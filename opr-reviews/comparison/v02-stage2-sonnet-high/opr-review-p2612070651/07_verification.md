# Verification log

Done in a fresh context: yes (a separate agent that had the skill files and the review files, not the reasoning that produced them)
Web access: yes (arXiv, Crossref, OpenAlex and the Nature page were reachable; the AIP, OSTI, repository and JPSJ hosts were not)

## 1. Sources

All 18 sources (C-001 to C-018) were looked up again in Phase 7 and checked with `scripts/verify_citations.py` (18 of 18 records match). Listed here: sources whose result is error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Lee et al., Appl. Phys. Lett. 107, 042906 (2015) (ref. 42) | abstract | could not open (full text) | none | The abstract matches the record and the topic (coherent acoustic phonons in LuFe2O4) but gives no sound velocity, so the 5.88 nm/ps that B-04 compares with is unverified. B-04 already says so (Partially Supported, Minor, Low). Kept as unverified; "partial" verification. |
| C-010 | Thomsen et al., Phys. Rev. B 34, 4129 (1986) | abstract | error | unsupported | The review credited the abstract with a link between deposited energy, temperature rise and strain (E-04, synthesis M1, methods Topic 4) and with the pulse crossing the film (B-02, B-03). The abstract says only that picosecond light pulses generate and detect stress pulses (coherent longitudinal phonons) at the surface. Statements rewritten as the reviewer's own reasoning; the source stays for surface generation only. No verdict rested on it alone. |
| C-006 | Rettig et al. (ref. 48) | full text (arXiv) | error | other | Quotation "the intensity off-resonance originates from the accompanying structural distortion" is about the (0 3 0) reflection of Pr0.5Ca0.5MnO3 at the Mn K edge; it was written as if general. Compound named in C-04 and in the synthesis. Status corrected. |
| C-013 | Buzzi et al. (ref. 31) | full text (arXiv) | error | other | Quotation "sensitive to purely structural dynamics" is about a nickelate peak at the Ni K edge; same fix as C-006. |
| C-009 | Stevens, Kuhl, Merlin (2002) | abstract | error | unsupported | The abstract supports the two-tensor model but does not state a phase for resonant excitation; the intermediate-phase consequence in D-10 is now labelled as the reviewer's reading. |
| C-015, C-017, C-018 | Erratum to ref. 37; corrections to refs. 31 and 51 | metadata | could not open (content) | none | Crossref and OpenAlex records confirm that each notice exists (dates 2025-11-15, 2018-06-12, 2024-10-14). Contents not opened. The review states only that they exist; no verdict depends on them. Unverified. |

Valid: C-001, C-002, C-004, C-005, C-007, C-008, C-011, C-012, C-014, C-016 (10 sources). Each was opened at the level in `citations.json` and the quoted text was found in it (arXiv sources by text search of the PDF; journal and abstract sources by reading the record). Details checked beyond the quotation: C-001 gives 12.9 uC/cm2, 16.5 deg, T_CO3D = 400 K and d11:d12:d26 = 1:-1.1:1.2, a minor SHG change between 300 and 400 K and a fall above 400 K with the c-axis correlation length; C-002 gives an in-plane time constant of 0.12 ps, d33 up by about 3% at 0.2 ps, d11/d12/d26 down by about 14% at 10.7 mJ/cm2, and the call for crystallographic studies; C-005 gives 0.85 to 1.15 THz on cooling from 300 to 40 K; C-007 and C-008 give about 32 cm-1 (bulk MoS2) and 43.5 cm-1 (bulk graphite); C-012 gives the rigid-layer model and the 100 cm-1 divide.

Two record slips in the reference files, not in any claim: ref_25.md gave a nature.com address that does not exist (correct: s41598-021-83655-6) and ref_42.md gave a DOI that belongs to a black-phosphorus paper (correct: 10.1063/1.4927739). Both fixed. The Phase 1 record check was unaffected.

Not in the review but useful context found while opening C-002: the same group's LuFe2O4 paper measured the pump-induced reflectance change at 1300 nm and found it below 3%. This was added to C-03 as context (it does not cover the 650 nm harmonic or the Yb compound, so the verdict is unchanged).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | Dc/c = 4.9e-4, Dc = 0.0123 A | 4.88e-4; 0.0123 A | q(009) = 2 pi 9 / 25.11 = 2.252 A^-1; 1.1e-3 / 2.252; x 25.11 | yes |
| B-04 | 6.67 nm/ps; 13% above 5.88; 17.0 ps | same | 100/15; 6.67/5.88 = 1.134; 100/5.88 | yes |
| A-06 | 32 fs | 32.4 fs | sqrt(30^2 + 10^2 + 7^2) | yes |
| D-01 | f = 1.397 THz = 46.6 cm^-1 | same | 1/0.7159 ps; 1.397e12 / 2.998e10 | yes |
| D-10, Q-8 | phase = 53 +- 9 fs | 52.9 +- 9.1 fs | 26.6/360 x 715.9; 4.6/360 x 715.9 | yes |
| D-10 | rise time 57 fs; 40-45 deg for 100 fs | 57.1 fs; 41.3 deg | omega = 8.777 rad/ps; tan 26.6 deg = 0.501; arctan(8.777 x 0.1) | yes |
| D-03 | 29 GHz; 1.17 THz | 29.4 GHz; 1.171 THz | 5880 / (2 x 100e-9); 5880 / (2 x 25.11e-10) | yes |
| D-09 | 7% attenuation of a 1.4 THz signal | 6.8% | sigma = 100/2.355 = 42.5 fs; exp(-2 (pi f sigma)^2) = exp(-0.070) | yes |
| D-07 | u_z 0.004 A; 1.9% in (0 0 9); u_par 0.012 A | 0.0041 A; 1.86%; 0.0123 A | q_par = (4 pi/(sqrt3 3.44)) x 0.577 = 1.218; q_z = 3.628; 0.03/(2 q) ; 2 x 2.252 x 0.0041 | yes (an estimate under equal phase sensitivity; wording fixed, it is not a bound) |
| C-04, C-05 | SHG/XRD slope ratio 3.8; 7x linear extrapolation | 3.8; 7.3 | 0.092/0.024; 0.65/(0.024 x 3.7) | yes (slope -0.092 read off Supp. Fig. 6c, ±0.01) |
| B-07, E-03 | 2.5-5; 85-90%; 30-70; recoveries 85% and 60% | same | 0.5/0.2, 1/0.2; 1.15/1.3; 0.5/15, 1/15; (1.3-0.2)/1.3; (0.65-0.25)/0.65 | yes |
| E-04 | about 50 K for DI/I = -0.65 | about 45 K | static curve read at 300 K: 11.4e3 (axis scale from the figure), at 345 K: 4.0e3 = 0.35 x 11.4e3 | yes within the stated +-10 K (the 350 K value is 3.4e3, not 4e3; no effect) |
| E-04 | deposited energy 370 J/cm3; 1.17e22 f.u./cm3; 3.4 J/cm3/K | 370; 1.166e22; 3.38 | 3.7e-3 J/cm2 / 1e-5 cm; 3 / (0.866 x 3.44^2 x 25.11 A^3); 21 kB x 1.166e22 | yes |
| E-04, synthesis M1 | DT = 77-116 K for 70-90% absorbed | 77-98 K (110 K at 100%) | 370 / 3.38 = 109.5; x 0.7; x 0.9 | **no: 116 K exceeds the 100% figure**. Corrected to 77-98 K in `group_E.md` and the synthesis; the argument is unchanged (still above the 45-50 K the static curve needs). |
| E-04 | Dc/c = 5.8e-4 at 0.2 ns (SR) | 5.77e-4 | 1.3e-3 / 2.252 | yes |

## 3. Quotations

All 47 claim texts were matched to the paper text mechanically (`build_claims.py --paper`): 47 exact, 0 not found. The page on which each claim text starts was then compared with the page in its Location line (all 47; the abstract is on p. 3, which the registry writes as "Abstract"): all agree. Figure readings were checked on rendered page images at 130 to 300 dpi: Fig. 2a-e (Dq about -1.1e-3 at 15 ps and -0.75e-3 at 50 ps; -1.3e-3 at 0.2 ns and about -1.15e-3 at 1 ns; superlattice DI/I -0.10, -0.16 at 50 ps, -0.6 at 1 ns; SHG -0.35 then -0.25), Fig. 3a-b (residual lobes +0.04 and -0.03; FFT maximum near 1.4 THz with shoulders at 0.15 to 0.22), Supp. Fig. 2b, 4, 6, 7. All agree within the stated reading uncertainty. Quotations from outside sources: see section 1 (found in the sources, with the context corrections listed there).

## 4. Consistency

Verdict, severity, confidence and tier of each of the 47 claims were compared between the scrutiny blocks and the synthesis table (Appendix A) by script: no difference. `claims.json` was built with `build_claims.py --write` from the registry and the blocks: 47 claims; 0 problems, 0 warnings. The headline assessment table (section 9) agrees with the verdicts of the nine headline claims. The synthesis header and citation-verification section, which still said "pending", were brought up to date.

## 5. Defence pass

No finding is Critical. For each Major finding the strongest reply from the paper itself, and whether the review already meets it, then the severity re-rated on the rubric's tests alone:

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-07 (headline) | The 15 ps maximum is the first strain maximum, the paper itself says the SR extremum is within ~200 ps, and the XFEL window shows relaxation from 15 to 50 ps. | Yes: the paper's own text (p. 14-15) concedes the SR extremum, but the Discussion (p. 23) still states the 15 ps / 1 ns factor as the central result; B-07 gives the narrower form that stands. | none; Major kept (narrower form stands) |
| C-04 (headline) | SHG in reflection weights the surface and XRD the whole film, so amplitudes differ; the earlier [C-002] work showed a small reflectance change; the paper says both probes "in principle" see both. | Yes in part: alternative (c) and the amplitude, saturation and non-resonance points; the reflectance control was missing and is now in C-03. | none; Major kept: the off-resonant point is not answered by the paper |
| D-04 | The wording is "suggests", and the coupling of the mode to charge order is supported by the 0.85-1.15 THz mode. | Yes (hedge and the rival reading of that mode). | none; Major kept (D-05 must be narrowed if it fails) |
| D-05 (headline) | "Consistent with" is hedged; the cosine phase and the SHG trace support DECP. | Yes (D-05, D-09, D-10). | none |
| D-07 | (0 0 9) has h = k = 0, so it cannot see in-plane motion, and l = 9 makes it sensitive to breathing. | Yes: no calculation is shown; the review's estimate (reproduced here) gives about 2% for a displacement that explains the superlattice signal. Wording changed from "upper bound" to "estimate under equal phase sensitivity". | none; Unsupported rests on the missing calculation and the sampling, not on the estimate |
| D-09 | The SHG trace has no 1.4 THz component of the size the superlattice shows. | Yes (strongest reading); not quantified by the paper. | none |
| E-03 | The two records differ in shape at 10-50 ps and the paper only says the timescales are different. | Yes (the recoveries and extrema overlap, no quantitative test). | none |
| E-04 (headline) | "Independent" means not paced by the strain wave; heating would give proportional lattice and charge-order changes, and the recoveries are not proportional. | Yes: the review states both sides. One more point checked here: the 50 ps c-axis strain (3.3e-4) would equal about 33 K at 1e-5 per K, against about 10 K from the superlattice, so a simple thermal mapping fails at 50 ps and fits only at 1 ns; the review's wording ("not examined", not "shown to be thermal") already allows for this. | none; Major kept |
| E-05 | The abstract says "suggesting" and the paper names the probes needed (p. 22-23). | Yes. Re-rated: if hopping fails, the mechanism picture (Fig. 4c-d, E-07, E-08) must be given evidence it lacks while the timing result stands, which is Major, not Minor; the paper states the limitation for the disordered-versus-homogeneous question (E-06, Minor) but not for heating or other causes. | none |
| E-07 | The inference follows from SHG on a plateau while the superlattice falls, and the paper cites [25] for the SHG-correlation link. | Yes (and the source cuts the other way). | none |
| E-08 | The paper says "we infer"; the Lu analogue [C-002] shows a c-axis increase. | Yes. | none |
| F-01, F-02 (headline) | The claim is about the first response and the strain wave; heating is a lattice response the paper need not rule out for the first 100 fs. | Yes (strongest readings give what stands). | none; Major kept |
| F-03 | The sentence itself says "even when photoexcited carriers transiently reduce its magnitude", so the introduction's remark on conventional ferroelectrics is already allowed for. | Yes (the review notes the distinction and that it is untested). | none; Major kept (a significance claim that must be narrowed) |

Minor findings were not re-rated upward. No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Heating estimate 77-116 K exceeds the 100%-absorbed value (110 K) | 77-98 K (110 K if all absorbed) | `03_scrutiny/group_E.md`, `06_synthesis.md` | E-04, F-02 | no |
| 2 | C-010 credited with a heat-strain link and with transit through the film, neither in its abstract | Rewritten as the reviewer's own reasoning; source kept for surface generation of stress pulses | `03_scrutiny/group_E.md`, `03_scrutiny/group_B.md`, `05_methods.md`, `06_synthesis.md` | E-04, B-02, B-03 | no |
| 3 | C-006 and C-013 quotations presented as general | Compounds and edges named; marked as analogy | `03_scrutiny/group_C.md`, `06_synthesis.md` | C-04 | no |
| 4 | C-009 resonant-phase statement beyond the abstract | Labelled as the reviewer's reading | `03_scrutiny/group_D.md` | D-10 | no |
| 5 | Ref. 47 file added a recalled remark on sine dependence | Removed; abstract quotation added | `04_references/ref_47.md` | D-10 | no |
| 6 | Wrong article address (ref. 25) and wrong DOI (ref. 42) | Corrected | `04_references/ref_25.md`, `04_references/ref_42.md` | none | no |
| 7 | D-07 estimate called an "upper bound" and "lower or higher" | Called an estimate under equal phase sensitivity | `03_scrutiny/group_D.md`, `06_synthesis.md` | D-07, M4 | no |
| 8 | D-06 sampling argument ignored the 0.4 ps damping | Clause added | `03_scrutiny/group_D.md` | D-06 | no |
| 9 | Reflectance control of [C-002] not mentioned | Added to C-03 as context | `03_scrutiny/group_C.md` | C-03, C-04 | no |
| 10 | Synthesis said verification was pending and Phase 7 not part of the run | Header, citation-verification section, Appendix B and C updated | `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the form that was wrong (the old 77-116 K figure, the old C-010 sentences, the wrong DOI and address and the sine remark are gone). Sources with status corrected remain in use only in the corrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (Lee et al.): the 5.88 nm/ps sound velocity behind B-04 (Partially Supported, Minor, Low confidence) and the transit-time check in B-03, which stands on the paper's own figures. C-015, C-017, C-018 (correction notices): only the statement that the notices exist; no verdict depends on them. Parts of C-004, C-005, C-009, C-010, C-011 and C-016 were read at abstract level only; the statements attached to them are limited to what the abstracts say. No Contradicted verdict or Critical severity exists, so none rests on an unverified source.
