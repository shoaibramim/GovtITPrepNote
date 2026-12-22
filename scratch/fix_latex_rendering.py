ch2_path = 'latex/chapter2_technical.tex'
with open(ch2_path, 'r', encoding='utf-8') as f:
    ch2 = f.read()

replacements = [
    (
        r"""\$\$
P\_i = \textbackslash\{\}frac\{e\textasciicircum{}\{z\_i\}\}\{\textbackslash\{\}sum\_j e\textasciicircum{}\{z\_j\}\}
\$\$""",
        r"""\[
P_i = \frac{e^{z_i}}{\sum_j e^{z_j}}
\]"""
    ),
    (
        r"""\$\$
\textbackslash\{\}theta \textbackslash\{\}leftarrow \textbackslash\{\}theta-\textbackslash\{\}eta\textbackslash\{\}nabla\_\textbackslash\{\}theta L
\$\$

where:

\begin{itemize}
  \item  = parameters
  \item  = learning rate
  \item L = loss
\end{itemize}""",
        r"""\[
\theta \leftarrow \theta - \eta \nabla_{\theta} L
\]

where:

\begin{itemize}
  \item $\theta$ = parameters
  \item $\eta$ = learning rate
  \item $L$ = loss
\end{itemize}"""
    ),
    (
        r"""\$\$
\textbackslash\{\}text\{iterations per epoch\}
=
\textbackslash\{\}frac\{\textbackslash\{\}text\{training samples\}\}\{\textbackslash\{\}text\{batch size\}\}
\$\$""",
        r"""\[
\text{iterations per epoch} = \frac{\text{training samples}}{\text{batch size}}
\]"""
    ),
    (
        r"""\$\$
Accuracy=\textbackslash\{\}frac\{TP+TN\}\{TP+TN+FP+FN\}
\$\$""",
        r"""\[
\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}
\]"""
    ),
    (
        r"""\$\$
Precision=\textbackslash\{\}frac\{TP\}\{TP+FP\}
\$\$""",
        r"""\[
\text{Precision} = \frac{TP}{TP + FP}
\]"""
    ),
    (
        r"""\$\$
Recall=\textbackslash\{\}frac\{TP\}\{TP+FN\}
\$\$""",
        r"""\[
\text{Recall} = \frac{TP}{TP + FN}
\]"""
    ),
    (
        r"""\$\$
F1=2\textbackslash\{\}frac\{Precision\textbackslash\{\}times Recall\}\{Precision+Recall\}
\$\$""",
        r"""\[
F_1 = 2 \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}
\]"""
    ),
    (
        r"""\$\$
O(V+E)
\$\$""",
        r"""\[
O(V+E)
\]"""
    ),
    (
        r"""\$\$
E=n-1
\$\$""",
        r"""\[
E = n - 1
\]"""
    ),
    (
        r"O(n\textbackslash\{\}textsuperscript\{2\}).",
        r"$O(n^2)$."
    ),
]

for old, new in replacements:
    assert old in ch2, f"Missing expected pattern:\n{old}"
    ch2 = ch2.replace(old, new)

with open(ch2_path, 'w', encoding='utf-8') as f:
    f.write(ch2)

print("All escaped math blocks fixed in latex/chapter2_technical.tex!")
