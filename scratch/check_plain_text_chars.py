with open('scratch/ch_compiler_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's remove code blocks first
import re
text_no_code = re.sub(r'```.*?```', '', text, flags=re.DOTALL)
# Remove display math
text_no_code = re.sub(r'\\+\[.*?\\+\]', '', text_no_code, flags=re.DOTALL)
# Remove inline math
text_no_code = re.sub(r'\\+\(.*?\\+\)', '', text_no_code)
# Remove inline code
text_no_code = re.sub(r'`[^`\n]+`', '', text_no_code)

for ch in ['&', '%', '#', '_', '$']:
    print(f"Plain text char '{ch}': count = {text_no_code.count(ch)}")
