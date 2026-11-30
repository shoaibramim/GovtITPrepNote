with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'\\\[(.*?)\\\]', text, re.DOTALL)
if m:
    raw_snippet = m.group(0)
    print("Exact characters in snippet:")
    for ch in raw_snippet:
        print(f"{ch} (ord {ord(ch)})", end=' ')
    print()
    print("Snippet print:")
    print(raw_snippet)
