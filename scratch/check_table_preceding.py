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

for idx, tbl in enumerate(tables[:15]):
    first_line_idx = tbl[0][0] - 1  # 0-based
    # check preceding non-empty line
    preceding = ""
    for k in range(first_line_idx - 1, max(0, first_line_idx - 5), -1):
        if lines[k].strip():
            preceding = lines[k].strip()
            break
    print(f"Table {idx+1} (line {tbl[0][0]}): preceding line: {repr(preceding)}")
