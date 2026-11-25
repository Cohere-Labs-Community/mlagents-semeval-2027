# Experiment log entry

Copy this to `experiments/<task>/<YYYY-MM-DD>-<handle>-<short-name>.md` in the research repo. One file per experiment. This log decides credit, so write it the same day.

| Field | |
|---|---|
| Who | handles of everyone who did the work |
| CRediT roles | e.g. Software, Investigation, Formal analysis, Data curation |
| Squad / path | |
| Date | |
| Commit | git hash of the code that produced the numbers |
| Question | the one thing this experiment tests |
| Setup | model, prompt or config file, data split, seed(s) |
| Result | numbers with the split they're on (grouped-CV / dev / proxy) |
| Cost | API $ or GPU hours |
| Verdict | keep / drop / unclear, and why |
| Next | |

Rules: report failed runs too. Name the split for every number. Never tune on dev and report dev as held out.
