"""
Full parser and converter script for Compiler Design & Theory of Computation.
"""

import re
import html
import os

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
    # Process line by line to strip markdown line-break trailing backslashes
    lines = math_str.splitlines()
    cleaned_lines = []
    for l in lines:
        cleaned = l.strip().rstrip('\\').strip()
        if cleaned:
            # Replace \\\\ with \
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

    # Display math
    s = re.sub(r'\\+\[(.*?)\\+\]', repl_display_math, text, flags=re.DOTALL)
    # Inline math
    s = re.sub(r'\\+\((.*?)\\+\)', repl_inline_math, s)
    # Inline code
    s = re.sub(r'`([^`\n]+)`', repl_inline_code, s)

    # Decode HTML entities
    s = html.unescape(s)
    s = s.replace('&#x20;', ' ')
    s = s.replace('—', '---')
    s = s.replace('→', r'$\to$')

    if not in_table:
        s = re.sub(r'(?<!\\)&', r'\&', s)

    s = re.sub(r'(?<!\\)%', r'\%', s)
    s = re.sub(r'(?<!\\)#', r'\#', s)
    s = re.sub(r'(?<!\\)_', r'\_', s)

    # Bold: **...** -> \textbf{...}
    s = re.sub(r'\*\*(.*?)\*\*', r'\\textbf{\1}', s)

    # Italic: *...* -> \textit{...}
    s = re.sub(r'(?<!\*)\*([^\*\n]+)\*(?!\*)', r'\\textit{\1}', s)

    # Restore tokens
    for idx, tok in enumerate(tokens):
        s = s.replace(f"@@TOK{idx}@@", tok)

    return s

def clean_code_block(body):
    lines = body.splitlines()
    cleaned_lines = []
    for l in lines:
        l = l.replace('↓', '  |  \n  v  ')
        l = l.replace('→', '->')
        l = l.replace('─', '-')
        l = l.replace('ε', 'eps')
        l = l.replace('φ', 'phi')
        cleaned_lines.append(l)
    return "\n".join(cleaned_lines)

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
    num_rows = len(rows)

    formatted_rows = []
    for r_idx, row in enumerate(rows):
        formatted_cells = []
        for c in row:
            cleaned = clean_text_formatting(c, in_table=True)
            formatted_cells.append(cleaned)
        while len(formatted_cells) < num_cols:
            formatted_cells.append("")
        formatted_rows.append(formatted_cells[:num_cols])

    if num_rows > 15:
        if num_cols == 2:
            col_spec = "p{5.5cm} p{11.8cm}"
        elif num_cols == 3:
            col_spec = "p{4.0cm} p{6.5cm} p{6.5cm}"
        elif num_cols == 4:
            col_spec = "p{3.0cm} p{4.5cm} p{4.5cm} p{5.0cm}"
        else:
            col_spec = " ".join(["p{2.5cm}"] * num_cols)

        out = []
        out.append(r"\begin{longtable}{" + col_spec + "}")
        out.append(r"\toprule")
        out.append(" & ".join([r"\textbf{" + c + "}" for c in formatted_rows[0]]) + r" \\")
        out.append(r"\midrule")
        out.append(r"\endfirsthead")
        out.append(r"\toprule")
        out.append(" & ".join([r"\textbf{" + c + "}" for c in formatted_rows[0]]) + r" \\")
        out.append(r"\midrule")
        out.append(r"\endhead")
        out.append(r"\bottomrule")
        out.append(r"\endfoot")
        out.append(r"\bottomrule")
        out.append(r"\endlastfoot")

        for row in formatted_rows[1:]:
            out.append(" & ".join(row) + r" \\")

        out.append(r"\end{longtable}")
        return "\n".join(out)
    else:
        if num_cols == 2:
            max_col1_len = max(len(r[0]) for r in rows)
            if max_col1_len < 25:
                col_spec = "l X"
            else:
                col_spec = "p{4.5cm} X"
        elif num_cols == 3:
            col_spec = "p{3.8cm} X X"
        elif num_cols == 4:
            col_spec = "p{3.0cm} X X X"
        elif num_cols == 6:
            col_spec = "l X X X X X"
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

    text = re.sub(r'^<USER_REQUEST>\s*', '', text)
    text = re.sub(r'Compiler and Theory of Computations Chapter \(Position this chapter before Programming chapter, ch11_programming\):\s*"', '', text)
    if text.endswith('"'):
        text = text[:-1]

    lines = text.splitlines()

    output = []
    
    # Chapter header & Roadmap
    output.append(r"\chapter{Compiler Design and Theory of Computation}")
    output.append(r"\label{ch:compiler_design_toc}")
    output.append("")
    output.append(r"This chapter bridges the architectural, algorithmic, and mathematical foundations of language translation and theoretical computation. It systematically covers the compilation pipeline---from lexical analysis and parsing through semantic validation, intermediate representations, control-flow optimization, and target code generation---alongside the Chomsky formal language hierarchy, finite automata, context-free grammars, pushdown automata, Turing machines, and undecidability.")
    output.append("")
    output.append(r"\begin{enumerate}[label=\bfseries Part \Roman*:, leftmargin=*, align=left, itemsep=4pt, parsep=2pt]")
    output.append(r"    \item \textbf{Compiler Design Fundamentals:} Lexical analysis, tokens, lexemes, compiler architecture, multi-pass design, front end vs. back end, and toolchain mechanics.")
    output.append(r"    \item \textbf{Formal Languages and Grammars:} Alphabets, strings, Kleene star, grammar classification ($G=(V, T, P, S)$), and the Chomsky hierarchy (Type-0 through Type-3).")
    output.append(r"    \item \textbf{Regular Expressions and Finite Automata:} RE identities, deterministic and non-deterministic finite automata (DFA/NFA), $\epsilon$-NFA, subset construction, and DFA minimization (Myhill-Nerode / equivalence partitioning).")
    output.append(r"    \item \textbf{Grammar Ambiguity and Transformation:} Derivation trees, leftmost/rightmost derivations, eliminating ambiguity, left recursion elimination, and left factoring.")
    output.append(r"    \item \textbf{Syntax Analysis and Parsing Techniques:} Top-down parsing (Recursive Descent, LL(1) parse tables, FIRST and FOLLOW sets) and bottom-up parsing (Shift-Reduce, LR(0), SLR(1), CLR(1), LALR(1), operator precedence).")
    output.append(r"    \item \textbf{Pushdown Automata and Context-Free Languages:} Deterministic vs. non-deterministic PDA, transition functions, acceptance by final state vs. empty stack, and CFL properties.")
    output.append(r"    \item \textbf{Pumping Lemmas for Regular and Context-Free Languages:} Proving non-regularity and non-context-freeness, adversary method, and closure property analysis.")
    output.append(r"    \item \textbf{Turing Machines and Computability:} Instantaneous descriptions, Church-Turing thesis, decidability, semi-decidability, the Halting Problem, and Rice's Theorem.")
    output.append(r"    \item \textbf{Advanced Compiler Concepts:} Syntax-Directed Translation (SDT), S-attributed vs. L-attributed definitions, Intermediate Code (TAC, quadruples, triples), runtime storage, activation records, and DAG representation.")
    output.append(r"    \item \textbf{Code Optimization and Generation:} Basic blocks, control flow graphs, loop optimizations, data-flow analysis, peephole optimizations, and register allocation.")
    output.append(r"    \item \textbf{Solved Examination Problems:} Worked numerical problems, grammar proofs, automata construction, FIRST/FOLLOW computations, and LR item construction.")
    output.append(r"    \item \textbf{Additional High-Yield Recruitment Topics:} Lex/Yacc lexer/parser generators, compiler passes, cross-compilation, boot-strapping, and symbol table collision management.")
    output.append(r"    \item \textbf{Comprehensive Comparative Revision Tables:} High-yield comparison matrices covering all phases, automata types, and language classes.")
    output.append(r"    \item \textbf{Final Exam-Ready Revision Sheet:} Rapid-fire formula sheet and comprehensive viva question-and-answer bank.")
    output.append(r"\end{enumerate}")
    output.append("")

    i = 0
    total_lines = len(lines)

    while i < total_lines:
        if re.match(r'^#\s+\*\*Part\s+\d+', lines[i].strip()):
            break
        i += 1

    in_list = None
    list_level = 0

    def close_list():
        nonlocal in_list, list_level
        res = []
        while list_level > 0:
            if in_list == 'enumerate':
                res.append(r"\end{enumerate}")
            else:
                res.append(r"\end{itemize}")
            list_level -= 1
        in_list = None
        return res

    while i < total_lines:
        line = lines[i]
        stripped = line.strip()

        # 1. Code Block
        if stripped.startswith('```'):
            if in_list:
                output.extend(close_list())
            code_lines = []
            i += 1
            while i < total_lines and not lines[i].strip().startswith('```'):
                code_lines.append(lines[i])
                i += 1
            i += 1
            cleaned_code = clean_code_block("\n".join(code_lines))
            output.append(r"\begin{lstlisting}[style=pseudocode]")
            output.append(cleaned_code)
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
            table_latex = convert_table(table_lines)
            output.append(table_latex)
            output.append("")
            continue

        # 3. Headings
        if stripped.startswith('#'):
            if in_list:
                output.extend(close_list())

            # Part header: # **Part N: ...**
            m_part = re.match(r'^#\s+\*\*(Part\s+\d+:.*?)\*\*', stripped)
            if m_part:
                part_title = m_part.group(1).replace('&#x20;', ' ')
                output.append(r"\clearpage")
                output.append(r"\vspace{1.5em}")
                output.append(r"{\Large\bfseries\color{primary} " + part_title + r"}\\[3pt]")
                output.append(r"{\color{primary}\rule{0.5\textwidth}{1.5pt}}")
                output.append(r"\vspace{1em}")
                output.append("")
                i += 1
                continue

            # Section: ## **N. Title**
            m_sec = re.match(r'^##\s+\*\*(.*?)\*\*', stripped)
            if m_sec:
                raw_title = m_sec.group(1).replace('&#x20;', ' ')
                clean_title = re.sub(r'^\d+(\.\d+)*[\.\s]\s*', '', raw_title)
                clean_title = clean_text_formatting(clean_title)
                slug = re.sub(r'[^a-zA-Z0-9]+', '_', clean_title.lower()).strip('_')
                output.append(r"\section{" + clean_title + r"}")
                output.append(r"\label{sec:comp_" + slug[:40] + r"}")
                output.append("")
                i += 1
                continue

            # Subsection: ### **N.N Title** or ### **Title**
            m_sub = re.match(r'^###\s+\*\*(.*?)\*\*', stripped)
            if m_sub:
                raw_title = m_sub.group(1).replace('&#x20;', ' ')
                clean_title = re.sub(r'^\d+(\.\d+)*[\.\s]\s*', '', raw_title)
                clean_title = clean_text_formatting(clean_title)
                slug = re.sub(r'[^a-zA-Z0-9]+', '_', clean_title.lower()).strip('_')
                output.append(r"\subsection{" + clean_title + r"}")
                output.append(r"\label{subsec:comp_" + slug[:40] + r"}")
                output.append("")
                i += 1
                continue

            # Subsubsection: #### **Title**
            m_subsub = re.match(r'^####\s+\*\*(.*?)\*\*', stripped)
            if m_subsub:
                raw_title = m_subsub.group(1).replace('&#x20;', ' ')
                clean_title = re.sub(r'^\d+(\.\d+)*[\.\s]\s*', '', raw_title)
                clean_title = clean_text_formatting(clean_title)
                output.append(r"\subsubsection{" + clean_title + r"}")
                output.append("")
                i += 1
                continue

            i += 1
            continue

        # 4. Display Math: lines starting with \[ or \\[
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
                list_level = 1
            item_text = clean_text_formatting(m_num.group(2))
            output.append(r"    \item " + item_text)
            i += 1
            continue

        m_bull = re.match(r'^[-*]\s+(.*)', stripped)
        if m_bull:
            if in_list != 'itemize':
                if in_list:
                    output.extend(close_list())
                output.append(r"\begin{itemize}")
                in_list = 'itemize'
                list_level = 1
            item_text = clean_text_formatting(m_bull.group(1))
            output.append(r"    \item " + item_text)
            i += 1
            continue

        m_sub_bull = re.match(r'^\s{2,4}[-*]\s+(.*)', line)
        if m_sub_bull:
            if in_list:
                item_text = clean_text_formatting(m_sub_bull.group(1))
                output.append(r"        \item " + item_text)
                i += 1
                continue

        # If indented text inside a list item, keep it inside the list item!
        if in_list and (line.startswith('   ') or line.startswith('\t')):
            para_text = clean_text_formatting(stripped)
            output.append("    " + para_text)
            i += 1
            continue

        if not stripped:
            output.append("")
            i += 1
            continue

        # If unindented non-empty line and in_list, close the list
        if in_list:
            output.extend(close_list())

        # 6. Blockquote
        if stripped.startswith('>'):
            quote_text = stripped.lstrip('>').strip()
            quote_text = clean_text_formatting(quote_text)
            output.append(r"\begin{quote}")
            output.append(quote_text)
            output.append(r"\end{quote}")
            output.append("")
            i += 1
            continue

        # 7. Paragraph
        para_text = clean_text_formatting(stripped)
        output.append(para_text)
        i += 1

    if in_list:
        output.extend(close_list())

    result_latex = "\n".join(output)
    result_latex = re.sub(r'\n{3,}', '\n\n', result_latex)

    return result_latex

if __name__ == '__main__':
    raw_path = 'scratch/ch_compiler_raw.txt'
    out_path = 'latex/ch11_compiler_design.tex'
    print(f"Converting {raw_path} to {out_path}...")
    tex = convert_document(raw_path)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(tex)
    print(f"Done! Written {len(tex)} characters ({len(tex.splitlines())} lines) to {out_path}.")
