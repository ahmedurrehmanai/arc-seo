---
name: seo-ai-search
description: "GEO, AEO and AI search intelligence. Use for GEO, AEO, AIO and AISO, AI Overviews, AI Mode."
---
# GEO, AEO and AI search intelligence
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Verify current platform documentation and opt-in controls. Create reproducible prompt set and record observed answers and citations; run citations CLI; analyze available official AI performance exports separately from sampled responses.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-geo seo-aeo seo-analytics. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output prompt-set.csv; citations.json; ai-performance.md; evidence-gaps.md. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
