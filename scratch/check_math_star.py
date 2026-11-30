with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

import re

display_matches = re.findall(r'\\+\[(.*?)\\+\]', text, re.DOTALL)
count_star = sum(1 for m in display_matches if r'\*' in m or r'\\*' in m)
print(f"Display math containing \\*: {count_star}")

inline_matches = re.findall(r'\\+\((.*?)\\+\)', text)
count_star_inline = sum(1 for m in inline_matches if r'\*' in m or r'\\*' in m)
print(f"Inline math containing \\*: {count_star_inline}")
