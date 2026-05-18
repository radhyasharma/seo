# SEO & GEO Skills Library

This workspace has the SEO & GEO Claude Skills library installed (v9.9.9) from [aaron-he-zhu/seo-geo-claude-skills](https://github.com/aaron-he-zhu/seo-geo-claude-skills).

## Skills Reference

Skills are located in `.kiro/skills/` organized by phase:

| Phase | Skills | Path |
|-------|--------|------|
| **Research** | keyword-research, competitor-analysis, serp-analysis, content-gap-analysis | `.kiro/skills/research/` |
| **Build** | seo-content-writer, geo-content-optimizer, meta-tags-optimizer, schema-markup-generator | `.kiro/skills/build/` |
| **Optimize** | on-page-seo-auditor, technical-seo-checker, internal-linking-optimizer, content-refresher | `.kiro/skills/optimize/` |
| **Monitor** | rank-tracker, backlink-analyzer, performance-reporter, alert-manager | `.kiro/skills/monitor/` |
| **Cross-cutting** | content-quality-auditor, domain-authority-auditor, entity-optimizer, memory-management | `.kiro/skills/cross-cutting/` |

## Commands Reference

Commands are in `.kiro/skills/commands/`. Key commands:

- `auto` — Infer SEO/GEO intent and route to the smallest useful workflow
- `discover` — Keyword demand, SERP intent, topic clusters
- `compete` — Competitor SEO/GEO, gaps, backlinks
- `map` — Site/topic/entity map and internal-link architecture
- `brief` — Executable content brief
- `write` — One SEO/GEO content asset
- `series` — Plan, write, continue, or hand off a series
- `refresh` — Update stale or declining content
- `audit` — On-page SEO + CORE-EEAT audit
- `visibility` — AI answer visibility and GEO citation readiness
- `tech` — Technical SEO health check
- `authority` — CITE, trust, backlinks, entity authority
- `watch` — Rankings, alerts, AI citation checks, GEO drift
- `report` — Performance report

## Quality Frameworks

- **CORE-EEAT**: 80-item content quality framework (8 dimensions). Reference: #[[file:.kiro/skills/references/core-eeat-benchmark.md]]
- **CITE**: 40-item domain authority framework (4 dimensions). Reference: #[[file:.kiro/skills/references/cite-domain-rating.md]]

## Skill Contract

All skills follow a shared contract defined in: #[[file:.kiro/skills/references/skill-contract.md]]

## Usage

To use a skill, describe what you need in SEO/GEO terms. The appropriate skill will be activated based on your intent. For example:
- "Find keywords for [topic]" → keyword-research skill
- "Audit this page for SEO" → on-page-seo-auditor skill
- "Write content for [keyword]" → seo-content-writer skill
- "Check technical SEO issues" → technical-seo-checker skill
