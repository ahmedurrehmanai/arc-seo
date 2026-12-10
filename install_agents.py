import argparse, shutil
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--project',type=Path);p.add_argument('--dry-run',action='store_true');a=p.parse_args()
src=Path(__file__).resolve().parent/'agents';dst=((a.project.resolve()/'.claude') if a.project else (Path.home()/'.claude'))/'agents'
files=sorted(src.glob('arc-*.md')); conflicts=[x.name for x in files if (dst/x.name).exists()]
if conflicts: raise SystemExit('No changes made; existing agent files: '+', '.join(conflicts))
print(f'{len(files)} agents -> {dst}')
if not a.dry_run:
 dst.mkdir(parents=True,exist_ok=True)
 for x in files: shutil.copy2(x,dst/x.name)
