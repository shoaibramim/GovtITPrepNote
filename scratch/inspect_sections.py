import re

with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    raw = f.read()

# Let's inspect sections (## **...)
sec_headers = list(re.finditer(r'## \*\*(\d+)\.\s*([^\n]+)\*\*', raw))
print(f"Found {len(sec_headers)} numbered sections:")
for m in sec_headers:
    print(f"Section {m.group(1)}: {m.group(2).strip()}")
