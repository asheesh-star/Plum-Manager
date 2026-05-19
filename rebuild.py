#!/usr/bin/env python3
"""
rebuild.py
----------
After editing any pages/page-NAME.html file, run:
    python3 rebuild.py

It replaces the matching block in index.html and saves it.
Then just refresh index.html in your browser.
"""
import os

BASE = os.path.dirname(os.path.abspath(__file__))

# (name, start_line, end_line)  — 1-indexed, inclusive
PAGES = [
    ('dashboard', 80,  247),
    ('menu',      250, 255),
    ('staff',     258, 260),
    ('orders',    263, 265),
    ('online',    268, 382),
    ('store',     385, 407),
    ('auth',      410, 508),
    ('alerts',    511, 546),
    ('devices',   549, 586),
    ('coupons',   1246, 1248),
    ('tax',       1266, 1269),
]

index_path = os.path.join(BASE, 'index.html')
with open(index_path, encoding='utf-8') as f:
    lines = f.readlines()

# Process pages in reverse order so line numbers stay valid
offset = 0  # track cumulative line shift
changes = []

# Build list of replacements (we apply all at once after reading)
replacements = []
for name, start, end in PAGES:
    page_file = os.path.join(BASE, 'pages', f'page-{name}.html')
    if not os.path.exists(page_file):
        print(f'  SKIP (not found): pages/page-{name}.html')
        continue
    with open(page_file, encoding='utf-8') as f:
        new_block = f.readlines()
        # Ensure it ends with newline
        if new_block and not new_block[-1].endswith('\n'):
            new_block[-1] += '\n'
    replacements.append((name, start, end, new_block))

# Apply in reverse order (largest line numbers first) to preserve positions
replacements.sort(key=lambda x: x[1], reverse=True)
for name, start, end, new_block in replacements:
    lines[start-1:end] = new_block
    old_len = end - start + 1
    new_len = len(new_block)
    print(f'  Updated: page-{name}.html  ({old_len} lines → {new_len} lines)')

with open(index_path, 'w', encoding='utf-8') as f:
    f.writelines(lines)

print('\nDone! Refresh index.html in your browser.')
