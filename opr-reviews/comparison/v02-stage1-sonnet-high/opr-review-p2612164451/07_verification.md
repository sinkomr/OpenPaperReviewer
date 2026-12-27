# Verification log

Done in a fresh context: no (the whole method, Phases 0-7, ran in one agent, with no sub-agents; the checker therefore remembers why each sentence was written, and this is a limit on the check)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | [30] Okuma et al., Appl. Phys. Express 17, 093001 (2024) | full_text (arXiv:2403.12612) | error in this review's working record | misattributed (the identifier I first entered for [30] was wrong; it was not the paper's) | patched: identifier corrected to doi:10.35848/1882-0786/ad7932 by Crossref title lookup; re-run of `verify_citations.py` matches author, year and title; no statement depended on the wrong identifier. Status corrected |
| C-009 | [62] Reagor and Butko, Nat. Mater. 4, 593 (2005) | metadata | could not open (full text); my first identifier (nmat1403) was another paper | misattributed (identifier, first attempt) | identifier corrected to doi:10.1038/nmat1402 (record matches); left unverified; no verdict rests on it |
| C-012 | [31] Ohtomo and Hwang, Nature 427, 423 (2004) | metadata | could not open; record carries an erratum notice | none | unverified; the C-14 verdict rests on [28] (C-002) and on the absence of any quoted LAO/STO value |
| C-013 | [63] Spinelli et al., PRB 81, 155110 (2010) | metadata | could not open | none | unverified; used only in C-10 (Minor) |
| C-014 | [64] Santander-Syro et al., Nature 469, 189 (2011) | metadata | could not open (first lookup returned HTTP 429, matched on retry) | none | unverified; used only in C-10 (Minor) |
| C-015 | [33] Ali et al., Mater. Chem. Phys. 162, 308 (2015) | metadata | could not open; my first identifier (...05.067) was a different paper | misattributed (identifier, first attempt) | corrected to doi:10.1016/j.matchemphys.2015.05.072 (record matches); bulk lattice value 4.007 A not checked in the source; used in A-02 (supported on the paper's own numbers) |
| C-016 | [65] Fujioka et al., Nat. Commun. 10 (2019) | metadata | could not open | none | unverified; used only in C-13 (Minor) |
| C-004 | [43] Zhang et al., PRB 104, L161404 (2021) | abstract | full text blocked (HTTP 403 from the repository); abstract valid | none | abstract-level use only, for C-03 (Cosmetic) and D-01 context |
| C-005 | [45] Hikami, Larkin, Nagaoka (1980) | abstract | full text blocked (HTTP 403 from the publisher); abstract valid | none | used only for "2D theory" |

Other record errors from the first pass: the identifiers I entered for [18] and [27] did not match and were replaced by title lookups (doi:10.1063/5.0151292; doi:10.1088/1361-6633/aad6ab); both records now match. These two references are background in the paper and are not cited in any claim block.

Valid: C-002, C-003, C-006, C-007 (full text); C-008, C-010, C-011 (abstract) (7 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | strain -2.55% | -2.55% | (3.905 - 4.007) / 4.007 = -0.02545 | yes (paper: "about -2.5%") |
| A-09 | one electron per cell 1.55e22 cm^-3 | 1.554e22 | 1 / (4.007e-8 cm)^3 | yes |
| A-09 | 10.7% Ta4+ gives 1.7e21 | 1.66e21 | 0.107 x 1.554e22 | yes |
| A-09 | Hall density about 2e21 | 1.97e21 | n = B / (e R_xy t) = 9 / (1.602e-19 x 2.5 x 11.4e-9) = 1.97e27 m^-3 | yes |
| A-09 | agree within 1.2 | 1.19 | 1.97e21 / 1.66e21 | yes |
| C-05 | n = 2.0e21 cm^-3 | 1.97e21 | as above | yes |
| C-06 | 13-15% and 5% of 1.55e22 | 2.0-2.4e21 gives 13-15%; 0.7-0.8e21 gives 4.5-5.2% | ratios to 1.55e22 | yes |
| C-08, D-01 | R_s = 0.031 ohm | 0.0310 ohm | 3.53e-8 ohm cm / 11.4e-7 cm | yes |
| C-08 | G = 32 S | 32.3 S | 1 / 0.0310 | yes |
| C-08 | G_STA = 0.009 S | 9.1e-3 S | 2e21 x 1.602e-19 x 25 x 11.4e-7 | yes |
| C-08 | G_2DEG = 0.016 S | 0.0154 S | 0.32e14 x 1.602e-19 x 3000 | yes |
| C-08 | G_STO about 0.08 S (0.5 mm assumed) | 0.080 S | 1e16 x 1.602e-19 x 1000 x 0.05 cm | yes; the 0.5 mm is my assumption, stated in the block |
| C-08 | total about 0.1 S, 300 times below; 2DEG 0.05% | 0.104 S; ratio 310; 0.016 / 32 = 0.05% | sum | yes |
| C-08 | Hall angle about 240; mu_H of order 3e5 cm2/Vs | 242; 2.7e5 | 7.5 / 0.0310; 242 / 9 T = 27 m2/Vs | yes |
| D-01 | e^2/(pi h) = 1.23e-5 S | 1.233e-5 S | e^2 / (pi h) | yes (matches [56], 1.2e-5 S) |
| D-01 | 5.5e-4 S/um for 22.3 nm | 5.53e-4 S/um | 1.233e-5 / 0.0223 um | yes |
| D-01 | ratio about 9e5 | 9.0e5 | 5e2 / 5.53e-4 | yes (read of the plot: Delta sigma of 5e2 +/- 0.3e2 S/um) |
| D-01 | 3D estimate about 2e-2 S/um at 5 T; ratio 2e4 | 2.1e-2 S/um; 2.4e4 | (e^2/hbar) / l_B, l_B = sqrt(hbar / eB) = 11.5 nm | yes (order of magnitude only; numerical factors dropped) |
| D-02 | prefactor 1e6 equals data over quantum scale | 9e5 against 1e6 | as above | yes, within the plot reading |
| D-06, D-07 | l_phi from B_phi = 0.13 T: 35.6 nm | 35.6 nm | sqrt(hbar / 4eB) | yes |
| D-08 | l_so for B_so = 1-3 T: 12.8-7.4 nm | 12.8 and 7.4 nm | sqrt(hbar / 4eB) | yes |
| D-08 | alpha_R = 1.2e-12 eV m with m = 2.8 m0, l_so = 11.4 nm | 1.19e-12 eV m (3.3e-12 with m = m0) | hbar^2 / (2 m l_so) | yes; the mass 2.8 m0 is the value in [30], not the paper's |
| D-07 | exponent 0.78 | 0.78 (0.63-0.95 for +/-2 nm reading error) | l_phi read as 35 nm at 10 K and 10 nm at 50 K: ln(35/10) / ln(50/10) = 1.253 / 1.609 | yes |
| B-07 | crossover A/B = 17.7, 19, 17 K | 17.7, 19.1, 17.0 K | 0.71e-4 / 4.01e-6; 1.0e-4 / 5.23e-6; 1.31e-4 / 7.7e-6 | yes |
| B-07 | BT^3/AT^2 = 5 at 100 K (11.4 nm) | 5.6 | 4.01e-6 x 100 / 0.71e-4 | yes (rounded) |
| D-10, D-11 | 1.2e-3 eV nm = 1.2e-12 eV m | same | 1 nm = 1e-9 m | yes |
| B-02 | 4.7 orders at 2 K, 2.5 at 300 K | 4.7 and 2.5 | log10(3.3e-3 / 7e-8) = 4.67; log10(9e-2 / 2.7e-4) = 2.52 | yes (log-axis reading, factor 1.5) |

Not recomputed: plot readings themselves (they depend on the figure, not on arithmetic). A mobility of 29.7 cm2/Vs that was in my working notes is not used anywhere in the review files.

## 3. Quotations

`build_claims.py --paper` compared all 45 claim texts with the paper text: 42 exact, 1 as words only, 2 not found, 0 problems. The three exceptions were checked by hand against paper.txt: D-05 (line 1118; the words match, "BSO" and "Bϕ" are symbol-mangled), D-07 (line 1148; the extraction joins "power-law" as "powerlaw" and splits the symbols) and D-08 (line 1162, the equation interleaves). All three are correct and correctly located. All quotations from the references were compared with the extracted text of the downloaded PDFs (C-001, C-002, C-003: found; C-006, C-007: found after whitespace and hyphen normalisation); the abstract quotations (C-004, C-005, C-008, C-010, C-011) were compared with the OpenAlex abstract text, and C-008 differs from it only in LaTeX typesetting of the units.

## 4. Consistency

claims.json was built from the registry and the blocks by `build_claims.py --write`, not retyped. Verdict, severity and confidence are taken from the blocks; Appendix A of the synthesis was generated from claims.json. No claim differs. Group summary counts match: 11 Supported, 21 Partially Supported, 10 Unsupported, 3 Contradicted; severities 8 Critical, 4 Major, 15 Minor, 7 Cosmetic. Blocked claims (C-11, D-03, D-07, D-08, D-09, E-01) are none of them Supported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-01 (WAL not isolated), D-02 | HLN fits with a large prefactor are used for multichannel 3D conductors; the low-field cusp is sharp and its width follows temperature, which a classical MR would not do. | yes, in D-01 and D-02 and Topic 6: the cusp is accepted as real ("strongest reading"), but a prefactor of 1e6 equals the ratio of the data to a quantum correction (9e5), the paper's own text uses 2D arguments for the same data, and the classical Hall-angle term is not removed; the verdict is Unsupported at Medium confidence, not Contradicted | none |
| C-08 (inputs fixed) | The STA mobility of 25 cm2/Vs is a measured value, and the Hall mobility in Fig. S9(b) is an effective one for all channels. | yes, in C-08: if the fixed value held, the model would carry 0.1 of 32 S, and the film's RRR of about 3900 requires the STA mobility to rise | none |
| C-11 (2DEG, hole sign) | The sign and size follow a published method [28], and the fit curves overlay the data. | yes, in C-11 and C-15: [28] itself says the hole-like band is "chosen to be the 2DEG" and the result "semi-qualitative"; overlay is not a test (C-09); the verdict is Unsupported, not Contradicted | none |
| D-09 (interfacial Rashba) | The film is metallic at low field with l_phi above the thickness and the value is a typical oxide value. | yes, in D-09: the same value was found on LSAT with no interface [30], and D-09 rests on D-01 and D-02 | none |
| D-10, D-11 (contradicted) | The figure compares films and interfaces together, and the abstract means "among the highest" for metallic oxides. | yes, in D-10 and D-11: the abstract text says "oxide heterointerfaces"; the interface values in Fig. 5(d) are 5-10 times larger; and the conclusion is read from the paper's own figure | none |
| E-01 | The measurements, even if the extraction is debatable, show an STA/STO device with 1200% MR and high mobility. | yes, in E-01: the MR is accepted (C-01 Supported); the claim is about mobility and SOC, which both fail | none |
| C-07, C-14, C-15, D-08 (Major) | The non-linear Hall data are real; [28] is the relevant precedent; the mass could be the free-electron value. | yes, each block; for D-08 both the m0 value (3.3e-12) and the m = 2.8 m0 value are shown, which does not rescue the fit it rests on | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Identifiers I entered for [18], [27], [30], [33], [62] did not match the records | Replaced by Crossref title lookup; re-checked with `verify_citations.py` | 01_checklist_and_references.md (noted), citations.json | none | no |
| 2 | RRR for the 22.3 nm film was first read as 1.2e3 | Re-read on a zoomed Fig. 3(d): 1.45e3 | 00_extraction.md | none | no |
| 3 | Ref [59] was described as SrNbO3 films on STO | The source describes SrNbO3 on LSAT; D-12 now notes the Fig. 5(d) label | 04_references/ref_59.md, 03_scrutiny/group_D.md | D-12 | no |
| 4 | Synthesis draft attributed a caption mismatch to Fig. 3 beyond the five/four orders point | Removed the duplicate statement | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the first identifiers for [18], [27], [30], [33] and [62] do not occur in the review files).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 ([62], one of the sources of mu_STO of 1000 cm2/Vs; named only in the Phase 1 triage), C-012 ([31], in C-14), C-013 and C-014 ([63], [64], n_STO range in C-10), C-015 ([33], the bulk lattice constant in A-02), C-016 ([65], in C-13). None of these supports a Contradicted verdict or a Critical severity; the Critical and Contradicted findings rest on locations in the paper and on C-001, C-002, C-003, C-006 and C-007 (full text).
