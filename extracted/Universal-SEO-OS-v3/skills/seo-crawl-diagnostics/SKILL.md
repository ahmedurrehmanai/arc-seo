---
name: seo-crawl-diagnostics
description: "Deep crawling and index diagnostics. Use for Googlebot, Crawl budget, Crawl depth, Orphan pages, Robots.txt."
---
# Deep crawling and index diagnostics
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Run bounded crawl and diagnostics command. Compare internal links, sitemap inventory, HTTP statuses, canonical targets, and headers; validate index status with authorized inspection. Separate uncrawled URLs from missing URLs.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-technical seo-indexing seo-architecture seo-log-analysis. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output crawl.json; diagnostics.json; index-evidence.csv; fix-plan.md. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
