"""Publish only the signed AtomicCore Issue 5 feed. No private key needed."""
import hashlib
import json
from pathlib import Path
import struct
import subprocess
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

REPO = 'AtomicRPM/AtomicCore_C64'
KEY = Ed25519PublicKey.from_public_bytes(bytes.fromhex(
    'fac338d5c8a1b55db0c9152f28564045f3f434686a57f0a6465cf2d54106a199'))
NAMES = ['core3.bit','core.cfg','core.nxi','DISKIMG.OVL','DISKMGR.OVL',
         'FTPCHK.OVL','SIDCAT.OVL','SIDPLAY.OVL','SIDTAG.OVL']


def api(path, *args):
    return subprocess.check_output(['gh','api','repos/'+REPO+'/releases'+path,*args])


def get(asset, size):
    if asset['state'] != 'uploaded' or asset['size'] != size:
        raise ValueError('Incomplete asset '+asset['name'])
    raw = api('/assets/'+str(int(asset['id'])),'-H','Accept: application/octet-stream')
    if len(raw) != size:
        raise ValueError('Short asset')
    return raw


def build(releases, root):
    chosen = {}
    for release in releases:
        if release['draft']:
            continue
        files = {a['name']:a for a in release['assets']}
        if 'LATEST.BIN' not in files:
            continue
        beta = release['prerelease']
        channel = 'beta' if beta else 'stable'
        m = get(files['LATEST.BIN'],512)
        KEY.verify(m[448:],m[:448])
        magic, version, number = struct.unpack_from('<8s8sQ',m)
        if (magic != (b'AC64KS5B' if beta else b'AC64KS51') or
                not version.isdigit() or not 0 < number < 2**63 or any(m[348:448])):
            raise ValueError('Invalid channel or manifest')
        entries = chosen.setdefault(channel,{})
        if number in entries and entries[number][1] != m:
            raise ValueError('Build ID reused')
        entries[number] = version,m,files
    root.mkdir()
    (root/'probe.txt').write_bytes(b'ATOMICCORE-UPDATE05-OK\n')
    (root/'index.html').write_text('<title>AtomicCore C64</title>AtomicCore C64 update service\n')
    for channel, entries in chosen.items():
        number = max(entries)
        version,m,files = entries[number]
        if version != max(item[0] for item in entries.values()):
            raise ValueError('Version regression')
        out = root/channel
        out.mkdir()
        for i,name in enumerate(NAMES):
            size,h = struct.unpack_from('<I32s',m,24+36*i)
            if not 0 < size <= (2228224 if i == 0 else 65536):
                raise ValueError(name)
            data = get(files[name],size)
            if hashlib.sha256(data).digest() != h:
                raise ValueError('Digest mismatch '+name)
            (out/name).write_bytes(data)
        (out/'LATEST.BIN').write_bytes(m)
        print(channel,version.decode(),number)


if __name__ == '__main__':
    pages=json.loads(api('?per_page=100','--paginate','--slurp'))
    build([r for page in pages for r in page],Path('site'))
