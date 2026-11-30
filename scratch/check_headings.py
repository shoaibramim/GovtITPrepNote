with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()
headings = [(i+1, l) for i, l in enumerate(lines) if l.strip().startswith('#')]

for line_no, h in headings:
    # check if any heading doesn't match standard
    if not (h.startswith('# **') or h.startswith('## **') or h.startswith('### **') or h.startswith('#### **')):
        print(f"Non-standard heading at line {line_no}: {repr(h)}")
