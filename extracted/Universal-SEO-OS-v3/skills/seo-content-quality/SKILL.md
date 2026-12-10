---
name: seo-content-quality
description: "Editorial and AI content quality. Use for Title tag, Meta description, H1 H2 H3, URL slug, Search intent alignment."
---
# Editorial and AI content quality
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Create source ledger before drafting. Record claim-level source, date, expert approval and unresolved claims. Compare draft with supplied corpus via lexical tool; review usefulness, accuracy, intent and duplicate flags. Do not publish without approval.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-ai-content seo-content-audit seo-onpage. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output content-brief.md; claims.csv; draft.md; editorial-qa.csv. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
