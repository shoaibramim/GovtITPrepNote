import glob
import re

tex_files = sorted(glob.glob('latex/*.tex'))

for fpath in tex_files:
    with open(fpath, 'r', encoding='utf-8') as f:
        text = f.read()
    for idx, m in enumerate(re.finditer(r'\\begin\{lstlisting\}(.*?)\\end\{lstlisting\}', text, re.DOTALL), 1):
        body = m.group(1)
        if '$' in body or '\\' in body:
            # Check if it has LaTeX math like $\rightarrow$, $\leftrightarrow$, $\times$, etc.
            has_math_cmd = bool(re.search(r'\$[^$\n]*\\[a-zA-Z]+[^$\n]*\$', body))
            has_dollar = '$' in body
            if has_math_cmd:
                print(f"[MATH IN LSTLISTING] {fpath} block #{idx}: {repr(body.strip()[:100])}")
            elif has_dollar:
                print(f"[LITERAL $ IN LSTLISTING] {fpath} block #{idx}: {repr(body.strip()[:100])}")
