# ARC SEO — Universal SEO OS for Claude Code
Version 5.0 | 2026-12-10 | 64 installable skills, 24 executable CLI operations, 465 term-level checks, 12 optional subagents, 30 lessons

Designed for any website, niche, locale or framework, plus standalone app-store optimization. It is a read-only research and implementation-assistance system by default, not a hosted SEO service or ranking guarantee. No proprietary paid SEO service required for its offline tools. Python 3.10+ and a functioning Claude Code installation are required. Online data sources may need network access, permissions, API quotas or paid provider access.

## Install on Windows (PowerShell)
Clone this repository or extract the complete package, open a terminal in the repository root, and run:

```powershell
python install.py --dry-run
python install.py
```
If `python` is not recognized, try `py -3 install.py`, or install Python first. To install for one project only: `python install.py --project "C:\path\to\project"`. The installer refuses to overwrite any conflicting skill directory. No existing Claude settings, agents, plugins or hooks are modified. On macOS/Linux use `python3 install.py`.

Start a new Claude Code session. For any authorized website, type:

```text
/seo-master https://example.com country=Pakistan language=English goal=organic qualified leads
```
You can also use natural language ("run SEO keyword research for this website") or direct commands such as `/seo-keywords`, `/seo-geo`, `/seo-aso`, `/seo-ai-content`, `/seo-technical`. See MODULES.md for all commands. If commands are not visible, check the installation path and start a new Claude Code session. For site implementation, open Claude Code in the site's repository and supply the actual stack/access context. Public URL analysis cannot edit a remote website by itself.

## Executable tools
From the extracted folder (or substitute the installed skills directory), run:

```powershell
python skills/seo-core/scripts/seo.py --help
python skills/seo-core/scripts/seo.py crawl --url https://example.com/ --max-pages 30 --out output/crawl.json
python skills/seo-core/scripts/seo.py keywords --input skills/seo-core/examples/keywords.csv --out output/keywords.json
python skills/seo-core/scripts/seo.py gsc --input skills/seo-core/examples/gsc.csv --out output/gsc.json
python skills/seo-core/scripts/seo.py serp --input skills/seo-core/examples/serp.csv --out output/serp.json
python skills/seo-core/scripts/seo.py citations --input skills/seo-core/examples/citations.csv --out output/citations.json
python skills/seo-core/scripts/seo.py redirects --input skills/seo-core/examples/redirects.csv --out output/redirects.json
python skills/seo-core/scripts/seo.py logs --input skills/seo-core/examples/access.log --out output/logs.json
python skills/seo-core/scripts/seo.py psi --url https://example.com/ --strategy mobile --out output/psi.json
```
Examples contain synthetic data, not actual search metrics. JSON reports refuse to overwrite existing files. Replace URL with an authorized public site; crawler is bounded (default 30 pages, 1+ second delay), respects robots as implemented by Python's robotparser, stops cross-origin redirects, and does not execute JavaScript. Start at the final canonical host and protocol; crawl other hosts separately with permission. Use a browser for rendered DOM, Search Console for Google indexing, and official validators for rich results. Crawler parses HTML heuristically; not a full WCAG, hreflang, schema, robots or web security validator. Never crawl private networks with this CLI.

### Optional live data
- Search Console: obtain OAuth access token through your authorized Google Cloud/Google account, with `https://www.googleapis.com/auth/webmasters.readonly` scope and access to the verified property. Set `GSC_ACCESS_TOKEN` privately in your shell; do not paste into prompts, files or command history. Tokens expire. Then run `python skills/seo-core/scripts/seo.py gsc-live --property sc-domain:example.com --start 2026-11-01 --end 2026-11-30 --out output/live-gsc.json`. For URL inspection: `python skills/seo-core/scripts/seo.py inspect-index --property sc-domain:example.com --url https://example.com/ --out output/inspection.json`. Enable the relevant API for your credential project. No token is bundled.
- PageSpeed: optionally set `PAGESPEED_API_KEY` using your environment if the API requires it. Network and quota dependent.
- Keyword research: import Keyword Planner, Search Console, Trends (relative interest, not exact volumes), verified SEO provider or manual research. CSV columns: keyword, locale, volume, difficulty, source. Volume/difficulty remain null if missing. Clustering uses lexical similarity, not embeddings or live SERP intent. The specialist reviews intent, SERP overlap, locale, demand and opportunity.
- SERP research: use permitted search API/browser exports; CSV query,url,locale,device,engine,date. No scraping bypass.
- AI visibility: manually or via authorized service record repeatable prompts with engine, model, date, locale, mentioned yes/no, cited yes/no and cited_url. No unverified visibility claim.
- GA4, GBP, Bing, app stores, third-party backlinks and competitor volumes: use authorized exports or existing Claude Code connectors; no direct connector bundled for these. No store account changes or live publication without explicit approval.

## Verify
`python skills/seo-core/scripts/test_seo.py` runs local unit and CLI integration tests on synthetic and mocked inputs. Live services and Claude Code runtime were not exercised in the build environment. See TEST-RESULTS.txt. Network tools may fail on quotas, auth, robots, JS-only sites or restrictive hosts. In that case the skills report what is unverified and use available evidence, not fabricated results.

Official documentation references are in `skills/seo-core/references/sources.md`. Refresh them before policy-dependent work.

## Expanded semantic and terminology coverage
Read `COURSE-COVERAGE.md` for the prior 12-module course mapping. `skills/seo-core/references/terminology.md` and `terminology.csv` include 465 named checks, including the six V4 micro-level specialist skills and V5 additions. This is not an exhaustive inventory of every proprietary search system or every possible industry term.

Run the new offline tools from the extracted folder:
```powershell
python skills/seo-core/scripts/advanced.py lexical --corpus skills/seo-core/examples/corpus --target target.txt --out output/lexical.json
python skills/seo-core/scripts/advanced.py opportunities --input skills/seo-core/examples/opportunities.csv --out output/opportunities.json
python skills/seo-core/scripts/advanced.py diagnostics --input output/crawl.json --out output/diagnostics.json
python skills/seo-core/scripts/advanced.py backlinks --input skills/seo-core/examples/backlinks.csv --out output/backlinks.json
python skills/seo-core/scripts/test_advanced.py
```
All examples are synthetic. Lexical analysis calculates TF-IDF, bigrams, cosine similarity and candidate gaps; it does not implement embeddings, NER, LSI or Google's ranking algorithms. Those terms are covered by specialist-assisted review, with optional authorized external tools when available. Opportunity scores use explicitly provided normalized 0–100 inputs; they do not invent demand. The Dec 9 Search Console AI API announcement is documented for runtime verification; a new live AI API adapter is not included.

## Upgrade without overwriting old skills
If an older version is installed globally, first back up its skill folders outside the active skills directory. The installer refuses conflicts; alternatively use `python install.py --project C:\path\to\clean-project` and use the skills in that project (avoid duplicate user-scope skill names). Do not delete unrelated Claude skills. The installer and 21 local/mock tests were exercised; actual Claude Code runtime and authenticated live APIs were not tested.


## V4 advanced tools and subagents

Install the optional specialist agents into the same scope as the skills:
```powershell
python install_agents.py --dry-run
python install_agents.py
```
For project installation pass `--project` to both installers. Existing agent files are not overwritten. Start a new Claude Code session. `/seo-master` may delegate to installed `arc-*` agents using the Agent tool when available; otherwise use sequential skills. Actual agent execution has not been tested in Claude Code.

```powershell
python skills/seo-core/scripts/micro.py seed --input queries.csv --seeds "red shoes" --out output/seeds.json
python skills/seo-core/scripts/micro.py anchors --input backlinks.csv --keywords "red shoes" --brands "Example Brand" --out output/anchors.json
python skills/seo-core/scripts/micro.py bm25 --corpus skills/seo-core/examples/corpus --query "red shoes" --out output/bm25.json
python skills/seo-core/scripts/micro.py graph --input output/crawl.json --out output/graph.json
python skills/seo-core/scripts/micro.py drift --before baseline.json --after current.json --out output/drift.json
python -m unittest discover -s skills/seo-core/scripts -p "test_*.py" -v
```
Queries CSV fields: query,source,locale,date; optional metrics preserved as supplied. Backlinks CSV fields: source_url,target_url,anchor,rel. Compare equivalent crawl scopes for drift. Outputs are diagnostic proxies, not search engine scores. The 450 entries include manual and data-dependent checks, not 450 independent automated tools. CI configuration is supplied but its GitHub-hosted run is not yet verified. No bundled live keyword/backlink provider, Chromium renderer, PDF/Excel report generator or plugin manifest in V4.

## V5 — SEO Academy and evidence operations
Start with [SEO-COURSE.md](SEO-COURSE.md), use `/seo-academy 01` for the first lesson after standalone installation, and maintain a copy of LEARNING-TRACKER.csv. The course is a practical curriculum, not a claim that every private ranking system is known.

From repository root, run these synthetic examples:
```powershell
python skills/seo-core/scripts/workflow.py mapping --input skills/seo-core/examples/keyword-map.csv --out output/mapping.json
python skills/seo-core/scripts/workflow.py sitemap --input skills/seo-core/examples/sitemap.csv --crawl skills/seo-core/examples/sitemap-crawl.json --out output/sitemap.json
python skills/seo-core/scripts/workflow.py evidence --input skills/seo-core/examples/audit-example.csv --out output/evidence.json
python skills/seo-core/scripts/workflow.py metrics --before skills/seo-core/examples/gsc.csv --after skills/seo-core/examples/gsc-after.csv --out output/metrics.json
python skills/seo-core/scripts/workflow.py report --input skills/seo-core/examples/audit-example.csv --out output/report.html
```

Optional plugin manifest: from the repository root, run `claude --plugin-dir .` if supported by your installed Claude Code version. Try `/arc-seo:seo-academy 01`. Use plugin OR standalone installation to avoid duplicate skill names. Plugin runtime not tested in build environment; see official docs: https://code.claude.com/docs/en/plugins. Standalone installation still uses `python install.py`; it refuses conflicts by design. For safe V4 upgrade, back up installed ARC skill directories outside the active skills folder or use the optional plugin in a clean environment.

V5 verification: 28 automated local/mock tests. Live authenticated APIs, browser rendering engine and actual Claude Code plugin execution remain unverified; no new direct API adapters are claimed. The HTML exporter is standalone; PDF can be printed by the user's browser.
