import glob
import re

tex_files = sorted(glob.glob('latex/*.tex'))
print(f"Scanning {len(tex_files)} .tex files...\n")

# 1. Check for 'rightarrow' or other math commands without backslash or inside \texttt
keywords = ['rightarrow', 'leftarrow', 'Rightarrow', 'Leftarrow', 'leftrightarrow', 'implies', 'iff', 'approx', 'neq', 'leq', 'geq', 'times', 'infty', 'emptyset', 'varnothing', 'subseteq', 'subset', 'notin']

for fpath in tex_files:
    with open(fpath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for i, l in enumerate(lines):
        for kw in keywords:
            # Check for $kw$ or bare kw without backslash
            if re.search(r'(?<![\\a-zA-Z])' + kw + r'(?![a-zA-Z])', l):
                print(f"[MISSING BACKSLASH] {fpath}:{i+1}: {l.strip()[:100]}")
            # Check for \texttt{... \kw ...} or \texttt{... $...$ ...}
            if r'\texttt{' in l and ('$' + kw in l or '\\' + kw in l):
                print(f"[IN TEXTTT] {fpath}:{i+1}: {l.strip()[:100]}")

print("\n--- Checking Non-ASCII characters across all .tex files ---")
non_ascii_summary = {}
for fpath in tex_files:
    with open(fpath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for i, l in enumerate(lines):
        for ch in l:
            if ord(ch) >= 128:
                non_ascii_summary.setdefault(ch, []).append((fpath, i+1, l.strip()[:80]))

for ch, locs in sorted(non_ascii_summary.items(), key=lambda x: -len(x[1])):
    print(f"Char {repr(ch)} (U+{ord(ch):04X}): {len(locs)} occurrences. First: {locs[0]}")
