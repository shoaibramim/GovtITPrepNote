with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

import re

# Find all display math: \[ ... \] or \\[ ... \\]
# Notice in raw text, it starts with \\[ or \[ and ends with \\] or \]
# Let's inspect the exact patterns
display_matches = re.findall(r'\\+\[(.*?)\\+\]', text, re.DOTALL)
print(f"Total display math matches: {len(display_matches)}")

# Check some samples after replacing \\ with \
for i, m in enumerate(display_matches[::30]):
    cleaned = m.replace('\\\\', '\\').strip()
    print(f"Sample {i+1}: {repr(cleaned[:80])}")

inline_matches = re.findall(r'\\+\((.*?)\\+\)', text)
print(f"Total inline math matches: {len(inline_matches)}")
for i, m in enumerate(inline_matches[::30]):
    cleaned = m.replace('\\\\', '\\').strip()
    print(f"Inline Sample {i+1}: {repr(cleaned[:80])}")
