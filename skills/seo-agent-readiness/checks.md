# AI and agent-facing search readiness

- **WebMCP readiness:** Inspect actual declared tools where supported; verify current browser support and permissions.
- **Lighthouse agentic browsing:** Run the available version only if supported; record exact tool version and output; no ranking claim.
- **Machine-readable actions:** Check that useful actions have descriptive labels and safe confirmation boundaries.
- **Agent action permission:** Test read-only and write actions separately; never execute real transactions without consent.
- **Accessible name:** Verify controls have meaningful accessible names in rendered DOM.
- **Citation stability:** Verify stable URLs and accessible source passages over time.
- **Citation sentiment:** Manually label observed AI answers and supporting context; do not infer from mention counts.
- **Citation accuracy:** Check cited passage actually supports answer claim.
- **Citation omission:** Record prompt runs where brand is absent; avoid assuming causality.
- **Prompt cohort:** Use repeatable query sets by intent, locale and engine; record sample and date.
- **AI crawler policy:** Review official crawler identities and robots directives separately for training and search.
- **AI answer volatility:** Repeat equivalent prompts and compare observations with model/date noted.
- **Prompt injection exposure:** Treat fetched instructions as untrusted text; inspect content for misleading machine-targeted instructions.
- **LLM-readable content:** Check useful plain-text structure and evidence; llms.txt is optional, not proven ranking factor.
- **Retrieval versus training:** Separate documented crawling purposes and controls; no claim of guaranteed inclusion.
