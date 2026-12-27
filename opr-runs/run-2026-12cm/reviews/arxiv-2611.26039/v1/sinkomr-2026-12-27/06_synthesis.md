# Review of "Three-mode chimera-like states in a minimal network of active camphor ribbons"

| | |
|---|---|
| Paper | arXiv:2611.26039v1 |
| Notices on the paper | none found on the arXiv page or in the Crossref record of the published version (doi:10.1103/ntf2-p2jl [C-010], whose text was not read) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that four pinned camphor rotors on water form a three-mode chimera-like state: one synchronized pair, one antisynchronized pair and incoherent pairs. The plotted data are one record of about 65 s. In it, rotors 3 and 4 hold a mirror-symmetric lock well. The other relations are not what the labels say. The "synchronized" pair 1,4 slides by about 60–70° of phase, and the "asynchronous" pairs involving rotor 2 drift by about 90–160° (less than half a cycle) and then nearly stop. Over the last 20 s shown, every pair is close to constant. This reads at least as well as a slow approach to a locked state, or as rotors with sub-percent frequency differences, as it does a chimera. No uncoupled control, long record, trial count or quantitative criterion is given, so the headline claim is not established. It may still be true of other data that were not shown.

**In plain language.** The experiment spins four small camphor-soaked paper ovals on water and watches whether they keep time with each other. The claim is that some keep step, one pair mirrors each other and one rotor goes its own way. In the minute of data shown, the "odd one out" slowly drifts and then almost settles into step. Much longer recordings would be needed to tell the two apart.

## 2. What the paper establishes

- The apparatus and recipe are clearly specified and produce steadily rotating, non-colliding rotors (A-01, A-02, A-03).
- The tracked traces are clean: sine and cosine readings of the same motion agree.
- Rotors 3 and 4, turning in opposite senses, stayed mirror-locked to within about 20° over the record shown (B-03).
- Configuration (2), three rotors turning one way and one the other, was observed (C-05).
- The prior three-rotor study reports a two-mode state (D-02), and the context statements D-01 and D-05 hold.

## 3. Main problems

### 3.1 Critical

#### I-1: The incoherent member, and so the chimera-like state, is not shown to persist (B-04, B-05, B-06, C-01, C-02, D-03, D-06)

The lag of rotor 2 behind rotor 1 changes by 155–160° in all, mostly in the first half, and by at most 16° after 49 s; against rotor 3 it changes by 91–101° and at most 15° after 49 s. No full phase slip occurs. Average frequencies differ by about 1% or less over the window and 0.3% or less at its end. Small-network definitions of chimera-like behaviour call for unequal average frequencies that persist [C-003], and the basic definition is coexistence of synchronous and asynchronous oscillation among identical oscillators [C-004]. Two ordinary explanations are not excluded: an unfinished transient, and slightly unequal natural frequencies with weak coupling. Without the incoherent part, the claimed state (C-01), the attribution to coupling (C-02), the priority claim (D-03) and the generalization (D-06) do not stand. Resolution: minutes of unwrapped phase data after the transient, over several trials, with each rotor also run alone.

![Phase lag against time for the four rotor pairs](figures/phase_differences.png)

*Lags read from the peak and trough times of the traces; solid lines from the sine panels, dashed from the cosine panels (counter-rotating pairs differ by about 180° between the two, as they should). The grey band marks the last 20 s or so, where all curves are nearly flat. Uncertainty about ±10°. Redrawn from Figs. 2 and 3 of Sarkar et al., arXiv:2611.26039v1; the plotted quantity is derived by this review.*

#### I-2: "Validates the theory" (D-04)

The abstract says the results validate theory of three-domain chimeras in reaction-diffusion systems. Page 4 narrows this to validating "the possibility of existence" and claims no direct validation, because the system is not a reaction-diffusion one. Neither form is established, since the state itself is not (I-1). The cited theory turns on spatial domains and a Maxwell point [C-002] (abstract read), none of which is examined here. Resolution: withdraw the sentence, or show the mechanism in a model of this system and test it.

### 3.2 Major

#### I-3: The synchrony labels do not match the plotted lags (B-01, B-07)

Pair 1,4, called synchronized, slides monotonically from about +30° to −35°. The stated contrast, nearly constant lags for locked pairs and continuously varying ones for desynchronized pairs, is not what Figs. 2 and 3 show. What holds: 1 and 4 stayed within about ±37° of in phase. No criterion for any label is given.

#### I-4: Time base, duration and repeatability (A-05, A-06, C-03)

Text: 2–4 min of transient removed; captions: 20 cycles (about 26 s); axes: start at 6.7 s. "2–5 minutes (approximately 40 to 150 cycles)" does not fit the plotted period of 1.31 s, which gives 92–229 cycles. No trial count or second trial is shown, so "consistently observed" cannot be judged.

#### I-5: Coupling is assumed, not measured (A-04)

No single-rotor or separation-dependence measurement isolates the interaction.

## 4. Minor and cosmetic points

- The vertical components of rotors 4 and 1 are not "always equal" (B-02).
- The narrower spread of the anti-phase pair is one pair against one pair (B-08); the proximity explanation is untested (B-09).
- Roles varying between runs (C-04) and rectangular rotors working (C-06) are not shown.
- The text should say that rotor 3 turns opposite to the others, so that "antisynchronized" is a mirror lock between counter-rotating rotors, and that rotors 1, 3 and 4 stay together in average frequency to within about 0.4% over the record.
- "phase difference ... is smaller" on p. 3 evidently means its fluctuation.
- References [57] and [67] are one article with two different years; the volume and article number printed for [64] belong to a different article [C-009].

## 6. References

[46] [C-002] and [67] [C-001] were read as abstracts only. [67] supports its use. [46] supports the existence of the theoretical concept but not a correspondence with this experiment. A relevant experiment on four candle-flame oscillators [C-006] is not cited. Camphor propulsion background was checked against [C-011]. Definitions were taken from [C-003], [C-004], [C-005] and [C-007], read as arXiv versions.

## 7. Methods

Preparation and environment control are well specified, and the tracked signals are clean. The gaps are: no single-rotor frequencies or decoupled control; states classified by eye with no criterion; one record with no trial statistics; an unclear time base; data on a personal drive link that was not reachable.

## 8. What would settle the open questions

The first two would settle I-1; the fifth addresses I-2.

1. Unwrapped phases of all four rotors over the whole stable period (minutes), time measured from placement on water, with mean frequencies and lags for all six pairs.
2. Each rotor alone, and rotor positions permuted between runs.
3. A table of all trials: configuration, classification per pair, stated criterion.
4. Separation dependence of the pair dynamics.
5. For the theory link, a model of this system showing the mechanism claimed.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: three-mode chimera-like state demonstrated | not established |
| C-02: coupling gives rise to three states | not established |
| B-01: rotors 1 and 4 synchronized | established in part |
| B-03: rotors 3 and 4 antisynchronized | established |
| B-04: rotors 1 and 2 asynchronous | not established |
| D-03: first experimental observation | not established |
| D-04: validates three-domain theory | not established |
| D-06: broad class of systems | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | rotor geometry | 1 | Supported | none | High |
| A-02 | no collisions | 1 | Supported | none | High |
| A-03 | fixed direction | 1 | Supported | none | Medium |
| A-04 | distance-dependent coupling | 2 | Partially Supported | Major | Medium |
| A-05 | transient removed | 2 | Cannot Evaluate | Major | Medium |
| A-06 | stable for 2–5 min | 2 | Unsupported | Major | Medium |
| B-01 | 1,4 synchronized | 2 | Partially Supported | Major | High |
| B-02 | components always equal | 1 | Contradicted | Minor | High |
| B-03 | 3,4 antisynchronized | 2 | Supported | none | High |
| B-04 | 1,2 asynchronous | 2 | Unsupported | Critical | High |
| B-05 | 2,3 asynchronized | 2 | Unsupported | Major | High |
| B-06 | plots fill the space | 1 | Unsupported | Major | High |
| B-07 | constant against varying | 2 | Contradicted | Major | High |
| B-08 | anti-phase fluctuates less | 1 | Partially Supported | Minor | High |
| B-09 | proximity explains it | 2 | Unsupported | Minor | Medium |
| C-01 | three-mode state exists | 2 | Unsupported | Critical | High |
| C-02 | coupling gives three states | 2 | Unsupported | Critical | High |
| C-03 | consistently observed | 2 | Cannot Evaluate | Major | High |
| C-04 | roles vary between runs | 1 | Cannot Evaluate | Minor | High |
| C-05 | configurations seen | 1 | Supported | none | Medium |
| C-06 | rectangular rotors | 1 | Unsupported | Minor | High |
| D-01 | two states usual | 1 | Supported | none | Medium |
| D-02 | earlier two-mode work | 1 | Supported | none | Medium |
| D-03 | first observation | 2 | Unsupported | Critical | High |
| D-04 | validates theory | 2 | Unsupported | Critical | High |
| D-05 | only theory so far | 1 | Supported | none | Medium |
| D-06 | broad class | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sharma et al. 2021 | abstract | confirmed |
| C-002 | Sun et al. 2025 | abstract | confirmed |
| C-003 | Ashwin and Burylko 2015 | full_text | confirmed |
| C-004 | Panaggio and Abrams 2015 | full_text | confirmed |
| C-005 | Kemeth et al. 2016 | full_text | confirmed |
| C-006 | Candle-flame oscillators 2019 | abstract | confirmed |
| C-007 | Maistrenko et al. 2017 | full_text | confirmed |
| C-009 | Sauer and Sugihara 2025 | abstract | confirmed |
| C-010 | Published version of this paper | metadata | unverified |
| C-011 | Nakata et al. 1997 | abstract | confirmed |

## Appendix C: Limits of this review

- Data folder, Supplementary Videos S1 and S2 and their description were not reached (drive host blocked; no ancillary files). The Critical findings rest on the figures in v1; the unshown data could support the claims.
- The published version (Phys. Rev. E, L062201) was not read; it may differ from v1.
- Phase lags were digitized from figure images (about ±10°) with axis calibration read by eye.
- [46] and [67] were read as abstracts only. Full texts marked as read for [C-003] to [C-005] were read in part.
- References [8] and [25]–[31] were not record-checked.
