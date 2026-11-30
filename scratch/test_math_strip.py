"""
Test math body cleaner and list continuity
"""
import re

def clean_math_body(math_str):
    s = math_str
    s = s.replace(r'\\\\', r'\\')
    s = re.sub(r'\\\\([a-zA-Z])', r'\\\1', s)
    s = re.sub(r'\\\\([\{\}\[\]\(\)\$\|\*])', r'\\\1', s)
    s = s.replace(r'\*', '*')
    s = s.strip()
    s = re.sub(r'^\\+', '', s).strip()
    s = re.sub(r'\\+$', '', s).strip()
    return s

test_snippets = [
    r"\\\n   X\rightarrow Y_1Y_2\ldots Y_n\\\n",
    r"FIRST(X)={X}\\",
    r"$\\in FOLLOW(S)\\",
    r"\\boxed{FOLLOW(S)=\\{\\$\\}}",
]

for snippet in test_snippets:
    cleaned = clean_math_body(snippet)
    print("RAW:", repr(snippet))
    print("CLEANED:", repr(cleaned))
    print("---")
