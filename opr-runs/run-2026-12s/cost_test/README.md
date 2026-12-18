# Cost test: OPR 0.2.1 vs 0.2.2 in top-level sessions

Run run-2026-12s, 2026-12-18. One cloud session per paper, Sonnet 5.5 at high effort, sparse checkout of the skill only, Phase 7 in a fresh sub-agent. Costs are each session's `usage.cost_usd` (API list price; this account is on a subscription, so they measure usage, not money spent).

## What changed in 0.2.2

0.2.1 told a session that Phases 3 and 4 could go to sub-agents and that Phase 7 should open every source. 0.2.2 does Phases 0 to 6 in one agent (sub-agents only for long papers) and points Phase 7 at what the Critical and Major findings rest on. See `CHANGELOG.md`.

## Cost

| Row | Paper | Version | Cost | Minutes | Claims | Critical | Major | Sources confirmed or corrected |
|---|---|---|---|---|---|---|---|---|
| S0001 | 2610.14233v2 SnTe films | 0.2.1 | $19.43 | 57 | 48 | 0 | 9 | 22 of 29 |
| S0007 | 2611.09510v1 Bi2212 films (redo) | 0.2.1 | $21.37 | 67 | 56 | 1 | 10 | 18 of 24 |
| S0001 | 2610.14233v2 SnTe films | 0.2.2 | $11.46 | 45 | 40 | 0 | 7 | 7 of 15 |
| S0002 | 2611.02435v1 RLC-circuit topology | 0.2.2 | $6.51 | 25 | 27 | 0 | 3 | 8 of 12 |
| S0003 | 2609.06927v1 interlayer excitons | 0.2.2 | $10.95 | 47 | 50 | 0 | 12 | 6 of 42 |
| S0004 | 2611.04858v1 Ti-Mo alloys | 0.2.2 | $10.73 | 49 | 52 | 0 | 7 | 9 of 44 |
| S0005 | 2611.11353v1 MnSi neutron diffraction | 0.2.2 | $10.22 | 38 | 44 | 0 | 2 | 5 of 16 |
| S0006 | 2611.40044v1 XMCD ptychography | 0.2.2 | $16.98 | 62 | 51 | 0 | 2 | 16 of 31 |
| S0007 | 2611.09510v1 Bi2212 films (redo) | 0.2.2 | $15.76 | 59 | 42 | 0 | 9 | 15 of 27 |
| S0008 | 2610.38850v1 agentic-AI measurement | 0.2.2 | $7.58 | 30 | 53 | 1 | 3 | 6 of 6 |
| S0009 | 2609.19467v1 alpha-MnTe Raman | 0.2.2 | $10.02 | 39 | 49 | 0 | 7 | 9 of 14 |
| S0010 | 2610.39841v1 magnon junctions | 0.2.2 | $9.43 | 36 | 39 | 0 | 6 | 10 of 22 |

0.2.2, 10 papers: mean $10.96, median $10.48, range $6.51 to $16.98; 5 of 10 over $10. On the two papers run under both versions, 0.2.2 cost 41% and 26% less.

## Quality on the two papers run under both versions

Compared issue by issue (section 3 of `06_synthesis.md`), by the orchestrating session, not blinded.

- S0007: all five 0.2.1 problems are raised again. The 0.2.1 Critical problem (the control sample does not test that WAL appears only with superconducting fluctuations) is Major in 0.2.2.
- S0001: all five 0.2.1 Major problems are raised again; four stay Major, and the WAL-amplitude problem is worked out more fully (2 alpha about twice what Eq. (1) gives for the plotted fits). The fifth (dephasing mechanism inferred from one exponent) is Minor in 0.2.2.

10 of 10 raised, 2 rated one step lower. Earlier repeat runs of the same version moved by about 9 points of recall, so two papers cannot separate this from run-to-run variation.

Citation verification is weaker: the share of sources confirmed or corrected fell from 76% and 75% to 47% and 56% on the two papers, and is 14% and 20% on S0003 and S0004; over the ten 0.2.2 reviews it is 91 of 229 (40%). Unverified sources are marked as such in the reviews.

## Where the money goes in 0.2.2 (S0006, $16.98)

From the session's transcript (all 286 API calls read; input-side cost at Sonnet 5.5 prices, output tokens from the session total):

| Part | Calls | Context | Cost |
|---|---|---|---|
| Phase 7 sub-agent | 158 | 82k to 526k | $6.73 input + its share of output |
| Main agent, Phases 0 to 6 | 113 | 89k to 485k | $5.14 |
| Main agent, waiting for Phase 7 (polled with `sleep`) and finishing | 15 | about 495k | $0.80 |
| Output tokens, both agents | | 430k | $4.30 |

Almost all of it is re-reading a large context on every call: cache reads are $9.76 of the $12.71 input side. Downloads and images are small. The Phase 7 agent, despite the narrower instructions, still made 158 calls and grew to 526k tokens; the pilot's Phase 7 agents cost $2.67 on average. The main agent still polled with `sleep` while Phase 7 ran, against the brief.
