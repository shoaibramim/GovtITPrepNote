with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()
fence_indices = [i for i, l in enumerate(lines) if l.strip().startswith('```')]

for k in range(0, len(fence_indices), 2):
    start = fence_indices[k]
    end = fence_indices[k+1]
    block = "\n".join(lines[start+1:end])
    for ch in ['ε', '→', '─', '↓', 'φ']:
        if ch in block:
            print(f"Block {k//2+1} (lines {start+1}-{end+1}) contains {ch}:")
            print(block[:150])
            print("---")
            break
