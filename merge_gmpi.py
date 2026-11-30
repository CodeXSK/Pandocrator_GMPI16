"""Merge separate GMPI builds. Inputs: directories containing extracted modules."""
import argparse, pathlib, shutil, plistlib, subprocess, sys, struct

def discover(root):
    found = {}
    for p in root.rglob('*.gmpi'):
        if any(a.suffix == '.gmpi' for a in p.parents): continue
        if p.name in found: raise ValueError(f'Duplicate module: {p.name}')
        found[p.name] = p
    return found

def pe_x64(p):
    with p.open('rb') as f:
        if f.read(2) != b'MZ': return False
        f.seek(60); off=struct.unpack('<I', f.read(4))[0]; f.seek(off)
        return f.read(6)==b'PE\0\0\x64\x86'

def merge(win, mac, out, check_arch=True):
    w,m=discover(win),discover(mac)
    if not w or w.keys()!=m.keys(): raise ValueError(f'Unmatched modules: Windows only {w.keys()-m.keys()}, Mac only {m.keys()-w.keys()}')
    if out.exists(): raise ValueError('Output already exists; choose an empty new destination')
    for name in sorted(w):
        if not w[name].is_file() or not pe_x64(w[name]): raise ValueError(f'Not a Windows x64 DLL: {w[name]}')
        if not m[name].is_dir(): raise ValueError(f'Not a Mac bundle: {m[name]}')
        info=plistlib.loads((m[name]/'Contents/Info.plist').read_bytes())
        exe=info['CFBundleExecutable']; binary=m[name]/'Contents/MacOS'/exe
        if not binary.is_file(): raise ValueError(f'Missing executable: {binary}')
        if check_arch:
            arches=subprocess.check_output(['lipo','-archs',str(binary)],text=True).split()
            if not {'x86_64','arm64'}.issubset(arches): raise ValueError(f'{name}: missing architecture: {arches}')
        print(f'Validated {name}')
    for name in sorted(w):
        dest=out/name; shutil.copytree(m[name],dest,symlinks=True)
        folder=dest/'Contents/x86_64-win'; folder.mkdir(exist_ok=True)
        shutil.copy2(w[name],folder/name)
        if (folder/name).read_bytes()!=w[name].read_bytes(): raise ValueError('Copy verification failed')
    print(f'Merged {len(w)} modules into {out}')

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('windows',type=pathlib.Path); p.add_argument('mac',type=pathlib.Path); p.add_argument('output',type=pathlib.Path); p.add_argument('--skip-lipo',action='store_true',help='Only for local Windows packaging; does not verify Mac architecture'); a=p.parse_args()
    merge(a.windows,a.mac,a.output,not a.skip_lipo)
