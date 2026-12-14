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
\hypersetup{pdftitle={Chore EFX with a variable number of high chores},pdfauthor={Maxwell Flanagan},colorlinks=true,urlcolor=accent,linkcolor=accent}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\color{ink}Maxwell Flanagan}\fancyhead[R]{\small\color{accent}Chore EFX with a variable number of high chores}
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
\noindent{\LARGE\bfseries Chore EFX with a variable number of high chores}\par
\noindent{\large Maxwell Flanagan}\par\medskip
\noindent{\itshape How to allocate chores when only a few are expensive to everyone.}\par\medskip
"""
body=pre
docs=[('MAIN.md', 'A variable number of missing high chores'), ('PROJECT.md', 'Reduction to a problem with three slots per owner'), ('RETURN.md', 'How many third chores to remove'), ('PRICES.md', 'Price and matching rules'), ('EDGES.md', 'The extra edge'), ('GROW.md', 'Growing the graph'), ('GROUPS.md', 'When every increase is one'), ('OVERLOAD.md', 'An overloaded group when no graph starts'), ('ROTATE.md', 'Sending a private chore around the classes'), ('COMPRESS.md', 'Fitting disjoint pairs into distinct piles'), ('CHOICE.md', 'Choosing pairs for an unbounded inventory'), ('THREE.md', 'Three missing empty chores'), ('LOCAL.md', 'Small groups and the third slot'), ('WIDE.md', 'Mandatory matching when increments outnumber owners'), ('SMALL.md', 'Reducing the two small inventories'), ('ONE.md', 'One missing empty item'), ('BLOCKS.md', 'Low groups and agents outside tight sets'), ('COUNT.md', 'Counting where the remaining items can be seen'), ('PAIR.md', 'Completing the one-item case'), ('PLANE.md', 'Two missing items and an additional block'), ('OUT.md', 'An outside block free of both line constraints'), ('LAST.md', 'Three distinguished owners'), ('CHECKS.md', 'Construction and verification')]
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
out=Path('output/pdf/efx-canopy.pdf')
out.parent.mkdir(exist_ok=True,parents=True)
shutil.copyfile(tmp/'note.pdf',out)
print(re.search(r'Output written on note.pdf \(\d+ pages',log)[0]+')')
print(out.name,sha256(out.read_bytes()).hexdigest())
