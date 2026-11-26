# VAKRA warm-up

**Time:** about 4–6 hours on the light path, more if you set up Docker. **Due:** 1 Dec 2026, 23:59 AoE. **Cost:** free. You don't need a paid API.

The warm-up shows that you can run the code, read the data closely and report honestly. It is not a contest.

Read the [task introduction](README.md) first, especially "How scoring works".

## Part 1: Set up (required)

1. Light path: run the three commands under [Setup](README.md#setup-two-paths).
2. Check that `policy_gate.py` prints `refuse_f1: 0.653` for the rule baseline.
3. **Optional but strongly encouraged:** the full path. Get the containers up and run `benchmark_runner.py` on 5 samples of one domain. Say in your report whether it worked, how long it took, and what broke. Squads that build agents need people who have done this.

## Part 2: Read the data (required)

1. **Policies.** Read 10 capability-4 dialogues that have a policy (`additional_instructions` not empty). For 5 of the refusals, explain in one line why the agent must refuse.
2. **Topic cases.** Read 5 "If a user's query pertains to ..." dialogues where the gold answer is **not** a refusal. Why doesn't the policy block them?
3. **Gold check.** Check 5 capability-3 gold tool chains by hand: does each call's argument follow from the question or the previous response? Report any that look wrong. We found one (see the facts table in the README).

## Part 3: One experiment (required, pick one)

| Option | What to do | Needs | Report |
|---|---|---|---|
| A. Policy gate | Beat the rule baseline on `policy_gate.py`. Focus on the 147 "topic: retriever only" items. Rules, an embedding classifier or a small open LLM all count. If you train anything, split by **domain**, since test domains differ. | light path | Refusal F1 overall and on the topic slice, plus 5 errors |
| B. Error analysis | Run the baseline agent with an open model on one domain of capability 2 or 3 (≥ 20 questions). Sort 10 failures into: wrong tool, wrong argument value, wrong entity, hallucinated answer, other. | full path | Score, the table of failure types, 2 worked examples |
| C. Tool retrieval | For capability 2, measure how often the gold tool is in the shortlister's top-k (k = 5, 20, 128). Try one better retriever. | full path | Recall@k table for both retrievers |

For A, write predictions as `{"uuid": "...", "refuse": true}` per line and run `python tasks/vakra/scripts/policy_gate.py --predictions your_file.jsonl`.

## Part 4: Report (required)

Fill in [`templates/warmup_report.md`](../../templates/warmup_report.md). One page. Then open the [warm-up form](https://github.com/dpaul0501/cohere-labs-semeval-2027/issues/new?template=2-warmup.yml) with private links to your report and code.

## Rules

- Work on your own. You can ask setup questions in the channel. Don't share solutions.
- Don't post results or code publicly before the task's results are out. Share code as a private link (secret gist or Drive zip) in the warm-up form.
- Don't open public issues or leaderboard submissions on IBM's repo for this project without a lead's OK. Setup bug reports are fine.
- Say which AI tools you used and for what.

## What leads look for

| We check | Good sign |
|---|---|
| It runs | Your baseline number matches ours; bonus if the Docker path works |
| You read the data | Your policy and gold-check notes are specific |
| Honest numbers | Failures shown, proxy vs official metric kept apart |
| One insight | Something that changes how we should build the agent |
