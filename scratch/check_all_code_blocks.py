with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()
fence_indices = [i for i, l in enumerate(lines) if l.strip().startswith('```')]

blocks = []
for k in range(0, len(fence_indices), 2):
    start = fence_indices[k]
    end = fence_indices[k+1]
    header = lines[start].strip()
    body = "\n".join(lines[start+1:end])
    blocks.append((start+1, end+1, header, body))

print(f"Extracted {len(blocks)} blocks.")
for idx, (s, e, h, b) in enumerate(blocks):
    first_few = b.strip().splitlines()[:2]
    first_few_str = " | ".join(first_few)
    print(f"Block {idx+1} (lines {s}-{e}): {first_few_str[:70]}")
