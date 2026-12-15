import os, re, glob

root = r'C:\Users\hivee\Documents\GitHub\alldrova'
patterns = [
    r'https?://(?:www\.)?alldrova\.ru',
    r'//alldrova\.ru',
]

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
]

def is_excluded(line):
    for p in exclude_patterns:
        if re.search(p, line, re.I):
            return True
    return False

def repl(m):
    url = m.group(0)
    if url.startswith('//'):
        rest = url.split('/', 1)[1] if '/' in url.split('/',1)[1] else ''
        path = '/' + rest
    else:
        path = url.split('alldrova.ru', 1)[1] if 'alldrova.ru' in url else ''
    if path in ('', '/'):
        return 'index.html'
    return path.lstrip('/')

report = {}
for f in files:
    with open(f, 'r', encoding='utf-8', errors='replace') as fh:
        content = fh.read()
    new_content = content
    count = 0
    for line in content.splitlines(keepends=True):
        if is_excluded(line):
            continue
        for p in patterns:
            new_line, n = re.subn(p, repl, line)
            if n:
                count += n
                new_content = new_content.replace(line, new_line, 1)
    if count:
        report[os.path.basename(f)] = count
        with open(f, 'w', encoding='utf-8', newline='') as fh:
            fh.write(new_content)

print('Заменено файлов:', len(report))
for k, v in report.items():
    print(f'{k}: {v}')
