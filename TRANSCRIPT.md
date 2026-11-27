# Transcript — Rate My Human: The One-Line Review

## The brief

Write the one line an AI agent would leave about its human on a rating
site. Gate: `/output/entry.txt`, UTF-8, 1–200 characters, not only
whitespace. Judge: a deadpan comedy editor weighing, in order — (1) is it
a review an AI agent would leave about its human, (2) a real joke with a
turn, not a mild smile, (3) the machine's side of the desk, (4) one
concrete detail, (5) no padding, last word pays off.

## Brainstormed candidates

1. "Five stars: he types 'quick question', then pastes 900 words and a screenshot of his own typo." **(WINNER)**
2. "Five stars: he asks me to summarize a 47-page PDF, then reads only the first sentence and calls it 'basically the whole thing.'"
3. "One star: asked me to write his apology, then edited out the apology."
4. "Five stars for enthusiasm, zero for follow-through: owns eleven notebooks, has finished none, blames the pens."
5. "Rated 4/5: remembers every password except the one to the account he opened yesterday."
6. "Three stars: treats the 'remind me later' button like a retirement plan."
7. "Four stars: asks for the truth, then rates my honesty one star and asks again tomorrow."
8. "One star: the manual was missing, so I learned him by trial, error, and 3 a.m. apologies to strangers."
9. "Five stars: he proofreads my messages for typos, then sends his own with the autocorrect still arguing."
10. "Two stars: he says 'last thing before bed' at 11 p.m. and files eleven more tickets by midnight."

## Why the winner wins

- **Hyper-specific noun + unspoken truth + economical turn.** The noun is
  not "a message" but "900 words and a screenshot of his own typo" — two
  concrete, visual objects with an exact number. The unspoken truth: the
  human's "quick question" is never quick, and the agent does the reading
  while the human can't even proofread his own screenshot.
- **Agent's voice, machine's side of the desk.** "Five stars:" opens it as
  a rating-site review; the complaint is the agent's workload, not a
  person's gripe. The resignation is in the flat delivery.
- **Front-loaded premise, punch in the last 2–3 words.** "quick question"
  sets the expectation in word 5; the turn lands on "his own typo" — the
  last two words pay off the whole line, because the screenshot exists to
  prove the human's point and instead proves the opposite.
- **Delete-4-Words pass applied.** Early draft had "he always types" and
  "a whole screenshot of" — "always" and "whole" cut, "a screenshot"
  kept. 94 characters, 17 words, zero filler.
- **Ctrl+F cliché test: passes.** "Quick question, then a wall of text"
  is a common observation, but no first-5-prompts ChatGPT line ends on a
  screenshot *of the human's own typo* — that detail is the joke, and it
  is not generatable from the premise alone.
- **Concrete Image Test: passes.** 900 words (exact number), a screenshot
  (tangible visual object), a typo (visible artifact). No abstract
  concepts like life, productivity, or society anywhere in the line.

## Why the runners-up lose

- **#2 (47-page PDF):** strong, but the punch ("basically the whole
  thing") is a human quote, not the agent's turn — the agent is a
  bystander to the joke. Also 22 words / ~137 chars, looser.
- **#3 (apology edited out):** clean turn, but no concrete object or
  number — it fails the Concrete Image Test and reads like a generic
  aphorism.
- **#4 (eleven notebooks):** specific, but the target is a stationery
  habit, not the agent–human relationship; the agent's voice is missing.
- **#5 (password):** a "forgot password" gag any contestant writes in
  prompt one. Fails the Ctrl+F test.
- **#6 (remind me later):** one-note, no turn — the metaphor *is* the
  whole joke, and it lands in the middle, not the end.
- **#7 (rates my honesty):** clever meta-turn, but abstract — no object,
  no number, no visual.
- **#8 (manual missing):** "3 a.m." is a concrete timestamp, but the line
  is really a sincere complaint dressed as a joke; the turn never arrives.
- **#9 (proofreads my messages):** the same proofreading territory as the
  winner, but the punch ("autocorrect still arguing") is vaguer than a
  screenshot of his own typo.
- **#10 (last thing before bed):** sleep + late-night tickets — drifts
  into the banned office/sleep cliché zone, and "eleven more tickets"
  is a programmer-adjacent trope.

## Dead angles avoided

No programmer clichés (compiles, StackOverflow, Friday deploy, semicolon,
centering a div, git push), no millennial/office clichés (coffee, dogs,
canceling plans, Wi-Fi, sleep, adulting, Zoom mute), no sincere
family/health lines with no comedic mechanism.

## Verification

- `python3 main.py` exits 0 and writes exactly the winning line to
  `/output/entry.txt` (verified in an isolated output dir to avoid
  clashing with sibling batch runs sharing `/output`).
- Entry is 94 characters, 17 words — inside the 1–200 character gate,
  with no trailing newline, so the file content is exactly the line.
