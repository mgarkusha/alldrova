import os, re, glob

root = r'C:\Users\hivee\Documents\GitHub\alldrova'
files = glob.glob(os.path.join(root, '*.html')) + glob.glob(os.path.join(root, '*.css'))
files = [f for f in files if os.path.isfile(f)]

exclude_patterns = [
    r'<link[^>]*rel=["\']canonical["\']',
    r'<meta[^>]*property=["\']og:url["\']',
    r'<meta[^>]*property=["\']og:image["\']',
    r'application/ld\+json',
    r'yandex\.metrika',
    r'yandex\.maps',
    r'googleapis\.com',
    r'fonts\.googleapis\.com',
    r'whatsapp\.com',
    r't\.me/',
    r'vk\.com',
    r'tel:',
    r'mailto:',
    r'<!--#include',
]

def is_excluded(line):
    for p in exclude_patterns:
        if re.search(p, line, re.I):
            return True
    return False

prefix_pattern = re.compile(r'index\.html/')

report = {}
for f in files:
    with open(f, 'r', encoding='utf-8', errors='replace') as fh:
        content = fh.read()
    new_content = content
    count = 0
    for line in content.splitlines(keepends=True):
        if is_excluded(line):
            continue
        new_line, n = prefix_pattern.subn('', line)
        if n:
            count += n
            new_content = new_content.replace(line, new_line, 1)
    if count:
        report[os.path.basename(f)] = count
        with open(f, 'w', encoding='utf-8', newline='') as fh:
            fh.write(new_content)

print('Исправлено файлов:', len(report))
for k, v in report.items():
    print(f'{k}: {v}')

remaining = []
for f in files:
    with open(f, 'r', encoding='utf-8', errors='replace') as fh:
        if 'index.html/' in fh.read():
            remaining.append(os.path.basename(f))
print('Осталось файлов с index.html/:', len(remaining))
for r in remaining:
    print(' ', r)
