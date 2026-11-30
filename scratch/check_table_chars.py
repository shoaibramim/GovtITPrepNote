with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()

tables = []
current_table = []
in_table = False

for i, line in enumerate(lines):
    if line.strip().startswith('|') and '|' in line.strip()[1:]:
        if not in_table:
            in_table = True
            current_table = [(i+1, line)]
        else:
            current_table.append((i+1, line))
    else:
        if in_table:
            tables.append(current_table)
            in_table = False
            current_table = []
if in_table:
    tables.append(current_table)

table_text = "\n".join(" ".join(l for _, l in tbl) for tbl in tables)
print("Table text length:", len(table_text))
for ch in ['&', '%', '#', '_', '$', '\\', '<', '>']:
    print(f"Char '{ch}': count = {table_text.count(ch)}")
