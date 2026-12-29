# Reviewing in bulk

It is much cheaper to have an AI check 400 agent actions in one call than in 400 calls. This project tests what that costs in missed mistakes.

**Paper:** [paper/reviewing_in_bulk.pdf](paper/reviewing_in_bulk.pdf)

![Main result](figures/reviewing-in-bulk-fig1_size.png)

- **Up to 100 at a time, we found no clear loss.** Four models missed 3.6% of bad actions in batches of 100 and 2.6% one by one, for 72% to 85% less money.
- **At 400, one model broke.** GPT-6 Luna went from missing 3% to 19%. Sonnet 5.6 and GPT-6.1 Terra still missed nothing.
- **A batch gets one reading.** When an action could fairly be judged either way, Terra blocked all of that kind in a batch or approved them all. This held in 197 of 198 batches.

Limits: invented office actions, clear rules, 5% bad actions, few batches of 400.

## What is here

- `paper/`: the paper and the script that builds it
- `PLAN.md`, `CHANGES.md`: the plan written before the main run (not registered with an outside service), its addendum, and what changed after
- `pilot1.py`, `pilot2.py`, `pilot3.py`: earlier, smaller designs
- `data/`: the mistakes, the ten house rules and the script that makes good and bad actions
- `run.py`, `followup.py`: the main run and the follow-up
- `cache/`, `results/`: every model reply with its prompt and cost, parsed replies and analysis

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py main
python followup.py
python analyze.py
python figures.py
python paper/build.py
```

This uses the saved replies, so it needs no API keys.

## Disclosure

Claude, an AI model made by Anthropic, wrote the actions, code, analysis and first draft of the paper under the author's direction. Two of the four models tested are Claude models.
