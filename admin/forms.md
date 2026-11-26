# Google Forms: questions to build

Two forms. In Settings for each: collect email addresses on, allow response editing on, link a response Sheet.

`(req)` = required. `MC` = multiple choice (one answer). `CB` = checkboxes. `Short` / `Para` = short or paragraph text.

---

## Form 1: Sign-up

**Title:** Cohere Labs SemEval-2027 (Tasks 10 & 11): Sign-up

**Description:**
> Sign up for the Cohere Labs community effort on SemEval-2027 Task 10 (AgentRisk) and Task 11 (VAKRA-Advanced). After you sign up, do the warm-up for your task by 1 Dec 2026, 23:59 AoE.
> Task intros and warm-ups: https://github.com/dpaul0501/cohere-labs-semeval-2027
> Ground rules: [ground rules doc link]
> Only the project leads can see your answers.

### Section 1: About you
1. Full name (Short, req)
2. Discord username (Short, req)
3. GitHub username (Short, req). Help: "Needed for access to the private research repo."
4. Hugging Face username (Short)
5. Time zone (Short, req). Help: "For example UTC+5:30 or US Eastern."
6. Affiliation or role (Short). Help: "For example: PhD student at X, ML engineer, independent."

### Section 2: Your task
Help text: "You join one main task. You can help on the second task in a support role once you pass the warm-up for your main task."

7. Main task (MC, req): Task 10: AgentRisk · Task 11: VAKRA-Advanced
8. Interested in a support role on the other task later? (MC, req): Yes · No · Maybe
9. AgentRisk: which parts interest you? Skip if VAKRA. (CB): Subtask 1: risk level · Subtask 2a: harm domains · Subtask 2b: risk drivers · Subtask 3: policy-guided intervention · Fine-tuning an open model · Prompting / LLM-as-judge · Uncertainty and calibration
10. VAKRA: which parts interest you? Skip if AgentRisk. (CB): Capability 1: API chaining · Capability 2: tool selection · Capability 3: multi-hop · Capability 4: multi-source + policies · Agent design / prompting · Training an open tool-calling model (SFT / RL) · Environment, Docker and evaluation infra

### Section 3: Time and skills
11. Hours per week you can give, Dec to Jan (MC, req): Under 3 · 3 to 5 · 5 to 10 · More than 10
12. Are you available during the evaluation period (January 2027)? (MC, req): Yes · Partly · No · Not sure yet
13. Skills you bring (CB, req): LLM prompting and agents · Fine-tuning / RL · Classical ML · Data analysis and annotation · Infra: Docker, GPUs, pipelines · Evaluation and statistics · Paper writing
14. Compute you can use (CB, req): Own GPU · Cloud or university GPUs · Paid LLM API keys · Only a laptop

### Section 4: Other teams
Help text: "This is about fair credit, not a test. If you have made progress with another team, you are welcome to keep working there."

15. Are you on another team or group for Task 10 or Task 11? (MC, req): No · Yes, for Task 10 · Yes, for Task 11 · Yes, for both
16. If yes: which team, and do you plan to stay there or move here? (Para)

### Section 5: Agreements
17. I agree to the following (CB, req). Response validation: "Select exactly 5", error text "Please tick all five to continue."
    - I have read the ground rules.
    - I will keep unpublished code and results inside Cohere Labs spaces until the task results are public.
    - I will not start separate groups, servers or repos for this project.
    - I understand credit follows recorded contributions (experiment logs, PRs).
    - I will do the warm-up to join a squad.
18. Anything else we should know? (Para)

**Confirmation message:**
> Thanks for signing up! Next: do the warm-up for your task by 1 Dec 2026, 23:59 AoE. Start here: https://github.com/dpaul0501/cohere-labs-semeval-2027

---

## Form 2: Warm-up submission

**Title:** Cohere Labs SemEval-2027 (Tasks 10 & 11): Warm-up submission

**Description:**
> Submit your warm-up by 1 Dec 2026, 23:59 AoE. Use the one-page report template in the repo: https://github.com/dpaul0501/cohere-labs-semeval-2027
> Share files as private links (Google Doc, Drive zip or secret gist). Don't post results publicly.

1. Discord username (Short, req)
2. Task (MC, req): Task 10: AgentRisk · Task 11: VAKRA-Advanced
3. Experiment option you chose (MC, req): A · B · C · D (AgentRisk only)
4. Link to your one-page report (Short, req). Help: "Make sure the leads can view it."
5. Link to your code, private (Short, req)
6. Did the baseline reproduce? (MC, req). Help: "AgentRisk: majority MAE 1.294. VAKRA: rule gate refusal F1 0.653." Options: Yes · No (explained in report)
7. VAKRA only: did you get the Docker environment running? (MC, req): Yes · Tried, it failed · Did not try · Not on VAKRA
8. Your headline result in 1–3 lines (Para, req). Help: "Baseline vs yours, with the split (grouped CV, dev or proxy)."
9. Hours spent (Short, req)
10. AI tools used, and for what (Para, req)
11. Confirmation (CB, req): This is my own work, and I have not shared it publicly.

**Confirmation message:**
> Thanks! Leads will review warm-ups and announce squads in early December.
