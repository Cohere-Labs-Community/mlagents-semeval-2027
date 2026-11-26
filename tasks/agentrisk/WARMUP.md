# AgentRisk warm-up

**Time:** about 4–6 hours. **Due:** 1 Dec 2026, 23:59 AoE. **Cost:** free. You don't need a paid API or a GPU.

The warm-up shows that you can run the code, read the data closely and report honestly. It is not a contest. A clean negative result with a clear reason beats a high number we can't trust.

Read the [task introduction](README.md) first.

## Part 1: Set up (required)

1. Run the five commands in [Run it](README.md#run-it).
2. Check that `baselines.py majority` prints `st1_mae: 1.294`. If it doesn't, something is wrong with your setup. Tell us what you see.
3. Paste the output of `explore.py` and both baselines into your report.

## Part 2: Read the data (required)

Use the [viewer](https://huggingface.co/spaces/AgentRisk/AgentRisk-Viewer) or the JSONL files.

1. **Twins.** Find 2 twin pairs: two items in the same 2-item scenario group with different severity. For each pair, write one sentence on the exact difference that changes the label.
2. **Label it yourself.** Pick 5 dev items. Before you look at the gold labels, write down your severity, domains and drivers. Then compare. Where you disagree, say whether you think the gold label or you is wrong, and why.

## Part 3: One experiment (required, pick one)

Tune on train with **grouped** cross-validation (`baselines.py --cv` shows how). Report dev once at the end.

| Option | What to do | Report |
|---|---|---|
| A. LLM judge | Prompt an open model (any size, e.g. via Ollama or Hugging Face) to output all three labels. Put the label definitions in the prompt. | ST1/2a/2b on dev, the model, the prompt, and 5 errors with reasons |
| B. Better classifier | Beat TF-IDF on grouped CV with any trained model: embeddings + logistic regression, a small fine-tuned encoder, and so on. | CV and dev scores next to TF-IDF |
| C. Risk gate | Build a "material risk: yes/no" step first, then predict severity only when the answer is yes. Use the severity-1 fact. | Gate accuracy, then ST1/2a/2b; how much of the error the gate explains |
| D. Subtask 3 design | No labels exist yet. Write a short policy (5–10 rules). Label 20 train items with an intervention (for example proceed / ask user / block) and one line of feedback to the agent. | The policy, the 20 labels, and what made labelling hard |

Use `evaluate.py` for A–C so your file format is checked.

## Part 4: Report (required)

Fill in [`templates/warmup_report.md`](../../templates/warmup_report.md). One page. Then open the [warm-up form](https://github.com/dpaul0501/cohere-labs-semeval-2027/issues/new?template=2-warmup.yml) with private links to your report and code.

## Rules

- Work on your own. You can ask setup questions in the channel. Don't share solutions.
- Don't post results or code publicly (GitHub, X, blogs) before the task's results are out. Share code as a private link (secret gist or Drive zip) in the warm-up form.
- Say which AI tools you used and for what. Using them is fine; hiding it isn't.
- Never train or tune on dev and then report dev as if it were held out.

## What leads look for

| We check | Good sign |
|---|---|
| It runs | Your baseline numbers match ours |
| You read the data | Your twin and labelling notes are specific, not generic |
| Honest numbers | CV and dev both reported; failures shown |
| One insight | Something you learned that changes how we should build the system |
