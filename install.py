#!/usr/bin/env python3
"""Install the SEO skills without overwriting existing skill directories."""
import argparse,shutil
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--project',type=Path,help='Install in this project instead of your user profile');p.add_argument('--dry-run',action='store_true');a=p.parse_args()
src=Path(__file__).resolve().parent/'skills';dest=(a.project.resolve()/'.claude' if a.project else Path.home()/'.claude')/'skills';items=sorted(x for x in src.iterdir() if (x/'SKILL.md').is_file());conflicts=[x.name for x in items if (dest/x.name).exists()]
if conflicts: raise SystemExit('No changes made. Existing skills: '+', '.join(conflicts)+'; back them up or choose a clean project.')
print(f'{len(items)} skills -> {dest}')
if not a.dry_run:
 dest.mkdir(parents=True,exist_ok=True)
 for x in items:shutil.copytree(x,dest/x.name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
 print('Installed. Open a new Claude Code session and use /seo-master.')
