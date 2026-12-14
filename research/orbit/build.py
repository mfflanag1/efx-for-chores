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
\usepackage{newtxtext,amsmath,amsthm,newtxmath,booktabs,array,xcolor,microtype,fancyhdr,needspace,hyperref}
\definecolor{ink}{HTML}{142B43}\definecolor{accent}{HTML}{00645C}
\hypersetup{pdftitle={Exchanging chores across groups},pdfauthor={Maxwell Flanagan},colorlinks=true,urlcolor=accent,linkcolor=accent}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\color{ink}Maxwell Flanagan}\fancyhead[R]{\small\color{accent}Exchanging chores across groups}
\fancyfoot[C]{\small\thepage}
\setlength{\emergencystretch}{3em}
\setlength{\parindent}{1.2em}\setlength{\parskip}{3pt}
\linespread{1.036}
\raggedbottom
\clubpenalty=10000\widowpenalty=10000
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\newcommand{\step}[1]{\Needspace{5\baselineskip}\par\medskip\noindent\textbf{\color{accent}#1}\par\nobreak\noindent}
\begin{document}
\color{ink}
\thispagestyle{plain}
\noindent{\color{accent}\rule{\linewidth}{1.3pt}}\par
\noindent{\sffamily\small\color{accent}\bfseries FAIR DIVISION\quad / \quad RESEARCH NOTE \hfill 13 DECEMBER 2026}\par\medskip
\noindent{\LARGE\bfseries Exchanging chores across groups}\par
\noindent{\large Maxwell Flanagan}\par\medskip
\noindent{\itshape A matching repair lowers the surplus required for complete EFX.}\par\medskip
"""
body=pre
docs=[('MAIN.md', 'A lower surplus threshold for many visible chores'), ('START.md', 'Cheap assignments and two ways to finish'), ('CUT.md', 'The components of a failed matching'), ('MANY.md', 'Many groups after item deletions'), ('FEW.md', 'The complete list for fewer deletions'), ('SPECIAL.md', 'Choosing fixed triples'), ('BASE.md', 'Where a base matching can fail'), ('REPAIR.md', 'Repair by changing one reservation'), ('TWO.md', 'Delivering the reservations and handling two sides'), ('GROUPS.md', 'Three or four groups'), ('EDGE.md', 'Completing the small cases'), ('RETURN.md', 'Returning owners and projecting dense groups'), ('SIX.md', 'Six agents without the two group caps'), ('FOUR.md', 'Four remaining owners and one missing empty item'), ('LAST.md', 'Intersecting masks and algorithmic details'), ('CHECKS.md', 'Verification and limits')]
docs.append(('LIMIT.md', 'A return that fails at eighteen chores'))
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
out=Path('output/pdf/efx-orbit.pdf')
out.parent.mkdir(exist_ok=True,parents=True)
shutil.copyfile(tmp/'note.pdf',out)
print(re.search(r'Output written on note.pdf \(\d+ pages',log)[0]+')')
print(out.name,sha256(out.read_bytes()).hexdigest())
