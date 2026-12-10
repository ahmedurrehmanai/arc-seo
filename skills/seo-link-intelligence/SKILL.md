---
name: seo-link-intelligence
description: "Backlinks and digital PR intelligence. Use for Backlink, Referring domain, Link equity, Internal linking, Nofollow sponsored ugc."
---
# Backlinks and digital PR intelligence
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Import comparable link exports and run backlinks command; verify important source pages and relationships manually; assess context and relevance; propose legitimate recovery and PR, no automated outreach.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-offpage seo-architecture. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output backlinks.json; link-gap.csv; outreach-drafts.md. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
