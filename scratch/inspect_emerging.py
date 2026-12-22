import re, collections

with open('scratch/ch_emerging_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()
print(f"Total lines: {len(lines)}, chars: {len(text)}")
print("Last 30 lines:")
for l in lines[-30:]:
    print(" ", l)

parts = [(i+1, l) for i, l in enumerate(lines) if re.match(r'^#\s+\*\*Part', l.strip())]
print(f"\nParts ({len(parts)}):")
for p in parts:
    print(" ", p)

fences = [i+1 for i, l in enumerate(lines) if l.strip().startswith('```')]
print(f"\nCode fences: {len(fences)} (pairs={len(fences)%2==0})")

non_ascii = collections.Counter(ch for ch in text if ord(ch) >= 128)
print("\nNon-ASCII chars:", non_ascii.most_common(25))

for name in ['Ayan', 'Bilal', 'Chitra', 'Dipa', 'Emon', 'Farah', 'Gita']:
    if name.lower() in text.lower():
        print("Found example name:", name)

# Check image/favicon links
img_links = [i+1 for i, l in enumerate(lines) if 'images.openai.com' in l or 'google.com/s2/favicons' in l]
print(f"\nWeb artifact image/favicon lines ({len(img_links)}): {img_links[:15]}...")
