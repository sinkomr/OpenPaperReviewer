# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Sugawara et al. 2016 (ref. 15) | abstract | error: recorded quotation read "below", the abstract reads "above the CDW-transition temperature" | other | patched in place; B-05 unaffected (about 200 K stands) |
| C-012 | Shtepliuk et al. 2017 (ref. 31) | metadata | could not open | | stays unverified; MDPI and urn.kb.se refused by the proxy |

Valid: C-001, C-003 to C-011 (10 sources), and C-013, added in this phase for the preprint arXiv:1806.00197 that E-04 relied on without an entry of its own. Records: 12 of 12 DOI/arXiv lookups matched (C-001 to C-012). Recorded quotations were found in the local preprint texts (C-005, C-008 to C-011) or the OpenAlex abstracts (C-001, C-003, C-004, C-006, C-007). For ref. 21 (C-001), arXiv and the OSTI record were tried again; no open full text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04: Fig. 4h peaks (cycles per field) | 15.7–16.4 | 15.7, 16.2, 16.3 | own FFT of the embedded panel | yes |
| C-04: amplitude over local background | half-order 11–37; 1×1 2–7; 4e 47–77 | 11.5–36.5; 2–7; 47–77 | script rerun; own FFT with another background definition also finds the half-order peaks far above it | yes |
| C-04: field and period | 9.93 nm; 0.71 nm | 10.0 nm; 0.72 nm | bar 52 px = 2.0 nm, panel 262 px; (2/√3)×10.0/16.1 | yes, within reading error |
| C-04: 4e lattice period | 0.36 nm | 0.36–0.37 nm | (2/√3)×10.0/31.8 | yes |
| C-04: 4h 1×1 / half-order power | not stated | 0.3–2% | peak power at 2k over k, three directions | added |
| C-01, C-05: Fig. 3d (−0.1 V) vs 4g | NCC 0.97 | 0.96 raw (subpixel aligned), 0.90 high-passed; visually identical including a scan-line glitch | own correlation; next best non-4g panel ≤0.15 | yes |
| E-03 | 1.0 and 0.8 eV | 1.0 and 0.8 eV | 5.3−4.3; 5.3−4.5 | yes |
| D-03, D-04 | 0.14 and 0.23 eV | 0.14 and 0.23 eV | 0.43−0.29; 0.66−0.43 | yes |
| C-04: STO(111) surface period | 0.55 nm | 0.552 nm | √2×0.3905 | yes |

The image checks used the compressed panels embedded in the PDF. Other readings of Fig. 4h: a wrong scale bar (field about 5 nm) would make it a 1×1 lattice and remove the contradiction; the weak 2k components can be second harmonics, so they do not exclude this. A second layer would also give 2×2 but would not fit the caption. A search for a match of 4h as an enlargement of another panel was not made. For Fig. 3d and 4g, resampling (206 and 262 px versions) does not undo the identity.

## 3. Quotations

All 32 claim texts were matched by script against the paper's text: 27 exact, 2 as words only (E-01, F-01), 3 not found (B-01, B-04, C-04, where extraction drops "×"). The five were checked by hand and are verbatim. Page locations of the Critical and Major claims were checked by hand; none wrong.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after the changes; the synthesis table was updated to match. No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 (Critical) | Growth mode, decomposition temperature, doping and moiré converge on a strong interface | yes, I-1 | none | — |
| C-01 | The as-grown film shows no 2×2 order in Figs. 3d and 4e | partly | confidence Medium; noted that all of Fig. 3d is the field of 4g | — |
| C-04 | The 4h scale bar is wrong and it shows the 1×1 lattice | no: the review said neither reading supports the sentence, which is false | block and I-2 rewritten; confidence High to Medium | Fig. 4h scale bar and caption are what the paper gives, so the verdict stands as published |
| C-05 | Panels 4e and 4g were exchanged | yes, I-3 | none; after an exchange the 480 °C text would still not match its panel | — |
| C-08 | Arrows in 4h mark the moiré | yes | none | — |
| D-01 | Observed during growth and annealing; details omitted | yes | none | — |
| D-05 | Ref. 30 reports bond strengthening on annealing | no | answered: that is a Ti–O bond tied to electron–phonon coupling in FeSe/STO, not to transfer; D-05 summary reworded | — |
| D-06 | Carrier density changes while the CDW stays suppressed | yes | verdict kept; wording no longer leans on 4h | — |
| E-02 | Bending follows from the work functions | yes | numbers for ref. 30 made explicit | — |
| E-03 | Graphene's low density of states limits transfer | yes | confidence High to Medium: the contradiction rests on reading the peak shift as doping (D-04, only partly supported) | — |
| E-04 | Screening by the first layer is expected | yes | source entry added | — |
| F-01 | Decomposition and spectra also indicate bonding | yes | none | — |
| F-03 | Doping suppression is shown in monolayers, so only the substrate is misstated | no | severity Major to Minor | Abstract (sixth sentence) and Summary (p. 10): the conclusions rest on the paper's own growth-mode, stability and doping comparison, not on a prior STO study; p. 9 states overdoping only as "can be due to", and ref. 21 does report suppression by doping |
| F-04 | Substrate and thickness visibly switch the CDW | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said neither alternative reading of 4h supports the sentence, and that weak 1×1 peaks argue against a wrong scale bar | Both statements corrected; wording now "as scaled" | group_C, group_D, group_F, synthesis | C-04, C-01, D-06, F-02 | no; confidence of C-01 and C-04 to Medium |
| 2 | All four Fig. 3d biases share the field of 4g; not reported | Added | group_C, synthesis | C-01, C-05 | no |
| 3 | C-002 misquote | Replaced | citations.json | B-05 | no |
| 4 | Preprint used in E-04 had no citation entry | C-013 added | citations.json, group_E, ref_23, synthesis | E-04 | no |
| 5 | Ref. 30 bending compared with an unstated work-function difference; its bond-strengthening statement omitted | Stated | group_D, group_E, ref_30, synthesis | E-02, D-05 | no |
| 6 | F-03 severity | Minor; moved from main problems to minor points | group_F, synthesis | F-03 | severity only |
| 7 | B-06 confidence High on abstracts only | Medium | group_B, synthesis | B-06 | no |
| 8 | E-03 confidence | Medium | group_E, synthesis | E-03 | no |
| 9 | Section 8 tied the Critical finding to item 1, which settles I-2 and I-3 | Corrected | synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. 31), the 4.30 eV work function of bilayer graphene (E-01; also used in E-03 as the paper's own number).
