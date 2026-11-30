import re

raw = r"| \(\|xy\|\leq p\) | \(\|vxy\|\leq p\) |"
# Protect \|
protected = re.sub(r'\\+\|', '@@PIPE@@', raw)
cells = [c.strip().replace('@@PIPE@@', r'\|') for c in protected.split('|')[1:-1]]
print("Cells:", cells)
