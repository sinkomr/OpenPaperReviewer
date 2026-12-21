# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning or working notes of phases 0 to 6)
Web access: yes (arXiv, Crossref and OpenAlex; publisher sites were not reachable)

## 1. Sources

Every outside source cited in phases 1 to 6 was collected by searching the files for citation ids, arXiv identifiers, DOIs and URLs: eleven sources, C-001 to C-011, all with an entry in `citations.json`. The record lookup (`verify_citations.py`) matched all eleven by identifier, first author and year; the six titles it could not compare (markup in the Crossref title) were compared by hand and agree. The arXiv records of the six preprints were fetched and tie each preprint to the work cited (C-001, C-002 and C-008 by the DOI on the arXiv record; C-006 and C-007 by title and authors; C-003 is cited by its arXiv identifier).

All eleven were fetched again in this phase from the recorded URLs: the full text of C-001, C-002, C-003, C-006, C-007 and C-008 (arXiv), and the abstracts of C-004, C-005, C-009, C-010 and C-011 (OpenAlex). Every quotation the review attributes to a source in the scrutiny, reference and synthesis files was matched mechanically against the fetched text; all were found in the source named. The numbers attributed to the sources behind Critical or Major findings and the Contradicted verdict were located in their text: C-001 (C = 0.0553 emu K mol^-1 Oe^-1, θ = −41.8 K, 0.16 μ_B per Rh, "27µB per impurity" at one impurity in 10 formula units, Rh of 99.99%, "crude estimate", no diffraction under pressure anywhere in the preprint), C-002 (9.9093 Å, 108.41 mJ/mol-K2, 46, 27 and 11.4 states/eV, λ = 0.7 and 0.58, 456 K, 1.84 Tc (1+λ)^1/2), C-003 (Rh16X1S15 with X = Fe, Pd, Ir, Ni; minima in the doped samples; −T^0.5 form; 223 mJ/mol-K2; 1.25 Bohr magneton; RKKY frustration), C-004 (0.42 J/mol K2), C-005 (280 mJ K-2 mol-1), C-006 (Tc = 5.4 K; covellite 1.6 K, parkerite 0.7 K), C-007 (117.1 mJ mol^-1 K^-2; about 470 K; nodeless), C-008 (Miller indices), C-009 (217.6 emu/g).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

No source was found in error and none could not be opened. One statement about the paper's use of two sources was wrong and is corrected (section 6, correction 1); the sources themselves say what the review attributes to them.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources).

Notes for a reader. C-003 states a moment of "1.25 Bohr magneton" per Fe from a Curie constant of 1.95 emu K/mol-Oe; the usual formula gives (8 × 1.95)^(1/2) = 3.9. The review quotes the source's number as the source's (E-08, a Minor finding) and also gives the case of 3 μ_B, so nothing changes. C-004, C-005, C-009, C-010 and C-011 were read as abstracts; each is used for a single statement that its abstract contains.

## 2. Numbers

Constants: a = 9.9093 Å [C-002], two formula units per cell, so 4.865 × 10^-28 m^3 per formula unit and 2.930 × 10^-4 m^3 per mole; molar mass of Rh17S15 2230.3 g/mol; density 7.61 g/cm^3; 5585 emu/mol per μ_B. Rows 1 to 16 are behind Critical or Major findings or the Contradicted verdict (B-04 rests on no derived number); rows 17 to 22 are others.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, G-01, I-4: γ ratios | 3.2; 63.6; 1.8; 1.1 to 2.0 | 3.21; 63.6; 1.78; 1.13 to 2.04 | 113/35.2; 27 states/eV × 2.357 mJ mol^-1 K^-2 per state/eV, from (π²/3) k_B² N_A; 113/63.6; each ratio divided by 1 + λ = 1.57 | yes |
| B-02: DOS conversion | N = 0.4248 γ; 15.0 states/eV | N = 0.4242 γ; 14.9 | 1/2.357; 35.2 × 0.4242 | no, by 0.1%; corrected (correction 8) |
| C-04, I-3: Hall number | 4.7 × 10^26 and 2.6 × 10^27 m^-3 | 4.68 × 10^26; 2.55 × 10^27 | R_H = ρyx/B = 12.0 × 10^-8 Ω m/9 T and 2.2 × 10^-8/9; n = 1/(e R_H) | yes |
| C-04, I-3: electrons per Fe | 1.0 per formula unit; about 6 per Fe | 0.997; 5.9 | (2.5 − 0.45) × 10^27 × 4.865 × 10^-28; divided by 0.27 − 0.10 | yes |
| C-04, D-05, I-3: carriers per formula unit | 0.23 | 0.229 (0.195 for the plotted 0.40) | 0.47 × 10^27 × 4.865 × 10^-28 | yes |
| C-04 (added in this phase): Hall angle | 0.010 | 0.0097 | 2.2 μΩ cm/227 μΩ cm at 9 T, x = 0.27 | new |
| C-09, C-10, G-02, I-5: upturn, drop, site fraction | 1.7%; 0.13%; 1.6% and 3.9% | 1.66%; 0.132%; 1.59% and 3.94% | (227.0 − 223.3)/223.3; 0.3/227.0; 0.27/17 and 0.67/17 | yes |
| D-03, I-3: excess γ per Fe | 322, 309, 227, 297 mJ per mole Fe per K² | 322.2, 308.8, 227.1, 297.0 | (200 − 113)/0.27; (218 − 113)/0.34; (222 − 113)/0.48; (312 − 113)/0.67 | yes |
| D-03: entropy share at x = 0.67 | 2.0 J mol^-1 K^-1; 52% and 33% | 1.99; 51.5% and 32.5% | 0.199 × 10 K; divided by 0.67 R ln 2 = 3.86 and 0.67 R ln 3 = 6.12 | yes |
| Synthesis I-3: "20 to 52% of the Fe spin entropy" | 20 to 52% | 19.9% (spin 5/2) to 51.5% (spin 1/2), x = 0.67 | 1.99/(0.67 R ln 6 = 9.98) to 1.99/3.86 | yes, but the 20% had no calculation in any phase file; wording made explicit (correction 4) |
| D-03: ratio to the parent | 2.8 | 2.76 | 312/113 | yes |
| D-04, D-05: free-electron mass | 49 m0 (x = 0.67); 31 to 32 (x = 0); 35 and 34 (x = 0.48, 0.34); 8.7; 2.2 | 49.4; 30.8 to 32.5; 35.1 and 34.0; 8.72; 2.15 | m* = 3ħ²γ_V/(k_B² k_F), k_F = (3π²n)^(1/3), γ_V = γ/2.930 × 10^-4 m^3, with n = 2.4, 0.47 to 0.40, 2.4 and 2.5 × 10^27 m^-3; 28 × 35.2/113; 10^(1/3) | yes |
| D-09: Fermi temperatures and the identity | 82, 260, 200 K; T_F = π² k_B n/(2γ_V) | 82.0, 259.8, 199.6 K; identity holds (153.55 K both ways at x = 0.67) | Eq. 4 with (n, m*) = (0.40 × 10^27, 28), (2.5 × 10^27, 30), (2.4 × 10^27, 38) | yes |
| D-06, I-3: γ per atom | 18.4, 210, 9.8, 60, 140; 7.6 | 18.35, 210, 9.75, 60, 140; 7.63 | 312/17, 420/2, 312/32, 420/7, 280/2; 140/18.35 | yes |
| E-09, E-10, I-2: size of the 300 K moment | 1.0 × 10^-4 μ_B per formula unit; 6 × 10^-6 per Rh; 1.1 ppm Fe (0.8 to 1.5); four orders below 0.1 μ_B scale | 0.998 × 10^-4; 5.9 × 10^-6; 1.15 ppm (0.83 to 1.47); factor 2.7 × 10^4 against 0.16 μ_B | 2.5 × 10^-4 emu/g × 2230.3/5585; divided by 17; 2.5 × 10^-4/217.6 (1.8 and 3.2 × 10^-4 for the range); 0.16/5.9 × 10^-6 | yes |
| E-09, I-2: moment per impurity from the source's Curie constant | 2.1 μ_B, against 27 stated by the source | 2.10; 0.161 per Rh; 27.2 | (8 × 0.0553/0.1)^(1/2); (8 × 0.0553/17)^(1/2); 170 × 0.16 | yes |
| E-03: moment per Fe at 2 K; ratio to the 300 K signal | 0.6 μ_B per Fe; "about four orders" | 0.66 and 0.56; factor 1800 to 3700 | 0.45 emu/g × 2217.6/5585/0.27; 0.95 × 2198.8/5585/0.67; 0.18 and 0.37 μ_B per formula unit against 10^-4 | first yes; second no: between three and four orders; corrected (correction 3) |
| C-01: full screening | −0.105 emu/g; 1.96 | −0.1046; 1.96 | 10/(4π × 7.61); 0.205/0.1046 | yes |
| D-08: McMillan λ | 0.574, 0.464, 0.466 | 0.574, 0.464, 0.466 | Eq. 3 with μ* = 0.13 and (Θ_D, Tc) = (472, 5.3), (482, 1.95), (444, 1.85) | yes |
| F-08: Pauli limit and extrapolation | 8.3 T; 6.6 T at 2 K; 7.5 T; 19% | 8.28; 6.63; 7.45; 19.3% | 1.84 × 4.5; 9.9 (1 − t²)/(1 + t²), t = 2/4.5; 0.69 × 4.5 × 2.4; 9.9/8.3 | yes |
| E-02: frequency shift | 0.036 per decade | 0.0362 | 0.4/(7.0 × log10(719/19)) | yes |
| D-07: β from Θ_D | 0.59 mJ mol^-1 K^-4 | 0.592 | 12π⁴ × 32 R/(5 × 472³) | yes |
| E-08: paramagnetic moment of 0.67 Fe at 300 K, 2000 Oe | 2 × 10^-3 emu/g, eight times; 4 × 10^-4 | 2.29 × 10^-3, 9.1 times; 3.97 × 10^-4 | C = 0.125 μ_eff² × 0.67; M = C/300 × 2000/2198.8, for 3 and 1.25 μ_B | first rounded low; corrected (correction 9) |

Figure values behind Critical or Major findings, read again from crops made in this phase (pdftoppm at 260 to 600 dpi): Fig. 3e (M = 4.4 × 10^-4 emu/g at 2.5 kOe; a linear slope of about 0.7 × 10^-4 emu/g per kOe above 1.5 kOe leaves 2.6 × 10^-4, inside the stated 2.5 ± 0.7); Fig. 2g (the x = 0.67 fit line lies above the points from 2 K to about 7 K; for x = 0.27, 0.34 and 0.48 line and points coincide); Fig. 2h (γ = 0.113, 0.120, 0.200, 0.218, 0.222, 0.312; m* = 28, 28, 30, 30, 38, 45); Fig. 2e (223.3 at 33 K, 227.0 at 7 K, about 226.7 at the lowest temperature; the −ln T line follows the points from about 12 to 30 K); Fig. 2c (n = 0.40, 0.45, 2.5, 2.5, 2.4, 2.4 × 10^27 m^-3); Fig. 4c and 4k (R(300 K) falls from about 0.40 to 0.19 Ω and from about 0.5 to 0.25 Ω between about 80 and 90 GPa). All agree with the values the review uses.

## 3. Quotations

All 60 claim texts were matched mechanically against the paper's text (`build_claims.py`): 59 are exact. The one not found, F-04 (a Major finding), was checked by hand: the paper breaks "high-pressure" across a line, the plain text extraction joins it as "highpressure", and the claim text is verbatim (Results, p. 10).

Every other quotation from the paper in the scrutiny blocks of the Critical and Major claims and in section 3 of the synthesis was matched mechanically or, where symbols defeat the match, by hand: "of the order of 0.1 μ_B" (Discussion p. 12), "Two bands" and "the Hall coefficient reverses its sign" (p. 5, p. 3), "has previously been observed" (p. 9), "measured from 2 to 300 K" (Fig. 4 caption), "Kerr Intensity (a.u.)" (axis of Fig. 3g), the title's "heavy electrons". All are verbatim and correctly located.

Not matched mechanically and not checked by hand, because they are figure labels, legends or fragments in files outside the fixed scope: the strings quoted in `00_extraction.md` (lines 9, 27, 38 to 61, 137) and in `01_checklist_and_references.md` (lines 23, 78), and the list of cosmetic slips in section 4 of the synthesis.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py` and rebuilt after the corrections. Verdict, severity, confidence and tier of all 60 claims agree between the scrutiny blocks, Appendix A of the synthesis and `claims.json`; the nine headline claims of section 9 are the nine flagged in the registry and their assessments match their verdicts; the group summaries and the counts in the synthesis summary (16, 30, 6, 1, 7) match the blocks; each of the 21 Critical or Major claims appears in exactly one issue heading of section 3; Appendix B matches `citations.json`. No claim differed.

Two things were repaired. The basis line of B-04 had semicolons inside a parenthesis, which split it into three entries in `claims.json`; it is now one. In `citations.json` the `used_for` lists lacked "synthesis" for C-006 and C-007, which section 3 cites.

A note on confidence. D-06, E-09 and E-10 are rated High and cite a source read as an abstract (C-004, C-005, C-009). In each the verdict rests on the paper's own figures and arithmetic, and the abstract supplies one number that it states outright (420, 280 and 217.6); High was kept.

## 5. Defence pass

Severity was re-rated on the rubric's tests for each finding. For the nine headline claims the rubric's rule fixes it (Unsupported is Critical, Partially Supported is Major), so the check there was of the verdict. No verdict and no severity was changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-03 (Critical) | The sentence is hedged three times, and the Introduction (p. 3) lists earlier signs of unconventional pairing: ΔC/γTc = 2, a critical field of twice the Pauli limit, a second dome, magnetism in the normal state. | in part: the magnetism, the Uemura plot, Hc2 under pressure and the dome were answered; the earlier ambient-pressure Hc2 and ΔC were not, and the block wrongly said the paper lists the nodal-gap result as support | answered with evidence: the source of both numbers reads the jump as strong coupling and declines to assign the critical field to one cause [C-002]; neither says what mediates pairing. Error corrected (correction 1). Unsupported stands, and for a headline claim that is Critical | — |
| E-09 | The loop disappears when Fe is added, which an impurity signal would not do; the earlier paper measured four crystals from different batches and used 99.99% Rh. | yes: Fig. 3f is normalised to M(2000 Oe); the signal equals 1.1 ppm of iron; 99.99% allows 100 ppm; the "27 μ_B" argument recomputes to 2.1 μ_B | none | — |
| E-10 | Two techniques show the hysteresis and an earlier paper found it. | yes: both show that a ferromagnetic signal is present, neither where it comes from | none (headline, Partially Supported) | — |
| B-07 | No moment without U and a moment with U is what "originates from correlations" means; the paper itself calls U large. | yes: U is set to the value that returns the measured moment, and no independent estimate of U is given | none; Major kept: the Discussion's conclusion on the origin of the moments needs evidence it lacks | — |
| C-04 | The text says "estimated"; ρyx is negative and quasi-linear in field, which indicates one dominant carrier type (Results p. 6). | in part: linearity was not addressed | answered with evidence: the Hall angle is 0.010 at 9 T for x = 0.27 (Fig. 2b, 2e), a regime in which a two-band Hall resistivity is linear for any densities; sentence added (correction 5) | — |
| D-03 | γ is the coefficient of a normal-state fit whose range is in the Supporting Information. | yes: the fit lies above the x = 0.67 data below about 7 to 8 K (Fig. 2g, seen again), Tf = 7.0 K, and the excess scales with x | none (headline) | — |
| D-04 | The mass is called an estimate (Results p. 8) and follows earlier papers. | yes: the relation is reconstructed and both inputs are in question | none (headline) | — |
| D-05 | The sentence says "calculated m*", and the same number is published for the parent. | yes: the source allows a factor 10 in n [C-001]; against the band calculation the enhancement is 2 to 3 | none; Major kept: "heavy" for the parent must be weakened to an enhancement of 2 to 3 | — |
| D-06 | γ per mole of formula units is the customary unit. | yes: per transition-metal atom 18 against 210 and 140, from the paper's own numbers | none (headline) | — |
| D-09 | "may be unconventional" is a hedge, and the parent was placed the same way before. | yes: x ≤ 0.48 only; T_F is the Hall number over the fitted γ; a factor 10 in n moves the points by 10 | none; Major kept: "well within" the regime needs evidence it lacks, and it is one of four supports of G-03 | — |
| B-03 | The authors' calculation gives 3.2 and other papers quote 3 to 5 (Introduction p. 3). | in part: the block used only the lower published value | answered and balanced: the block now notes ratios up to 5; the paper's own λ = 0.57 (Fig. 2i) takes a factor 1.57 from any of them (correction 7). Partially Supported stands | — |
| B-04 (Contradicted) | ν0 = 1 does not depend on the weak indices. | yes: the verdict concerns the set (1; 011) as written; the threefold axis of Pm-3m makes the three planes equivalent, and no gapped band manifold is named | none | — |
| G-01 | "Enhanced" may mean relative to ordinary metals, to which the flat-band DOS does contribute. | yes: the paper's own comparison (p. 5) is with its calculated value, and neither topology nor correlations is tested | none (headline) | — |
| C-07 | The argument is in the Supporting Information, as the text says (Results p. 6-7). | cannot be answered: that material was not available | none. The verdict is already Cannot Evaluate; Major kept, because no passage of the available paper answers the objection and the Kondo reading depends on this exclusion | — |
| C-09 | "suggest" is a hedge; the upturn may vanish at high x because the moments interact. | in part: the second point was not addressed | answered with evidence: x = 0.48 freezes at 3.2 K against 2.9 K for x = 0.34 (Fig. 3a) yet has no upturn; sentence added, "dilute" inserted (correction 6) | — |
| C-10 | Independent Kondo impurities give a saturating resistivity; a maximum followed by a fall is what Kondo lattices show (Results p. 7). | yes: the fall is 0.13% (Fig. 2e, seen again), Fe is on 1.6% of Rh sites at random, the sample freezes at 2.7 K and has a superconducting onset at 1.95 K | none | — |
| G-02 | The abstract says "possible". | yes: the block notes the hedge and that the title drops it | none (headline) | — |
| E-03 | The paper admits that the Rh site is not determined (p. 5). | yes: the admission concerns which Rh site, and the block says so; the other two links are asserted | none (headline) | — |
| F-04 | Fig. S17 shows the diffraction. | cannot be answered: not available; the preprint of [19] was searched again and has no diffraction under pressure | none; Major kept: the sentence concerns the parent only, and R(300 K) halves at the onset pressure in both doped samples (Fig. 4c, 4k, seen again) | — |
| F-07 | Zero resistance, a critical current and Hc2 are what a megabar experiment can provide. | yes: they show a connected path, not a volume | none; Major kept: the paper states no such limit, and whether the state is bulk decides how far F-10 holds | — |
| F-10 | The pristine data are in [19]; x = 0.27 superconducts at 1.95 K at ambient pressure and not above 2 K at intermediate pressure. | yes | none (headline) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The G-03 block and issue I-1 said that the paper mentions the nodal-gap result of [17] among its "unconventional characteristics" and passes over the nodeless result of [45]. The paper's text mentions neither: [17] is cited for the mineral background and [45] for γ and the mass estimate. | Rewritten: two of the paper's references disagree on the gap and the paper discusses neither. | `03_scrutiny/group_G.md`, `06_synthesis.md` (I-1, section 6) | G-03 | no: re-judged; the verdict rests on the absence of any probe of fluctuations or of the gap |
| 2 | The reply from the earlier ambient-pressure results in the Introduction (ΔC, Hc2) was not answered. | Answer added with a quotation from [C-002]; basis of G-03 extended (Introduction p. 3; C-002). | `03_scrutiny/group_G.md`, `06_synthesis.md`, `citations.json` | G-03 | no |
| 3 | E-03 called the 300 K signal "about four orders of magnitude" smaller per formula unit than the 2 K magnetisation; the factor is 1800 to 3700. | "more than three orders of magnitude", with the two values. | `03_scrutiny/group_E.md` | E-03 | no |
| 4 | "20 to 52% of the Fe spin entropy" in I-3 had no calculation behind its lower end and read as if it held for every composition. | Stated for x = 0.67 and for spin 5/2 to 1/2; the ln 6 case added to D-03. | `06_synthesis.md`, `03_scrutiny/group_D.md` | D-03 | no |
| 5 | C-04 did not answer the paper's argument from the linearity of ρyx. | Hall-angle sentence added. | `03_scrutiny/group_C.md` | C-04 | no |
| 6 | C-09 said without qualification that Kondo scattering grows with Fe concentration. | "dilute" inserted; freezing temperatures of x = 0.34 and 0.48 compared; Fig. 3a added to the basis. | `03_scrutiny/group_C.md` | C-09 | no |
| 7 | B-03 gave the range of γ ratios as 1.8 to 3.2 although B-02 and G-05 record statements of up to 5. | Range attributed to the two calculations at hand; upper statements noted; last sentence of the strongest reading reworded. | `03_scrutiny/group_B.md` | B-03 | no |
| 8 | DOS conversion constant 0.4248 (15.0 states/eV). | 0.4242 (14.9). | `03_scrutiny/group_B.md` | B-02 | no |
| 9 | E-08: 2 × 10^-3 emu/g, "eight times". | 2.3 × 10^-3 emu/g, nine times. | `03_scrutiny/group_E.md` | E-08 | no |
| 10 | The synthesis summary said the paper "describes" the compound as "a two-carrier semimetal", which are not its words. | Replaced by what the paper states: two bands at the Fermi level and a Hall coefficient that changes sign. | `06_synthesis.md` | — | no |
| 11 | The synthesis (I-3) and the checklist put "second only to LiV2O4" in quotation marks; the abstract reads "second only to the well-documented d-electron heavy-fermion material LiV2O4". | Quotation marks now enclose only the words "second only to". | `06_synthesis.md`, `01_checklist_and_references.md` | D-06 | no |
| 12 | Basis line of B-04 split into three entries; `used_for` labels missing for C-006 and C-007. | Punctuation of the basis line; labels added; notes on what was confirmed in this phase added to every source. | `03_scrutiny/group_B.md`, `citations.json`, `claims.json` (rebuilt) | B-04 | no |
| 13 | After this phase's checks, the blocks of C-04 and C-09 were about 380 words, above the rubric's 350-word budget. | Trimmed to 350 words each by the agent that wrote phases 0 to 6 (same context as the review, not the separate verifier): wording shortened, the quotation from C-007 dropped from the C-04 block and C-007 removed from its Basis line; no argument, number or verdict changed. `claims.json` rebuilt and the validator rerun (OK). | `03_scrutiny/group_C.md`, `04_references/ref_45.md`, `citations.json` (C-04 removed from the `used_for` of C-007), `claims.json` | C-04, C-09 | no |

Corrections 5 and 6 lengthen the blocks of C-04 and C-09 by about thirty words each, to a little under 400 words by a plain count of the whole block; the added sentences are the answers the defence pass required, and other wording in the two blocks was shortened to make room.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none is so marked), and no remaining statement that the paper cites the nodal-gap result in its support.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Five sources (C-004, C-005, C-009, C-010, C-011) were read as abstracts only, and four (C-001, C-002, C-006, C-007) as arXiv preprints, not as the journal versions; Appendix C of the synthesis says so.

Final counts: 16 Supported, 30 Partially Supported, 6 Unsupported, 1 Contradicted, 7 Cannot Evaluate; 1 Critical, 20 Major, 23 Minor, 16 without severity.

Not checked in this phase, being outside its fixed scope: the reference-list statistics in section 6 of the synthesis (61 of 64 with a DOI, 59 matching), figure values behind Minor findings other than those in section 2, the quotations listed at the end of section 3, and the paper's Supporting Information, which remained unavailable. The Crossref record of the journal version was looked up again and carries no correction or retraction notice.
