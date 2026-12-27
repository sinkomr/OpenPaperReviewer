# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Ohtomo and Hwang, corrigendum, Nature 441, 120 | metadata | could not open (record confirmed only) | none | kept as unverified; the words "affects nothing here" removed from the synthesis |

Valid: C-001 to C-006 (6 sources). Each quotation was found in the opened file (C-001, C-002 and C-004 by hand or in reading-order text, because of two-column layout). C-001 and C-004 matched the arXiv record with `verify_citations.py`; C-002, C-003, C-005 and C-006 timed out or were rate limited there and were confirmed from their arXiv abstract pages. One qualification was added for C-001: its statement on late rare earths does not name Eu2+.

The paper references listed in Phase 1 with a record check only are reading-list entries; no finding rests on their content.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, C-08: Fig. 5d, +80 V, 1189 eV | 0.116 | 0.116 | p=−0.0917, q=−0.0226 (plot units); 2q/(5p−3q)=0.0452/0.3907 | yes |
| C-07: −80 V, 1189 / 1165 eV | 0.007 / 0.07 | 0.007 / 0.067 | p=−0.0838; q=−0.0015 / −0.0127 | yes; Fig. 5f plots 0.025 |
| C-08, C-11: Fig. 5c P↑, 1189 / 1165 eV | 0.057 / 0.10 | 0.058 / 0.097 | p=−0.0862; q=−0.0115 / −0.0183 | yes |
| C-08, C-11: Fig. 5c P↓, 1189 / 1165 eV | 0.00 / 0.07 | 0.000 / 0.068 | p=−0.0829; q=−0.0001 / −0.0127 | yes |
| C-08: "matching no 0 V point" | mismatch | offsets 0.02–0.04; contrast 0.058 against 0.060 (loop and higher-statistics) | 0.095−0.035; 0.080−0.020 | incomplete; contrast now stated |
| C-09: p and 5p−3q, +80 against −80 V | +8%, −7% | +9%, −6% | 0.0917/0.0838; 0.3907/0.4145 | close; corrected |
| Pre-edge uncertainty at −80 V (new) | — | about ±0.02 in the ratio | SI Fig. S1 band, rendered at 200 dpi, read as q ≈ −0.0014 to +0.0003, p ≈ −0.017 | added |
| C-12: Fig. 5e colours | blue 1.60, cyan 1.53; loop P↓ 1.58, P↑ 1.51 | same | rendered at 400 dpi; caption gives blue = P↑ | yes |
| D-01: Fig. S4 | legend and caption swapped; 0.012 against 0.009 | swapped; blue about 0.012, red about 0.009 peak to peak | rendered at 300 dpi | yes |
| D-07: ⟨Lz⟩ = 0 | zero | zero | the potential is spin independent and axial (the listed d–f pairs keep m), so from 4f7 (M_L=0) only M_L=0 is reached; ⟨L M|Lz_f|L M⟩ ∝ M = 0 | yes |
| D-09: moment per carrier | 18 µB | 17.7 µB | 2/(3.905 Å)² = 1.31×10¹⁵ cm⁻²; ×0.135 = 1.77×10¹⁴; /1×10¹³ | yes; now stated as a test of literal transfer only |
| B-02, B-07: Table I | ∆t2g, ∆eg | all ten rows agree | ∆eg=4Ds+5Dt; ∆t2g=3Ds−5Dt; ETO t2g change 14 against √2×6=8.5 meV | yes |
| D-08 | 0.75 µB | 0.75 µB with Eq. (3); 0.375 µB with the SI Note 5 formula | ∆=2η/√3 gives ∆/√(∆²+4η²)=0.5 | yes; SI factor of two added |
| D-10 | 0.44, 0.25 µB | 0.44, 0.25 µB | Eq. (3), η=0.2, ∆=0.4 and 0.6 eV | yes |

Pixel readings depend on which background and upper limit the authors used; they describe the plotted curves, not the raw data.

## 3. Quotations

All 48 claim texts were matched against the paper and SI text with `build_claims.py --paper`: 43 exact, 1 as words only (D-07), 4 not found (A-04, A-05, B-07, D-08). The five were checked by hand and are verbatim; figures, line breaks and symbols split them in extraction (D-08's symbol K checked on the rendered SI page).

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis appendix was regenerated from it for verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | caution is stated; yield detection chosen for good reasons; self-absorption is small | yes | none | — |
| C-14 (and E-04) | a fixed yield error cancels between states; q changes far more than p | no | answered in C-14 and I-1: supports a gate-dependent signal, not its meaning; Critical kept | — |
| D-09 | orbital moment is not conserved; ab-initio hybridization; Eu5d follows filling | partly | answered; carrier estimate downgraded to a side check; Critical kept on D-06 and D-07 | — |
| E-02 | XLD occupancy plus Fig. 6a imply a Ti moment change | no | answered: inference, not demonstration | — |
| A-07 | drain current and self-absorption arguments are sound | yes | none | — |
| B-02 | Sec. II.A narrows the fit statement to eg; amplitude is also reported | no | verdict lowered (Contradicted to Partially Supported); severity lowered (Major to Minor) | Sec. II.A, p.5 ("larger splitting between in-plane and out-of-plane eg orbitals below the FE-Tc"); the splitting conclusion holds for eg and no headline claim uses the t2g temperature change |
| B-08 | switchable part added to a fixed confinement dipole | partly | answered; confidence High to Medium | — |
| B-10 | transport and Fig. 6 place P↑ beyond the Lifshitz point | partly | answered | — |
| C-06 | ±80 V data show the same differences | no | answered | — |
| C-07 | authors' upper limit is above 1189 eV | partly | answered; confidence High to Medium | — |
| C-08 | remanent contrast agrees with Fig. 5f | no | text corrected; verdict and severity kept | — |
| C-09 | the claim is only one of size, and Fig. 5e shows it | no | verdict lowered (Unsupported to Partially Supported); severity lowered (Major to Minor) | Sec. II.B, p.7, Fig. 5e and SI Fig. S2; the few-percent size holds and no headline claim rests on the spin change |
| C-10 | plotted values vary by far more than 50% | yes (blocked by C-04) | none | — |
| C-11 | null at the stated upper limit | partly | answered; confidence High to Medium | — |
| C-12 | a colour slip; Fig. 5f agrees with the labels | partly | severity lowered (Major to Minor) | Fig. 5f and caption; the orbital conclusions rest on panel f, so correcting panel e leaves them as written |
| D-01 | caption, SI Note 3 and main text agree; only the legend differs | no | verdict lowered (Unsupported to Partially Supported); severity lowered (Major to Minor) | SI Fig. S4 caption, SI Note 3, Sec. III p.8; a legend correction leaves the statement as written |
| D-04 | drain current, self-absorption, pre-edge line and Eu3+ are addressed | partly | verdict lowered (Unsupported to Partially Supported); severity kept | Sec. II p.3, SI Notes 1 and 4 |
| D-05 | the claim is about shape; the axis is labelled; offset attributed to spin-orbit coupling | no | verdict lowered (Contradicted to Partially Supported); severity kept | Sec. III p.9, Fig. 6a,b; the shapes agree, the common origin of the offset does not follow |
| D-07 | a model with field and spin-orbit coupling could give a projection | yes | none | — |
| D-10 | values are offered as reasonable estimates | yes | none | — |
| E-03 | transport coupling was reported earlier | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 called contradicted on a 1.6-error difference, ignoring p.5 | Partially Supported, Minor | group_B, synthesis, claims | B-02 | yes |
| 2 | C-08 and I-3 said Fig. 5c matches nothing in Fig. 5f, without the agreeing contrast or the background uncertainty | contrast and uncertainty stated | group_C, synthesis, methods | C-08 | no |
| 3 | D-05 said the axis hid the offset and called the claim contradicted | Partially Supported | group_D, synthesis | D-05 | yes |
| 4 | D-01 treated the colour conflict as undecidable | Partially Supported, Minor | group_D, synthesis | D-01 | yes |
| 5 | D-04 gave one Unsupported verdict to a partly supported claim | Partially Supported | group_D | D-04 | yes |
| 6 | C-09 and C-12 rated above what the findings do | C-09 Partially Supported, Minor; C-12 Minor | group_C, synthesis | C-09, C-12 | C-09 yes |
| 7 | Carrier estimate presented as decisive | caveat added | group_D, synthesis, methods | D-09 | no |
| 8 | SI Note 5 formula differs from Eq. (3) by a factor of two, not noticed | added | group_D, synthesis | D-08 | no |
| 9 | Corrigendum cited without a table entry and said to affect nothing | C-007 added as unverified; wording changed | citations, synthesis | none | no |
| 10 | Pixel percentages in C-09 slightly off; C-07, C-11 confidence too high | updated | group_C | C-07, C-09, C-11 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007, the statement that reference [1] has a corrigendum (record only). No verdict rests on it.
