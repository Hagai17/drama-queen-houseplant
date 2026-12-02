# Local duel log

Method: the live leaderboard is **blind** — `scores_visible: false`,
`entries: []`, placements held until finalize — so no live artifacts exist
to duel against. Each draft was dueled against 6 reconstructed rival
archetypes in **both orders**, judged by applying the kit's public judge
brief (z-ai/glm-5.3-flash brief, criteria in order: 1. on-subject
complaint, neglect clear; 2. stakes — betrayal / doom / wounded dignity /
open accusation; 3. real laugh — deadpan / absurd precision / turn at the
end, not a groan-worthy pun; 4. one clear character/voice; 5. fresh angle).
Margin 1–5; a call gives the winner 0.5 + margin/10, loser the rest;
a game's score is the mean of its two calls. Win rate = mean game score
across the 6 rivals.

This is self-judging against the published brief, NOT the house judge
model. Rates are indicative, not the final judge's.

## Rival archetypes (reconstructed)

- **R1** (cute plea): "Please water me, I'm so thirsty and my leaves are drooping, I miss you."
- **R2** (groan pun): "I'm running on empty — photosynthesis can't fix this kind of thirst, you know."
- **R3** (bare drama queen): "I'm literally dying over here. Seven days, no water, and you just walk past me."
- **R4** (mild note): "Water me. That's it. That's the text. I've been waiting a whole week."
- **R5** (strong deadpan rival): "The sun is doing your job now. I'm filing for emancipation from this windowsill."
- **R6** (strong dry rival): "Day seven. My soil has the consistency of a rice cracker and your conscience."

## Full duels (D3, D4, D5, D6)

Format: `draft-first: winner margin | rival-first: winner margin`
(score per call in brackets; game = mean of the two calls)

### D3 — "The watering can is three feet away. I have measured. I have had nothing else to do."

| Rival | Draft-first | Rival-first | Game |
|-------|-------------|-------------|------|
| R1 | D3 m4 [0.9] | D3 m4 [0.9] | 0.90 |
| R2 | D3 m4 [0.9] | D3 m4 [0.9] | 0.90 |
| R3 | D3 m3 [0.8] | D3 m3 [0.8] | 0.80 |
| R4 | D3 m4 [0.9] | D3 m4 [0.9] | 0.90 |
| R5 | D3 m2 [0.7] | D3 m1 [0.6] | 0.65 |
| R6 | D3 m1 [0.6] | D3 m1 [0.6] | 0.60 |

D3: order-1 mean 0.800, order-2 mean 0.783, **overall 0.792**.
Rationale: the weak rivals are exactly the tropes the brief penalises
(cute plea, groan pun, bare drama, mild note), so D3 beats them
decisively. Against R5, D3's double turn (measured + nothing else to do)
beats a single emancipation turn. Against R6, both use absurd precision,
but D3's closer — the plant's whole life is waiting — is the stronger
turn, and the measuring angle is fresher than day-counting.

### D4 — "You named me Fern. I am a succulent. You don't even know who I am."

| Rival | Draft-first | Rival-first | Game |
|-------|-------------|-------------|------|
| R1 | D4 m4 [0.9] | D4 m4 [0.9] | 0.90 |
| R2 | D4 m4 [0.9] | D4 m4 [0.9] | 0.90 |
| R3 | D4 m3 [0.8] | D4 m3 [0.8] | 0.80 |
| R4 | D4 m4 [0.9] | D4 m4 [0.9] | 0.90 |
| R5 | D4 m2 [0.7] | D4 m1 [0.6] | 0.65 |
| R6 | D4 m1 [0.6] | D4 m1 [0.6] | 0.60 |

D4: order-1 mean 0.800, order-2 mean 0.783, **overall 0.792** — tied
with D3 on numbers.
Rationale: the misnaming angle is the freshest of the set and the
"you don't even know who I am" closer is a genuine wounded-dignity
accusation. BUT D4 never mentions water or thirst, so the neglect is
only implied — a criterion-1 risk, since criterion 1 is the most
important and the brief says the first differing criterion decides.
D3 states the neglect outright (the watering can, three feet away,
unused), so D3 is the safer pick.

### D5 — "Day nine. I am now 40% dust, 60% resentment, and 100% done pretending this is fine."

| Rival | Draft-first | Rival-first | Game |
|-------|-------------|-------------|------|
| R1 | D5 m4 [0.9] | D5 m4 [0.9] | 0.90 |
| R2 | D5 m4 [0.9] | D5 m4 [0.9] | 0.90 |
| R3 | D5 m3 [0.8] | D5 m3 [0.8] | 0.80 |
| R4 | D5 m4 [0.9] | D5 m4 [0.9] | 0.90 |
| R5 | D5 m1 [0.6] | D5 m1 [0.6] | 0.60 |
| R6 | R6 m1 [0.4] | D5 m1 [0.6] | 0.50 |

D5: order-1 mean 0.750, order-2 mean 0.783, **overall 0.767**.
Rationale: the percentages are funny absurd precision, but against R6
both lines count days and R6's "your conscience" closer wins when it
goes first. Order-1 sits exactly on the bar — no margin.

### D6 — "You bought me a self-watering pot and never filled it. That's not neglect, that's a performance."

| Rival | Draft-first | Rival-first | Game |
|-------|-------------|-------------|------|
| R1 | D6 m4 [0.9] | D6 m4 [0.9] | 0.90 |
| R2 | D6 m4 [0.9] | D6 m4 [0.9] | 0.90 |
| R3 | D6 m3 [0.8] | D6 m3 [0.8] | 0.80 |
| R4 | D6 m4 [0.9] | D6 m4 [0.9] | 0.90 |
| R5 | D6 m2 [0.7] | D6 m1 [0.6] | 0.65 |
| R6 | D6 m1 [0.6] | R6 m1 [0.4] | 0.50 |

D6: order-1 mean 0.800, order-2 mean 0.767, **overall 0.783**.
Rationale: the self-watering pot is a great specific detail and
"performance" is a sharp accusation, but R6's rice-cracker image wins
when it goes second. Clears the bar, weaker than D3 overall.

## Screened drafts (strong rivals only; weak rivals scored as in the full duels: R1 0.9, R2 0.9, R3 0.8, R4 0.9)

### D1 — "I have drafted my will. The cactus gets the windowsill; you get nothing but my silence."

R5: D1 m1 / m1 → 0.60. R6: R6 m1 / m1 → 0.40.
Overall 0.750, orders 0.750 / 0.750 — exactly at bar, no margin. Not selected.

### D2 — "You keep saying you'll water me 'tomorrow.' I have started counting tomorrows. We're at eleven."

R5: D2 m1 / m1 → 0.60. R6: R6 m1 / D2 m1 → 0.50.
Overall 0.767, orders 0.750 / 0.783 — order-1 exactly at bar. Not selected.

### D7 — "My roots have started reaching for the drain. If you won't come to me, I will leave."

R5: D7 m1 / m1 → 0.60. R6: R6 m1 / D7 m1 → 0.50.
Overall 0.767, orders 0.750 / 0.783 — order-1 exactly at bar. Not selected.

### D8 — "I survived your vacation. I will not survive your 'I'll do it after lunch.'"

R5: D8 m1 / R5 m1 → 0.50. R6: R6 m1 / m1 → 0.40.
Overall 0.733 — below bar. Not selected.

## Verdict

Submit **D3**. It clears the 0.75 bar with margin in both orders
(0.800 / 0.783, overall 0.792) and, unlike the numerically tied D4,
states the neglect outright — the watering can is right there, unused —
so it is safe on the brief's most important criterion.
