---
name: seo-serp-features
description: "SERP feature intelligence. Use for SERP, Organic results, Featured snippet, Rich result, Sitelinks."
---
# SERP feature intelligence
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Collect comparable query snapshots, record actual result type and URLs; compute overlaps with core CLI; identify format and evidence gaps without inferring hidden search signals.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-serp seo-rank-tracking. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output serp-features.csv; serp-opportunities.md. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
