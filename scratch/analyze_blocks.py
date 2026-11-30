import re

with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's count how many ``` lines there are
lines = text.splitlines()
fence_lines = [i+1 for i, l in enumerate(lines) if l.strip().startswith('```')]
print(f"Total lines starting with ```: {len(fence_lines)}")
print("Fence line numbers:", fence_lines[:20])

# Verify if they are in pairs
if len(fence_lines) % 2 == 0:
    print(f"Verified: {len(fence_lines)} fence lines form exactly {len(fence_lines)//2} code blocks.")
else:
    print(f"WARNING: Odd number of fence lines: {len(fence_lines)}")
