import re

with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's check occurrences of \[ and \( and $
print("Occurrences of \\[:", text.count(r'\['))
print("Occurrences of \\]:", text.count(r'\]'))
print("Occurrences of \\(:", text.count(r'\('))
print("Occurrences of \\):", text.count(r'\)'))
print("Occurrences of $:", text.count('$'))

# Let's check some examples of math expressions
display_math = re.findall(r'\\\[(.*?)\\\]', text, re.DOTALL)
print(f"Total display math: {len(display_math)}")
for m in display_math[:5]:
    print("DISPLAY MATH SAMPLE:", repr(m.strip()))

inline_math = re.findall(r'\\\((.*?)\\\)', text)
print(f"Total inline math: {len(inline_math)}")
for m in inline_math[:5]:
    print("INLINE MATH SAMPLE:", repr(m.strip()))
