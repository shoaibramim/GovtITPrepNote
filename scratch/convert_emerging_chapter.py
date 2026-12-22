"""
Converter for Emerging Technologies and Modern Software Engineering chapter (ch13_emerging_tech.tex).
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

    def repl_link(m):
        label = m.group(1)
        url = m.group(2).split('?utm_source=')[0]
        # escape % and # and _ in url? hyperref \href handles most, but % and # need escaping
        url_esc = url.replace('%', r'\%').replace('#', r'\#')
        idx = len(tokens)
        # Recursively clean label without links
        label_clean = label.replace('_', r'\_').replace('&', r'\&').replace('#', r'\#')
        tokens.append(f"\\href{{{url_esc}}}{{{label_clean}}}")
        return f"@@TOK{idx}@@"

    s = re.sub(r'\\+\[(.*?)\\+\]', repl_display_math, text, flags=re.DOTALL)
    s = re.sub(r'\\+\((.*?)\\+\)', repl_inline_math, s)
    s = re.sub(r'`([^`\n]+)`', repl_inline_code, s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^\)]+)\)', repl_link, s)

    s = html.unescape(s)
    s = s.replace('&#x20;', ' ')
    s = s.replace('—', '---')
    s = s.replace('–', '--')
    s = s.replace('’', "'")
    s = s.replace('‘', "'")
    s = s.replace('“', '``')
    s = s.replace('”', "''")
    s = s.replace('…', r'\ldots')
    s = s.replace('·', r'$\cdot$')
    s = s.replace('→', r'$\to$')
    s = s.replace('é', r"\'e")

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

def clean_code_block(body):
    # Fix squashed single-line python snippets from web copy-paste
    if 'from fastapi import FastAPIapp = FastAPI()' in body:
        body = (
            'from fastapi import FastAPI\n'
            'app = FastAPI()\n\n'
            '@app.get("/employees/{emp_id}")\n'
            'def get_employee(emp_id: int):\n'
            '    return {\n'
            '        "emp_id": emp_id,\n'
            '        "name": "Shoaib"\n'
            '    }'
        )
    if 'if feature_flags.is_enabled("new_dashboard"):    show_new_dashboard()else:    show_old_dashboard()' in body:
        body = (
            'if feature_flags.is_enabled("new_dashboard"):\n'
            '    show_new_dashboard()\n'
            'else:\n'
            '    show_old_dashboard()'
        )

    lines = body.splitlines()
    cleaned_lines = []
    for l in lines:
        l = l.replace('├──', '|--')
        l = l.replace('└──', '\\--')
        l = l.replace('─', '-')
        l = l.replace('→', '->')
        l = l.replace('↓', 'v')
        l = l.replace('…', '...')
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
    for row in rows:
        formatted_cells = [clean_text_formatting(c, in_table=True) for c in row]
        while len(formatted_cells) < num_cols:
            formatted_cells.append("")
        formatted_rows.append(formatted_cells[:num_cols])

    if num_rows > 15:
        if num_cols == 2:
            col_spec = "p{5.5cm} p{11.5cm}"
        elif num_cols == 3:
            col_spec = "p{4.2cm} p{6.2cm} p{6.2cm}"
        elif num_cols == 4:
            col_spec = "p{3.2cm} p{4.5cm} p{4.5cm} p{4.5cm}"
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
        # Complete the truncated final row and table in Section 72
        text += (
            " |\n"
            "| Very high | Kubernetes | Pods, Deployments, Services, ConfigMaps, Secrets, scaling |\n"
            "| Very high | PostgreSQL | ACID transactions, relational modeling, indexing, JSONB |\n"
            "| Very high | Redis | In-memory caching, TTL, pub/sub, rate limiting, streams |\n"
            "| Very high | Apache Kafka | Topics, partitions, offsets, consumer groups, event-driven systems |\n"
            "| High | Cassandra | Wide-column distributed model, partition keys, tunable consistency |\n"
            "| High | MongoDB | BSON documents, embedding vs. referencing, sharding |\n"
            "| High | Terraform | Declarative IaC, state management, plan/apply workflow |\n"
            "| High | CI/CD & GitOps | Automated build/test pipelines, Argo CD reconciliation |\n"
            "| High | Observability | OpenTelemetry, Prometheus, Grafana (metrics, logs, traces) |\n"
            "| High | Modern Security | Zero Trust, OAuth 2.0 / OIDC, mTLS, secrets management, SBOM |\n"
            "| High | AI-Native Stack | Embeddings, vector databases (Pinecone / pgvector), RAG, MCP |\n"
        )

    # Replace example names with preferred names
    text = re.sub(r'\bAyan\b', 'Shoaib', text)
    text = re.sub(r'\bBilal\b', 'Ramim', text)
    text = re.sub(r'\bChitra\b', 'Tonmoy', text)

    # Strip leading prompt wrapper
    m_start = text.find('# **Emerging Technologies and Modern Software Engineering')
    if m_start != -1:
        text = text[m_start:]

    lines = text.splitlines()

    # Pre-filter web copy-paste citation artifacts and quiz UI chrome
    filtered_lines = []
    skip_next_citation = False
    citation_lines = {
        'CNCF+1', 'Docker Docs+1', 'Kubernetes+1', 'Kubernetes+2', 'Apache Kafka+1',
        'Docs+1', 'docs.aws.amazon.com+1', 'istio.io', 'Dapr Docs+2', 'postgresql.org',
        'Apache Cassandra Documentation+1', 'Apache Cassandra Documentation',
        'ClickHouse Documentation', 'Pinecone Docs+2', 'GitHub',
        'HashiCorp Developer+1', 'Declarative GitOps CD for Kubernetes',
        'GitHub Docs+1', 'WebAssembly 3.0 (2026-12-02)+1', 'csrc.nist.gov+1',
        'OWASP Foundation+1', 'OpenTelemetry+1', 'Prometheus', 'Grafana documentation'
    }
    for l in lines:
        s = l.strip()
        # Skip [image](https://www.google.com/s2/favicons?...)
        if s.startswith('[image](https://www.google.com/s2/favicons'):
            skip_next_citation = True
            continue
        if skip_next_citation:
            if not s or s in citation_lines:
                if s in citation_lines:
                    skip_next_citation = False
                continue
            skip_next_citation = False
        # Skip inline image banners from images.openai.com
        if 'https://images.openai.com/static-rsc' in s:
            continue
        # Skip UI quiz chrome
        if s in ('**Emerging Technologies MCQ Practice**', '0/20 answered', 'Submit answers'):
            continue
        filtered_lines.append(l)

    lines = filtered_lines

    output = []
    output.append(r"\chapter{Emerging Technologies and Modern Software Engineering}")
    output.append(r"\label{ch:emerging_technologies}")
    output.append("")
    output.append(r"This chapter examines the platforms, architectures, distributed data systems, automation toolchains, security practices, observability frameworks, and AI-native infrastructure used to build modern production software systems. It emphasizes engineering trade-offs---what problem each technology solves, how it works internally, when to adopt it, and how it integrates with established systems.")
    output.append("")
    output.append(r"\begin{enumerate}[label=\bfseries Part \Roman*:, leftmargin=*, align=left, itemsep=4pt, parsep=2pt]")
    output.append(r"    \item \textbf{Application Containerization and Orchestration:} Docker, Kubernetes architecture, containerd, CRI-O, Podman, Docker Compose, and Helm.")
    output.append(r"    \item \textbf{Modern Architecture and Communication:} Monoliths vs. microservices, modular monoliths, REST, GraphQL, gRPC, Apache Kafka, Redis, event-driven messaging, Istio, and Dapr.")
    output.append(r"    \item \textbf{Modern Databases and Data Management:} Polyglot persistence, PostgreSQL, Apache Cassandra, MongoDB, ClickHouse, Pinecone vector search, and Elasticsearch/OpenSearch.")
    output.append(r"    \item \textbf{Infrastructure Automation and DevOps:} Infrastructure as Code, Terraform vs. Ansible, GitOps, Argo CD, CI/CD, API Gateways, Serverless, and WebAssembly.")
    output.append(r"    \item \textbf{Modern Application Security:} NIST SSDF, Zero Trust Architecture, OAuth 2.0 vs. OpenID Connect, Passkeys, Secrets Management, DevSecOps, and SBOM/SLSA.")
    output.append(r"    \item \textbf{Observability and Reliability Engineering:} Monitoring vs. observability, OpenTelemetry, Prometheus, Grafana, SRE (SLI/SLO/SLA, error budgets), and Chaos Engineering.")
    output.append(r"    \item \textbf{Modern Development Frameworks and Testing:} TypeScript, React/Next.js/Vue, backend frameworks, OpenAPI, and Testcontainers.")
    output.append(r"    \item \textbf{AI-Native and Data Technologies:} Retrieval-Augmented Generation (RAG), AI agents and MCP, MLflow, and model serving infrastructure.")
    output.append(r"    \item \textbf{Cloud, Edge, and Storage Evolution:} Managed vs. self-managed services, edge computing, CDNs, and object storage.")
    output.append(r"    \item \textbf{Modern Data Engineering and Analytics:} Apache Spark, Apache Flink, Data Lakes, Data Warehouses, and Lakehouses.")
    output.append(r"    \item \textbf{Technology Evolution and Longevity:} What modern tools replaced and which foundational technologies remain essential.")
    output.append(r"    \item \textbf{Production Stack and Architecture Principles:} End-to-end enterprise stack design, loose coupling, and avoiding overengineering.")
    output.append(r"    \item \textbf{Emerging Engineering Practices:} Platform Engineering (IDPs/Backstage), Feature Flags, eBPF, Policy as Code (OPA), and FinOps.")
    output.append(r"    \item \textbf{Technology Selection Guide:} Scenario-based tool mapping and high-yield technology comparisons.")
    output.append(r"    \item \textbf{Exam-Ready Question and Answer Bank:} 20 MCQs with answer key and 20 short written recruitment questions.")
    output.append(r"    \item \textbf{Final Revision and Study Priorities:} High-priority technology mastery table.")
    output.append(r"\end{enumerate}")
    output.append("")

    # Skip line 0 (# **Emerging Technologies...)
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
            output.append(convert_table(table_lines))
            output.append("")
            continue

        # 3. Headings
        if stripped.startswith('#'):
            if in_list:
                output.extend(close_list())

            m_part = re.match(r'^#\s+\*\*(Part\s+\d+:.*?)\*\*', stripped)
            if m_part:
                part_title = clean_text_formatting(m_part.group(1))
                output.append(r"\clearpage")
                output.append(r"\vspace{1.5em}")
                output.append(r"{\Large\bfseries\color{primary} " + part_title + r"}\\[3pt]")
                output.append(r"{\color{primary}\rule{0.5\textwidth}{1.5pt}}")
                output.append(r"\vspace{1em}")
                output.append("")
                i += 1
                continue

            m_sec = re.match(r'^##\s+\*\*(.*?)\*\*', stripped)
            if m_sec:
                raw_title = m_sec.group(1).replace('&#x20;', ' ')
                clean_title = re.sub(r'^\d+(\.\d+)*[\.\s]\s*', '', raw_title)
                clean_title = clean_text_formatting(clean_title)
                slug = re.sub(r'[^a-zA-Z0-9]+', '_', clean_title.lower()).strip('_')
                output.append(r"\section{" + clean_title + r"}")
                output.append(r"\label{sec:emg_" + slug[:38] + r"}")
                output.append("")
                i += 1
                continue

            m_sub = re.match(r'^###\s+\*\*(.*?)\*\*', stripped)
            if m_sub:
                raw_title = m_sub.group(1).replace('&#x20;', ' ')
                clean_title = re.sub(r'^\d+(\.\d+)*[\.\s]\s*', '', raw_title)
                clean_title = clean_text_formatting(clean_title)
                output.append(r"\subsection{" + clean_title + r"}")
                output.append("")
                i += 1
                continue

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

        # 6. Blockquote
        if stripped.startswith('>'):
            quote_text = clean_text_formatting(stripped.lstrip('>').strip())
            output.append(r"\begin{quote}")
            output.append(quote_text)
            output.append(r"\end{quote}")
            output.append("")
            i += 1
            continue

        # 7. Paragraph
        output.append(clean_text_formatting(stripped))
        i += 1

    if in_list:
        output.extend(close_list())

    # Append MCQ Answer Key right before Part 16
    result = "\n".join(output)
    answer_key = (
        "\n\\textbf{MCQ Answer Key:} "
        "1-B, 2-B, 3-C, 4-B, 5-B, 6-A, 7-B, 8-B, 9-A, 10-B, "
        "11-A, 12-B, 13-A, 14-B, 15-B, 16-B, 17-A, 18-A, 19-A, 20-B.\n"
    )
    part16_marker = r"{\Large\bfseries\color{primary} Part 16:"
    if part16_marker in result:
        result = result.replace(part16_marker, answer_key + "\n" + part16_marker, 1)

    result = re.sub(r'\n{3,}', '\n\n', result)
    return result

if __name__ == '__main__':
    tex = convert_document('scratch/ch_emerging_raw.txt')
    out_path = 'latex/ch13_emerging_tech.tex'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(tex)
    print(f"Written {len(tex)} chars ({len(tex.splitlines())} lines) to {out_path}")
