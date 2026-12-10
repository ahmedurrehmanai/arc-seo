---
name: seo-measurement
description: "Measurement, experiments and SEO agency delivery. Use for GSC clicks impressions CTR, Average position, GA4 users sessions events, Key events and conversions, Organic attribution."
---
# Measurement, experiments and SEO agency delivery
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Collect date-aligned baselines and authorized reports; run GSC and applicable CLI checks; segment by device, locale, query and page; build test hypothesis, owner, acceptance criteria and rollback.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-analytics seo-report seo-migration seo-conversion seo-recovery. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output baseline.csv; experiment-plan.md; executive-report.md; client-scope.md. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
