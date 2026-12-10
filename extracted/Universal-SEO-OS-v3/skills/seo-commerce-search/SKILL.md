---
name: seo-commerce-search
description: "Commerce and scalable SEO. Use for Product variants, Category pages, Product feed, Merchant Center, GTIN MPN SKU."
---
# Commerce and scalable SEO
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Detect actual catalog and platform; map product and category intent; reconcile inventory, feed and rendered product facts; test variant URLs and facets; reject thin template expansion.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-commerce seo-programmatic. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output catalog-audit.csv; template-tests.md; feed-diff.csv. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
