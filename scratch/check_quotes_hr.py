with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()
quotes = [i+1 for i, l in enumerate(lines) if l.strip().startswith('>')]
hrs = [i+1 for i, l in enumerate(lines) if l.strip() == '---' or l.strip() == '***']
print("Quotes:", quotes)
print("Horizontal rules:", hrs)
