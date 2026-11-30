with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

import collections
non_ascii = collections.Counter(ch for ch in text if ord(ch) >= 128)
for ch, count in non_ascii.most_common():
    print(f"Char: {repr(ch)} ({hex(ord(ch))}), count: {count}")
