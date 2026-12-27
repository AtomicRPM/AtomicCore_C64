"""Build AtomicCore Pages from the signed 2.07 floor and GitHub releases."""
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import tempfile
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

REPO = 'AtomicRPM/AtomicCore_C64'
KEY = Ed25519PublicKey.from_public_bytes(bytes.fromhex(
    'fac338d5c8a1b55db0c9152f28564045f3f434686a57f0a6465cf2d54106a199'))
NAMES = ('core3.bit','core.cfg','core.nxi','DISKIMG.OVL','DISKMGR.OVL',
         'FTPCHK.OVL','SIDCAT.OVL','SIDPLAY.OVL','SIDTAG.OVL','UPDATE.OVL')
SIZES = (2192107,584,28376,7168,5120,10496,4608,6656,6912,5888)
FLOOR = {'stable': '4d32f7b819456828901524a2e719f3cd888b00bb0490bc903cbe62fbaa3af91c', 'beta': '077932a4d9016f040f2c92ac23e0b1e36fbe6760d5ebb3e9a8e452a4f48eb3d0'}
from cryptography.hazmat.primitives.asymmetric import rsa,padding
from cryptography.hazmat.primitives import hashes
DEVICE=rsa.RSAPublicNumbers(65537,23552655727053320411475913441030854720288943950601072584895805348263408554892609349853998747087735291546739634757967281643876584703721188454416994094684926118480093703955250561414854014363605247980263363966810881588421769327007812768307996330311163395514809807501777303156640607409082649396806887245341483160289244873731423061319003872272347013842996967960398565945375501046497583676185075832943429844602881202483717430960988721138192573441064809603997313129030054728036039475519469340958575649639082283972089743755648571383190836964571994544771746019818205796765918549991911487904216734958908353611487406839773976087).public_key()
BASE = Path(__file__).resolve().parent

def require(ok, message):
    if not ok:
        raise ValueError(message)

def api(path,*args):
    return subprocess.check_output(['gh','api','repos/'+REPO+'/releases'+path,*args])

def get(asset,size):
    require(asset['state']=='uploaded' and asset['size']==size,'Bad asset '+asset['name'])
    data=api('/assets/'+str(int(asset['id'])),'-H','Accept: application/octet-stream')
    require(len(data)==size,'Short asset')
    return data

def local(folder,name,size):
    p=folder/name
    require(not folder.is_symlink() and not p.is_symlink() and p.is_file()
            and p.stat().st_size==size,'Bad local file '+str(p))
    return p.read_bytes()

def parse(m,channel):
    require(len(m)==512,'Manifest size')
    KEY.verify(m[448:],m[:448])
    magic,version,number=struct.unpack_from('<8s8sQ',m)
    require(magic=={'stable':b'AC64KS51','beta':b'AC64KS5B'}[channel]
            and version.isdigit() and 0<number<2**63,'Invalid channel or version')
    legacy=not any(m[348:448])
    if not legacy:
        require(any(m[384:416]) and m[416:448]==b'RC14PAIR'.ljust(32,b'\0'),
                'Unknown signed layout')
    for i in range(9 if legacy else 10):
        size=struct.unpack_from('<I',m,24+36*i)[0]
        require(0<size<=(2228224 if i==0 else 65536),'Invalid size '+NAMES[i])
        if not legacy:
            require(size==SIZES[i],'Wrong RC14 size '+NAMES[i])
    return number,version,legacy

def payload(m,version,reader):
    result={'LATEST.BIN':m}
    for i,name in enumerate(NAMES):
        size,h=struct.unpack_from('<I32s',m,24+36*i)
        raw=reader(name,size)
        require(len(raw)==size and hashlib.sha256(raw).digest()==h,'Digest mismatch '+name)
        if i==0:
            require(raw[40:48]==version,'Core UserID mismatch')
        result[name]=raw
    return result

NOTES_BEGIN = '<!-- ATOMICCORE-OSD-NOTES -->'
NOTES_END = '<!-- /ATOMICCORE-OSD-NOTES -->'
NOTES_LEGACY = {
    b'02080007': ('FIX TAPE FAST LOADERS','1280 KIB TAP CAPACITY',
                  'FTP SAVE STATE TRANSFERS','1351 MOUSE SUPPORT',
                  'OTA INSTALL AND RESTART UI','HARDWARE RESOURCE SAVINGS'),
    b'02080006': ('FIX CIA2 TAPE TIMING','FTP SAVE STATE TRANSFERS',
                  'LARGER TAP FILES','OTA DOWNLOAD SUCCESS MSG'),
}

def notes_bullets(items):
    items = tuple(items)
    if not 1 <= len(items) <= 8:
        raise ValueError('Provide 1-8 release-note bullets')
    for item in items:
        if (type(item) is not str or not 1 <= len(item) <= 28
                or item.strip() != item or
                any(c not in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 /.-+()' for c in item)):
            raise ValueError('OSD bullet must be 1-28 uppercase ASCII characters: '+repr(item))
    return items

def notes_from_body(body, version):
    body = body or ''
    if NOTES_BEGIN not in body and NOTES_END not in body:
        return NOTES_LEGACY.get(version, ('NO NOTES AVAILABLE',))
    # Malformed metadata must not disrupt delivery of the signed release.
    if body.count(NOTES_BEGIN) != 1 or body.count(NOTES_END) != 1:
        return ('NO NOTES AVAILABLE',)
    _, _, tail = body.partition(NOTES_BEGIN)
    content, sep, _ = tail.partition(NOTES_END)
    if not sep:
        return ('NO NOTES AVAILABLE',)
    rows = [s.strip() for s in content.splitlines() if s.strip()]
    if not all(s.startswith('- ') for s in rows):
        return ('NO NOTES AVAILABLE',)
    try:
        return notes_bullets([s[2:] for s in rows])
    except ValueError:
        return ('NO NOTES AVAILABLE',)


def notes_date(bitstream):
    """Read only the calendar date in Xilinx header field c."""
    import datetime
    if not bitstream or bitstream[:13]!=bytes.fromhex('00090FF00FF00FF00FF0000001'):
        return bytes(8)
    pos=13
    for field in b'abc':
        if pos+3>len(bitstream) or bitstream[pos]!=field:
            return bytes(8)
        size=int.from_bytes(bitstream[pos+1:pos+3],'big')
        pos+=3
        if pos+size>len(bitstream):return bytes(8)
        raw=bitstream[pos:pos+size].rstrip(b'\0')
        pos+=size
    try:
        return datetime.date.fromisoformat(raw.decode('ascii').replace('/','-')).strftime('%Y%m%d').encode('ascii')
    except ValueError:
        return bytes(8)

def notes_record(manifest, body, channel, bitstream=None):
    # Caller has already verified the signed manifest and selected the exact
    # release. This informational record is NOT signed; never install from it.
    magic, version, build = struct.unpack_from('<8s8sQ', manifest)
    if (len(manifest) != 512 or magic != {'stable': b'AC64KS51','beta': b'AC64KS5B'}[channel]
            or not version.isdigit() or not 0 < build < 2**63):
        raise ValueError('Invalid manifest for notes')
    rows = notes_bullets(notes_from_body(body, version))
    out = bytearray(768)  # same HTTP body size as SIGNED.BIN; distinct magic
    out[:24] = manifest[:24]
    out[24:32] = notes_date(bitstream)
    out[7] = ord('N' if channel == 'stable' else 'M')
    def glyph(c):
        return ord(c)-64 if 'A' <= c <= 'Z' else ord(c)&63
    screen = ''.join(('  - '+row).ljust(32) for row in rows).ljust(256)
    out[256:512] = bytes(glyph(c) for c in screen)
    return bytes(out)

def stable_distribution(files, assets):
    # A separate PC download; never add it to the signed OTA slot layout.
    names = {b'02090001':'AtomicCore-C64-v2.09-Stable.zip',
             b'02090006':'AtomicCore-C64-v2.09-Hotfix1-Stable.zip'}
    name = names.get(files['LATEST.BIN'][8:16])
    if name is None:
        return {}
    import io
    import zipfile
    require(name in assets and name+'.sha256' in assets, 'Missing stable distribution')
    size = assets[name]['size']
    require(0 < size <= 16*1024*1024, 'Unexpected stable ZIP size')
    archive = get(assets[name], size)
    checksum = (hashlib.sha256(archive).hexdigest()+'  '+name+'\n').encode()
    require(get(assets[name+'.sha256'],len(checksum)) == checksum, 'Stable ZIP checksum mismatch')
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        names=z.namelist()
        require(len(names)==len(set(names)) and sum(i.file_size for i in z.infolist())<32*1024*1024,
                'Unsafe stable ZIP')
        require(all(not n.startswith('/') and '..' not in n.split('/') and '\\' not in n for n in names),
                'Unsafe stable ZIP path')
        require(z.testzip() is None, 'Corrupt distribution')
        for n in NAMES:
            path=('machines/atomic_c64/' if n in NAMES[:3] else 'C64/')+n
            require(z.read(path)==files[n], 'Distribution/OTA mismatch '+n)
        require(z.read('C64/ACTV.MAN')==files['LATEST.BIN'], 'Distribution manifest mismatch')
        require(b'PAL core only' in z.read('README.txt'), 'Missing PAL warning')
    return {'downloads/'+name:archive,'downloads/'+name+'.sha256':checksum,
            'index.html': ('<title>AtomicCore C64</title><h1>AtomicCore C64 v2.09</h1>'
                           '<p>PAL core only. AtomicCore C64 is permanently PAL-only; NTSC support will not be implemented.</p>'
                           '<p><a href="downloads/'+name+'">Stable distribution ZIP</a> '
                           '<a href="downloads/'+name+'.sha256">SHA256</a></p>').encode()}


def build(releases,root):
    candidates={}
    original={}
    for ch,expected in FLOOR.items():
        folder=BASE/ch
        m=local(folder,'LATEST.BIN',512)
        require(hashlib.sha256(m).hexdigest()==expected,'Unexpected 2.07 baseline '+ch)
        number,version,legacy=parse(m,ch)
        require(not legacy,'2.07 baseline required')
        original[ch]=payload(m,version,lambda name,size:local(folder,name,size))
        candidates[ch]={number:(version,m,None,False,None)}
    s,b=original['stable'],original['beta']
    require(s['LATEST.BIN'][384:416]==b['LATEST.BIN'][384:416]
            and all(s[n]==b[n] for n in NAMES[1:]),'Mixed baseline pair')
    for release in releases:
        if release['draft']:
            continue
        assets={a['name']:a for a in release['assets']}
        if 'LATEST.BIN' not in assets:
            continue
        require(len(assets)==len(release['assets']),'Duplicate release asset')
        ch='beta' if release['prerelease'] else 'stable'
        m=get(assets['LATEST.BIN'],512)
        number,version,legacy=parse(m,ch)
        entries=candidates[ch]
        if number in entries:
            require(entries[number][1]==m,'Build ID reused in '+ch)
        else:
            entries[number]=(version,m,assets,legacy,release.get('body'))
    output={'probe.txt':b'ATOMICCORE-UPDATE05-OK\n',
            'index.html':b'<title>AtomicCore C64</title>AtomicCore C64 update service\n'}
    for ch,entries in candidates.items():
        number=max(entries)
        version,m,assets,legacy,notes_body=entries[number]
        require(version==max(x[0] for x in entries.values()),'Version regression '+ch)
        require(not legacy,'Refusing nine-file downgrade '+ch)
        if assets is None:
            files=original[ch]
        else:
            files=payload(m,version,lambda name,size:get(assets[name],size))
        signed=get(assets['SIGNED.BIN'],768) if assets else local(BASE/ch,'SIGNED.BIN',768)
        require(signed[:512]==m,'Signed manifest differs')
        DEVICE.verify(signed[512:],m,padding.PKCS1v15(),hashes.SHA256())
        files['SIGNED.BIN']=signed
        files['NOTES.BIN']=notes_record(m,notes_body,ch,files['core3.bit'])
        require(all(files[n]==original[ch][n] for n in NAMES[1:3]),'Machine asset change requires SD package')
        output.update({ch+'/'+n:d for n,d in files.items()})
        if ch=='stable' and assets is not None:
            output.update(stable_distribution(files,assets))
        print('PASS',ch,version.decode(),number,'release' if assets else 'verified 2.07 baseline')
    root.mkdir()
    for name,raw in output.items():
        p=root/name
        p.parent.mkdir(exist_ok=True)
        p.write_bytes(raw)
        require(p.read_bytes()==raw,'Write failed '+name)

if __name__=='__main__':
    import sys
    if sys.argv[1:]==['--check-local']:
        with tempfile.TemporaryDirectory() as t:
            build([],Path(t)/'site')
        print('PASS local baseline. No GitHub access or deployment.')
    else:
        require(len(sys.argv)==1,'Use --check-local or no arguments')
        pages=json.loads(api('?per_page=100','--paginate','--slurp'))
        build([r for page in pages for r in page],Path('site'))
