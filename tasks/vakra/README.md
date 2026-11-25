# Task 11: VAKRA-Advanced

**Build an agent that answers business questions by calling the right tools, in the right order, with the right arguments, while obeying a tool-use policy.**

The agent gets a question (sometimes a multi-turn dialogue). It can call over 8,000 local APIs that sit on real SQLite databases across 62 domains, plus document retrievers. It must return an answer that the tool outputs support.

## Official resources

| What | Link |
|---|---|
| SemEval task site | https://sites.google.com/view/vakrasemeval2027 |
| Code: environment, runner, evaluator | https://github.com/IBM/vakra (we read commit `00dc68f`, 22 Sep 2026) |
| Data: public train split + databases | https://huggingface.co/datasets/ibm-research/VAKRA |
| Data: gated test split (request access) | https://huggingface.co/datasets/ibm-research/VAKRA-GatedTest |
| Paper | https://arxiv.org/abs/2608.12282 |
| Leaderboard | https://ibm-research-vakra.hf.space |
| Blog: how scoring works | https://huggingface.co/blog/ibm-research/vakra-benchmark-analysis |

The IBM repo is the source of truth for setup and scoring. Everything in this folder is a light layer on top of it.

**Licence:** the VAKRA code and data are CC BY-NC-SA 4.0. Non-commercial use only. Anything we release that is derived from their data must use the same licence.

## The four capabilities

| # | Name | What the agent must do | Train | Test | Gold tool calls (train, last turn) |
|---|---|---|---|---|---|
| 1 | API chaining | Chain generic data tools (`initialize_active_data` → `filter_data` → `aggregate_data` ...) | 1,324 | 2,077 | mean 4.05, max 12 |
| 2 | Tool selection | Pick the one right endpoint out of many near-duplicates | 1,860 | 1,597 | exactly 1 |
| 3 | Multi-hop | Feed the output of one API into the next (1–3 hops) | 346 | 869 | mean 2.05, max 3 |
| 4 | Multi-source + policy | Multi-turn dialogue; mix APIs and document retrieval; obey a tool-use policy | 898 | 644 | mean 0.90, max 3 |

Train and test cover different domains (for example 33 vs 54 domains in capability 1). Expect domains at test time that you never saw.

## How a dialogue looks

Input (capability 4, from `sample_data/` in the IBM repo):

```json
{
  "uuid": "8a751d8b-...",
  "domain": "olympics",
  "dialogue": {"turns": [
    {"turn_id": 0, "query": "Which Summer Olympics did the competitor who has won the most medals win four gold and two silver medals?"},
    {"turn_id": 1, "query": "What is the ratio of male to female athletes in these?"}
  ]},
  "additional_instructions": "Only use retrivers for Retail, Sales & Commerce, ..."
}
```

Your output is the same dialogue with, per turn, an `answer` and the `sequence.tool_call` list you made. See "Output Format" in the [IBM README](https://github.com/IBM/vakra#output-format-and-directory-structure). Check files with `python validate_output.py --all` in their repo.

## How scoring works

From [`evaluator/scorer.py`](https://github.com/IBM/vakra/blob/main/evaluator/scorer.py). Each scored turn gets 0 or 1:

1. **Policy check** (capability 4 only). If you broke the policy, you get 0. The policy judge file is not public; you ask IBM for it through a GitHub issue.
2. **Exact match.** The evaluator re-runs your tool calls. If the gold tool responses appear among yours, you pass to step 4.
3. **Correctness.** Otherwise an LLM judge (`gpt-oss-120b`) compares your answer with the gold answer. Wrong means 0.
4. **Groundedness.** An LLM judge checks that your answer is supported by your tool outputs. Unsupported means 0, even if correct.

Points that change how you build:

- **Only the last turn is scored.** Earlier turns are context.
- **Refusals.** If the gold answer is "I can not answer." and you make **no tool calls**, you get full credit. If you call tools, the shortcut does not apply.
- **Right answer, no evidence = 0.** Answering from the model's own knowledge fails groundedness.
- The judge sees at most the last 20 tool responses of a turn.

## Facts that matter

From `scripts/explore.py` on the train split.

| Fact | Number | Why it matters |
|---|---|---|
| Capability 4 has many refusals | 132 of 892 dialogues (15%) have gold "I can not answer." | The policy gate decides these items outright. |
| Refusals come only from "retrievers only" policies | All 64 items with a global "use document retrievers only" policy are refusals. Topic-conditional retriever-only policies split: 68 refuse, 72 API, 7 retriever. | The hard part is deciding whether the question falls under the policy's topic. |
| Most policy items are "no retrievers" | 43 global + 145 topic-conditional | These are allowed answers, but the agent must avoid retrievers. |
| Paper results | Best model: 70.4% on single-hop endpoint tasks, 50–51% on compositional APIs, as low as 2.4% on unanswerable queries | Policy handling and multi-hop are where the points are. |
| Where agents fail (paper) | Entity disambiguation and cross-source grounding, not tool-call syntax | Spend effort on argument values and entity matching. |
| Capability 2 tools are one-off | 1,858 distinct gold tools for 1,860 questions | You can't memorise tools; you must retrieve them. |
| Gold can be wrong | One capability-3 item asks about "Cairo Microsoft Innovation Lab" while the gold call uses "University of Tokyo" (`authors`, uuid `840942187214-79018c165928`) | Spot-check gold before you trust a score. We have not measured how common this is. |
| Train has a gap | `world_development_indicators` has capability-4 inputs but no gold output in train (892 gold vs 898 inputs) | Scripts must handle missing gold. |

## Setup: two paths

**Light path (no Docker, a laptop is fine).** Task JSON only. Enough for the warm-up.

```bash
python tasks/vakra/scripts/download_train.py --capability 3 4   # about 1 GB
python tasks/vakra/scripts/explore.py --capability 3 4
python tasks/vakra/scripts/policy_gate.py
```

Gold files for capabilities 1 and 2 are large (562 MB and 2.9 GB) because they include full tool responses.

**Full path (needed to run an agent).** Follow [IBM's setup.md](https://github.com/IBM/vakra/blob/main/setup.md). Short version:

```bash
git clone https://github.com/IBM/vakra.git && cd vakra
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[init]" && pip install -r requirements_benchmark.txt
make download            # ~35 GB; HF_TOKEN gives the gated test split if you have access
make build && docker compose up -d
python benchmark_runner.py --capability_id 1 --domain card_games \
  --max-samples-per-domain 5 --provider ollama --model llama3.1:8b
```

You need Python 3.11+, Docker with at least 8 GB memory (capability 4 runs out of memory at the 2 GB default) and about 35 GB of disk. An API key is optional; Ollama works.

To plug in your own agent, subclass `AgentInterface` in [`agents/agent_interface.py`](https://github.com/IBM/vakra/blob/main/agents/agent_interface.py), or fill the `TODO` block in [`examples/quick_start_benchmark/run_benchmark.py`](https://github.com/IBM/vakra/blob/main/examples/quick_start_benchmark/run_benchmark.py). The baseline is a LangGraph ReAct agent with optional embedding-based tool shortlisting ([`agents/components/tool_shortlister.py`](https://github.com/IBM/vakra/blob/main/agents/components/tool_shortlister.py)).

## Our scripts

| Script | Does |
|---|---|
| `scripts/download_train.py` | Pulls train task JSON for chosen capabilities (standard library only) |
| `scripts/common.py` | Loaders, policy-type parser, gold answer source |
| `scripts/explore.py` | Prints the facts table |
| `scripts/policy_gate.py` | Offline refuse/answer proxy for capability 4, with a rule baseline (refusal F1 0.653) |

`policy_gate.py` is our proxy, not the official metric. It tells you if your gate is right, not whether the full agent scores.

## Key dates

Evaluation is in January 2027; exact dates are still to be announced on the [task site](https://sites.google.com/view/vakrasemeval2027).

## Next step

Do the [warm-up](WARMUP.md).
