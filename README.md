# Cohere Labs Community: SemEval-2027 Agentic AI Tasks

A Cohere Labs community project for two SemEval-2027 shared tasks on AI agents. This repo holds the task introductions, starter code and warm-up exercises.

| Task | In one line | Start here |
|---|---|---|
| **Task 10: AgentRisk** | Judge how risky an agent's next action is, what it could harm, why, and what to do under a policy | [tasks/agentrisk](tasks/agentrisk/README.md) |
| **Task 11: VAKRA-Advanced** | Build a tool-calling agent that answers questions over 8,000+ APIs and documents while obeying tool-use policies | [tasks/vakra](tasks/vakra/README.md) |

## Which task suits you?

| If you like... | Pick |
|---|---|
| Classification, LLM-as-judge, safety, calibration, small data (711 labelled items) | AgentRisk |
| Agents, tool use, retrieval, systems work, Docker | VAKRA |
| Light compute (a laptop) | Either. VAKRA's full environment needs ~35 GB disk and Docker. |

You join **one main task**. See [Rules in short](#rules-in-short) and [CONTRIBUTING.md](CONTRIBUTING.md).

## How to join

1. **Sign up:** [open the sign-up form](https://github.com/dpaul0501/cohere-labs-semeval-2027/issues/new?template=1-signup.yml) (one minute; needs a GitHub account).
2. **Do the warm-up** for your task by **1 Dec 2026, 23:59 AoE**: [AgentRisk](tasks/agentrisk/WARMUP.md) · [VAKRA](tasks/vakra/WARMUP.md).
3. **Submit** your one-page report ([template](templates/warmup_report.md)) and tell us with the [warm-up form](https://github.com/dpaul0501/cohere-labs-semeval-2027/issues/new?template=2-warmup.yml). Keep the report behind a leads-only link.
4. **Early December:** leads form squads, share the private research repo and start the research.

## Timeline

| When | What |
|---|---|
| 24 Nov 2026 | Sign-up form and warm-ups out |
| 1 Dec 2026 | Warm-up due |
| Early Dec 2026 | Squads formed; research starts in the private repo |
| Dec 2026 | Explore: each squad builds one complete approach |
| Early Jan 2027 | Exploit: combine the best parts; freeze the system |
| 10–31 Jan 2027 | AgentRisk evaluation (VAKRA: January, dates to be announced) |
| After evaluation | System papers (deadline on the SemEval site) |

Official dates come from the task pages. If they disagree with this table, theirs win.

## Official sources

| | AgentRisk | VAKRA |
|---|---|---|
| Task page | https://agentrisk-semeval.lovable.app/ | https://sites.google.com/view/vakrasemeval2027 |
| Data | https://huggingface.co/datasets/AgentRisk/agentrisk-data-2027 | https://huggingface.co/datasets/ibm-research/VAKRA |
| Code | not released yet | https://github.com/IBM/vakra |
| Viewer / leaderboard | https://huggingface.co/spaces/AgentRisk/AgentRisk-Viewer | https://ibm-research-vakra.hf.space |
| Paper | – | https://arxiv.org/abs/2608.12282 |

SemEval 2027: https://semeval.github.io/SemEval2027/

## Setup

```bash
git clone https://github.com/dpaul0501/cohere-labs-semeval-2027.git && cd cohere-labs-semeval-2027
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Data downloads to `data/` and outputs go to `outputs/`. Both are git-ignored. Never commit data.

## Repo layout

```
tasks/agentrisk/   README (task intro), WARMUP, scripts/
tasks/vakra/       README (task intro), WARMUP, scripts/
templates/         warm-up report, experiment log
admin/             Google Form questions for leads
```

## Rules in short

- Keep unpublished results and code inside Cohere Labs spaces until the task results are public.
- Credit follows what you did, recorded in the experiment log (CRediT roles). See [CONTRIBUTING.md](CONTRIBUTING.md).
- If you are on another team for the same task, say so in the sign-up form and message a lead.

## Licences

The code in this repo is ours. The data is not. VAKRA is CC BY-NC-SA 4.0 (non-commercial, share-alike). The AgentRisk data card states no licence; ask the organizers before redistributing.
