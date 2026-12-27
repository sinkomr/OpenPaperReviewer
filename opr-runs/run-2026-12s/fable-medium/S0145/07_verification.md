# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

How each was checked in this phase:

- A search of every phase file for citation ids, DOIs and arXiv numbers found no outside source without an entry in `citations.json`. The DOI 10.1021/acsnano.8b03153 in `01_checklist_and_references.md` is the paper's own reference [9] as printed in its bibliography file, reported there as having no registry record; the review does not rely on it.
- Records: the scripted lookup matched C-001, C-002, C-004, C-005 and C-006 and failed for C-003 (HTTP 429). C-003 was then confirmed by a direct Crossref request (Ahmad, Srivastava, Das; J. Phys.: Condens. Matter 32, 415606; 2020). The arXiv listings of 1408.0379, 2008.03005, 2005.04634 and 1307.6667 each carry the DOI recorded for C-001, C-002, C-003 and C-006, so the preprints read are the cited works.
- Content: the recorded quotation of each source was searched in the saved full text. C-003 and C-006 match exactly. C-001 and C-002 match by hand: the sentences run across figure labels in the two-column text. For C-003, which the size comparison in C-01 and I-2 leans on, Table 3 (uniform strain: 4.76 µB at −6%, 4.96 at −1%, 5.0 at 0%, 5.01 at +1% to +4%, 5.10 at +6%) and Table 4 (tetragonal distortion: 4.96 to 5.01 µB) were read again. For C-001: λ = 14 × 10^-6, E = 243 GPa and Ms ≃ 820 emu/cm^3 were found again. C-004 was fetched again from Crossref (abstract only; the publisher host is blocked); its abstract concerns the anomalous Nernst effect of Co/Pt multilayers and does not mention saturation magnetization or Heusler alloys. C-005: the saved open-access HTML has no occurrence of "Heusler".
- No Critical severity and no Contradicted verdict rests on an outside source; the Critical finding (D-10) rests on locations in the paper and its SM.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, D-10, I-1: model magnetization at zero strain | 4.0 × 10^5 A/m | 3.99 × 10^5 A/m | cell volume a³/4 = 5.69³/4 = 46.05 Å^3; 1.98 × 9.274 × 10^-24 / 46.05 × 10^-30 | yes |
| D-07, I-1: measured over model Ms | 2.6 | 2.56 | 10.22 × 10^5 / 3.99 × 10^5 | yes |
| A-02, D-07, I-1: measured Ms per formula-unit volume | 5.08 µB | 5.08 µB | 10.22 × 10^5 × 46.06 × 10^-30 / 9.274 × 10^-24 | yes |
| A-02, I-1: moment per transition-metal atom | 2.69 µB (3.07 at −0.25%) | 2.69 (3.07) | 5.08 / 4 / 0.471; with 11.65 × 10^5 A/m: 5.79 / 4 / 0.471 | yes |
| D-07: model high-moment state | 6.3 × 10^5 A/m, "below every measured value but one" | 6.32 × 10^5 A/m; below every measured value (lowest 7.98 × 10^5) | 3.14 × 9.274 × 10^-24 / 46.06 × 10^-30 | value yes; wording no (correction 1) |
| D-07: relative size of the model step | +59%, −25% | +58.6%, −25.3% | 3.14/1.98; 1.48/1.98 | yes |
| D-10: ratio of calculated to experimental strains | 4 to 170 | 4 to 167 | 1/0.25; 5/0.03 | yes |
| D-06, I-1: Co + Fe sums for Al2CoFe (Table I) | 3.53, 3.64, 1.18, 1.59, 1.89, 1.75, 1.65, 1.41 | 3.526, 3.637, 1.179, 1.592, 1.885, 1.746, 1.654, 1.408 | Co + Fe row by row | yes |
| D-06: differences from Fig. 5(b) totals | +0.80 to −0.50 | +0.80 (0%), −0.50 (−1%), −0.11, −0.48, −0.35, −0.25, −0.01 | total minus sum; totals 3.14, 1.98, 1.48, 1.41, 1.40, 1.40, 1.40 read again from the figure file | yes |
| D-06: the same difference for Co2FeAl | −0.30 to −0.35 | −0.25 to −0.35 | 5.000 − (2 × 1.158 + 2.930) = −0.25; 5.000 − 5.302 = −0.30; 5.022 − 5.372 = −0.35 | no (correction 2) |
| C-01, I-2: relative Ms change | +14.0%, −21.9% | +14.0%, −21.9% | 11.65/10.22; 7.98/10.22 (values read again from Fig. 4a) | yes |
| C-01, I-2: change per unit strain against the benchmark | −88 and −56; 50–90 times the calculated Co2FeAl value | −87.7, −56.0; benchmark at most 0.8 per unit strain | −0.219/0.0025; +0.140/(−0.0025); C-003 Table 3: (5.0 − 4.96)/5.0 per 1%, (5.01 − 5.0)/5.0 per 1% | yes |
| B-08, I-3: slope of Fig. 4(c) and λ | −4.4 × 10^-4; λ = −3.0 × 10^-4 | −4.45 × 10^-4; −2.97 × 10^-4 | (0.50 − 0.71) × 10^6 / ((53.7 − 6.5) × 10^7 Pa); × 2/3 (points read again from the figure file: 6.5, 25.7, 53.7; 0.71, 0.65, 0.50) | yes |
| B-08: stress from the SM formula | 79, 315, 656 MPa | 78.8, 315, 656 MPa | 234 GPa / (1 − 0.33²) = 262.6 GPa, times 0.03, 0.12, 0.25% | yes |
| B-08: plotted stress per unit strain | 215 per % | 217, 214, 215 | 6.5/0.03; 25.7/0.12; 53.7/0.25 | yes |
| B-08: point-by-point 2Ku/(3σ) | 7 × 10^-3, 1.7 × 10^-3, 6 × 10^-4 | 7.3 × 10^-3, 1.7 × 10^-3, 6.2 × 10^-4 | with σ = 65, 257, 537 MPa | yes |
| B-09, I-3: plotted Ku over µ0Ms²/2 | 1.34, 1.26, 1.13 | 1.34, 1.26, 1.13 | µ0Ms²/2 = 6.56, 4.00, 8.53 × 10^5 J/m^3 for 10.22, 7.98, 11.65 × 10^5 A/m; Ku = 0.88, 0.505, 0.96 × 10^6 read again | yes |
| B-09, I-3: in-plane Ku at zero strain | 2.6 × 10^3 J/m^3, about 340 times below the plot | 2.55 × 10^3; 345 | 0.5 × 0.005 T × 1.02 × 10^6 A/m; 0.88 × 10^6 / 2.55 × 10^3 | yes |
| B-05, B-09, I-3: in-plane hard-axis saturation fields | 5, 10, 30 mT and "above 50 mT" at 0.25% | 5–8, about 10, about 30 mT; at 0.25% the loop reaches about 0.5 of saturation at 30 mT, the end of the axis | read from Fig. 2(c) and Fig. S6(c, d); 30 mT / 0.52 ≈ 57 mT by linear extrapolation | first three yes; the fourth is an extrapolation, not a reading (correction 3) |
| B-05, B-08: λ from the in-plane loops | about 2 × 10^-5 | 2.4 × 10^-5 | Ku = 0.5 × 0.055 × 8 × 10^5 = 2.2 × 10^4 J/m^3; 2Ku / (3 × 0.6 GPa) | yes, as an order of magnitude |
| Random 1, A-03: mold radii | 5 and 42 mm | 5.0 and 41.7 mm | R = (t/ε − t)/2 with t = 25 µm | yes |
| Random 2, B-01: µ0Ms and the Fig. S8 ratios | 1.28 T; 0.62 against 0.75; 1.12 against 1.09 | 1.28 T; 0.615, 0.75; 1.115, 1.087 | 4π × 10^-7 × 1.02 × 10^6; 8/13, 7.8/10.4, 14.5/13, 11.3/10.4 (Fig. S8 read again) | yes |
| Random 3, A-06: model distances | 2.845 and 2.464 Å | 2.845 and 2.464 Å | a/2; √3a/4 for a = 5.69 Å | yes |
| Random 4, D-02: Slater–Pauling moment | 5 µB | 5 µB | 2 × 9 + 8 + 3 = 29 valence electrons; 29 − 24 | yes |
| Random 5, section 4: effective modulus | 215 GPa against 234 GPa/(1 − ν²) | 215 GPa against 263 GPa (ν = 0.33) or 257 GPa (ν = 0.3) | 53.7 × 10 MPa / 0.0025 | yes |

Figure files looked at again: Fig. 4 (all three panels), Fig. 5, Fig. 2, Fig. S6, Fig. S8 and Fig. S5 (the EDXS spectrum: largest peak near 1.74 keV, small Al K peak beside it, table 52.9 / 18.3 / 28.8 at.%, as the review describes).

## 3. Quotations

All 35 claim texts were matched mechanically against the paper's text: 35 exact, none unmatched. Seventeen further quotations used in the blocks and the synthesis were matched against the paper text or the SM source file; all were found. The synthesis quotes "mechanical bending" in lower case where the paper has a capital at the start of the sentence. No quotation was mislocated.

## 4. Consistency

`claims.json` was built by the script from the registry and the blocks, before and after the corrections below. After the corrections, verdict, severity and confidence agree between the blocks, Appendix A of the synthesis and `claims.json` for all 35 claims. Before them there was no disagreement; the two changes (B-09 verdict, D-06 confidence) were made in the block first and carried to the table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-10 (Critical) | The paper says the ordered cells "do not represent the exact amorphous structure" and are models of local motifs (p. 4); the calculation gives an inverted response for the Al-rich cell and none for Co2FeAl, with the sign seen in the experiment, so it identifies the origin qualitatively. | yes, in the D-10 block and I-1: the sign agreement is credited under D-07; the measured Ms (10.2 × 10^5 A/m) is above even the model's parallel state (6.3 × 10^5 A/m), so the film is not in the compensated state the mechanism starts from; no calculated point lies within the experimental strain range; no measurement probes local order or sublattice moments. A stated limitation that the conclusions then ignore ("reveal ... originates") is not capped at Minor. | none. Re-rated on the rubric's test: the claim is the attribution of origin, a headline claim; the narrower statements its evidence supports (a same-sign change in a model cell at ≥1% strain; a Co sign change in the model) are separate registry claims (D-07, D-08), and no narrower statement of origin stands. Critical. | — |
| D-06 (Major) | Site-projected moments are integrated in atomic spheres and need not sum to the cell total; Fig. 5(b), the total, is the quantity the claim cites, and it shows the stated trend. | in part: the block compared the remainder with Co2FeAl but its summary said the table contradicts the tensile part. | answered with evidence, and confidence lowered from High to Medium: the remainder is steady for Co2FeAl (−0.25 to −0.35) and swings from +0.80 to −0.50 for Al2CoFe within 1% strain, which is not explained; but how much weight the table carries against the total is a judgement experts may weigh differently. Severity re-rated: the tensile half of the calculated response, on which D-10 rests, needs evidence it lacks. Major. | — |
| D-07 (Major) | "Consistent" means the same sign; an ordered model is not expected to match an amorphous film in magnitude, as p. 4 says. | yes: the block grants the sign and shows the mismatch in magnetization scale, strain scale and shape of the response. | none. Major: the agreement must be narrowed to a sign. | — |
| D-11 (Major) | The abstract says "consistent with" a reconfiguration, not that it was measured. | yes: the block grants it within the model and notes that the measured Ms is that of a parallel state. | none. Major, blocked by D-10. | — |
| A-02 (Major) | SM S4 says EDXS was done at multiple regions with uniform results; the target was Al-rich. | yes: the block notes that the regions are stated, not shown, and that the film's own Ms is hard to reconcile with 53 at.% Al. The density assumption was checked here: a larger atomic volume, as expected for an Al-rich alloy, would raise the moment per magnetic atom further. | none. Major: the composition is the premise of the title and of "created by Al enrichment", and needs evidence it lacks. | — |
| C-01 (Major) | The main text says pre-bent deposition gives "reproducible strain states" (p. 2); the seven points order monotonically for both signs, which random film-to-film scatter would not do; the out-of-plane saturation fields order the same way. | yes: the block credits the out-of-plane cross-check and names a systematic, curvature-dependent deposition difference, which would also be monotonic and sign-dependent; no same-film measurement, repeat film or per-film thickness or composition exists. The synthesis said the main text "does not say this"; it does mention the second method, without saying the magnetometry used it (correction 5). | none on verdict or severity. Major: the headline claim survives as a difference between films. | — |
| C-03 (Major) | The benchmark is the conventional trend in the cited literature. | yes: one composition, no control film; the benchmark is a calculation. | none. Major. | — |
| E-04 (Major) | SM S2 says deformations are within the elastic limit, "ensuring reversible strain". | yes: reversibility of strain is assumed, and Ms was never changed in one film. | none. Major: a conclusion sentence must be narrowed to anisotropy and coercivity. | — |
| B-08 (Major) | Ku ∝ λσ and the magnitude of the slope gives λ; units on the stress axis are a labelling matter. | yes: with any reading of the units the slope is negative, and the magnitude reproduces 4.8 × 10^-6 only if Ku is taken in 10^4 J/m^3 and the factor 3/2 dropped. | none. Major: a reported quantity of a main figure does not follow from the data; the sign (B-07) stands. | — |
| B-09 (Major) | SM S7 defines Ku = µ0HsMs/2 "from the SQUID data", with Hs "along the hard axis"; the only hard-axis SQUID loops are out of plane (Fig. S8). Fig. 4(b) plots that quantity, and it does fall monotonically with tensile strain and vary non-monotonically under compression, as the sentence says. | in part: the block named this reading under Alternatives but still gave Contradicted. | verdict lowered from Contradicted to Partially Supported. Severity re-rated and kept at Major: the paper presents this quantity as the strain-dependent uniaxial anisotropy with Ku ∝ λσ, and that conclusion must be changed. | SM S7 (definition of Ku from the SQUID loops) with Fig. S8 and Fig. 4(b): for the quantity defined there, the stated trend is what is plotted, so the sentence survives as a description of an out-of-plane effective anisotropy; it does not survive as the strain-induced in-plane anisotropy, which the MOKE loops show rising with strain. |
| E-03 (Major) | The DFT comparison of Co2FeAl with Al2CoFe is compositional tuning; the films demonstrate a strain response. | yes: the block keeps exactly that calculated comparison as the narrower form. | none. Major: a headline claim that survives in a narrower form. | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 said the model's high-moment state (6.3 × 10^5 A/m) "is below every measured value but one"; every measured value in Fig. 4(a) is higher (lowest 7.98 × 10^5 A/m). | Sentence corrected. | `03_scrutiny/group_D.md` | D-07 | no |
| 2 | D-06 gave the Co2FeAl table-minus-figure difference as −0.30 to −0.35; it is −0.25 to −0.35 (D-01 already had this). The summary said the table "contradict[s]" the tensile part without meeting the reply that projected moments need not sum to the total. | Range corrected; reply stated and answered in the block and in I-1; summary reworded; confidence High to Medium. | `03_scrutiny/group_D.md`, `06_synthesis.md` (I-1, Appendix A), `claims.json` | D-06 | no (confidence only) |
| 3 | "Above 50 mT" for the in-plane hard-axis saturation field at 0.25% was given as a reading; the loops end at 30 mT unsaturated, and about 55 mT is a linear extrapolation. | Reworded as an extrapolation. | `03_scrutiny/group_B.md` (B-05, B-09), `06_synthesis.md` (I-3) | B-05, B-08, B-09 | no |
| 4 | B-09 was Contradicted although, for Ku as SM S7 defines it, the plotted trend is the stated one (defence pass). | Verdict changed to Partially Supported, severity Major and confidence Medium kept; block, strongest reading and summary reworded; group B counts, Appendix A row, I-3 heading and text updated; `claims.json` rebuilt. | `03_scrutiny/group_B.md`, `06_synthesis.md`, `claims.json`, `citations.json` (C-001 `used_for` now lists B-09, whose block cites it) | B-09 | yes: Contradicted to Partially Supported |
| 5 | The synthesis said each Ms point is "a different deposition" and that the main text "does not say this". The SM establishes seven different films, each deposited on its own mold, not that they came from separate runs; and the main text (p. 2) does mention deposition on pre-bent substrates, without saying the magnetometry used it. | Reworded: "separately prepared" films; the main-text sentence made exact. | `06_synthesis.md` (sections 1, 3 I-2, 9), `03_scrutiny/group_C.md`, `group_D.md`, `group_E.md`, `05_methods.md` | C-01, D-10, E-04 | no |
| 6 | `citations.json` notes did not record the Phase 7 checks; C-003 had failed the scripted lookup. | Notes extended with what was confirmed and how. | `citations.json` | — | no |
| 7 | `run.json` needed its end date and verification fields confirmed. | `review.finished` set from `date -u +%F` (2026-12-21); `citation_verification` all; `verification_context` separate. | `run.json` | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error), no remaining Contradicted verdict, and no remaining instance of the corrected sentences.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. One source, C-004 (the paper's reference [25]), was read as an abstract only; the statement attached to it (that it concerns the anomalous Nernst effect of Co/Pt multilayers) is what the abstract says, and only the Minor finding C-02 uses it. Two checklist items (P-25, P-26) remain unverified judgement with no source opened, as Appendix C of the synthesis says; the kOe reading of the Fig. S8 axis, which B-01, A-02 and the interpretation in B-09 use, rests on P-25.
