# Contributing

## During the warm-up

Work alone and submit through the [warm-up form](https://github.com/dpaul0501/cohere-labs-semeval-2027/issues/new?template=2-warmup.yml). Don't open pull requests here with warm-up solutions.

Fixes to the starter code are welcome: a bug in a script, a wrong number in a README, a broken link. Open an issue or a small PR and say how you checked it.

## During the research phase (private repo)

**Branches and PRs**
- One branch per experiment: `<handle>/<short-name>`.
- Merge to `main` by PR, with one review from your squad.
- Every PR that changes a number adds or updates an experiment log entry ([template](templates/experiment_log.md)).

**Numbers**
- Name the split on every number: grouped CV, dev, proxy or official.
- Log failed runs. A dropped idea with a reason saves the next person a week.
- Keep config files and seeds next to results so anyone can rerun them.

**Credit**
- Authorship and order follow the experiment logs and PR history, using CRediT roles.
- Leads publish the authorship rules before squads start. Disputes go to the task leads first, then the Cohere Labs community team.
- Talk to a lead before you take over someone else's work.

**Confidentiality**
- Code, results and data from the research phase stay in Cohere Labs spaces until the task results are public.
- No copies in personal repos, other teams or public posts before then.
- After results are out, we release the code together, with credit for everyone.

**Data**
- Never commit data, model weights or API keys. `data/`, `outputs/` and `.env` are git-ignored.
- VAKRA data is CC BY-NC-SA 4.0. Keep anything derived from it non-commercial and under the same licence.
