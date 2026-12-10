---
name: seo-ranking
description: "Google ranking systems and myths. Use for BERT, RankBrain, Neural matching, MUM, Passage ranking."
---
# Google ranking systems and myths
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Read the current official ranking systems guide and quality guidance. Separate public systems, historical systems, editorial heuristics and unverified theories; compare affected page groups before diagnosing any update.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-policy-update seo-recovery. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output ranking-evidence.md; myth-check.csv. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
