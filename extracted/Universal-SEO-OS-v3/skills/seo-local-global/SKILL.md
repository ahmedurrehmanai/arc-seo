---
name: seo-local-global
description: "Local, multilingual and international search. Use for NAP, Google Business Profile, Local citations, Proximity relevance prominence, Service area business."
---
# Local, multilingual and international search
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Collect real business/location and language evidence. Compare localized SERPs and page content; test hreflang and local listing consistency; distinguish actual properties and service areas.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-local seo-international. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output locale-map.csv; location-audit.csv; hreflang-audit.csv. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
