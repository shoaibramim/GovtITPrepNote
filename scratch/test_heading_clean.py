with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

import re
lines = text.splitlines()

for i, l in enumerate(lines):
    if l.startswith('## **') or l.startswith('### **'):
        raw_title = l.lstrip('#').strip().strip('*').strip()
        # Decode HTML entities
        raw_title = raw_title.replace('&#x20;', ' ')
        # Cleaned title
        cleaned_title = re.sub(r'^\d+(\.\d+)*\s*', '', raw_title)
        if i < 400: # print first few
            print(f"Line {i+1}: {repr(raw_title)} -> {repr(cleaned_title)}")
