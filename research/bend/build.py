"""Rebuild the research note from the local proof sources."""
from pathlib import Path
from hashlib import sha256
import os,re,shutil,subprocess
os.chdir(Path(__file__).resolve().parent)
tmp=Path('tmp/pdfs')
tmp.mkdir(parents=True,exist_ok=True)
os.environ.update(SOURCE_DATE_EPOCH='1797163200',FORCE_SOURCE_DATE='1')
pre=r"""\documentclass[11pt,letterpaper]{article}
\usepackage[margin=1.08in,top=1.04in,bottom=1.03in,headheight=15pt]{geometry}
\usepackage[T1]{fontenc}
\usepackage{newtxtext,amsmath,amsthm,newtxmath,booktabs,longtable,array,xcolor,microtype,fancyhdr,needspace,hyperref}
\definecolor{ink}{HTML}{142B43}\definecolor{accent}{HTML}{00645C}
\hypersetup{pdftitle={Chore EFX at six and seven agents},pdfauthor={Maxwell Flanagan},colorlinks=true,urlcolor=accent,linkcolor=accent}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\color{ink}Maxwell Flanagan}\fancyhead[R]{\small\color{accent}Chore EFX at six and seven agents}
\fancyfoot[C]{\small\thepage}
\setlength{\emergencystretch}{3em}
\setlength{\parindent}{1.2em}\setlength{\parskip}{3pt}
\linespread{1.036}
\raggedbottom
\clubpenalty=10000\widowpenalty=10000
\newcounter{none}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\newcommand{\step}[1]{\Needspace{5\baselineskip}\par\medskip\noindent\textbf{\color{accent}#1}\par\nobreak\noindent}
\begin{document}
\color{ink}
\thispagestyle{plain}
\noindent{\color{accent}\rule{\linewidth}{1.3pt}}\par
\noindent{\sffamily\small\color{accent}\bfseries FAIR DIVISION\quad / \quad RESEARCH NOTE \hfill 13 DECEMBER 2026}\par\medskip
\noindent{\LARGE\bfseries Chore EFX at six and seven agents}\par
\noindent{\large Maxwell Flanagan}\par\medskip
\noindent{\itshape At six agents the surplus condition now covers every visible count at seventeen and eighteen chores.}\par\medskip
"""
body=pre
docs=[('MAIN.md', 'The surplus criterion'), ('SCOPE.md', 'Partition of the proof'), ('REMOVE.md', 'Removing an overloaded group'), ('ROUND.md', 'A final round of empty items'), ('CROSS.md', 'Exchanges and the four-owner exception'), ('MATCH.md', 'Two ways to use the visible items'), ('RANK.md', 'Which long piles fit'), ('TWO.md', 'Counting joint misses'), ('ONE.md', 'Finishing the count and choosing a single mark'), ('UNIQUE.md', 'A pair seen together by just one owner'), ('STAR.md', 'Completing the mixed piles'), ('FINITE.md', 'The finite lemma at fifteen visible items'), ('SECOND.md', 'Checking by saturated sets'), ('LOW.md', 'One less unit of surplus'), ('MISSES.md', 'Restricting the count to high owners'), ('HIGH.md', 'Finding and using a full pair'), ('CHECKS.md', 'Construction and verification')]
for no,(doc,title) in enumerate(docs):
    s=Path(doc).read_text().split('\n',1)[1]
    s=re.sub(r'\[([^\]]+)\]\((?!https:)[^)]+\)',r'\1',s)
    tex=subprocess.check_output(['pandoc','-f','markdown','-t','latex','--wrap=none'],input=s,text=True)
    tex=re.sub(r'\\subsection\{(.*?)\}\\label\{[^}]+\}',r'\\step{\1}',tex)
    if no:body+=r'\clearpage'+'\n'
    body+=(r'\Needspace{8\baselineskip}' if no else '')+r'\section{'+title+'}\n'+tex+'\n'
body+='\\end{document}\n'
(tmp/'note.tex').write_text(body)
for _ in range(3):
    with (tmp/'transcript.log').open('w') as f:
        subprocess.run(['pdflatex','-halt-on-error','-interaction=nonstopmode','-shell-restricted','note.tex'],cwd=tmp,stdout=f,check=True)
log=(tmp/'note.log').read_text()
issues=[s for s in log.splitlines() if re.search(r'Overfull|Underfull|LaTeX Warning|Package .* Warning|^Missing character',s)]
if issues:raise ValueError(issues[:12])
out=Path('output/pdf/efx-bend.pdf')
out.parent.mkdir(exist_ok=True,parents=True)
shutil.copyfile(tmp/'note.pdf',out)
print(re.search(r'Output written on note.pdf \(\d+ pages',log)[0]+')')
print(out.name,sha256(out.read_bytes()).hexdigest())
