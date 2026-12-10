---
name: seo-keyword-intelligence
description: "Advanced keyword intelligence. Use for Seed keywords, Short-tail keywords, Long-tail keywords, Primary keyword, Secondary keywords."
---
# Advanced keyword intelligence
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Combine actual query exports, customer questions and permitted SERP observations. Normalize by locale and provider, retain original query, cluster by intent and overlap, assign a unique page owner. Run opportunities command only on supplied numerical inputs.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-keywords seo-serp seo-competitors. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output keyword-universe.csv; opportunities.json; intent-map.csv; keyword-gap.csv. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
