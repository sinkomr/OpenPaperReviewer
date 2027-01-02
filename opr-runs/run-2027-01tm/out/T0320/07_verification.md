# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Watcharinyanon et al., Surf. Sci. 605, 1918 (2011) | metadata | could not open | — | kept unverified; D-04 stays Cannot Evaluate |
| C-007 | Zhao et al., J. Phys. Chem. C 126, 19685 (2022) | abstract (Phase 4) | could not open | — | kept unverified; B-07 stays Cannot Evaluate |
| C-011 | Shin et al., Curr. Appl. Phys. 20, 484 (2020) | metadata | could not open | — | added as unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-009, C-010 (8 sources). Record lookup (verify_citations.py): eight records match; C-008 is a Zenodo data DOI unknown to the registry queried, and its record was read from the Zenodo API. C-010 and C-011 were added in this phase because the review mentions refs. 45 and 44. The wording attached to C-002 ("DFT without correction") was narrowed to PBE-based DFT: that study does not test HSE.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-4: Fig. S7 gaps at 0, +0.015, +0.03, +0.05 | 0.24, 0.23, 0.23, 0.22 eV | 0.24, 0.23, 0.22, 0.21 eV | 900 dpi, line centres of blue pixels | no, corrected |
| E-02: Fig. S7b | slight reduction | 0.16 eV against 0.24 eV | same | no, corrected |
| C-03, I-3: dagger, Gamma | +0.04, -0.02 eV | +0.03 (0.03-0.04), -0.02 | 900 dpi EDC crop, peaks and flanks | yes |
| C-03, I-3: dagger, Y | +0.01, -0.01 eV | +0.01, -0.01 | same | yes |
| C-03, I-3: star, Y | +0.01, -0.045 eV | +0.015, -0.02 to -0.04 | same | partly, range now given |
| B-02: dagger, Gamma, data against HSE | -0.38 / -0.30 eV | -0.37 / -0.32 eV | Fig. 2 EDC; Fig. S3a overlay pixels | yes within reading |
| B-02: dagger, Y, data against HSE | -0.47 / -0.43 eV | -0.48 / -0.54 eV at the same momentum | -0.43 eV is the calculated maximum away from Y | no, corrected |
| E-03, C-01: gate charge at 8 V | 1.3-2.2e13 /cm2 | 1.33e13 to 2.21e13 | e0 er V/(e d), er 3-4, d 10-8 nm | yes |
| C-01: ref. 40 capacitance | about 4e12 /cm2 | 4.0e12 | 80 nF/cm2 x 8 V / e | yes |
| D-02: graphene Fermi crossings | 0.42 /A, 1.4e14 /cm2 | 0.417 /A, 1.38e14 | crossing separation over scale bar; n = kF^2/pi | yes |
| D-02: "0.8e14 is a linear cone with v = 1e6 m/s" | — | about 5e13 for 0.8 eV | n = E^2/(pi (hbar v)^2) | no, sentence removed |
| D-03: pocket density | 2.06e14 /cm2 | 2.06e14 | 0.36^2/(2 pi) per A^2 | yes |
| C-02: Fig. S5b at 0.05 eV | 1.6e13 | 1.61e13 | read from table | yes |

## 3. Quotations

All claim texts were matched mechanically against the paper's text by build_claims.py. Quotations used in the defence pass (pp. 9, 10, 14-16) were read in the extracted text. Source quotations for C-001, C-002 and C-005 were confirmed against the downloaded copies; the others were confirmed by their recorded text and a search of the copies.

## 4. Consistency

claims.json was built from the registry and the scrutiny blocks. Synthesis Appendix A and section 9 were updated for B-02, C-02, E-01, F-01 and F-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | Figs. 4c and S7 show added charge closing the gap, a change beyond a rigid shift, and gap closure is how topology changes | partly | kept Unsupported, Critical; confidence High to Medium, since experts may count the calculated closure as a surviving narrower form | — (no invariant or charged-state topology is computed anywhere) |
| B-02 | "Agree" between ARPES and DFT is a statement about number, ordering and dispersion of bands; 50-60 meV is ordinary | partly | verdict raised to Supported (was Partially Supported, Major) | Figs. 1e-g and S3a; the claim carries no numerical accuracy and no conclusion needs one better than the match shown |
| B-04 | Valence bands match a gapped HSE calculation, and transport (ref. 31) finds an insulator | yes | none | — |
| C-02 | The shift is stated as approximate and holes are plainly added | partly | severity lowered Major to Minor | p. 7 and p. 9 (Y cut described as nearly unchanged); hole doping stands, the density needs an uncertainty |
| C-03 | The two polarities differ in line shape and intensity, which is the asymmetry meant | yes | none; shift values updated | — |
| C-04 | The text says "suggests" | yes | none; the conclusions (p. 15) state it firmly | — |
| E-01 | Each panel is labelled with its density; the gap does shrink monotonically and close | no | verdict raised to Supported (was Partially Supported, Major) | p. 14, Figs. 4c, S7c-g; the claim is about the calculations, which show it; small size at gate densities is judged under E-03 and F-01 |
| E-03 | "Gated and dosed": Cs can supply more charge than the gate | partly | answered in the block; verdict kept | — (the Cs charge in TaIrTe4 is not measured) |
| E-04 | The paper states the limitation of the monolayer-only calculation | yes | none; Major kept because p. 15 says the renormalization is "well predicted" | — |
| F-02 | The paper says the VHS regime was not reached | yes | none; Major kept because the same paragraph draws the update regardless; C-002's support for a charge-density wave added | — |
| F-03 | With Cs, graphene takes 0.8 eV of shift against 0.1 eV in TaIrTe4, which is screening by graphene | no | verdict to Partially Supported (was Unsupported), severity Major to Minor | p. 10, Fig. 3b; screening is shown for Cs, and the sentence explains a limit of the study on which no result rests |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Computed gaps at +0.03 and +0.05 read too high; "essentially unchanged" | 0.22 and 0.21 eV; reading 0.01 eV; hole-side value added | 00, group_E, group_F, 06 | E-01, E-02, E-04, F-01 | E-01 yes (defence pass) |
| 2 | HSE offset at Y compared data with a calculated maximum at another momentum | same-momentum comparison; offsets 50-60 meV of opposite sign | group_B, 06 | B-02 | yes (defence pass) |
| 3 | Y-cut star-band shifts given as single values | +0.015 and -0.02 to -0.04 eV; noted that +8 V has the rigid-filling sign | 00, group_C, 06 | C-03, C-04 | no |
| 4 | Unsupported explanation of the 0.8e14 figure; unchecked use of Fig. S2c | removed | group_D | D-02 | no |
| 5 | Literature wording on C-002 implied it tested the paper's functional; 33 meV called DFT+U | PBE-based DFT, DFT and DFT+U | group_B, 06 | B-02, B-04, B-05 | no |
| 6 | "Gaps far below resolution" for ref. 31's correlated state, not found in the text read | removed; C-002's support for the charge-density-wave picture added | group_F | F-02 | no |
| 7 | F-01 marked blocked although it fails on its own grounds too | Blocked-by removed | group_F | F-01 | no |
| 8 | Refs. 45 and 44 mentioned without table entries | C-010, C-011 added; ref. 45 abstract read | citations, 01, group_D, 06 | D-05 | no |
| 9 | C-02 severity, F-03 verdict and severity (defence pass) | Minor; Partially Supported, Minor | group_C, group_F, 06 | C-02, F-03 | F-03 yes |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. 42; D-04, Cannot Evaluate), C-007 (ref. 37; B-07, Cannot Evaluate), C-011 (ref. 44; no finding). No Critical or Major finding and no Contradicted verdict rests on an unverified source. The Zenodo record read in this run showed access "restricted"; later requests in this phase were rate-limited.
