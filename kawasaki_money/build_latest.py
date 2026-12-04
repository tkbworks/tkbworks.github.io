#!/usr/bin/env python3
"""最新の items-YYYY-MM.json を自動で選んで build_site.py を実行するラッパー。
GitHub Actions から呼ばれる想定。出力先はこのスクリプトと同じフォルダ。
使い方: python3 build_latest.py [YYYY-MM-DD]
"""
import glob, os, re, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))

def key(path):
    m = re.search(r'items-(\d{4})-(\d{2})\.json$', os.path.basename(path))
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)

candidates = sorted(glob.glob(os.path.join(here, 'items-*.json')), key=key)
if not candidates:
    sys.exit('items-*.json が見つかりません')
latest = candidates[-1]
print(f'using {os.path.basename(latest)}')
cmd = [sys.executable, os.path.join(here, 'build_site.py'), latest, here]
if len(sys.argv) > 1:
    cmd.append(sys.argv[1])
subprocess.run(cmd, check=True)
