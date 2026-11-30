with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

import re
names_to_check = ['Alice', 'Bob', 'Charlie', 'David', 'Rahim', 'Karim', 'John', 'Jane', 'Smith', 'Doe', 'Shoaib', 'Ramim', 'Tonmoy', 'Tareq', 'Zunaeed', 'Likhon', 'Sifat', 'Hridoy', 'Bappi', 'Aurnob', 'Avinash', 'Talukder', 'Shojib']
for n in names_to_check:
    if n.lower() in text.lower():
        print(f"Found name: {n}")
