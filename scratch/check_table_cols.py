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

col_counts = {}
for idx, tbl in enumerate(tables):
    header = tbl[0][1]
    cols = [c.strip() for c in header.split('|')[1:-1]]
    num_cols = len(cols)
    col_counts[num_cols] = col_counts.get(num_cols, 0) + 1
    # print headers for tables with > 4 cols
    if num_cols > 4:
        print(f"Table {idx+1} (line {tbl[0][0]}): {num_cols} cols -> {cols}")

print("Column counts distribution:", col_counts)
