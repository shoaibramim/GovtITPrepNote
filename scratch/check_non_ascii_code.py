with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()
fence_indices = [i for i, l in enumerate(lines) if l.strip().startswith('```')]

code_text = []
for k in range(0, len(fence_indices), 2):
    start = fence_indices[k]
    end = fence_indices[k+1]
    code_text.append("\n".join(lines[start+1:end]))

all_code = "\n".join(code_text)
non_ascii = set(ch for ch in all_code if ord(ch) >= 128)
print("Non-ASCII chars in code blocks:", non_ascii)
for ch in sorted(non_ascii):
    print(f"Char: {ch} (ord {ord(ch)}, hex {hex(ord(ch))})")
