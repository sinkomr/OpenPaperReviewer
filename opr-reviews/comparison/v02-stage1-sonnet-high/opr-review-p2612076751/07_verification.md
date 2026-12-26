# Verification log

Done in a fresh context: no (single agent; no sub-agent or separate checker was available, so the same context that wrote the review checked it)
Web access: yes

## 1. Sources

Sources whose result is error or could not open. Records were checked with `verify_citations.py` (19 of 19 match after two corrections noted in section 6).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | [16] Al-Sawai et al., PRB 82, 125208 | abstract | could not open full text | none | verdict "Could not access"; E-03 stays Partially Supported on other grounds |
| C-010 | [53] Joshi et al., Heliyon 5, e01155 | abstract | could not open full text | none | D-11 set to Cannot Evaluate |
| C-011 | [54] Mansur et al., RSC Adv. 15, 38562 | abstract | could not open full text | none | D-11 set to Cannot Evaluate |
| C-014 | Hikami, Larkin, Nagaoka 1980 | metadata | could not open | none | used only as record for checklist item P-25; marked unverified |
| C-015 | Dudarev et al. 1998 | metadata | could not open | none | used only as record for P-30; unverified |
| C-016 | Beck and Anderson 1987 | metadata | could not open | none | used only as record for P-23, P-24; unverified |
| C-017 | Crossref record of the paper | metadata | record only | none | notice check; unverified by the rubric (metadata) |
| C-018 | Erratum to [59] (PRB 94, 039901) | metadata | text not opened | none | noted in D-09 and 04_references; unverified |
| C-019 | Erratum to [48] (PRL 123, 079901) | metadata | text not opened | none | noted in the references section; unverified |

Valid (opened, record matches, statement supported at the level stated): C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-012, C-013 (10 sources; C-013 at abstract level).

No Contradicted verdict or Critical severity rests on an unverified source: C-03 (Contradicted) rests on Fig. S4(c) and B-11 (Contradicted) on a recomputation from printed values; F-01 (Critical) rests on paper locations (Fig. 1c, 2, S4) and the opened sources C-006 and C-007.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-11 | sigma_xx(0) from 3-band fit 1536 S/cm | 1536 S/cm | e (1.3e18 x 691 + 1.16e18 x 3873 + 9.18e17 x 4571) cm^-3 cm^2/Vs, e = 1.602e-19 C | yes |
| B-11 | factor 6.6 against the measured value | 6.60 | 1536 / (1000/4.3 mOhm cm = 232.6 S/cm) | yes |
| B-11, Topic 4 | net hole density 1.54e18; 9 T Hall slope 1.34e18 | 1.542e18; 1.337e18 | (1.3 + 1.16 - 0.918)e18; B / (e rho_xy) at 9 T with rho_xy = 4.2 mOhm cm | yes |
| B-12 | sigma_xx(0) at 30 K and 50 K, ratio to measured 1.7 and 2.2 | 208 S/cm (ratio 1.72), 271 S/cm (ratio 2.17) | e (n_h mu_h + n_e mu_e) from the Fig. S3(f) readings | yes |
| D-03, D-12 | sigma_dc = eps0 omega_p^2 / gamma: 138 S/cm (5 K), 163 S/cm (295 K) | 137.9, 162.7 | omega_p = 180 meV, gamma = 255 cm^-1; 150 meV, 150 cm^-1 | yes |
| D-03 | optical against transport differences 26, 29, 13, -8, 11 % | 26.4, 28.8, 12.6, -7.6, 10.7 | (transport - optical) / transport from the plotted values | yes |
| D-08, Topic 6 | epsilon_inf about 27 | 27.2 (5 K), 26.8 (295 K) | (omega_p / omega_p^scr)^2 = (180 / 34.5)^2, (150 / 29)^2 | yes |
| D-02 | 29 and 34.5 meV equal 234 and 278 cm^-1 | 233.9, 278.3 | meV x 8.0655 | yes |
| D-05 | 4.8 (unscreened ratio), 23 (weight ratio) | 4.84; 23.4 | 180 meV x 8.0655 = 1452 cm^-1 divided by 300 cm^-1; squared | yes |
| D-12 | omega_p^2 up 44 %, gamma up 70 %, sigma_dc(opt) down about 15 % | 1.44; 1.70; 0.847 | (180/150)^2; 255/150; ratio of the two | yes |
| D-10 | E_F 20-31 meV, T_F 240-355 K for n = 1e18-3.4e18 cm^-3, v_F = 1e5 m/s (assumed) | 20.4-30.6 meV; 236-355 K | hbar v_F (3 pi^2 n)^(1/3) | yes (illustrative, v_F assumed) |
| F-01, synthesis 3.1 | orbital condition mu B = 1 at 2.2 T, 2.6 T, 14.5 T | 2.19, 2.58, 14.5 T | B = 1/mu with mu = 4571, 3873, 691 cm^2/Vs | yes |
| B-06 | HLN alpha about -3.4e7 m^-1 | -3.43e7 m^-1 | -600 S/m / [e^2/(2 pi^2 hbar) (psi(1/2 + x) - ln x)], x = hbar/(4 e L^2 B), L = 100 nm, B = 0.4 T (x = 0.041, bracket 1.417) | yes |
| A-04 | free-ion mu_eff 10.65 mu_B (paper 10.48) | 10.65 | g_J sqrt(J (J + 1)) = 4/3 sqrt(7.5 x 8.5) | yes |
| Topic 2 | 3nR = 74.8 J/mol K | 74.83 | 3 x 3 x 8.3145 | yes |
| Topic 2 | g_J J = 10 mu_B | 10.0 | 4/3 x 7.5 | yes |

Values read off figures (Figs. 4, 5, S3, S4) carry reading uncertainty of a few percent; the Curie-Weiss slope (about 9.8-10.0 mu_B against 10.41) is a graphical reading and is reported as such in A-03.

## 3. Quotations

All 56 claim texts were compared with `paper.txt` by `build_claims.py` after normalization (NFKC, whitespace, hyphen-newline joins): 56 exact, 0 not found. Quotations placed in citations.json (19 entries; the three record-only entries and the three metadata entries carry none) were taken from the opened source texts; each is at most 40 words. Quotations from the paper inside scrutiny blocks (for example "multiband transport, a shifting chemical potential, band nonlinearities..." and "are more pronounced in the transport data") were checked against the paper text by search. An earlier draft of group D had quoted source passages from memory; these were replaced by paraphrases or by passages found in the opened texts (section 6).

## 4. Consistency

`claims.json` was built from the registry and the verdict blocks by `build_claims.py --write` (56 claims, 0 problems), and Appendix A of the synthesis was generated from it, so verdict, severity and confidence agree in the block, the table and the JSON. The verdict counts are 26 Supported, 20 Partially Supported, 7 Unsupported, 2 Contradicted, 1 Cannot Evaluate. No claim differs between its block, the synthesis and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-01 (Critical) | The text says "suggesting"; polarization of Dy moments also grows above T_N, so a 4 K feature is expected; the calculations show strong sensitivity to polarization; [43, 44] set the precedent. | yes, partly: the F-01 block now carries this reply and answers it (no magnetization anomaly at 4 T, orbital mu B = 1 at 2.2-2.6 T, the abstract names an AFM to polarized crossover that cannot be at 4 K) | none; verdict kept, confidence Medium. A shown magnetization or heat-capacity anomaly near 4 T, or a joint orbital-plus-magnetic model that fails to fit, would move it toward Partially Supported (Major). |
| F-03 (Major) | "Governed by" is a summary of the paper's discussion; multiband conduction is shown. | yes (block F-03) | none; already Partially Supported |
| B-09 (Major, headline) | Nonlinear Hall effect at all T below 100 K shows both carrier types without any fit. | yes (block B-09) | none; the verdict credits the nonlinearity and doubts the 2 K pocket assignment |
| B-10, B-11 (Major) | A fit of sigma_xy alone need not reproduce sigma_xx; absolute resistivity depends on geometry. | yes: a physical band set must obey sigma_xx(0) = e sum n_i mu_i whatever was fitted, and the factor 6.6 is beyond a geometric error of tens of percent | none |
| B-13 (Major) | The text says the Hall evolution "corroborates the possibility". | yes (block B-13; hedged wording noted) | none |
| C-03 (Major) | The sign of C2 depends on a phase convention. | yes: the plotted amplitudes are smooth and of one sign; the sentence was added to block C-03 | none |
| C-05 (Major) | The fields agree within experimental resolution. | yes: the resolution is the +/-1 T the verdict states; no coincidence is claimed to be demonstrated | none |
| E-01 (Major, headline) | MBJ is the reliable functional for gaps, and the paper discusses the dependence. | yes: the verdict credits the openness and notes the FM and lattice variations and the missing AFM calculation | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-11 first drafted as Unsupported from the abstracts of [53, 54], which do not settle whether the spectra resemble DyPtSb's (the abstracts mention high infrared reflectivity and strong low-energy absorption) | Cannot Evaluate, Minor, Low | 03_scrutiny/group_D.md, 04_references/ref_53.md, ref_54.md | D-11 | yes (written block changed before finalization) |
| 2 | Group D draft contained quotations of source passages and some numbers not backed by the opened texts | replaced by passages found in the opened sources or by paraphrase | 03_scrutiny/group_D.md | D-03, D-06, D-09, D-10, D-11, D-12 | no |
| 3 | citations.json reference text for C-016 gave an approximate title; the record check found the correct one | corrected to "Determination of electrical transport properties using a novel magnetic field-dependent Hall technique", J. Appl. Phys. 62, 541 (1987) | citations.json | none | no |
| 4 | C-018 and C-019 reference text lacked the first author of the erratum record | added Tabert et al. and Hosur et al. | citations.json | none | no |
| 5 | F-01 block lacked the paramagnetic-polarization reply; C-03 block lacked the phase-convention reply | added | 03_scrutiny/group_F.md, group_C.md | F-01, C-03 | no |
| 6 | During drafting, E-06, E-07, F-03 were first planned as Unsupported (with Critical for F-03); on the merits the hedged wording ("can account for", "governed by") and the half that stands gave Partially Supported (E-06 Minor, E-07 Minor, F-03 Major) | recorded as written | 03_scrutiny/group_E.md, group_F.md | E-06, E-07, F-03 | no (never written otherwise) |
| 7 | Count typos in earlier group summaries (A, B) and a mis-registered C-02 | corrected in place before this phase | 02_claims_registry.md, group_A.md, group_B.md | A, B, C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009, C-010, C-011 at abstract level only (E-03, D-11, F-05 note on [16]); C-014, C-015, C-016 record-only (checklist items P-23 to P-25 and P-30, which are stated as judgement); C-017 (no-notice check, metadata); C-018, C-019 (erratum texts not opened; D-09 notes that the published version of [59] may differ from the arXiv text read).
