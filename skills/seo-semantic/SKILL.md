---
name: seo-semantic
description: "Semantic SEO and NLP. Use for Semantic SEO, NLP, LSI keywords, LSA, TF-IDF."
---
# Semantic SEO and NLP
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Build query → intent → entity → attributes → evidence → page map. Run lexical analysis on supplied corpus; inspect top terms, pairs and similarity; manually verify synonyms, ambiguities and missing concepts.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-keywords seo-entity seo-content-strategy. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output entity-map.csv; topical-map.csv; lexical.json; semantic-brief.md. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
