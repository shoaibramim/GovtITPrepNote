r"""
Script to insert Relational Algebra, Horizontal Partitioning, and Database Fragmentation
supplement into latex/ch05_dbms_sql.tex at the exact appropriate positions.
All example names are updated to the user's preferred names:
Ayan -> Shoaib, Bilal -> Ramim, Chitra -> Tonmoy, Dipa -> Tareq,
Emon -> Zunaeed, Farah -> Likhon, Gita -> Sifat.
"""

PART_RELATIONAL_ALGEBRA = r"""
\subsection{Relational Algebra Fundamentals and Closure Property}
\textbf{Relational Algebra} is a formal, procedural query language used to manipulate and retrieve data from relational databases. It provides a mathematical foundation for relational database operations and SQL query processing.

In relational algebra:
\begin{itemize}
    \item A \textbf{relation} represents a table.
    \item A \textbf{tuple} represents a row.
    \item An \textbf{attribute} represents a column.
    \item An operation takes one or more relations as input and produces another relation as output.
\end{itemize}

This last property is called the \textbf{closure property} of relational algebra, which enables algebraic expressions to be nested arbitrarily. For example, given:
\[
Employee(emp\_id, name, age, direction)
\]
here \texttt{Employee} is the relation name, \texttt{emp\_id}, \texttt{name}, \texttt{age}, and \texttt{direction} are attributes, and each employee record is a tuple.

\begin{table}[htbp]
\centering
\small
\caption{Fundamental Relational Algebra Terminology and Database Equivalents}
\label{tab:ra_terminology}
\begin{tabularx}{\textwidth}{l X X}
\toprule
\textbf{Term} & \textbf{Meaning} & \textbf{Relational Database Equivalent} \\
\midrule
Relation & A set of tuples & Table \\
Tuple & A record & Row \\
Attribute & A property of a relation & Column \\
Domain & Permitted values of an attribute & Data type / value set \\
Degree & Number of attributes & Number of columns \\
Cardinality & Number of tuples & Number of rows \\
Relation schema & Structure of a relation & Table definition \\
Relation instance & Actual data stored in the relation & Current table contents \\
\bottomrule
\end{tabularx}
\end{table}

\textbf{Example:} For \texttt{Employee(emp\_id, name, age, direction)}, the degree is $\boxed{4}$. If the table contains $100$ employee records, the cardinality is $\boxed{100}$. \textit{Common exam trap:} Degree means the number of columns, whereas cardinality means the number of rows.

\begin{table}[htbp]
\centering
\small
\caption{Relational Algebra versus SQL}
\label{tab:ra_vs_sql}
\begin{tabularx}{\textwidth}{X X}
\toprule
\textbf{Relational Algebra} & \textbf{SQL} \\
\midrule
Mathematical query language & Practical database query language \\
Uses mathematical operators & Uses SQL statements \\
Primarily procedural in its classical form & Declarative \\
Relations are treated using set semantics & SQL commonly uses bag (multiset) semantics unless \texttt{DISTINCT} is specified \\
Foundation for relational query processing & Used to interact with relational database systems \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Selection Operator ($\sigma$)}
The \textbf{Selection operator} ($\sigma$) selects tuples (rows) from a relation that satisfy a specified condition (equivalent to filtering rows). Its general form is:
\[
\sigma_{\text{condition}}(R)
\]
where $R$ is a relation and the condition specifies which tuples should be selected.

\textbf{Example:} Consider the following \texttt{Employee} relation:

\begin{table}[htbp]
\centering
\small
\caption{Sample \texttt{Employee} Relation for Relational Algebra Operations}
\label{tab:ra_employee_sample}
\begin{tabularx}{0.75\textwidth}{l X c l}
\toprule
\textbf{emp\_id} & \textbf{name} & \textbf{age} & \textbf{direction} \\
\midrule
101 & Shoaib & 24 & left \\
102 & Ramim & 32 & right \\
103 & Tonmoy & 29 & left \\
104 & Tareq & 41 & right \\
105 & Zunaeed & 26 & left \\
106 & Likhon & 35 & right \\
107 & Sifat & 30 & center \\
\bottomrule
\end{tabularx}
\end{table}

\begin{itemize}
    \item \textbf{Retrieve all employees whose direction is \texttt{left}:}
    \[
    \boxed{E_L = \sigma_{\text{direction}='left'}(Employee)}
    \]
    Result: \texttt{(101, Shoaib, 24, left)}, \texttt{(103, Tonmoy, 29, left)}, \texttt{(105, Zunaeed, 26, left)}.
    \item \textbf{Retrieve all employees whose direction is \texttt{right}:}
    \[
    \boxed{E_R = \sigma_{\text{direction}='right'}(Employee)}
    \]
    Result: \texttt{(102, Ramim, 32, right)}, \texttt{(104, Tareq, 41, right)}, \texttt{(106, Likhon, 35, right)}.
\end{itemize}

\subsubsection{Multiple Conditions and Properties of Selection}
Selection supports logical connectives ($\land$ AND, $\lor$ OR, $\neg$ NOT) and relational comparisons ($=, \ne, >, <, \geq, \leq$):
\begin{itemize}
    \item \textbf{AND condition:} Find employees whose direction is \texttt{left} and age is greater than $25$:
    \[
    \boxed{\sigma_{\text{direction}='left' \land \text{age}>25}(Employee)}
    \]
    Result: \texttt{(103, Tonmoy, 29, left)} and \texttt{(105, Zunaeed, 26, left)}.
    \item \textbf{OR condition:} Find employees whose direction is \texttt{left} or whose age is greater than $35$:
    \[
    \boxed{\sigma_{\text{direction}='left' \lor \text{age}>35}(Employee)}
    \]
    Result: \texttt{(101, Shoaib, 24, left)}, \texttt{(103, Tonmoy, 29, left)}, \texttt{(104, Tareq, 41, right)}, \texttt{(105, Zunaeed, 26, left)}.
    \item \textbf{NOT EQUAL condition:} Find employees whose direction is not \texttt{left}:
    \[
    \boxed{\sigma_{\text{direction}\ne'left'}(Employee)}
    \]
    This returns employees with direction \texttt{right} or \texttt{center}.
    \item \textbf{Commutativity:} Independent selections commute:
    \[
    \sigma_{C_1}(\sigma_{C_2}(R)) = \sigma_{C_2}(\sigma_{C_1}(R)) = \sigma_{C_1 \land C_2}(R)
    \]
    \item \textbf{Distribution over Set Operations:} Selection distributes over union, intersection, and set difference:
    \[
    \sigma_C(R \cup S) = \sigma_C(R) \cup \sigma_C(S)
    \]
\end{itemize}
\textit{Important exam point:} Selection filters rows, not columns.

\subsection{Projection Operator ($\pi$)}
The \textbf{Projection operator} ($\pi$) selects specified attributes (columns) from a relation:
\[
\pi_{\text{attribute}_1, \text{attribute}_2, \ldots}(R)
\]
For example, retrieving only employee names uses $\boxed{\pi_{\text{name}}(Employee)}$, and retrieving names and ages uses $\boxed{\pi_{\text{name},\text{age}}(Employee)}$.

\subsubsection{Combining Projection with Selection}
To retrieve only the names of employees whose direction is \texttt{left}, first filter rows and then project columns:
\[
\boxed{\pi_{\text{name}}(\sigma_{\text{direction}='left'}(Employee))}
\]
Result: \texttt{\{Shoaib, Tonmoy, Zunaeed\}}.

\begin{table}[htbp]
\centering
\small
\caption{Selection ($\sigma$) versus Projection ($\pi$)}
\label{tab:selection_vs_projection}
\begin{tabularx}{\textwidth}{X X}
\toprule
\textbf{Selection ($\sigma$)} & \textbf{Projection ($\pi$)} \\
\midrule
Selects rows & Selects columns \\
Uses conditions & Uses attribute names \\
Filters tuples & Restricts attributes \\
Horizontal subset of a relation & Vertical subset of a relation \\
Similar to SQL \texttt{WHERE} & Similar to SQL \texttt{SELECT} column list \\
Example: $\sigma_{\text{age}>30}(Employee)$ & Example: $\pi_{\text{name}}(Employee)$ \\
\bottomrule
\end{tabularx}
\end{table}

\textit{Important:} Classical relational algebra uses set semantics, so duplicate tuples are automatically eliminated by projection. In contrast, SQL \texttt{SELECT} retains duplicates unless \texttt{DISTINCT} is specified.

\subsection{Set Operators: Union ($\cup$), Difference ($-$), and Intersection ($\cap$)}
\begin{itemize}
    \item \textbf{Union ($R \cup S$):} Combines tuples present in either relation, eliminating duplicates under set semantics.
    \item \textbf{Union Compatibility:} Two relations $R$ and $S$ are union-compatible if and only if: (1) they have the same degree (number of attributes), and (2) corresponding attributes have compatible domains/types. (Attribute names do not need to be identical.)
    \item \textbf{Set Difference ($R - S$):} Returns tuples present in $R$ but not in $S$. Requires union-compatible relations. Note that $R - S \ne S - R$. For example, if $Employee\_A = \{101, 102, 103, 104\}$ and $Employee\_B = \{102, 104\}$, then $Employee\_A - Employee\_B = \{101, 103\}$ whereas $Employee\_B - Employee\_A = \varnothing$.
    \item \textbf{Intersection ($R \cap S$):} Returns tuples present in both $R$ and $S$. Intersection is a derived operator expressible via set difference:
    \[
    \boxed{R \cap S = R - (R - S)}
    \]
\end{itemize}

\subsection{Cartesian Product ($\times$) and Rename ($\rho$)}
The \textbf{Cartesian product} ($R \times S$) combines every tuple from $R$ with every tuple from $S$. If $R$ has $m$ tuples and degree $a$, and $S$ has $n$ tuples and degree $b$:
\[
\boxed{|R \times S| = m \times n} \qquad \qquad \boxed{\text{Degree}(R \times S) = a + b}
\]
For example, if \texttt{Employee} has $50$ rows and \texttt{Department} has $5$ rows, \texttt{Employee} $\times$ \texttt{Department} produces $50 \times 5 = 250$ tuples. In practice, Cartesian product is followed by a selection condition to form a join.

The \textbf{Rename operator} ($\rho$) changes the name of a relation or its attributes, e.g., $\rho_{\text{Staff}}(Employee)$. Renaming is essential when creating table aliases ($\rho_{E1}(Employee)$, $\rho_{E2}(Employee)$) for self-joins or disambiguating identical attribute names.

\subsection{Join Operators ($\bowtie$): Theta, Equijoin, Natural, and Outer Joins}
\begin{itemize}
    \item \textbf{Theta Join ($R \bowtie_{\theta} S$):} Combines tuples from $R$ and $S$ satisfying a general comparison condition $\theta \in \{=, <, >, \leq, \geq, \ne\}$. Equivalent to $\sigma_{\theta}(R \times S)$.
    \item \textbf{Equijoin ($R \bowtie_{R.A = S.B} S$):} A theta join using only equality comparisons. Both join columns are retained in the result.
    \item \textbf{Natural Join ($R \bowtie S$):} Automatically joins relations on all common attribute names with compatible domains and eliminates duplicate join columns. \textit{Caution:} Natural join can produce unintended matches if two relations share non-key column names.
    \item \textbf{Outer Joins:} Preserve unmatched tuples from one or both relations, padding missing attributes with \texttt{NULL}:
    \begin{itemize}
        \item \textbf{Left Outer Join ($R \mathbin{\text{\tiny$\sqsupset\hspace{-0.3em}\bowtie$}} S$ / \texttt{LEFT JOIN}):} Keeps all rows from $R$.
        \item \textbf{Right Outer Join (\texttt{RIGHT JOIN}):} Keeps all rows from $S$.
        \item \textbf{Full Outer Join (\texttt{FULL OUTER JOIN}):} Keeps unmatched rows from both $R$ and $S$.
    \end{itemize}
\end{itemize}

\begin{table}[htbp]
\centering
\small
\caption{Inner Join versus Outer Join}
\label{tab:inner_vs_outer_join}
\begin{tabularx}{\textwidth}{X X}
\toprule
\textbf{Inner Join} & \textbf{Outer Join} \\
\midrule
Returns only matching rows & Preserves specified unmatched rows \\
Excludes rows without matches & Includes unmatched rows with \texttt{NULL}s \\
Commonly used for matching related entities & Useful when unmatched records must also be reported \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Division Operator ($\div$)}
The \textbf{Division operator} ($R \div S$) is used when a query asks for entities associated with \textbf{all} values in another relation. Given $R(X, Y)$ and $S(Y)$, $R \div S$ returns those values of $X$ that are paired with \textbf{every} value of $Y$ in $S$.

\textbf{Example:} Suppose \texttt{Works(emp\_id, project\_id)} records \texttt{(101, P1), (101, P2), (101, P3), (102, P1), (102, P2), (103, P1), (103, P3)} and \texttt{RequiredProjects(project\_id)} contains \texttt{\{P1, P2\}}.
\[
\boxed{Works \div RequiredProjects = \{101, 102\}}
\]
Employee $103$ is excluded because they did not complete $P2$. \textit{Exam clue:} Whenever a question says ``all'', ``every'', or ``each of the required items'', relational division is the appropriate operator.
"""

PART_RELATIONAL_CALCULUS_EXT = r"""
\begin{table}[htbp]
\centering
\small
\caption{Relational Algebra versus Tuple and Domain Relational Calculus}
\label{tab:ra_vs_trc_drc}
\begin{tabularx}{\textwidth}{l X X X}
\toprule
\textbf{Feature} & \textbf{Relational Algebra} & \textbf{Tuple Relational Calculus (TRC)} & \textbf{Domain Relational Calculus (DRC)} \\
\midrule
Nature & Procedural & Declarative & Declarative \\
Variables & Relations & Tuple variables & Domain / attribute variables \\
Describes & How to retrieve data & What tuples satisfy a predicate & What attribute values satisfy a predicate \\
Example & $\sigma_{\text{age}>30}(Employee)$ & $\{t \mid Employee(t) \land t.\text{age}>30\}$ & $\{\langle i,n,a,d\rangle \mid Employee(i,n,a,d) \land a>30\}$ \\
\bottomrule
\end{tabularx}
\end{table}

\textbf{Safe Relational Calculus:} Relational calculus expressions must be restricted so they cannot produce infinite sets of values unrelated to the database. A \textbf{safe} expression always yields a finite result drawn from the database's active domain.

\subsection{Extended Relational Algebra: Aggregate Functions and Grouping ($\gamma$)}
Extended relational algebra introduces the grouping and aggregation operator $\boxed{\gamma}$, supporting \texttt{COUNT}, \texttt{SUM}, \texttt{AVG}, \texttt{MIN}, and \texttt{MAX}:
\begin{itemize}
    \item \textbf{Count all employees:} $\gamma_{\text{COUNT}(emp\_id)}(Employee) \implies 6$ (for 6 tuples).
    \item \textbf{Average age:} $\gamma_{\text{AVG}(age)}(Employee) = \frac{24+32+29+41+26+35}{6} = \frac{187}{6} \approx 31.17$.
    \item \textbf{Count employees by direction:} $\boxed{\gamma_{\text{direction};\ \text{COUNT}(emp\_id)}(Employee)}$ yields \texttt{(left, 3)} and \texttt{(right, 3)}.
    \item \textbf{Maximum age by direction:} $\gamma_{\text{direction};\ \text{MAX}(age)}(Employee)$ yields \texttt{(left, 29)} and \texttt{(right, 41)}.
\end{itemize}

\subsection{Relational Algebra Equivalences and Query Optimization}
A DBMS Cost-Based Optimizer applies algebraic equivalence rules to transform queries into lower-cost execution trees:
\begin{enumerate}
    \item \textbf{Selection Cascade:} $\sigma_{C_1 \land C_2}(R) = \sigma_{C_1}(\sigma_{C_2}(R))$.
    \item \textbf{Selection Commutativity:} $\sigma_{C_1}(\sigma_{C_2}(R)) = \sigma_{C_2}(\sigma_{C_1}(R))$.
    \item \textbf{Projection Cascade:} If $L_1$ contains all attributes in $L_2$, then $\pi_{L_2}(\pi_{L_1}(R)) = \pi_{L_2}(R)$.
    \item \textbf{Selection Pushdown:} If condition $C$ references only attributes of $Employee$, pushing selection before a join reduces intermediate tuple volume:
    \[
    \boxed{\sigma_{\text{direction}='left'}(Employee \bowtie Department) = \sigma_{\text{direction}='left'}(Employee) \bowtie Department}
    \]
    \item \textbf{Selection and Cartesian Product:} $R \bowtie_C S = \sigma_C(R \times S)$.
\end{enumerate}
"""

PART_FRAGMENTATION = r"""
\subsection{Horizontal Partitioning (Fragmentation) Using Selection}
\textbf{Horizontal partitioning (horizontal fragmentation)} divides a relation into multiple smaller relations based on its rows (tuples). Each fragment retains the exact same attribute schema as the original relation, but holds only a subset of tuples.

Given $Employee(emp\_id, name, age, direction)$, we partition it using the Selection operator ($\sigma$):
\[
\boxed{E_L = \sigma_{\text{direction}='left'}(Employee)} \qquad \qquad \boxed{E_R = \sigma_{\text{direction}='right'}(Employee)}
\]
If \texttt{left} and \texttt{right} are the only possible direction values, the original relation is reconstructed via Union:
\[
\boxed{Employee = E_L \cup E_R}
\]
\textbf{Handling Additional Values (Completeness Trap):} If \texttt{Employee} also contains a tuple with \texttt{direction = 'center'} (e.g., \texttt{(104, Tareq, 41, center)}), then $E_L \cup E_R \ne Employee$ because Tareq's record is omitted. To reconstruct the complete relation, a third fragment must be defined:
\[
E_O = \sigma_{\text{direction}\ne'left' \land \text{direction}\ne'right'}(Employee) \implies \boxed{Employee = E_L \cup E_R \cup E_O}
\]

\subsection{Correctness Properties of Horizontal Fragmentation}
A valid horizontal fragmentation must satisfy three correctness rules:
\begin{table}[htbp]
\centering
\small
\caption{Three Correctness Properties of Database Fragmentation}
\label{tab:fragmentation_properties}
\begin{tabularx}{\textwidth}{l X X}
\toprule
\textbf{Property} & \textbf{Meaning} & \textbf{Horizontal Fragmentation Rule} \\
\midrule
\textbf{Completeness} & All original data must be represented & Every tuple appears in at least one fragment ($E_1 \cup \dots \cup E_n$ covers $R$) \\
\textbf{Disjointness} & No overlapping tuples across disjoint partitions & $E_i \cap E_j = \varnothing$ for all $i \ne j$ \\
\textbf{Reconstruction} & Original relation must be recoverable & $Employee = E_1 \cup E_2 \cup \ldots \cup E_n$ \\
\bottomrule
\end{tabularx}
\end{table}
\textit{Exam question:} If two horizontal fragments are disjoint ($E_L \cap E_R = \varnothing$) but their union does not contain every original tuple, which property is violated? \textbf{Answer:} Completeness.

\subsection{Primary versus Derived Horizontal Fragmentation}
\begin{itemize}
    \item \textbf{Primary Horizontal Fragmentation:} Partitions a relation using predicates on its \textbf{own attributes} (e.g., $E_L = \sigma_{\text{direction}='left'}(Employee)$).
    \item \textbf{Derived Horizontal Fragmentation:} Partitions one relation based on the fragmentation of another related relation, typically using a \textbf{semijoin} ($\ltimes$). Given \texttt{Department(dept\_id, location)} partitioned into $D_{\text{Dhaka}} = \sigma_{\text{location}='Dhaka'}(Department)$ and $D_{\text{Chattogram}} = \sigma_{\text{location}='Chattogram'}(Department)$, employee fragments are derived as:
    \[
    E_{\text{Dhaka}} = Employee \ltimes D_{\text{Dhaka}} \qquad \qquad E_{\text{Chattogram}} = Employee \ltimes D_{\text{Chattogram}}
    \]
\end{itemize}

\begin{table}[htbp]
\centering
\small
\caption{Primary versus Derived Horizontal Fragmentation}
\label{tab:primary_vs_derived_frag}
\begin{tabularx}{\textwidth}{X X}
\toprule
\textbf{Primary Fragmentation} & \textbf{Derived Fragmentation} \\
\midrule
Based on the relation's own attributes & Based on another relation's fragmentation \\
Direct selection ($\sigma$) is sufficient & Uses relationships between relations via semijoin ($\ltimes$) \\
Example: Employee partitioned by \texttt{direction} & Example: Employees partitioned by department \texttt{location} \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Vertical Partitioning Using Projection and Join}
\textbf{Vertical partitioning} divides a relation by its \textbf{columns (attributes)} using the Projection operator ($\pi$). Each fragment must retain the primary key so the original relation can be reconstructed via Join ($\bowtie$). For example:
\[
E_B = \pi_{emp\_id, name}(Employee) \qquad \qquad E_D = \pi_{emp\_id, age, direction}(Employee)
\]
Reconstruction:
\[
\boxed{Employee = E_B \bowtie E_D}
\]

\begin{table}[htbp]
\centering
\small
\caption{Horizontal Partitioning versus Vertical Partitioning}
\label{tab:horiz_vs_vert_part}
\begin{tabularx}{\textwidth}{l X X}
\toprule
\textbf{Feature} & \textbf{Horizontal Partitioning} & \textbf{Vertical Partitioning} \\
\midrule
Divides & Rows (Tuples) & Columns (Attributes) \\
Main operator & Selection ($\sigma$) & Projection ($\pi$) \\
Schema & Same attributes in each fragment & Different attribute subsets (sharing PK) \\
Reconstruction & Union ($\cup$) & Join ($\bowtie$) \\
Common use & Regional distribution, row-based scaling & Separating hot and cold attributes \\
\bottomrule
\end{tabularx}
\end{table}
\[
\boxed{\text{Horizontal} = \text{Rows} = \text{Selection} (\sigma) = \text{Union} (\cup)} \qquad \boxed{\text{Vertical} = \text{Columns} = \text{Projection} (\pi) = \text{Join} (\bowtie)}
\]

\subsection{Practical Partitioning Techniques: Range, List, and Hash}
In physical DBMS implementations, horizontal partitions correspond to:
\begin{itemize}
    \item \textbf{Range Partitioning:} $E_1 = \sigma_{\text{age}<30}(Employee)$, $E_2 = \sigma_{30 \leq \text{age}<40}(Employee)$, $E_3 = \sigma_{\text{age}\geq 40}(Employee)$.
    \item \textbf{List Partitioning:} Discrete attribute values such as \texttt{'left'}, \texttt{'right'}, \texttt{'center'}.
    \item \textbf{Hash Partitioning:} Evenly distributes rows via $Partition = \text{hash}(emp\_id) \bmod 3$.
\end{itemize}
"""

PART_SOLVED_PROBLEMS = r"""
\subsection{Section F: Relational Algebra and Database Fragmentation Problems}

\begin{enumerate}[label=\textbf{Problem \arabic*.,resume},leftmargin=1.5cm]
\item \textbf{Horizontal Partitioning:} Given $Employee(emp\_id, name, age, direction)$, divide it into two horizontal fragments based on \texttt{direction}. \\
\textbf{Solution:} $E_L = \sigma_{\text{direction}='left'}(Employee)$ and $E_R = \sigma_{\text{direction}='right'}(Employee)$. If \texttt{left} and \texttt{right} are exhaustive and mutually exclusive, $Employee = E_L \cup E_R$ and $E_L \cap E_R = \varnothing$.

\item \textbf{Multiple-Condition Selection:} Find employees whose direction is \texttt{right} and age is greater than $30$. \\
\textbf{Solution:} $\boxed{\sigma_{\text{direction}='right' \land \text{age}>30}(Employee)}$. From Table~\ref{tab:ra_employee_sample}, this returns \texttt{(102, Ramim, 32, right)}, \texttt{(104, Tareq, 41, right)}, and \texttt{(106, Likhon, 35, right)}.

\item \textbf{Projection After Selection:} Retrieve only employee names and ages for employees whose direction is \texttt{left}. \\
\textbf{Solution:} $\boxed{\pi_{\text{name},\text{age}}(\sigma_{\text{direction}='left'}(Employee))}$, yielding \texttt{(Shoaib, 24)}, \texttt{(Tonmoy, 29)}, and \texttt{(Zunaeed, 26)}.

\item \textbf{Complement Selection:} Retrieve all employees whose direction is not \texttt{right}. \\
\textbf{Solution:} $\boxed{\sigma_{\text{direction}\ne'right'}(Employee)}$, or equivalently $\boxed{Employee - E_R}$ when fragments are complete and disjoint.

\item \textbf{Horizontal Fragment Completeness:} A relation has $500$ tuples and is partitioned into disjoint fragments $A$ ($200$ tuples) and $B$ ($250$ tuples). Can the original relation be reconstructed from $A$ and $B$ alone? \\
\textbf{Solution:} $|A \cup B| = |A| + |B| = 200 + 250 = 450 \ne 500$. The fragmentation violates \textbf{completeness}; another fragment is required.

\item \textbf{Vertical Partitioning Reconstruction:} Given $E_1 = \pi_{emp\_id, name}(Employee)$ and $E_2 = \pi_{emp\_id, age, direction}(Employee)$, how is $Employee$ recovered? \\
\textbf{Solution:} $\boxed{Employee = E_1 \bowtie E_2}$ using the shared primary key \texttt{emp\_id}.

\item \textbf{Cartesian Product Cardinality and Degree:} Relation $A$ has $20$ tuples and $4$ attributes; $B$ has $10$ tuples and $3$ attributes. Find the degree and cardinality of $A \times B$. \\
\textbf{Solution:} $\text{Degree} = 4 + 3 = \boxed{7}$; $\text{Cardinality} = 20 \times 10 = \boxed{200}$.

\item \textbf{Union Compatibility:} Relation $A$ has $4$ attributes and $B$ has $4$ attributes. Can they always be unioned? \\
\textbf{Solution:} Not necessarily. Having equal degree is insufficient; corresponding attributes must also have compatible domains.

\item \textbf{Relational Division:} Given \texttt{Works(emp\_id, project\_id)} with \texttt{(101, P1), (101, P2), (102, P1), (102, P2), (102, P3), (103, P1)} and \texttt{RequiredProjects(project\_id)} $= \{P1, P2, P3\}$, evaluate $Works \div RequiredProjects$. \\
\textbf{Solution:} Only employee $102$ completed all three projects ($P1, P2, P3$). Result: $\boxed{\{102\}}$.

\item \textbf{Grouped Aggregation:} Find the number of employees in each direction using extended relational algebra. \\
\textbf{Solution:} $\boxed{\gamma_{\text{direction};\ \text{COUNT}(emp\_id)}(Employee)}$, yielding \texttt{(left, 3)} and \texttt{(right, 3)} (plus \texttt{(center, 1)} if \texttt{107} is included).
\end{enumerate}
"""

PART_PRACTICE_BANK = r"""
% =============================================================================
% SECTION: RELATIONAL ALGEBRA & FRAGMENTATION PRACTICE BANK
% =============================================================================
\section{Relational Algebra and Fragmentation Practice Bank}
\label{sec:dbms_ra_frag_practice}

\subsection{Multiple-Choice Questions}
\begin{enumerate}[label=\textbf{\arabic*.}]
    \item Which relational algebra operator selects tuples satisfying a condition? \\
    A. Projection ($\pi$) \quad B. Selection ($\sigma$) \quad C. Union ($\cup$) \quad D. Rename ($\rho$)

    \item Which operator is used for selecting particular columns? \\
    A. $\sigma$ \quad B. $\pi$ \quad C. $\div$ \quad D. $\times$

    \item Horizontal partitioning primarily divides a relation by: \\
    A. Rows \quad B. Columns \quad C. Indexes \quad D. Data types

    \item Which relational algebra operator is most directly used to define a horizontal fragment? \\
    A. Projection \quad B. Selection \quad C. Rename \quad D. Division

    \item Which operation normally reconstructs horizontal fragments? \\
    A. Intersection \quad B. Join \quad C. Union \quad D. Projection

    \item Which operation normally reconstructs vertical fragments? \\
    A. Union \quad B. Join \quad C. Difference \quad D. Selection

    \item Which operator is useful for queries involving ``all required projects''? \\
    A. Union \quad B. Division \quad C. Selection \quad D. Cartesian product

    \item If $R$ has $8$ tuples and $S$ has $5$ tuples, how many tuples does $R \times S$ contain? \\
    A. $13$ \quad B. $40$ \quad C. $8$ \quad D. $5$

    \item What is the degree of $Employee(emp\_id, name, age, direction)$? \\
    A. $2$ \quad B. $3$ \quad C. $4$ \quad D. Depends on rows

    \item What must be true for two relations to be union-compatible? \\
    A. Same number of tuples \quad B. Same relation name \quad C. Equal degree and compatible corresponding domains \quad D. Same primary key

    \item Which fragmentation type uses a relation's own attributes to define row fragments? \\
    A. Derived horizontal \quad B. Primary horizontal \quad C. Vertical \quad D. Hash only

    \item In a DFA, can one state have two transitions on the same input symbol? \\
    A. Always \quad B. Never \quad C. Only when accepting \quad D. Only with an empty string
\end{enumerate}
\textbf{Answer Key:} 1-B, 2-B, 3-A, 4-B, 5-C, 6-B, 7-B, 8-B, 9-C, 10-C, 11-B, 12-B.

\subsection{Short Theoretical Questions}
\begin{enumerate}[label=\textbf{Q\arabic*.}]
    \item \textbf{What is the difference between selection and projection?} Selection retrieves rows satisfying a condition, whereas projection retrieves selected columns.
    \item \textbf{What is horizontal fragmentation?} Division of a relation into fragments containing different subsets of tuples with the same attribute schema.
    \item \textbf{What is vertical fragmentation?} Division of a relation into fragments containing different subsets of attributes, retaining a common key for reconstruction.
    \item \textbf{What is the difference between primary and derived horizontal fragmentation?} Primary uses predicates on the relation's own attributes; derived uses the fragmentation of another related relation.
    \item \textbf{Why must horizontal fragments be union-compatible?} Because their union reconstructs the original relation, requiring identical degree and compatible domains.
    \item \textbf{What are the three correctness properties of fragmentation?} Completeness, disjointness, and reconstruction.
    \item \textbf{What is relational division used for?} Queries requiring an entity to be associated with \textit{all} values in another relation.
    \item \textbf{What is the difference between equijoin and natural join?} Equijoin uses an explicit equality predicate and retains both columns; natural join automatically matches common attributes and deduplicates the join column.
    \item \textbf{What is the difference between a Cartesian product and a join?} Cartesian product pairs every tuple unconditionally; join pairs tuples satisfying a matching condition.
    \item \textbf{Why is projection related to vertical decomposition?} Both select subsets of attributes (columns) rather than tuples (rows).
\end{enumerate}

\subsection{Last-Minute Relational Algebra and Fragmentation Memory Sheet}
\begin{table}[htbp]
\centering
\small
\caption{Ten Essential Relational Algebra Operations}
\label{tab:ten_ra_relationships}
\begin{tabularx}{\textwidth}{X c}
\toprule
\textbf{Requirement} & \textbf{Operator / Expression} \\
\midrule
Select rows & $\sigma$ \\
Select columns & $\pi$ \\
Combine compatible relations & $\cup$ \\
Find common tuples & $\cap$ \\
Find tuples in one relation but not another & $-$ \\
Combine every possible row pair & $\times$ \\
Rename a relation & $\rho$ \\
Combine related tuples & $\bowtie$ \\
Find entities related to all required values & $\div$ \\
Group and aggregate & $\gamma$ \\
\bottomrule
\end{tabularx}
\end{table}

\textbf{Core Partitioning Formulas:}
\[
E_L = \sigma_{\text{direction}='left'}(Employee), \quad E_R = \sigma_{\text{direction}='right'}(Employee), \quad Employee = E_L \cup E_R, \quad E_L \cap E_R = \varnothing
\]
(The last two hold when the left and right predicates are exhaustive and mutually exclusive.)
"""

def integrate():
    path = 'latex/ch05_dbms_sql.tex'
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Insert PART_RELATIONAL_ALGEBRA right after tab:relational_algebra_ops (before \subsection{Relational Calculus: The Declarative Foundation})
    target1 = r"\subsection{Relational Calculus: The Declarative Foundation}"
    assert target1 in content, "Target 1 not found!"
    content = content.replace(target1, PART_RELATIONAL_ALGEBRA + "\n" + target1, 1)

    # 2. Insert PART_RELATIONAL_CALCULUS_EXT right after Codd's Equivalence Theorem quote (before % SECTION: DATABASE VIEWS & MATERIALIZED VIEWS)
    target2 = r"% SECTION: DATABASE VIEWS & MATERIALIZED VIEWS"
    assert target2 in content, "Target 2 not found!"
    content = content.replace(target2, PART_RELATIONAL_CALCULUS_EXT + "\n% =============================================================================\n" + target2, 1)

    # 3. Insert PART_FRAGMENTATION right before \subsection{Database Replication: Synchronous versus Asynchronous}
    target3 = r"\subsection{Database Replication: Synchronous versus Asynchronous}"
    assert target3 in content, "Target 3 not found!"
    content = content.replace(target3, PART_FRAGMENTATION + "\n" + target3, 1)

    # 4. Insert PART_SOLVED_PROBLEMS right after Section E's \end{enumerate} (before \newpage and SECTION 38)
    target4 = "% SECTION 38: WORKED PROBLEM BANK (PART 2): SQL, JDBC, MONGODB & BIG DATA"
    assert target4 in content, "Target 4 not found!"
    # Insert right before \newpage preceding SECTION 38
    idx4 = content.find(target4)
    newpage_idx = content.rfind(r"\newpage", 0, idx4)
    assert newpage_idx != -1, "Newpage before Section 38 not found!"
    content = content[:newpage_idx] + PART_SOLVED_PROBLEMS + "\n" + content[newpage_idx:]

    # 5. Insert PART_PRACTICE_BANK right before \section{Common DBMS Examination Traps and Diagnostic Misconceptions}
    target5 = r"\section{Common DBMS Examination Traps and Diagnostic Misconceptions}"
    assert target5 in content, "Target 5 not found!"
    content = content.replace(target5, PART_PRACTICE_BANK + "\n" + target5, 1)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Successfully integrated supplement into latex/ch05_dbms_sql.tex!")

if __name__ == '__main__':
    integrate()
