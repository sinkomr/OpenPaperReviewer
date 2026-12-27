# Cost test: OPR 0.2.1, 0.2.2 and 0.2.3 in top-level sessions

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

## 0.2.3: the same ten papers again

0.2.3 (commit 1fbbf50) gives Phase 7 a fixed scope: mechanical checks first, full reads only of the synthesis, citations table, registry and the scrutiny blocks behind Critical, Major and Contradicted findings, and about forty actions. Phase 7 runs in the foreground, so the main agent no longer polls; the paper's text is read in full once; and Phase 4 opens the sources that Critical, Major and Contradicted findings rest on. Same model (Sonnet, high effort), same briefs apart from the version, one fresh session per paper. Reviews are in `../reviews/`, the 0.2.2 ones in `v0.2.2/`.

### Cost

| Row | Paper | 0.2.1 | 0.2.2 | 0.2.3 | 0.2.3 vs 0.2.2 | Minutes (0.2.2 → 0.2.3) |
|---|---|---|---|---|---|---|
| S0001 | 2610.14233 SnTe films | $19.43 | $11.46 | $8.39 | −27% | 45 → 40 |
| S0002 | 2611.02435 RLC quadrupole | | $6.51 | $7.53 | +16% | 25 → 30 |
| S0003 | 2609.06927 interlayer excitons | | $10.95 | $11.50 | +5% | 47 → 49 |
| S0004 | 2611.04858 Ti-Mo alloys | | $10.73 | $7.38 | −31% | 49 → 36 |
| S0005 | 2611.11353 MnSi neutrons | | $10.22 | $9.75 | −5% | 38 → 39 |
| S0006 | 2611.40044 XMCD ptychography | | $16.98 | $6.96 | −59% | 62 → 32 |
| S0007 | 2611.09510 Bi2212 films | $21.37 | $15.76 | $9.72 | −38% | 59 → 41 |
| S0008 | 2610.38850 agentic quantum measurement | | $7.58 | $8.24 | +9% | 30 → 33 |
| S0009 | 2609.19467 α-MnTe Raman | | $10.02 | $8.68 | −13% | 39 → 38 |
| S0010 | 2610.39841 magnon junctions | | $9.43 | $7.74 | −18% | 36 → 29 |
| **Mean** | | | **$10.96** | **$8.59** | **−22%** | |

Median $8.32 (0.2.2: $10.48). Range $6.96–$11.50 (0.2.2: $6.51–$16.98). Over $10: 1 of 10 (0.2.2: 5). No failures, no skips. The S0009 worker restarted once, so its cost may include some repeated work.

The bounded Phase 7 removes the long tail (S0006, S0007) but does not cut the cheap papers, which got a little dearer (S0002, S0008). The spread shrank from $10.47 to $4.54.

### Issues

`ISSUE_MATCH_0.2.3.md` has the paper-by-paper match. It counts the distinct issues behind the Critical and Major findings of the 0.2.2 reviews (and of 0.2.1 for S0001 and S0007), 37 in all. An issue counts as raised only if 0.2.3 makes the same objection.

| Outcome in 0.2.3 | Issues |
|---|---|
| Same severity | 29 |
| One step lower | 5 (two Critical → Major; three Major → Minor) |
| Only mentioned in the detailed reasoning | 1 |
| Absent | 2 |

31 of 37 (84%) are still raised at Major or above. 0.2.3 has no Critical findings; the two earlier ones (S0008, "generalizable framework"; S0007 in 0.2.1, the control sample) are Major with the same substance. In S0008 the change is a verdict judgement: 0.2.3 accepts a narrower form of the claim ("a working control system on two samples") and gives Partially Supported, so the headline rule gives Major instead of Critical.

0.2.3 also raises 5 new Major issues, all of which 0.2.2 had at Minor. Severity moving up and down on borderline issues in both directions points to run-to-run noise rather than a systematic change, but without a repeat of 0.2.2 on the same papers the two cannot be separated.

The losses that matter:

- **S0010, absent.** 0.2.2 argued that the Pt particles, which touch the top YIG, could carry spin by electron-mediated accumulation as in a YIG/Pt/YIG spin valve, and that there is no control spacer that cannot transmit spin. This undercuts the paper's central "magnon junction" reading. 0.2.3 checks only lateral insulation.
- **S0002, absent.** 0.2.2 found that the paper's own corner ratios imply a grounded-node |Z| of about 0.5 Ω, above the passive limit |Z| ≤ R, so either there is a measurement offset or the effective loss is near the transition. 0.2.3 concludes the opposite ("both values of loss are far from the threshold").
- **S0004, only mentioned.** One 600 °C snapshot cannot tell delayed from reduced α precipitation; 0.2.3 rates the claim Supported.
- **S0007 and S0006, Major → Minor.** The Hall sign change read as a change of carrier type (the cited precedent attributes it to fluctuations and vortices), and the 10 nm resolution claim (never shown in the time-resolved images).

### Citations

Over all citations, the share confirmed or corrected is 84 of 179 (47%) under 0.2.3 against 91 of 229 (40%) under 0.2.2. The tables differ in size between runs (S0007: 27 → 8 entries; S0010: 22 → 32), so the share alone says little. For the citations that Critical and Major claims depend on, 44 of 53 (83%) are confirmed or corrected under 0.2.3, against 37 of 49 (76%) under 0.2.2.
