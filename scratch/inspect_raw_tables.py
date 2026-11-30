import re

with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# Find tables in raw text
# Tables are marked by | ... |
tables = []
current_table = []
for line in text.splitlines():
    if line.strip().startswith('|') and line.strip().endswith('|'):
        current_table.append(line.strip())
    else:
        if current_table:
            tables.append(current_table)
            current_table = []
if current_table:
    tables.append(current_table)

print(f"Total markdown tables: {len(tables)}")
for i, t in enumerate(tables):
    header = t[0]
    cols = [c.strip() for c in header.split('|')[1:-1]]
    print(f"Table {i+1} ({len(cols)} cols, {len(t)-2} rows): {' | '.join(cols[:4])}")
