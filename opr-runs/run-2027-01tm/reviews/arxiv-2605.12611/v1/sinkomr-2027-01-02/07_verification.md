# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Koc et al. 2014 [27] | metadata | could not open (repository copy refused by session network policy) | — | stays unverified; D-08 stays Cannot Evaluate |
| C-011 | Erratum to [13] (added in this phase) | metadata | could not open (not attempted beyond the record; background notice only) | — | listed as unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010 (9 sources). Record lookup: 11 of 11 match. Quotations for C-001 to C-005 and C-010 were matched against the copies read; C-006 to C-008 against the OpenAlex abstracts. [26] was read in full here (arXiv:2010.07601) and its entry updated.

## 2. Numbers

Scripts were re-run or reimplemented. "Second set" is an independent digitization of Fig. 2B,C made in this phase (tracks followed by eye, refined by ring matching; 384 points).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 1, transfer matrix | follows Eqs. S2–S11 | matches the plotted fit to 0.03–0.12° rms | model from Table 1 against the solid curves of Fig. 2B,C | yes |
| Topic 1, digitized points | on measured markers | 288 used; against the hand-followed tracks, rms 0.15–0.36° (Ψ), 0.44–0.49° (Δ); a few points over 1° | overlay on the embedded raster | yes, within the scatter |
| Topic 1, Table 1 / Table S1 | 219 / 402 | 218.5 / 402.3 | realfit.py re-run | yes |
| Topic 1, refits | 167, 178, 211, 234, 216, 214 | 167.3, 177.9, 211.1, 234.3, 215.9, 213.7 | realfit.py, robust.py re-run; own fitter, more starts: 166.0, 177.1, 211.1 | yes |
| Same, second set | — | Table 1 287; best 227; metallic εc 276; no Type-II 271; no hyperbolicity 317; none at 1.9–2.6 eV 243 | own fitter | same ordering for Type-II |
| C-01, I-3 | "a fit with no hyperbolicity" does as well | that fit is Type-I above 1.45 eV; forbidding every window gives 217 (first set), 317 (second) | penalized refits | no; corrected |
| E-02, I-2 | \|R\| 97, 1.6×10³, 158, 41 | 96.5, 1550, 157.7, 41.2 | Table 1 | yes |
| D-02, I-1 | Re εc ≤ +1.4; Re εab −0.9 to −3.1 | +1.37; −0.84 to −3.10 | Table 1, 1.93–2.6 eV | yes (−0.8 at the low end) |
| D-01 | zeros at 0.780, 1.435 eV | 0.779, 1.434 | Table 1 | yes |
| Fig. 3A bands | c lower edge > 0 at 0.95–1.34 eV | same | figure reading | yes |
| E-01, E-04 | Q 2.81, 1.7, 1.5, 0.59; 0.09, 0.35 | 2.81, 1.69, 1.51, 0.59; 0.09, 0.35 | Table 1 | yes; "monotonic" holds only below about 1.9 eV, reworded |
| C-09 | 0.444 | 0.444 (200 nm), 0.446 (59 nm) | normal-incidence transfer matrix | yes |
| C-09, Topic 3, substrate | agrees to 0.01 | bare SiO2/Si at 635 nm: 0.133 (300 nm), 0.188 (285 nm); bare Si 0.35 | same; checked by hand for 300 nm | no; corrected |
| C-08 | 0.91–0.94 | 0.909–0.941 | Table 1, 59 nm, 0.1–0.5 eV | yes |
| A-02 | within 0.6 % | −0.58 %, +0.21 % | 3.43/3.45, 9.37/9.35 | yes |

## 3. Quotations

All 36 claim texts were matched against the paper text: 35 exact. C-04 was checked by hand (p. 4; "in-plane" is split across lines) and is verbatim.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. No mismatch remains between blocks, synthesis table and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | Table 1 gives Type-II at 1.9–2.6 eV | yes: both bands span zero; DFT and refits | none; forbidding the window fits better than Table 1 (186 against 219; 243 against 287) | — |
| E-02 (Critical) | Even the band's lower end gives \|R\| near 8, so anisotropy is large | partly | answered: fits with metallic εc match about as well as Table 1 and give \|R\| below 1 | — |
| C-01 | Best fits keep the paper's near-infrared signs | yes | answered with evidence; summary reworded | — |
| B-03 | SI S5 states smaller c-axis matrix elements | yes: none are shown | none | — |
| C-03 | The paper states the differences and claims qualitative agreement | no | verdict lowered to Partially Supported, severity to Minor | p. 4, "notable difference between experiment and theory"; p. 5, "qualitative agreement". Conclusions resting on it are judged in D-04 and D-07 |
| C-05 | Best fits and DFT give less c-axis free-carrier response | no | verdict lowered to Partially Supported; Major kept | Table 1; Fig. 2F (DFT σc below σab, 0.2–0.8 eV). The reduced weight is suggested; the delayed onset and transport are not shown |
| C-08 | Data are noisy and show a metal, as the text says | partly | verdict changed from Contradicted to Unsupported; confidence Medium | Fig. S5C ±σ shading (gap about 2σ) and SI S4, p. S20 (metallic character, kept in C-04) |
| C-09 | 0.35 is near DFT's 0.38 | yes | none; substrate finding added | — |
| D-01 | All best fits give the window | yes | answered with evidence (numbers corrected); Major kept | — |
| D-03 | Fits and DFT agree near 1 eV | yes | none | — |
| D-04 | DFT shows an SOC-created window | yes | none | — |
| D-09 | The sentence says "suggests" | yes: no mode calculation; visible part fails | none | — |
| E-01 | εab is well determined, so Q is too | yes: the edge is not | none | — |
| E-04 | "Visible" is loose wording for low energies | yes: 0.78 eV is near-infrared and the claim is about visible energies | none | — |
| E-05 | Anisotropy near 0.8 eV is real in the fit | yes, E-02 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A metallic-εc fit was called a fit with no hyperbolicity | "no Type-II window"; second-digitization and restricted-fit numbers added | group_C, group_D, 05, 06 | C-01, D-01 | no |
| 2 | The bare-substrate check was praised; its simulated value does not recompute | finding added; praise removed | group_C, 05, 06 | C-09, D-03 | no |
| 3 | C-03 rated Contradicted, Major | Partially Supported, Minor | group_C, 06 | C-03 | yes |
| 4 | C-05 rated Unsupported; evidence omitted that best fits give a small c-axis Drude weight | Partially Supported; text corrected | group_C, 06 | C-05 | yes |
| 5 | C-08 rated Contradicted on a gap of about 2σ | Unsupported, Medium | group_C, 06 | C-08 | yes |
| 6 | E-06: Fig. 4 does not contradict "higher energies where losses are significant" | Partially Supported, Medium | group_E, 06 | E-06 | yes |
| 7 | Q called monotonic over the whole range | "across the near-infrared" | group_E, 06 | E-01 | no |
| 8 | [26] read only as abstract; [13] erratum missing from the table | [26] read in full; C-011 added | citations.json, 04_references, group_D, 06 | D-08 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 ([27]) in D-08 (Cannot Evaluate); C-011, a record notice on [13] that no finding rests on.
