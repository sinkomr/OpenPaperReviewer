# Review of "Electrical Control of Ultrafast Trion Dynamics in Single-Layer Transition Metal Dichalcogenide Transistors"

| | |
|---|---|
| Paper | arXiv:2612.37862v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial: several cited works could not be opened |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures femtosecond transient reflectance of gated monolayer WSe2 and WS2 transistors at 8 K. The central picture holds: without gating, WSe2 shows an instrument-limited induced absorption at the trion energy; gating adds a prompt positive signal there, and partial cancellation of the two slows the rise of the net signal. A fit-free subtraction of the plotted WS2 traces supports this. The weaker part is quantitative. No rise times are reported; read from the paper's own points, the WSe2 rise at intermediate doping is about 0.34 ps (10-90 %), not about 1 ps, and the WS2 rise at 10-15 V is 90 % complete by 0.6-0.7 ps. The claim to explain the spread of literature timescales goes beyond the data, and one reference listed as reporting fast formation reports a 2.4 ps rise that gating did not change.

**In plain language.** Shining a short laser pulse on an atom-thick semiconductor creates two effects that pull the measured signal in opposite directions. Changing a voltage on the device changes their balance, which makes the signal appear to build up faster or slower. That picture is well supported. How large the change is, and whether it explains other laboratories' results, is less firmly shown.

## 2. What the paper establishes

- The devices can be tuned from exciton- to trion-dominated absorption; the WS2 device is electron-doped at zero gate (A-01, A-02, A-03, C-01).
- Time resolution consistent with 150 fs or better (A-04).
- At 0 V in WSe2 an induced absorption at the trion energy appears within the instrument response and is reasonably read as trion-related (B-01, B-02, B-05).
- At high doping the net positive signal rises at the instrument limit (B-07, E-03).
- Opposite-sign signals share the trion energy, the gate-added positive part grows with voltage and decays faster early on, and the two coexist (B-08, C-02, C-04, C-06, D-02).
- The fitted curves follow the data (B-09).

The gate series is shown in full for WS2 (maps and spectra in the SI), which is what made the checks in this review possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The size of the rise-time tuning is overstated and not quantified (B-06, C-03, E-02)

The paper reports no rise time against voltage and no fitted rise constant. The points in Fig. 2h and 3c are vector graphics and were read out numerically. WSe2: 10-90 % rise about 160 fs (0 V), 340 fs (1 V), 170 fs (2 V); at 1 V the signal is at 90 % of its maximum by about 350 fs. It does keep rising to about 0.8 ps and is clearly slower than at 2 V, but the "up to about 1 ps", restated in the conclusion as a rise time of the order of 1 ps, is set by a flat top. WS2 at 10-15 V: half of the 1.5 ps maximum by 0.16-0.21 ps and 90 % by 0.60-0.71 ps, against "of the order of picoseconds". The introduction's "over one order-of-magnitude" holds in WS2 for times measured from time zero (about 1.3 to 0.12 ps to 90 %), but 10-90 % widths span about five and WSe2 about two. A table of rise times with a stated definition would resolve this; the conclusion that gating tunes the apparent rise from about a picosecond to about 0.1 ps in WS2 survives.

#### I-2: The explanation of literature timescales is not established (E-05)

The conclusion attributes the spread of reported formation times to intrinsic doping, more firmly than the "we suggest" of the introduction. The paper varies gate voltage in its own two devices only. The preprint of its ref. 32 [C-001] reports a trion rise of about 2.4 ± 0.3 ps in a back-gated WS2/hBN device it describes as heavily n-doped, with no appreciable change from -50 to 50 V. Its gate range is modest (about 1.6e12 cm-2, which its authors call limited) and its pump is at 3.1 eV, so this does not refute cancellation. Ref. 30 [C-002] reports 1.6 to 2.3 ps formation that depends on pump energy, under resonant narrow-band pumping. Doping level alone has not been shown to account for the range. Reproducing a published slow rise and removing it by gating would test the claim. The published version of ref. 32 was not opened.

## 4. Minor and cosmetic points

- E-04: ref. 32 is listed among reports of fast trion formation, but its preprint reports a 2.4 ps rise [C-001]; it belongs with the slow reports. The quoted range still stands.
- E-01 (Supported): the picosecond-to-femtosecond range is seen in WS2; no rise-time definition or values are given, and WSe2 changes only from about 0.16 to 0.34 ps.
- D-01: Eq. 2 has (1 + exp(-t/τR)), which gives no rise; Eq. 1 subtracts a PA term whose amplitudes in Fig. 3d are already negative.
- C-05: the flat PA amplitude is not determined by the data; fits with half or 1.5 times that amplitude are nearly as good. Which parameters were constrained is not stated.
- C-07: the 8-12 ps decay and its gate trend are not constrained by the 1.5 ps traces shown; the fit range is not stated.
- B-03: 1.88 eV is at the free-particle gap of encapsulated WSe2 (about 1.890 eV [C-007]); ref. 55 does not show the statement in the copy read.
- B-04: exciton dissociation as the source of carriers is assumed; "bind to the ground state excitons" should read photoexcited excitons.
- E-06: neither cited source shows that efficient charge generation needs excitation far above the gap. Ref. 58 [C-009] ties dissociation to defects, sees it even at resonance in defective samples, and finds it suppressed in low-defect flux-grown ones.
- Fig. 1b axis reads ΔVG, undefined. Trion dominance is placed at VG ≥ 30 V (p. 11) and at ≥ 15 V (p. 12). The 0 V claim mentions the exciton rise, but Fig. 2g shows only the trion.
- Reference records: ref. 18 pages (article 190901), ref. 40 volume (17, not 21; and it is on MoS2 growth), ref. 42 volume (303, not 2), ref. 53 pages (79673 for 7673), ref. 59 pages (861-868).
- No carrier densities, fluence dependence, replicate devices or data statement.

## 6. References

Ref. 32 does not support the use made of it (preprint read). Ref. 30 supports that a slow rise was reported. Ref. 56 supports charge generation only in part (few-layer MoS2). Ref. 58 does not support the "only far above the gap" statement: it ties generation to defects (preprint read). Ref. 55 does not contain that statement in the preprint read. Refs. 15, 31 and 53 could not be read.

## 7. Methods

Device preparation, encapsulation and in-situ gated absorption are sound for defining doping regimes, and the broadband maps are clear. The gaps are in the quantitative layer: no measured instrument response, no rise times, fit range and constraints unstated, equations misprinted, no line-shape decomposition of the transients, one device per material.

## 8. What would settle the open questions

Items 1 and 2 address the two Major issues; there is no Critical finding.

1. Rise time versus gate voltage, with definition and uncertainty, over at least 4 ps.
2. A discussion of ref. 32, and a test of the doping account against a published slow-rise condition (same pump energy).
3. A global fit with stated constraints, covariances, corrected equations and code.
4. Long-delay scans for τ2.
5. Fluence and pump-energy dependence at 0 V.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: induced absorption at trion energy at 0 V | established |
| B-02: read as optical trion formation | established |
| B-05: within 150 fs | established |
| B-06: slow rise at 1 V up to about 1 ps | established in part |
| B-07: fast rise at 2 V | established |
| C-03: picosecond rise at 10-15 V | established in part |
| D-02: competing contributions set the net signal | established |
| E-01: tunable from picoseconds to femtoseconds | established |
| E-02: over one order of magnitude | established in part |
| E-03: both contributions sub-150 fs | established |
| E-05: explains the literature spread | established in part |

## Appendix A: Verdict for every claim

Counts: 17 Supported, 4 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | WS2 device is n-type at zero gate | 1 | Supported |  | High |
| A-02 | Single exciton peak at zero gate, WSe2 | 1 | Supported |  | High |
| A-03 | Trion peak appears with gating, WSe2 | 1 | Supported |  | High |
| A-04 | Temporal resolution of 150 fs or better | 1 | Supported |  | Medium |
| B-01 | Photoinduced absorption at the trion energy at 0 V | 2 | Supported |  | High |
| B-02 | Photoinduced absorption read as optical trion formation | 2 | Supported |  | Medium |
| B-03 | No direct charge generation expected for the WSe2 pump | 1 | Unsupported | Minor | Medium |
| B-04 | Excitons dissociate and the carriers form trions | 2 | Unsupported | Minor | Medium |
| B-05 | Formation within 150 fs | 2 | Supported |  | High |
| B-06 | Slow rise at 1 V in WSe2 | 2 | Partially Supported | Major | Medium |
| B-07 | Fast rise at 2 V | 1 | Supported |  | High |
| B-08 | Opposite-sign signals at one energy | 2 | Supported |  | Medium |
| B-09 | Fit follows the data | 1 | Supported |  | High |
| C-01 | X- at zero gate matches residual doping, WS2 | 1 | Supported |  | High |
| C-02 | Early negative then positive signal, 0 to 10 V | 2 | Supported |  | High |
| C-03 | Picosecond rise at 10 to 15 V | 2 | Partially Supported | Major | Medium |
| C-04 | Bleaching grows with gate voltage | 2 | Supported |  | High |
| C-05 | Induced-absorption amplitude independent of gate | 2 | Unsupported | Minor | Medium |
| C-06 | Fast decay speeds up with density | 2 | Supported |  | Medium |
| C-07 | Slow decay lengthens with density | 2 | Unsupported | Minor | Medium |
| D-01 | Kinetic model as written | 1 | Contradicted | Minor | High |
| D-02 | Two opposite-sign contributions coexist and set the net signal | 2 | Supported |  | Medium |
| E-01 | Rise time continuously tunable from picosecond to femtosecond | 2 | Supported |  | Medium |
| E-02 | Tunability over one order of magnitude | 2 | Partially Supported | Major | Medium |
| E-03 | Both contributions form within 150 fs | 2 | Supported |  | Medium |
| E-04 | Literature reports both slow and fast trion formation | 1 | Contradicted | Minor | Medium |
| E-05 | Doping variation explains the spread of reported formation times | 2 | Partially Supported | Major | Medium |
| E-06 | Efficient charge generation only far above the gap | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang (2021) | full_text | confirmed |
| C-002 | Singh (2016) | full_text | confirmed |
| C-004 | Jeong (2020) | metadata | unverified |
| C-005 | Genco (2025) | metadata | unverified |
| C-006 | Kozawa (2014) | full_text | confirmed |
| C-007 | Stier (2018) | full_text | confirmed |
| C-008 | Borzda (2015) | full_text | confirmed |
| C-009 | Handa (2024) | full_text | corrected |
| C-010 | Austin (2024) | metadata | unverified |
| C-011 | Genco (2023) | metadata | unverified |
| C-012 | Goryca (2019) | full_text | confirmed |
| C-013 | Trovatello (2022) | metadata | unverified |

## Appendix C: Limits of this review

- The paper's refs. 15, 16, 18, 31 and 53 were not read; several hosts were blocked by the session's network settings. Statements about them are unverified.
- Refs. 30, 32, 55, 56, 58 and the two gap-value sources were read as preprints.
- Rise times and refits are the reviewer's own calculations from points read out of the figure graphics (about ±30 fs; smoothing and window affect threshold times). The refit assumes a Gaussian response of 60 fs standard deviation and the corrected rise form; it uses 1.5 ps of data, while the paper's fit may use more. The scripts are not part of this folder.
- Raw data were not available.
