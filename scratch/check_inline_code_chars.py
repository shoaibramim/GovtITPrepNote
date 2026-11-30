with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

import re
inline_codes = re.findall(r'`([^`\n]+)`', text)
special = set()
for c in inline_codes:
    for ch in c:
        if ch in '_&%#$<>{}~^\\':
            special.add(ch)
print("Special chars found in inline code:", special)
for c in inline_codes:
    if any(ch in c for ch in special):
        print(f"Code with special: {repr(c)}")
