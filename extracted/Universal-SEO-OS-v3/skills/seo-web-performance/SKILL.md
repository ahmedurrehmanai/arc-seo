---
name: seo-web-performance
description: "Developer SEO and performance diagnostics. Use for LCP, INP, CLS, FID, TTFB."
---
# Developer SEO and performance diagnostics
Inputs: $ARGUMENTS (URL, project, locale, query exports, corpus or goals).

## Execute
1. Establish project scope, access, locale and date. Read sibling seo-core/references/operating-standard.md and sources.md.
2. Compare raw HTML with rendered DOM using available browser; run PSI and collect field vs lab metrics; inspect network waterfall and keyboard behavior; prepare stack-specific tests and retest approved changes.
3. Read checks.md in this skill. Mark each term/check as passed, failed, not measured, not applicable or manual review with evidence and next action. Never imply every term is a ranking factor.
4. Consult sibling skills: seo-performance seo-javascript seo-accessibility. Use the Skill tool or read their instructions directly; save real evidence, not only recommendations. For supported operations run `python <skills-root>/seo-core/scripts/advanced.py --help` and the relevant command; use seo.py for existing tools.
5. Output render-diff.md; performance.json; acceptance-tests.md. Save dated files in seo-output/project/date; do not overwrite previous runs. Include evidence, limitations, priority, owner and acceptance criteria. No website changes, publishing, account changes or outreach without permission.
