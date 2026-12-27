# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Nam et al., Nanotechnology 22, 415203 | metadata | could not open (record confirmed, text not opened) | none | keep as unverified; reference triage only |
| C-009 | Born and Wolf, Principles of Optics | none | could not open | none | keep as unverified; no verdict rests on it |
| C-010 | Liu et al., PRL 114, 036601 | metadata | could not open (record confirmed, text not opened) | none | keep as unverified; reference triage only |
| C-011 | Szafran, PRB 84, 075336 | metadata | could not open (record confirmed, text not opened) | none | keep as unverified; reference triage only |

Valid: C-001 to C-007 (7 sources). Records of all ten sources with an identifier match the public record. During this phase a DOI first typed for C-006 resolved to a different work; it was found by the record check and replaced with the correct DOI before citations.json was finalised. The review text had given no DOI, so no statement was affected.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, methods: Fourier resolution | about 56 nm | 54-56 nm | π/∆kF with ∆kF = 56-58 µm⁻¹ (Fig. 2d, -133 to -77) | yes |
| C-05: length change that moves fringes | 14 and 27 nm | 13.7 and 27.3 nm | π/(2 × 115 µm⁻¹), π/115 µm⁻¹ | yes |
| C-04: spectrum peaks | 450, 500, 540 nm | 450, 500, 537 nm; mean 496 nm | pixel positions against the 0 and 1000 nm ticks | yes |
| C-04, C-05: stripe drift (new) | within about 5 µm⁻¹ | 4-6 µm⁻¹ | column of the extremum, row by row, four stripes of Fig. 2d; noisy. 5/100 × 0.5 µm ≈ 25 nm | used as an approximate bound |
| D-02: η Vtip | 0.7 at 7 V, 1.0 at 10 V | 0.7, 1.0 | 0.1 V⁻¹ × V | yes |
| D-02: local term from lever arm (new) | 0.2-0.3 of EF at 7 V | 0.18-0.31 | 0.28 × 7 = 1.96 V mean; /0.345 = 5.7 V peak; extra 3.7 V on offsets 7.0-9.4 V; √(1 ∓ 3.7/offset) - 1 | yes; rests on R = 430 nm and one lever arm |
| D-02: transverse momentum (new) | about 0.5 kF | 0.56 kF | 530 nm × 0.65 × 0.7 kF / 430 nm | yes |
| E-03: contour elongation | 2.1 and 1.5 | 2.10 and 1.47 | numerical average of the Lorentzian over 3 × 0.53 µm | yes |
| E-03: average over peak | about 0.35 | 0.345 | same integral | yes |
| B-07: DC against lock-in G | about 45 % | 43-46 % | 105/72 and 115/79 | yes |
| B-05: Isw·Rn | 52.7 and 46.8 µV | 52.7, 46.8 µV | 225 nA × 25813/110.2 Ω; 193 nA × 25813/106.5 Ω | yes |
| C-01: CNP slope | 0.28 V/V | 0.28 | (10.4 - 4.8) V / 20 V | yes |
| A-03: density per volt | 6.0 × 10¹⁰ cm⁻² V⁻¹ | 5.99 × 10¹⁰ | 8.2 × 10¹¹ / 13.7 | yes |

## 3. Quotations

All 33 claim texts were matched against the raw text extraction: 30 exact, 3 as words only (B-07, D-01, F-02; symbols and line breaks), none missing. B-07 and F-02 were compared by eye with the layout text and agree apart from the marked ellipses. Other quoted phrases from the paper in the scrutiny blocks were matched mechanically; no misquotation found.

## 4. Consistency

Before the defence pass, the blocks and the synthesis table agreed (no claims.json existed yet). claims.json was built from the registry and blocks with build_claims.py; the synthesis table, group counts and headline table were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Major) | The stripes of Fig. 2d stay nearly in place over 20 V, so Lc barely changes, whatever the broad FFT peaks show | no | severity lowered to Minor; verdict kept (the quoted value and uncertainty still do not match Fig. 2f) | Fig. 2d, right half; p.6 "no relevant variations". Little variation is supported, so no conclusion changes |
| C-05 (Major, Unsupported) | A length change big enough to tilt one stripe family would tilt the others too | no | verdict raised to Partially Supported, severity Minor; blocked-by C-04 removed | Fig. 2d and Fig. 2c. The exclusion holds for a uniform change although the FFT argument does not establish it |
| C-07 (Major, headline) | The sentence claims only that a local perturbation gives oscillations at fixed kF; crossings rule out a global gate, and non-uniform gating is itself local | no | verdict raised to Supported, severity removed | p.6 with Fig. 2c (crossings, contrast with refs. [21, 22]) and Fig. 2d. The mechanism is judged under D-05 |
| D-02 (Major) | For Klein-collimated modes ky is linear in the potential, so the linearization holds even at ratio 0.7 | no | answered with evidence: straight paths and kx conservation fail at that amplitude, and the lever arm implies a smaller term. Severity kept; confidence High to Medium | — |
| D-03 (Major) | The main harmonic and broad envelope agree, and the authors note finer oscillations | partly | none; mismatches near 0 V are in the main harmonic itself | — |
| D-05 (Major, headline) | The paper defines lensing as the phase modification (p.6), so no focusing need be shown | no | block and I-2 reworded to say so; severity kept, because the identification still rests on an uncalibrated model with partial agreement and no comparison model | — |
| E-03 (Major) | The paper says the local term makes patterns deviate from the equipotentials; the average term still gives closed rounded curves | no | severity lowered to Minor | p.7, "deviate from the equipotential curves". The explanation survives with "rounded ovals" for "circular"; observation B-01 does not depend on it |
| E-04 (Major) | Same colour scale; vertical structure and central reduction are reproduced | yes | none; arcs and streaks are not reproduced | — |
| F-01 (Major, headline) | The sentence is hedged ("indicate", "consistent with"), and FP modulation of Ic is established [40, 41] | partly | block revised: the hedged part is granted; narrowing now rests on "this mechanism" (blocked-by D-05). Confidence High to Medium. Severity kept by the headline rule | — |
| F-02 (Major) | The tip changes the phases of electrons and holes; [41] links Ic oscillations to FP transparency | partly | answered in the block: that link does not support the closed-loop argument. Severity kept | — |
| F-03 (Major, Unsupported) | It is a closing outlook; the tip modulates this junction in both regimes | no | verdict raised to Partially Supported, severity Minor; blocked-by F-02 removed | Figs. 1c, 1e and p.9. No result or headline conclusion changes if the sentence is limited to this junction |
| F-04 (Major, headline) | A tunable local gate that shifts phases is what the paper calls a lens (p.6) | partly | none; "establish" inherits D-05 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Cavity-length findings ignored the stripe positions in Fig. 2d | rewritten as above | group_C, synthesis, methods | C-04, C-05 | yes (C-05) |
| 2 | C-07 judged on more than the sentence claims | rewritten; I-2 narrowed to D-05 and F-04 | group_C, synthesis, methods | C-07, C-06 (alternatives) | yes |
| 3 | D-02 omitted that the linear phase is valid near normal incidence, and left the electrostatic amplitude open | both added | group_D, synthesis, methods | D-02 | no |
| 4 | D-01 said L in Eq. 3 had no value; the paper gives L = 600 nm for the junction, and the ambiguity is between L and Lc | reworded | group_D, synthesis, methods | D-01 | no |
| 5 | D-05 did not say that the paper defines lensing as the phase shift | added | group_D, synthesis | D-05 | no |
| 6 | E-03, F-01, F-02, F-03 as in the defence pass; E-03 also now notes that observed arcs are somewhat wider than tall | rewritten | group_E, group_F, synthesis | E-03, F-01, F-02, F-03 | yes (F-03) |
| 7 | Reference file for [50] said "same device"; only the junction dimensions are known to match | reworded | ref_50 | none | no |
| 8 | Sources listed in the triage had no citations entry | C-008 to C-011 added as unverified | citations.json, synthesis | none | no |

Severity changes: C-04, C-05, E-03, F-03 Major to Minor; C-07 Major to none. Major findings went from 12 to 7.

Final sweep: after corrections, no source is marked as an error, and no statement in the phase files rests on an unverified source.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 to C-011 (refs. [22], [56], [57], [58]). No claim verdict rests on them; they appear in the reference triage, and [56] is noted in D-05 as not opened.
