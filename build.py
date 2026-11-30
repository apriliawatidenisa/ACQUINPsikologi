#!/usr/bin/env python3
"""Bangun halaman statis: index.html dan halaman/annex-N/index.html dari template.html + data.js.
Jalankan ulang setelah mengubah template.html atau daftar annex di data.js:  python3 build.py"""
import re, os
t = open('template.html', encoding='utf-8').read()
d = open('data.js', encoding='utf-8').read()
nums = sorted({int(x) for x in re.findall(r'(\d+):"', d)})
def page(base, cur, title):
    return t.replace('{{BASE}}', base).replace('{{CUR}}', str(cur)).replace('{{TITLE}}', title)
open('index.html', 'w', encoding='utf-8').write(page('', 0, 'Dokumen ACQUIN Psikologi'))
os.makedirs('halaman', exist_ok=True)
open('halaman/index.html', 'w', encoding='utf-8').write(page('../', 0, 'Halaman — Dokumen ACQUIN Psikologi'))
for n in nums:
    os.makedirs(f'halaman/annex-{n}', exist_ok=True)
    open(f'halaman/annex-{n}/index.html', 'w', encoding='utf-8').write(page('../../', n, f'ANNEX {n} — Dokumen ACQUIN Psikologi'))
open('404.html', 'w', encoding='utf-8').write(page('/', 0, 'Halaman tidak ditemukan'))
print(len(nums), 'annex dibuat')
