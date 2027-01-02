# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Mydosh, Spin Glasses (2014), ref. [56] | none | could not open | none | added to the table as unverified; C-06 says its canonical range is unchecked |

Valid: C-001 to C-011 (11 sources). Records were run through `verify_citations.py`: C-001 to C-010 matched; C-011 differed in year because an arXiv identifier (2009) was paired with the published reference (2010). The identifier was changed to the journal DOI; the arXiv URL, the version read, is kept. Titles the script did not match (C-001 to C-003, C-006, C-008, C-009) differ only by markup and were compared by hand. Quotations for C-001, C-003 to C-007 and C-011 were matched in the local copies; C-002 by eye (symbols break the text match); C-008 to C-010 against the abstracts indexed by OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | 2.19 A; 3.52, 2.85 A | 2.191; 3.523, 2.851 A | minimum-image distances from the printed coordinates, a = 4.253, c = 17.870 A; (0.2049 - 0.0823) c = 2.19 | yes |
| A-04 | Mn1.85Sb2.15Te5 | Mn 1.85, Sb 2.15 | 2(0.775 + 0.150), 2(0.220 + 0.854) | yes |
| E-02 | 4.0e17 cm-3 (mOhm-m) | 4.01e17 | slope (0.195 - 0.055)/9 = 0.0156; p = 1/(e R_H) | yes; muOhm-m gives 4.0e20 |
| E-02 (added) | rho_yx at 9 T exceeds rho_xx of [39] | 2.0e-4 > 1.43e-4 Ohm m | 0.2 mOhm-m against 14.3 mOhm-cm | yes |
| F-06 | EF 0.19 eV; 2 meV at 4e17 | 0.187 eV; 2.2 meV | hbar^2 (3 pi^2 p)^(2/3) / 2 m_e | yes |
| D-05 | 169 K; n = 2.9 for 116 K | 169.4 K; 2.89 | (12 pi^4 n R / 5 beta)^(1/3), n = 9 | yes |
| D-04 | gamma 0.14, beta 0.0036 | about 0.139, 0.0037 | two end points of the Fig. 4 inset | yes |
| D-03 | 0.155 to 0.095, about 40%; 7% near 10 K | 39%; 6 to 7% | read again from Fig. 4 | yes |
| D-06 | gamma_el about 0.002, ratio 70 | 0.00194; 72 | pi^2 kB^2 N / 2 EF, cell volume 169 cm3/mol | yes |
| C-06 | 0.024 | 0.0239 | 0.41 / (10.70 log10 40) | yes |
| C-07 | z nu 1.8 at 10.62 K; 2.8 to 1.1; tau0 7e-9 to 7e-7 s | 1.78; 2.80 to 1.12; 7.5e-9 to 7.2e-7 s | log-log least squares on Tf from Fig. 3d, tau = 1/(2 pi f); the line drawn in Fig. 3b has slope about 1.9 and gives tau0 about 5e-8 s | yes |
| C-09 | Ea/kB 880 K, nu0 1e39 | 881 K, 1.4e39 rad/s | ln(2 pi f) against 1/Tf | yes |
| C-10 | Ea 0.99 / 0.63 meV, T0 9.65 / 9.90 K | 0.987 / 0.627; 9.65 / 9.90 | fit of 1/ln(nu0/nu), nu = f or 2 pi f, nu0 = 1/5.01e-8 | yes |
| B-09 | 0.6 muB per Mn, 12 to 16% | 0.615; 12 to 15% | 1.23/2, against 4 to 5 muB | yes |

## 3. Quotations

`build_claims.py --paper` on 50 claim texts: 40 exact, 8 as words only (A-06, B-02, B-06, C-03, C-09, D-05, D-06, F-05), 2 not found (D-04, F-09). D-04 was checked on the rendered p. 10 (equation symbols are lost in text extraction). F-09 differs only by a line break inside "Mn-Sb". Of the words-only matches, those behind Major findings (F-05) and the numbers in the others agree with the extracted text apart from symbol and line-break handling. No mislocated quotation was found among the Major findings.

## 4. Consistency

Before corrections, `claims.json` agreed with the scrutiny blocks and the synthesis table. It was rebuilt from the blocks after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | The axis label is a typo: the plotted digits give the stated density in muOhm-m | no (left undecided) | severity lowered, Major to Minor; confidence High to Medium; verdict stays Contradicted as printed | p. 11 value and Fig. 6a (p. 24) slope agree to 10% under one prefix change; supported by rho_xx of [39] [C-001]. The density and what rests on it survive a label correction |
| F-06 | An order-of-magnitude estimate from a density that is right but for the figure label | no | verdict Unsupported to Partially Supported; severity Major to Minor | p. 12 ("order-of-magnitude estimate", bare electron mass); EF exceeds either node energy by more than 20 times |
| F-07 | The sentence says "likely" | yes, in I-1 | none to verdict; blocked-by reduced to E-07, B-09 | — |
| F-05 | "Topological" Hall was meant as intrinsic anomalous Hall | yes: no anomalous Hall conductivity is computed either | none | — |
| D-03 | The paper itself treats the large gamma as magnetic | no | severity lowered, Major to Minor | p. 10, "competing magnetic interactions"; Fig. 4 caption. No conclusion rests on the field effect being small |
| C-02 | The wording is "most likely", and nothing is built on it | partly | severity lowered, Major to Minor | p. 7 hedge; abstract and p. 12-13 conclusions do not use it; two phases are weighed under C-05 |
| D-07 | Fig. 5 is a summary sketch | no | severity lowered, Major to Minor | p. 10, "summarized in" and "illustrates"; abstract and conclusion rest on no boundary |
| A-04 | The coordinates are a typo | yes | none: the percentages still cannot be checked | — |
| B-09, C-05, C-11, D-01 | Wording is qualitative ("FM-like", "indicates") | yes | none (headline claims that stand only in narrower form) | — |
| C-07, C-08 | Vogel-Fulcher T0 supports clusters independently; the Fig. 3b line does give 5e-8 s | yes: z nu unreported and about 2; T0 > 0 does not by itself show clusters | none | — |
| E-06, E-07 | A hysteretic step is visible and no hump is seen | yes | none | — |
| F-09, F-10 | Both are hedged or forward-looking | yes | none (headline rule) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Density conflict rated Major and made the main ground against the Weyl discussion, though a unit typo explains it | Re-rated; summary and main problems rewritten | group_E, group_F, 05, 06 | E-02, F-06, F-07 | F-06 yes |
| 2 | D-03, C-02, D-07 rated Major though no conclusion must change | Re-rated Minor; moved to section 4 | group_C, group_D, 06 | D-03, C-02, D-07 | no |
| 3 | D-06 misstated what p. 10 implies about gamma | Reworded | group_D | D-06 | no |
| 4 | Ref. [56] relied on in C-06 but missing from the citations table | Added as C-012, unverified; line set to partial | citations.json, group_C, ref_56, 06, run.json | C-06 | no |
| 5 | C-011 identifier did not match its reference | Journal DOI | citations.json | E-06, E-07 | no |
| 6 | C-010 missing from the abstract-only limits | Added | 06 | A-02 | no |

Final sweep: no source is marked as an error; no phase file relies on one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. [56]), the canonical range 0.0045 to 0.08 in C-06.
