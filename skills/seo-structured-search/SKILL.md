---
name: seo-structured-search
description: "Structured data and search appearances. Use for Schema.org, JSON-LD, Microdata and RDFa, Organization, LocalBusiness."
---
# Structured data and search appearances
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Inventory visible entities and properties, parse markup and use relevant official validator; check current rich-result support; compare live output after approved fix.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-schema. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output schema-inventory.csv; validation.md; proposed-schema.json. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
