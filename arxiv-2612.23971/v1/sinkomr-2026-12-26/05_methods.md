# Methods deep-dive

## Topic 1: Resistance readout and controls

**What the paper does.** RN measured before ABAA; R read with an LCR bridge at about 0.1 V between pulse groups on a hot plate; ΔRN/RN = (R − RN)/RN (p. 2).

**What standard practice requires.** Heated but unbiased junctions alongside treated ones [C-001] [C-002]; the temperature of each reading stated.

**Assessment.** Gap. No zero-bias control; the temperature at which RN is read is not stated (if RN were read at room temperature and R hot, the difference enters ΔRN/RN). The probes are joined in two-probe fashion (Fig. 1c), adequate at kΩ values. Sound: in-situ monitoring and a small read voltage.

**Claims affected.** B-01, B-02, D-03 (verdicts unchanged: effects are much larger than the ±4 % scatter of Fig. 2a).

**What would close it.** An unbiased junction on the same chip for each run, and RN and final R both read at room temperature.

## Topic 2: Reproducibility across series

**What the paper does.** Several sweeps with common nominal conditions; no repeated reference (Figs. 2–4).

**What standard practice requires.** A stated n, chip identity and a repeated reference condition.

**Assessment.** Gap. 14.6–19.8 % for nominally matching conditions; RN at 200 Torr 6 h below that at 100 Torr 6 h.

**Claims affected.** A-05, B-06, D-04.

**What would close it.** A table of chips, n, pulse number, waiting time and RN for every series.

## Topic 3: Breakdown statistics

**What the paper does.** Probabilities only (Fig. 3b).

**What standard practice requires.** Counts, an interval and a failure criterion (unverified judgement).

**Assessment.** Gap; also see the Fig. 2a comparison in B-05.

**Claims affected.** B-05, B-06.

**What would close it.** Failed/tested counts per point and the handling of failed junctions everywhere.

## Topic 4: Junction geometry and sidewalls

**What the paper does.** Nominal sizes in the main text; measurements deferred to the supplement; sidewall structure drawn (Fig. 4b).

**What standard practice requires.** Measured dimensions; microscopy where structure is invoked [C-003].

**Assessment.** Gap for the mechanism. Sound: the sweep design holding aspect ratio fixed (Fig. 4a) and area fixed (Fig. 4c) separates the two geometric variables well.

**Claims affected.** C-04, C-07, C-08, C-09.

**What would close it.** SEM-measured x and y per design; TEM of both edges.

## Topic 5: Thermal history

**What the paper does.** Fig. 2a series in air at 80 °C; 24 h NMP at 85 °C thereafter.

**What standard practice requires.** The history used as a standard is the one characterized.

**Assessment.** Sound: the dense time series. Gap: the two histories differ in medium and temperature.

**Claims affected.** A-04, A-05.

**What would close it.** An NMP-time series, or an inert-atmosphere comparison.

## Topic 6: Availability

**What the paper does.** Data on request; supplement announced; no code.

**What standard practice requires.** Data and supplement accessible.

**Assessment.** Gap: the supplement could not be obtained.

**Claims affected.** C-04, C-06, C-07, C-08.

**What would close it.** Posting the supplement and the per-junction data with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | uncertainties defined | departs | B-03; Topic 2 |
| P-3 | effect-absent comparison | not enough detail to tell (20 °C point only) | Topic 1 |
| P-4 | alternatives tested | departs | A-04, C-07 |
| P-5 | processing from R stated | complies | Topic 1 |
| P-6 | conclusions match results | departs | B-06, C-07, D-04 |
| P-7 | independent evidence for mechanisms | departs | A-04, C-08 |
| P-8 | values agree across figures | departs | A-05, B-06 |
| P-9 | labels and units | departs (RN axis in Fig. 4c) | C-05 |
| P-10 | n stated | departs | B-05 |
| P-11 | exclusions disclosed | departs | B-05 |
| P-12 | heated-only controls | departs | Topic 1 |
| P-13 | post-tuning drift | departs | D-04 |
| P-14 | measured dimensions | not enough detail to tell (supplement) | Topic 4 |
| P-15 | thickness bounded | departs | B-06 |
| P-16 | breakdown counts | departs | B-05 |

## Effect on verdicts

No verdict changed.

## Outside sources opened besides the four deep-dives

- [C-005] L. J. Zeng et al., J. Phys. D: Appl. Phys. 48, 395308 (2015), doi:10.1088/0022-3727/48/39/395308. Read: full text of arXiv:1407.0173 (https://arxiv.org/pdf/1407.0173); journal version not opened. Quote: "we find, in agreement with resistance measurements on similar junctions, that an increased to gives a thicker barrier than an increased po." Used for B-06, checklist.
- [C-006] C. Križan et al., arXiv:2602.20002 (https://arxiv.org/pdf/2602.20002). Read: abstract. Quote: "Following the manipulation, the resistance increases spontaneously through contributions proportional to both the initial resistance and the preceding manipulation." Used for D-04, references.
