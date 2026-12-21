"""Check self-contained UML SVGs and optionally render two widths in local Chrome."""
import argparse
import base64
from collections import Counter
from pathlib import Path
import re
import shutil
import struct
import subprocess
import tempfile
try:
    import pyexpat
    import xml.etree.ElementTree as ET
except ImportError:
    # Some macOS Python builds link to a newer expat than the OS provides.
    from lxml import etree as ET


def inspect_svg(data):
    if b'<!DOCTYPE' in data:
        raise ValueError('请省略 DTD')
    root = ET.fromstring(data)
    if root.tag != '{http://www.w3.org/2000/svg}svg':
        raise ValueError('需要带 SVG 命名空间的根节点')
    view = list(map(float, re.split(r'[ ,]+', root.get('viewBox', '').strip())))
    if len(view) != 4 or min(view[2:]) <= 0:
        raise ValueError('请设置有效的 viewBox')
    for tag in ('title', 'desc', 'text'):
        if not any(''.join(e.itertext()).strip() for e in root.iter('{http://www.w3.org/2000/svg}' + tag)):
            raise ValueError(f'缺少 {tag}')
    ids = Counter(e.get('id') for e in root.iter() if 'id' in e.attrib)
    duplicates = sorted(k for k, count in ids.items() if count > 1)
    if duplicates:
        raise ValueError(f'重复 ID {duplicates}')
    refs = set()
    for e in root.iter():
        tag = e.tag.split('}')[-1]
        if tag in ('script', 'foreignObject', 'image'):
            raise ValueError(f'请使用独立的可编辑矢量元素替代 {tag}')
        for key, value in e.attrib.items():
            if key in ('aria-labelledby', 'aria-describedby'):
                refs.update(value.split())
            if key.split('}')[-1] == 'href':
                if not value.startswith('#'):
                    raise ValueError(f'外部引用 {value}')
                refs.add(value[1:])
        styles = ' '.join(e.attrib.values())
        if tag == 'style':
            styles += e.text or ''
        if '@import' in styles:
            raise ValueError('请内嵌样式')
        for link in re.findall(r'url\(\s*([^)]*)\)', styles):
            link = link.strip().strip("\"'")
            if not link.startswith('#'):
                raise ValueError(f'外部引用 {link}')
            refs.add(link[1:])
    if refs - ids.keys():
        raise ValueError(f'未定义的 ID {sorted(refs - ids.keys())}')
    return view[2:]


def previews(data, width, height, folder, stem):
    mac = Path('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
    chrome = str(mac) if mac.is_file() else (shutil.which('google-chrome') or shutil.which('chromium'))
    if not chrome:
        raise ValueError('生成预览需要 Chrome 或 Chromium')
    folder.mkdir(parents=True, exist_ok=True)
    encoded = base64.b64encode(data).decode('ascii')
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / 'preview.html'
        page.write_text('<!doctype html><style>body{margin:0}img{display:block;width:100%;height:100vh}</style>'
                        f'<img src="data:image/svg+xml;base64,{encoded}">')
        small = 1300 if width >= 1520 else 960
        for w in (round(width), small if width > small else round(width * 0.75)):
            h = round(w * height / width)
            out = folder / f'{stem}-{w}.png'
            shot = Path(tmp) / out.name
            proc = subprocess.run([
                chrome, '--headless', '--no-first-run', '--disable-background-networking',
                '--hide-scrollbars', '--force-device-scale-factor=1', f'--user-data-dir={tmp}/profile',
                f'--window-size={w},{h}', f'--screenshot={shot}', page.as_uri()
            ], capture_output=True, timeout=30)
            if proc.returncode or not shot.exists():
                raise ValueError(proc.stderr.decode(errors='replace')[-500:] or 'Chrome 未生成预览')
            png = shot.read_bytes()
            if struct.unpack('>II', png[16:24]) != (w, h):
                raise ValueError('Chrome 截图尺寸与预期不符')
            out.write_bytes(png)
            print(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('svg', type=Path, nargs='+')
    parser.add_argument('--preview', type=Path, metavar='DIR', help='写入原尺寸和缩略 PNG')
    args = parser.parse_args()
    failed = False
    for path in args.svg:
        try:
            data = path.read_bytes()
            width, height = inspect_svg(data)
            print(f'{path.name}  {width:g} × {height:g}  OK')
            if args.preview:
                previews(data, width, height, args.preview, path.stem)
        except (ET.ParseError, OSError, ValueError, subprocess.TimeoutExpired) as exc:
            print(f'{path}  ERROR  {exc}')
            failed = True
    raise SystemExit(int(failed))


if __name__ == '__main__':
    main()
