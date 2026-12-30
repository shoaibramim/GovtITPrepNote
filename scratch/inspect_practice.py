import re, collections

with open('scratch/ch_practice_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()
print(f"Total lines: {len(lines)}, chars: {len(text)}")
print("Last 25 lines:")
for l in lines[-25:]:
    print(" ", l)

secs = [(i+1, l) for i, l in enumerate(lines) if re.match(r'^##?\s+\*\*', l.strip())]
print(f"\nSections ({len(secs)}):")
for s in secs[:30]:
    print(" ", s)
if len(secs) > 30:
    print("  ...")
    for s in secs[-10:]:
        print(" ", s)

fences = [i+1 for i, l in enumerate(lines) if l.strip().startswith('```')]
print(f"\nCode fences: {len(fences)} (pairs={len(fences)%2==0})")

non_ascii = collections.Counter(ch for ch in text if ord(ch) >= 128)
print("\nNon-ASCII chars:", non_ascii.most_common(25))

for name in ['Rahim', 'Karim', 'Ayan', 'Bilal', 'Chitra', 'Dipa', 'Emon', 'Farah', 'Gita']:
    if re.search(r'\b' + name + r'\b', text, re.IGNORECASE):
        print("Found example name:", name)
