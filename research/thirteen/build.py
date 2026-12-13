"""Typeset the two readers' exact Markdown source with local references as notes."""
from pathlib import Path
import os, re, subprocess as sp
from hashlib import sha256
from shutil import copyfile
root=Path(__file__).resolve().parent
tmp=root/'tmp'/'build'
tmp.mkdir(parents=True,exist_ok=True)
out=root/'output'/'pdf'
out.mkdir(parents=True,exist_ok=True)
md=root/'PROOF.md'
for report in ('REVIEW.md','SECOND_REVIEW.md'):
    if sha256(md.read_bytes()).hexdigest() not in (root/report).read_text():
        raise ValueError('review digest mismatch')
body=sp.check_output(['pandoc','-f','markdown','-t','latex','--wrap=none',str(md)],text=True)
body=body[body.index(r'\textbf{Theorem.}'):]
def cite(match):
    name=match[1][3:].replace('_',r'\_')
    return match[2]+r'\footnote{Companion source in the archive, \texttt{'+name+r'}.}'
body=re.sub(r'\\href\{(\.\./[^}]+)\}\{([^}]+)\}',cite,body)
body=body.replace('result linked above','result cited above')
body=body.replace(r'\subsection',r'\section')
body=body.replace(r'\section{What failure',r'\clearpage\section{What failure')
body=body.replace(r'\section{Allocations}',r'\clearpage\section{Allocations}')
body=body.replace(r'\textbf{Block sizes',r'\clearpage\section{When every degree is at least three}'+'\n'+r'\textbf{Block sizes')
body=body.replace('We will pair',r'\medskip\noindent\textbf{Pairing rule.} We will pair')
body=body.replace(r'\textbf{Several blocks',r'\pairfigure\medskip\noindent\textbf{Several blocks').replace(r'\textbf{An agent',r'\medskip\noindent\textbf{An agent')
body=body.replace(r'\textbf{A block',r'\medskip\noindent\textbf{A block').replace(r'\textbf{A single',r'\medskip\noindent\textbf{A single')
header=r"""
\documentclass[11pt,letterpaper]{article}
\usepackage[margin=1.18in,top=1.08in,bottom=1.05in,headheight=15pt]{geometry}
\usepackage[T1]{fontenc}
\usepackage{newtxtext,amsmath,newtxmath,microtype,fancyhdr,xcolor,tikz}
\usepackage{hyperref}
\definecolor{ink}{HTML}{123252}
\definecolor{accent}{HTML}{00645C}
\hypersetup{pdftitle={Thirteen Chores for Six Agents},pdfauthor={Maxwell Flanagan},
 colorlinks=true,urlcolor=accent,linkcolor=accent}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\color{ink}Maxwell Flanagan}
\fancyhead[R]{\small\color{ink}Thirteen Chores for Six Agents}
\fancyfoot[C]{\small\thepage}
\setlength{\parindent}{1.25em}
\setlength{\emergencystretch}{1em}
\newcommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\linespread{1.13}
\raggedbottom
\input{figures.tex}
\begin{document}
\thispagestyle{plain}
\begin{center}
{\fontsize{24}{27}\selectfont\bfseries\color{ink}Thirteen Chores for Six Agents\par}
\vspace{6pt}
{\large\color{accent}A matching argument for complete EFX\par}
\vspace{10pt}
{\large Maxwell Flanagan\par}
\vspace{3pt}
{\small Local addendum to \emph{Residues and Robust Matchings} $\cdot$ 12 December 2026}
\end{center}
\medskip
\noindent """
body=body.replace('A chore\'s mask',r"""Complete EFX requires a partition into piles \(P_i\) such that
\[
 c_i(P_i\setminus\{e\})\le c_i(P_j)
 \quad\text{for every }i,j\text{ and every }e\in P_i.
\]
A chore's mask""")
copyfile(root/'figures.tex',tmp/'figures.tex')
body=body.replace(r'\textbf{Block sizes when all degrees are at least three.}',r'\textbf{Block sizes.}')+r'\splitexample'
(tmp/'thirteen.tex').write_text(header+body+'\n'+r'\end{document}'+'\n')
env=dict(os.environ,SOURCE_DATE_EPOCH='1797076800',FORCE_SOURCE_DATE='1')
for _ in range(3):
    with (tmp/'build.txt').open('w') as f:
        sp.run(['pdflatex','-shell-restricted','-halt-on-error','-file-line-error','-interaction=nonstopmode','thirteen.tex'],env=env,stdout=f,cwd=tmp,check=True)
log=(tmp/'thirteen.log').read_text()
for line in log.splitlines():
    if re.search(r'Warning|Overfull|Underfull|undefined references|Missing character',line):
        raise ArithmeticError(line)
if '4 pages,' not in log:raise ValueError('check layout')
pdf=out/'efx-thirteen.pdf'
copyfile(tmp/'thirteen.pdf',pdf)
print('PDF built from reviewed Markdown',sha256(pdf.read_bytes()).hexdigest())

