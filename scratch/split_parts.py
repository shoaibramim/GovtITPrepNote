import re

with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    raw = f.read()

# Let's inspect parts positions
part_headers = list(re.finditer(r'# \*\*Part (\d+):([^\n]+)\*\*', raw))
print(f"Found {len(part_headers)} parts:")
for i, m in enumerate(part_headers):
    num = m.group(1)
    title = m.group(2).strip()
    start = m.start()
    end = part_headers[i+1].start() if i+1 < len(part_headers) else len(raw)
    print(f"Part {num}: {title} (chars: {end - start})")
