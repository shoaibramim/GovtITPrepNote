"""
Verification script for latex/ch11_compiler_design.tex
"""

import re

with open('latex/ch11_compiler_design.tex', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()

# 1. Check environment balances
envs = ['lstlisting', 'table', 'tabularx', 'longtable', 'enumerate', 'itemize', 'quote']
for env in envs:
    begins = text.count(f'\\begin{{{env}}}')
    ends = text.count(f'\\end{{{env}}}')
    print(f"Environment '{env}': begin={begins}, end={ends} -> {'MATCH' if begins == ends else 'MISMATCH!'}")

# 2. Check math delimiter balance
display_begins = text.count(r'\[')
display_ends = text.count(r'\]')
print(f"Display math: \\[ = {display_begins}, \\] = {display_ends} -> {'MATCH' if display_begins == display_ends else 'MISMATCH!'}")

inline_begins = text.count(r'\(')
inline_ends = text.count(r'\)')
print(f"Inline math: \\( = {inline_begins}, \\) = {inline_ends} -> {'MATCH' if inline_begins == inline_ends else 'MISMATCH!'}")

# 3. Check for any non-ASCII characters
non_ascii = set(ch for ch in text if ord(ch) >= 128)
print(f"Non-ASCII characters in generated tex: {non_ascii}")

# 4. Check for any unmatched curly braces outside of code blocks
# Strip lstlisting blocks first
text_no_code = re.sub(r'\\begin\{lstlisting\}.*?\\end\{lstlisting\}', '', text, flags=re.DOTALL)
open_braces = text_no_code.count('{') - text_no_code.count(r'\{')
close_braces = text_no_code.count('}') - text_no_code.count(r'\}')
print(f"Curved braces: {open_braces} open, {close_braces} close -> diff = {open_braces - close_braces}")
