"""Build AtomicCore Pages from the signed RC14 floor and GitHub releases."""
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
FLOOR = {
    'stable': '37d3cb32e6f8dd60e305adf95d9125def27d4b83a46df39f88b1da1a1786984b',
    'beta': '5c6d7b940af3476aa73cfdb00ab552a2e8e9d60543246d768b17cab6ab90377a',
}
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

def build(releases,root):
    candidates={}
    original={}
    for ch,expected in FLOOR.items():
        folder=BASE/ch
        m=local(folder,'LATEST.BIN',512)
        require(hashlib.sha256(m).hexdigest()==expected,'Unexpected RC14 baseline '+ch)
        number,version,legacy=parse(m,ch)
        require(not legacy,'RC14 baseline required')
        original[ch]=payload(m,version,lambda name,size:local(folder,name,size))
        candidates[ch]={number:(version,m,None,False)}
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
            entries[number]=(version,m,assets,legacy)
    output={'probe.txt':b'ATOMICCORE-UPDATE05-OK\n',
            'index.html':b'<title>AtomicCore C64</title>AtomicCore C64 update service\n'}
    for ch,entries in candidates.items():
        number=max(entries)
        version,m,assets,legacy=entries[number]
        require(version==max(x[0] for x in entries.values()),'Version regression '+ch)
        require(not legacy,'Refusing nine-file downgrade '+ch)
        if assets is None:
            files=original[ch]
        else:
            files=payload(m,version,lambda name,size:get(assets[name],size))
        output.update({ch+'/'+n:d for n,d in files.items()})
        print('PASS',ch,version.decode(),number,'release' if assets else 'verified RC14 baseline')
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
