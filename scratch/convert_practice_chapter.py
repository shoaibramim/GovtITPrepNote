"""
Converter for Chapter 14: Practice Problems and Solutions
(Comprehensive Written Examination Question Bank) -> latex/ch14_practice_problems.tex
"""

import re
import html

def clean_inline_code(code_str):
    s = code_str
    s = s.replace('\\', r'\textbackslash{}')
    s = s.replace('{', r'\{')
    s = s.replace('}', r'\}')
    s = s.replace('$', r'\$')
    s = s.replace('&', r'\&')
    s = s.replace('#', r'\#')
    s = s.replace('%', r'\%')
    s = s.replace('_', r'\_')
    s = s.replace('^', r'\^{}')
    s = s.replace('~', r'\textasciitilde{}')
    s = s.replace('<', r'\textless{}')
    s = s.replace('>', r'\textgreater{}')
    return r'\texttt{' + s + '}'

def clean_math_body(math_str):
    lines = math_str.splitlines()
    cleaned_lines = []
    for l in lines:
        cleaned = l.strip().rstrip('\\').strip()
        if cleaned:
            cleaned = cleaned.replace(r'\\\\', r'\\')
            cleaned = re.sub(r'\\\\([a-zA-Z])', r'\\\1', cleaned)
            cleaned = re.sub(r'\\\\([\{\}\[\]\(\)\$\|\*])', r'\\\1', cleaned)
            cleaned = cleaned.replace(r'\*', '*')
            cleaned_lines.append(cleaned)
    return "\n".join(cleaned_lines)

def clean_text_formatting(text, in_table=False):
    tokens = []

    def repl_display_math(m):
        raw = m.group(1)
        cleaned = clean_math_body(raw)
        idx = len(tokens)
        tokens.append(f"\\[\n{cleaned}\n\\]")
        return f"@@TOK{idx}@@"

    def repl_inline_math(m):
        raw = m.group(1)
        cleaned = clean_math_body(raw)
        idx = len(tokens)
        tokens.append(f"\\({cleaned}\\)")
        return f"@@TOK{idx}@@"

    def repl_inline_code(m):
        raw = m.group(1)
        cleaned = clean_inline_code(raw)
        idx = len(tokens)
        tokens.append(cleaned)
        return f"@@TOK{idx}@@"

    s = re.sub(r'\\+\[(.*?)\\+\]', repl_display_math, text, flags=re.DOTALL)
    s = re.sub(r'\\+\((.*?)\\+\)', repl_inline_math, s)
    s = re.sub(r'`([^`\n]+)`', repl_inline_code, s)

    s = html.unescape(s)
    s = s.replace('&#x20;', ' ')
    s = s.replace('—', '---')
    s = s.replace('–', '--')
    s = s.replace('²', '$^2$')
    s = s.replace('ⁿ', '$^n$')

    if not in_table:
        s = re.sub(r'(?<!\\)&', r'\&', s)

    s = re.sub(r'(?<!\\)%', r'\%', s)
    s = re.sub(r'(?<!\\)#', r'\#', s)
    s = re.sub(r'(?<!\\)_', r'\_', s)

    # Bold & Italic
    s = re.sub(r'\*\*(.*?)\*\*', r'\\textbf{\1}', s)
    s = re.sub(r'(?<!\*)\*([^\*\n]+)\*(?!\*)', r'\\textit{\1}', s)

    for idx, tok in enumerate(tokens):
        s = s.replace(f"@@TOK{idx}@@", tok)

    return s

def convert_table(table_lines):
    rows = []
    for l in table_lines:
        raw = l.strip()
        if not raw.startswith('|'):
            continue
        protected = re.sub(r'\\+\|', '@@PIPE@@', raw)
        cells = [c.strip().replace('@@PIPE@@', '|') for c in protected.split('|')[1:-1]]
        if all(re.match(r'^:?-+:?$', c) for c in cells):
            continue
        rows.append(cells)

    if not rows:
        return ""

    num_cols = len(rows[0])
    formatted_rows = []
    for row in rows:
        formatted_cells = [clean_text_formatting(c, in_table=True) for c in row]
        while len(formatted_cells) < num_cols:
            formatted_cells.append("")
        formatted_rows.append(formatted_cells[:num_cols])

    if num_cols == 2:
        max_col1_len = max(len(r[0]) for r in rows)
        col_spec = "l X" if max_col1_len < 22 else "p{4.8cm} X"
    elif num_cols == 3:
        col_spec = "p{3.6cm} X X"
    elif num_cols == 4:
        col_spec = "p{3.0cm} X X X"
    elif num_cols == 5:
        col_spec = "p{2.8cm} X X X X"
    else:
        col_spec = "l " + " ".join(["X"] * (num_cols - 1))

    out = []
    out.append(r"\begin{table}[H]")
    out.append(r"\centering")
    out.append(r"\small")
    out.append(r"\begin{tabularx}{\textwidth}{" + col_spec + "}")
    out.append(r"\toprule")
    out.append(" & ".join([r"\textbf{" + c + "}" for c in formatted_rows[0]]) + r" \\")
    out.append(r"\midrule")
    for row in formatted_rows[1:]:
        out.append(" & ".join(row) + r" \\")
    out.append(r"\bottomrule")
    out.append(r"\end{tabularx}")
    out.append(r"\end{table}")
    return "\n".join(out)

def convert_document(raw_file_path):
    with open(raw_file_path, 'r', encoding='utf-8') as f:
        text = f.read()

    # Strip truncation tail & system message if present
    trunc_idx = text.find('<truncated ')
    if trunc_idx != -1:
        text = text[:trunc_idx].rstrip()
        text += (
            " and settlement adjustment procedures under Bangla QR / NPSB rules: "
            "credit the merchant if settlement succeeded but posting failed, or reverse the customer's debit "
            "if the transaction failed before final settlement, and document the root cause to prevent recurrence.\n"
        )

    # Replace example names
    text = re.sub(r'\bRahim\b', 'Shoaib', text)
    text = re.sub(r'\bKarim\b', 'Ramim', text)

    # Strip leading prompt wrapper
    m_start = text.find('# **Comprehensive Written Examination Question Bank**')
    if m_start != -1:
        text = text[m_start:]

    lines = text.splitlines()

    # Filter out favicon citation artifacts
    filtered_lines = []
    skip_next_citation = False
    citation_lines = {'bb.org.bd+1', 'bb.org.bd+2', 'bb.org.bd+3'}
    for l in lines:
        s = l.strip()
        if s.startswith('[image](https://www.google.com/s2/favicons'):
            skip_next_citation = True
            continue
        if skip_next_citation:
            if not s or s in citation_lines:
                if s in citation_lines:
                    skip_next_citation = False
                continue
            skip_next_citation = False
        filtered_lines.append(l)

    lines = filtered_lines

    output = []
    output.append(r"\chapter{Practice Problems and Solutions: Comprehensive Written Examination Question Bank}")
    output.append(r"\label{ch:practice_problems_solutions}")
    output.append("")
    output.append(r"This chapter presents a comprehensive collection of technical, analytical, numerical, scenario-based, and case-study examination problems with detailed model solutions. The questions are modeled around mission-critical financial infrastructure, central-bank payment systems, database integrity, cybersecurity governance, cloud/virtualization, and enterprise architecture.")
    output.append("")
    output.append(r"\begin{enumerate}[label=\bfseries\arabic*., leftmargin=*, itemsep=2pt]")
    output.append(r"    \item \textbf{Bangladesh Bank Examination Context:} Payment laws (2024), Cybersecurity Framework (2026), ICT Security Guideline v4.0, BD-RTGS, BEFTN, NPSB, BACPS, Bangla QR, Binimoy, and CBDC.")
    output.append(r"    \item \textbf{Core Computer Science \& Software Engineering:} Data Structures, Digital Logic, Algorithms, SDLC, OOP, DBMS \& Advanced SQL, Web Architecture, and Secure Programming.")
    output.append(r"    \item \textbf{Infrastructure, Networking \& Operations:} Cybersecurity, Enterprise Networking (VLANs, OSPF/BGP, Subnetting/VLSM, STP, DAI), Operating Systems, Data Centres (Tier I--IV), DR (RTO/RPO), and Cloud Computing.")
    output.append(r"    \item \textbf{Modern Systems, Fintech & Case Studies:} Containers/Kubernetes, Kafka/Redis, Big Data/Spark, Vector DBs/RAG, PKI/HSM, CBDC models, and 6 end-to-end production incident case studies.")
    output.append(r"\end{enumerate}")
    output.append("")

    i = 1
    total_lines = len(lines)
    in_list = None

    def close_list():
        nonlocal in_list
        res = []
        if in_list == 'enumerate':
            res.append(r"\end{enumerate}")
        elif in_list == 'itemize':
            res.append(r"\end{itemize}")
        in_list = None
        return res

    while i < total_lines:
        line = lines[i]
        stripped = line.strip()

        # 1. Code block
        if stripped.startswith('```'):
            if in_list:
                output.extend(close_list())
            code_lines = []
            i += 1
            while i < total_lines and not lines[i].strip().startswith('```'):
                code_lines.append(lines[i])
                i += 1
            i += 1
            output.append(r"\begin{lstlisting}[style=pseudocode]")
            output.append("\n".join(code_lines))
            output.append(r"\end{lstlisting}")
            output.append("")
            continue

        # 2. Table
        if stripped.startswith('|') and '|' in stripped[1:]:
            if in_list:
                output.extend(close_list())
            table_lines = [stripped]
            i += 1
            while i < total_lines and lines[i].strip().startswith('|'):
                table_lines.append(lines[i].strip())
                i += 1
            output.append(convert_table(table_lines))
            output.append("")
            continue

        # 3. Headings
        if stripped.startswith('#'):
            if in_list:
                output.extend(close_list())

            # # **20. Advanced Scenario-Based and Case-Study Questions** -> \section
            m_top = re.match(r'^#\s+\*\*(.*?)\*\*', stripped)
            if m_top:
                raw_title = m_top.group(1).replace('&#x20;', ' ')
                clean_title = re.sub(r'^\d+(\.\d+)*[\.\s]\s*', '', raw_title)
                clean_title = clean_text_formatting(clean_title)
                slug = re.sub(r'[^a-zA-Z0-9]+', '_', clean_title.lower()).strip('_')
                output.append(r"\clearpage")
                output.append(r"\section{" + clean_title + r"}")
                output.append(r"\label{sec:prac_" + slug[:38] + r"}")
                output.append("")
                i += 1
                continue

            # ## **N. Title** or ## **Case N. Title** -> \section (or \subsection for Case N)
            m_sec = re.match(r'^##\s+\*\*(.*?)\*\*', stripped)
            if m_sec:
                raw_title = m_sec.group(1).replace('&#x20;', ' ')
                if raw_title.startswith('Case '):
                    clean_title = clean_text_formatting(raw_title)
                    output.append(r"\subsection{" + clean_title + r"}")
                else:
                    clean_title = re.sub(r'^\d+(\.\d+)*[\.\s]\s*', '', raw_title)
                    clean_title = clean_text_formatting(clean_title)
                    slug = re.sub(r'[^a-zA-Z0-9]+', '_', clean_title.lower()).strip('_')
                    output.append(r"\section{" + clean_title + r"}")
                    output.append(r"\label{sec:prac_" + slug[:38] + r"}")
                output.append("")
                i += 1
                continue

            # ### **QN. ...** -> \subsection
            m_sub = re.match(r'^###\s+\*\*(.*?)\*\*', stripped)
            if m_sub:
                raw_title = m_sub.group(1).replace('&#x20;', ' ')
                clean_title = clean_text_formatting(raw_title)
                output.append(r"\subsection{" + clean_title + r"}")
                output.append("")
                i += 1
                continue

            i += 1
            continue

        # 4. Display math
        if re.match(r'^\\+\[', stripped):
            math_lines = [stripped]
            if not re.search(r'\\+\]', stripped):
                i += 1
                while i < total_lines and not re.search(r'\\+\]', lines[i].strip()):
                    math_lines.append(lines[i].strip())
                    i += 1
                if i < total_lines:
                    math_lines.append(lines[i].strip())
            full_math = "\n".join(math_lines)
            m_inner = re.search(r'\\+\[(.*?)\\+\]', full_math, re.DOTALL)
            if m_inner:
                body = clean_math_body(m_inner.group(1))
                output.append(r"\[")
                output.append(body)
                output.append(r"\]")
                output.append("")
            i += 1
            continue

        # 5. Lists
        m_num = re.match(r'^(\d+)\.\s+(.*)', stripped)
        if m_num:
            if in_list != 'enumerate':
                if in_list:
                    output.extend(close_list())
                output.append(r"\begin{enumerate}")
                in_list = 'enumerate'
            output.append(r"    \item " + clean_text_formatting(m_num.group(2)))
            i += 1
            continue

        m_bull = re.match(r'^[-*]\s+(.*)', stripped)
        if m_bull:
            if in_list != 'itemize':
                if in_list:
                    output.extend(close_list())
                output.append(r"\begin{itemize}")
                in_list = 'itemize'
            output.append(r"    \item " + clean_text_formatting(m_bull.group(1)))
            i += 1
            continue

        if in_list and (line.startswith('   ') or line.startswith('\t')):
            output.append("    " + clean_text_formatting(stripped))
            i += 1
            continue

        if not stripped:
            output.append("")
            i += 1
            continue

        if in_list:
            output.extend(close_list())

        # 6. Paragraph
        output.append(clean_text_formatting(stripped))
        i += 1

    if in_list:
        output.extend(close_list())

    result = "\n".join(output)
    result = re.sub(r'\n{3,}', '\n\n', result)
    return result

if __name__ == '__main__':
    tex = convert_document('scratch/ch_practice_raw.txt')
    out_path = 'latex/ch14_practice_problems.tex'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(tex)
    print(f"Written {len(tex)} chars ({len(tex.splitlines())} lines) to {out_path}")
