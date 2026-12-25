# Verification log

Done in a fresh context: yes
Web access: yes (Crossref, OpenAlex, Europe PMC; publisher sites blocked)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Wang et al. 2007 | abstract | error | unsupported | patched: the abstract does not state the peak-current or b-value form; D-03, D-05 and Topic 3 reworded. The point rests on the paper's Eq. (1) |
| C-006 | Augustyn et al. 2014 | abstract | could not open (abstract silent on b) | — | stays unverified; no verdict rests on it |
| C-014 | Hurlbutt et al. 2018 | metadata | could not open | — | stays unverified; record statement only |
| C-015 | Phadke et al. | metadata | could not open | — | stays unverified; record statement only. Crossref confirms vol. 40, pp. 31-38 |

Valid: C-001, C-002, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-016 (12 sources). Recorded quotations were found in the text fetched for each. `verify_citations.py`: 15 records match, 1 lookup failed (C-015, rate limit), checked separately. C-001 carries a correction (noted in `citations.json`); C-016 too.

## 2. Numbers

Figure values behind Critical and Major findings were re-read from the embedded images (Figs. 1, 2, 6, 7, 8).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 NiHCF b | 0.86 (0.7–1.1) | 0.86 | slope of log(0.008, 0.016, 0.032) on log(10, 25, 50) | yes |
| D-03 fit of Fig. 7 NiHCF | 0.28 ± 0.18 | 0.28 ± 0.18 | least squares | yes |
| D-03 CoHCF | "background-like current" | cathodic peaks give 0.56 | log(0.173/0.048)/log 10 | no: corrected, claim split (D-06) |
| D-06 FeHCF | 0.7–0.8 | 0.80 anodic, 0.72 cathodic | least squares on Fig. 6a | yes |
| E-02 | 15.5 in modulus | 15.5 | 10198/657 | yes |
| E-03 | 1.2 orders | 1.18 | log10(4010/267) | yes |
| E-04 Table 6 at 0.1 Hz | 141−j15, 3540−j1390, 1650−j1490 | same | circuit as written | yes |
| E-04 factor in −Z″ | up to about 6 | 40, 4.2, 6.3 (Fe, Co, Ni) | 600/15, 5800/1391, 9380/1487 | no: corrected |
| E-06 phase bound | 54° against 67° | same | max(90·0.6, 45); atan(9380/3992) | yes |
| A-01 | 1.6 µm; 6 mC for 200 nm | 1.61 µm; 6.2 mC | 0.1 C/cm² ÷ e × a³/4 | yes |
| A-03 | a ≈ 10.24, 10.01 Å | same | a = √3 λ/(2 sin θ) | yes |
| A-04 | 0.03 Å per 0.05° | 0.028 Å | a·cot θ·Δθ | yes |
| B-04 width | about 130 cm⁻¹ | about 140 cm⁻¹ | half height on Fig. 2f, 855 px per 300 cm⁻¹ | yes, within reading error |
| C-05 | CoHCF smallest range | factors Fe 2.6, Co 1.7, Ni 2.4; without LiCl 1.6, 1.7, 2.4 | Table 3 | partly: summary reworded |
| C-08 | C:Fe 26 | 26.4 | 41.48/1.57 | yes |
| E-05 | 68 | 68 | 8.9e3/1.3e2 | yes |

## 3. Quotations

All claim texts were matched against the paper by `build_claims.py`: 38 exact, 4 as words only (B-06, C-05, C-08, E-03), 3 not found (B-01, B-02, F-02). The three are abstract sentences broken by superscripts or hyphenation; B-01, B-02 and F-02 were compared by hand with the abstract and are verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks. Group summary counts in Groups A and D and the synthesis tables were updated after the changes below. No other disagreement was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | Fig. 5 compares electrolytes | yes | none | — |
| F-03, F-04 (Critical) | FWHM2 and n are both monotonic over the three films | yes (three points, metal varies, n does not fit) | none | — |
| F-05 (Critical) | Raman splitting reflects defect environments | yes: no measure of arrangement or connectivity | none | — |
| F-06 (Critical) | Lattice parameter does not order impedance | partly: no expanded film is in the transport set | none | — |
| D-03 (Critical) | CoHCF cathodic peaks and FeHCF reproduce the values; baseline-subtracted NiHCF heights could be smaller | CoHCF: no | claim split: D-03 (NiHCF) stays Critical, D-06 (Fe, Co) Partially Supported, Major | Fig. 6a,b; §2.3 rules out baseline correction for NiHCF |
| D-05 (Critical) | b is called an empirical descriptor | yes: the conclusions still use it | none | — |
| A-01 (Major) | same bath and potential, less charge | no | confidence lowered to Medium | §2.1 states 50 mC, so verdict kept |
| A-03 (Major) | "secondary" means non-PBA phases | no | answered: one lattice value given for a split pattern | — |
| A-04 (Major) | CoHCF and FeHCF do shift | no | verdict Contradicted → Partially Supported | Table 1: CoHCF +0.21 Å, FeHCF +0.04 Å |
| A-05 (Major) | NaCl NiHCF is weak and broad | yes | none | — |
| B-01, B-02, F-02, F-07 (Major) | Raman, EDS, SEM support part | yes (already partial) | none | — |
| B-04 (Major) | broadening is obvious whatever the number | partly | severity → Minor | Fig. 2e–g: NaCl CoHCF envelope far wider than the KCl and NH4Cl ones, so every conclusion stands |
| D-04 (Major) | anodic peak does fade | partly | verdict → Partially Supported, severity → Minor | Fig. 6c: shoulder at 100 mV/s; b is judged under D-03 |
| E-04 (Major) | "below 10%" may be an average | no | answered; wording and figures corrected | — |
| E-05 (Major) | the impedance does rise strongly | partly | severity → Minor | Fig. 8, Abstract and §4 rest on impedance, not fitted R |
| E-06 (Major) | n is a fitted, effective descriptor (§3.5) | yes: n = 0.60 cannot give 67° | none; headline consequence carried by F-04 | — |
| F-08 (Major) | §3.5 says thickness was identical | yes: not measured or shown | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | CoHCF b said not to follow from Fig. 6 | cathodic peaks reproduce it; D-03 split | 02, group_D, 06, 05, 00, ref_77 | D-03, D-06, D-05 | yes (new D-06) |
| 2 | A-04 "Contradicted" although part holds | Partially Supported | group_A, 06 | A-04 | yes |
| 3 | B-04, D-04, E-05 rated too high | see §5 | groups B, D, E, 06 | B-04, D-04, E-05 | D-04 |
| 4 | A-01 confidence | Medium | group_A, 06 | A-01 | no |
| 5 | Table 6 misfit factor; fit miss counted the 45° guide | 4–40; 20–25% | group_E, 06 | E-04 | no |
| 6 | [57] "pages belong to [18]" (they do not) | title only | 06 | — | no |
| 7 | C-003 attribution | reworded; status corrected | group_D, 05, citations.json | D-03, D-05 | no |
| 8 | C-05 wording | NiHCF varies most | group_C, 06 | C-05 | no |
| 9 | Lazanas listed as not read in checklist | full text read | 01 | — | no |
| 10 | D-05 current ratio "10 to 300" | about 10 to 100 or more | group_D | D-05 | no |
| 11 | C-016 marked metadata | abstract read | citations.json, 06 | — | no |

Also added: a note in A-03 that KCl CoHCF (222) has a high-angle shoulder.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the unsupported statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (what the paper's [77] supports), C-014 and C-015 (record mismatches of [60] and [73]). No verdict or severity rests on them.
