import glob
import re

tex_files = sorted(glob.glob('latex/*.tex'))

print("=== 1. Searching for 'rightarrow' or '$rightarrow$' or '\\textbackslash{}' ===")
for fpath in tex_files:
    with open(fpath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for i, l in enumerate(lines):
        if 'rightarrow' in l.lower():
            # Check if it's NOT preceded by \
            if re.search(r'(?<!\\)rightarrow', l, re.IGNORECASE):
                print(f"[NO BACKSLASH rightarrow] {fpath}:{i+1}: {l.strip()[:120]}")
        if r'\textbackslash' in l:
            # Check if it's inside math or looks like escaped LaTeX
            if any(cmd in l for cmd in ['rightarrow', 'leftarrow', 'frac', 'times', 'theta', 'eta', 'nabla', 'sum', 'sigma', 'pi', 'boxed', 'leq', 'geq', 'neq', 'approx']):
                print(f"[ESCAPED LATEX] {fpath}:{i+1}: {l.strip()[:120]}")

print("\n=== 2. Searching for '$<word>$' or '$\textbackslash...' ===")
for fpath in tex_files:
    with open(fpath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for i, l in enumerate(lines):
        if re.search(r'\$(?:rightarrow|leftarrow|Rightarrow|Leftarrow|to|implies|times|div|sigma|pi|cup|cap|neq|leq|geq)\$', l):
            print(f"[LITERAL MATH WORD] {fpath}:{i+1}: {l.strip()[:120]}")

print("\n=== 3. Searching for raw Unicode '—' (em-dash) or '°' or other non-ASCII in non-comment lines ===")
for fpath in tex_files:
    with open(fpath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for i, l in enumerate(lines):
        if l.lstrip().startswith('%'):
            continue
        for ch in l:
            if ord(ch) >= 128:
                print(f"[NON-ASCII {repr(ch)} U+{ord(ch):04X}] {fpath}:{i+1}: {l.strip()[:100]}")
                break
