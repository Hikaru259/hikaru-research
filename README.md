# Hikaru Research

English · [Tiếng Việt](README.vi.md)

An evidence-based research skill for AI agents. It provides one entry point, five on-demand references, and three templates for tracing conclusions back to evidence. The skill instructions are in English. The report follows the language you request, or the language of your question by default. Search languages are chosen for source coverage.

## Install and use

Copy the entire [skills/hikaru-research](skills/hikaru-research) directory into your agent's skill directory and refresh its skill list. If your agent supports the Skills CLI:

```sh
npx skills add Hikaru259/hikaru-research --skill hikaru-research
```

Use the examples below on hosts that support slash commands. Otherwise, ask the agent to use `hikaru-research` by name. The flags guide research depth; they are not shell options.

```text
/hikaru-research --quick Do these revenue reports use the same denominator?
/hikaru-research --deep Compare flashcard users' experiences with retention experiments. Search in English and Vietnamese.
/hikaru-research --rigorous Assess the four-day workweek. Separate hours worked, productivity, and employee turnover. Produce a report and two CSVs.
```

| Mode | Use when | Output |
|---|---|---|
| quick | The question is narrow | Short answer, sources, and limitations |
| deep (default) | Multiple perspectives need checking | Evidence table with claims, sources, and disagreements |
| rigorous | The conclusion needs an audit trail | Adds search criteria, a log, source checks, and review status |

## Read the evidence

One survey reported by three outlets is still one data group. S identifies a source document, G a data group, and C a claim. Separate multiple IDs in a CSV cell with `;`. Distinguish source text you actually read from material supplied in the request. See the [skill instructions](skills/hikaru-research/SKILL.md) and the [report template](skills/hikaru-research/assets/report.md).

No extra skills or dedicated API are required. Live research requires access to source tools. The workflow does not rerun experiments, replace expert judgment, or guarantee comprehensive coverage. Do not send private material to external services. Run `python tests/check.py` (Python 3.9+, offline) for package checks. See the [behavior scenarios](tests/scenarios.md) for manual checks.

## Credits

The instructions were written for this project and do not bundle third-party code or skills. Methods draw on [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills) (literature reviews, critical assessment, market reports), [Tavily](https://github.com/tavily-ai/skills) (question decomposition and search), [Anthropic](https://github.com/anthropics/knowledge-work-plugins) (synthesis and deduplication), [Last30Days](https://github.com/mvanhorn/last30days-skill) (community research), and [ECC](https://github.com/affaan-m/ECC) (counterevidence and decision-making).
