with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

import re
inline_codes = re.findall(r'`([^`\n]+)`', text)
print(f"Total inline code snippets: {len(inline_codes)}")
for c in inline_codes[:25]:
    print(repr(c))
