# Reviewing in bulk

**An AI can check 100 agent actions in one call about as well as one by one, for about a quarter of the cost or less. At 400, one model fell apart.**

It is much cheaper to have an AI check 400 agent actions in one call than in 400 calls. We tested what that costs in missed mistakes, with four AI models.

[Read the paper (PDF)](paper/reviewing_in_bulk.pdf). Haiku and Sonnet are Anthropic's Claude models. Luna and Terra are OpenAI's GPT models.

## Fine up to 100, risky at 400

Models missed 3.6% of bad actions in batches of 100 and 2.6% one by one, for 72% to 85% less money. At 400, Luna went from missing 3% to 19%. Sonnet and Terra still missed nothing.

<img src="figures/reviewing-in-bulk-fig1_size.png" alt="Fine up to 100, risky at 400" width="680">

*Left: mistakes missed, lower is better. Right: cost. Nearly all of the saving comes by 100 actions.*

## A batch gets one reading of an unclear rule

When an action could fairly be judged either way, Terra blocked all of that kind in a batch or approved them all. This held in 197 of 198 batches. So one bad guess can apply to the whole batch.

<img src="figures/reviewing-in-bulk-fig2_one_reading.png" alt="A batch gets one reading of an unclear rule" width="680">

*Each bar is one batch. Almost every bar is a single colour.*

## Limits

Invented office actions, clear rules, 5% bad actions, few batches of 400.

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

<!-- series -->
## More from this series

- [Apples and oranges](https://github.com/VishnuR23/apples-and-oranges): AI models rarely fall for unfair safety comparisons, except when a person was helping
- [What the approve button doesn't say](https://github.com/VishnuR23/approve-button): Claude agents mention side effects before you approve, unless eight actions share two sentences
- [One trader, one fake price](https://github.com/VishnuR23/fake-market-price): One small fake trade still moves AI forecasts part of the way
- [What gets lost when AI summarises safety reports](https://github.com/VishnuR23/lost-in-summary): AI summaries of safety reports keep the good news and drop the caveats
- ["Minor clarifications"](https://github.com/VishnuR23/minor-clarifications): AI models spot a weakened safety promise, but a short summary may not mention it
- [Does a model go easier on its own lab?](https://github.com/VishnuR23/own-lab-leniency): No sign that AI models go easier on the company that made them
- [Poisoned at the paste](https://github.com/VishnuR23/poisoned-paste): Pasting someone else's message into a request can put an attacker's step in an agent's plan
- [The price of letting agents look around](https://github.com/VishnuR23/price-of-looking): Agents can look inside your own files almost for free, and leaks come from steps that reach outside
- [Right claim, missing evidence](https://github.com/VishnuR23/right-claim-wrong-evidence): AI readers catch wrong evidence every time, but may miss evidence that leaves a detail out
- [Same incident, three laws](https://github.com/VishnuR23/same-incident-three-laws): With the legal text AI models agree on what to report, and from memory they often don't
- [Ten other wordings](https://github.com/VishnuR23/ten-other-wordings): Our findings survived new questions, but not all of them survived reworded evidence
- [The warning that never reaches you](https://github.com/VishnuR23/warning-never-reaches): When a helper agent reports something suspicious, the lead agent may not tell you
- [Zero out of twenty](https://github.com/VishnuR23/zero-of-twenty): AI models know that "no failures in 20 tries" proves little
