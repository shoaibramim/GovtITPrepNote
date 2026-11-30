with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = list(re.finditer(r'\\\(', text))
print(f"Total \\(: {len(matches)}")
for i, m in enumerate(matches[:10]):
    start = m.start()
    end = text.find(r'\)', start)
    snippet = text[start:end+2]
    print(f"--- Inline Math {i+1} ---")
    print(repr(snippet))
