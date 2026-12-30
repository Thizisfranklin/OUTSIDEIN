"""Assemble the static public research site from the maintained project artifacts."""
import shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1]; D=R/'dist'
D.mkdir(exist_ok=True)
for f in ('index.html','replay.html'):
    shutil.copy2(R/'frontend'/f,D/f)
for folder,pattern in [('figures','*.png'),('reports','*.pdf'),('presentations','OutsideIn_Executive.*')]:
    (D/folder).mkdir(exist_ok=True)
    for f in (R/folder).glob(pattern):
        if f.is_file():shutil.copy2(f,D/folder/f.name)
shutil.copy2(R/'experiments'/'comparative_results.json', D/'comparative_results.json')
(D/'.nojekyll').touch()
