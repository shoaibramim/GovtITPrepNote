with open('latex/ch11_compiler_design.tex', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Check non-ascii arrow →
for i, l in enumerate(lines):
    if '→' in l:
        print(f"Arrow at line {i+1}: {repr(l)}")

# Check unmatched \[ or \]
display_stack = []
for i, l in enumerate(lines):
    if r'\[' in l and r'\]' in l:
        continue
    if r'\[' in l:
        display_stack.append((i+1, l.strip()))
    if r'\]' in l:
        if display_stack:
            display_stack.pop()
        else:
            print(f"Unmatched \\] at line {i+1}: {repr(l.strip())}")

if display_stack:
    print(f"Unmatched \\[ (count {len(display_stack)}):")
    for line_no, content in display_stack[:15]:
        print(f"  Line {line_no}: {repr(content)}")

# Check unmatched \( or \)
inline_open = []
for i, l in enumerate(lines):
    # count \( and \) on this line
    c_open = l.count(r'\(')
    c_close = l.count(r'\)')
    if c_open != c_close:
        print(f"Line {i+1} inline math diff (open={c_open}, close={c_close}): {repr(l.strip())}")
