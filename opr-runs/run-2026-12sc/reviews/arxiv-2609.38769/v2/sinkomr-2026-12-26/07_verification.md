# Verification log

Done in a fresh context: yes
Web access: yes (several hosts refused by the network settings)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Janssen et al. 2023 (J23) | metadata | could not open | — | keep marked unverified; F-01 keeps its convention caveat, E-03 stays Cannot Evaluate |
| C-008 | Gao et al. 2008 | metadata | could not open | — | keep; no verdict rests on its content |
| C-009 | Nie et al. 2022 | metadata | could not open | — | keep; E-04 rests on C-006 |
| C-012 | R. Nie thesis 2023 | none | could not open | — | keep marked unverified |
| C-013 | Zmuidzinas 2012 | none | could not open | — | keep; F-07 does not rest on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-010, C-011 (8 sources). Their recorded quotations were matched by program against the downloaded copies (all found). Record lookup: 8 match, 4 differ only in year (preprint or posting year against journal or conference year), 1 has no identifier. No source was cited without a table entry. For C-005 the journal volume and pages were not confirmed and were removed. C-010 was reread for the D-08 finding.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, I-1: LW line, floor line | 1.54e-17, 1.10e-17 | 1.54e-17, 1.10e-17 | pixel positions on a 300 dpi render, log axis | yes |
| D-08, I-1: photon noise at 206 fW | 1.97e-17 | 1.97e-17 | sqrt(2 h 0.81 THz x 206 fW x 1.17/0.67) | yes |
| D-07: floor share, amplitude excess | 23%, 1.16 | 23.3%, 1.16 | (1.1/2.28)^2; 2.28/1.97 | yes |
| F-01: ratio to single-pixel value | 3.1; about 10; 38%; 8.8e-18 | 3.14; 9.9; 38%; 8.75e-18 | 1.1/0.35; squared; (1.1/1.79)^2; 3.5e-18/0.4 | yes |
| B-03: dQ deficit | 40-55% | 43% at 280 mK, 54% at 250 mK | 1-1.77/3.08; 1-0.48/1.05 | yes |
| B-03: 2 S1/S2 | 0.18; data 0.08-0.10 | 0.180; 0.096 at 280 mK | S1, S2 at 0.7 GHz, 250 mK; 1.77e-5/1.84e-4 | yes |
| Summary: model against ten medians | about 3% | 0.968-1.017 | medians / sqrt(K^2 + photon term) | yes |
| E-01: efficiency range | 0.64-0.71 | 0.64-0.72 | solve for eta at 45 fW to 1.9 pW | no, corrected |
| E-01: sensitivity to eta_pb 0.4-0.8 | +11/-5% | +12/-2% | (1+0.122/eta_pb)/1.17 | no, corrected |
| C-05: band power above TM01 | 16% at 5.5 K, 25% at 8 K | 16%, 25% | Planck integral, flat transmission 0.70-1.07 THz | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text by program: 40 exact, none mislocated among those of the Major findings.

## 4. Consistency

The program check found no difference in verdict, severity or confidence between blocks and registry. `claims.json` was built from them after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Secs. III and V report the weak dQ and offer causes; the sensitivity result does not use the thermal model | yes: the abstract and Sec. VI still state consistency without exception | none | — |
| D-08 | Fig. 5 draws the limit; photon noise alone exceeds it, so it limits detector noise, and the floor and lowest-load distribution lie below it | partly | answered with evidence; severity kept Major, because the caption puts the specification on the floor line, where about half would fail, and no count is given | — |
| A-05 | Sec. III claims full spatial and frequency coverage; Secs. V and VI call the cut conservative and defer full-array statistics | yes: the conclusions still call the subset representative and Sec. III selects partly for ease of characterization | none | — |
| F-01 | responsivity matches J23 (Fig. 3); medians follow photon scaling (Fig. 5); reference [5] reports comparable Sxx | partly | added the Sxx evidence; severity kept, since noise is not compared like for like and only the isolated subset is shown | — |
| F-02 | Sec. II C states the added chain; Sec. IV B states simultaneous readout as the aim | partly | wording answered with Sec. IV B; severity kept, since tone count and the excluded resonators are not shown | — |
| F-04 | Sec. V names three failure modes and bounds degraded Q below 2%; the no-redesign conclusion does not need the attribution | no | severity lowered Major to Minor; verdict unchanged | Sec. V, p. 6, and Fig. 5: the distribution is narrow at all loads, so the few outliers leave the conclusion standing whatever their cause |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Efficiency range 0.64-0.71 | 0.64-0.72 | group_E | E-01 | no |
| 2 | eta_pb sensitivity +11/-5% | +12/-2% | group_E | E-01 | no |
| 3 | D-08 omitted that the line must be a detector-noise limit and that most low-load detectors pass it; C-010's qualitative requirement was missed; "never given a value" ignored the plotted line | rewritten | group_D, 05_methods, 06_synthesis, citations | D-08 | no |
| 4 | F-01 omitted the comparable Sxx reported by the same source it quoted | added | group_F, 06_synthesis, citations | F-01 | no |
| 5 | F-02 did not mention the Sec. IV B statement on simultaneous readout | added | group_F | F-02 | no |
| 6 | F-04 severity too high | Major to Minor; moved to minor points | group_F, 06_synthesis | F-04 | no (severity only) |
| 7 | Synthesis said items 1-3 cover the Major findings | items 1-5 | 06_synthesis | — | no |
| 8 | Unconfirmed volume and pages for C-005 | removed | citations | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (J23 curves as plotted, the 40% efficiency, the convention behind 3.5e-18 as quoted in C-005); C-008 (TLS spectral shape, D-03); C-009 (original source of the 90% absorption, E-04, supported through C-006); C-012 (up to 30% waveguide loss, E-02); C-013 (part of the support cited for F-07).
