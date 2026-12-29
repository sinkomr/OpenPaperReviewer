# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Schmid 1968, ref. [46] | none | could not open | — | stays unverified; no verdict rests on it |
| C-017 | Abrikosov and Gor'kov 1960, ref. [26] | none | could not open | — | stays unverified; only its title is used |
| C-018 | Tinkham, ref. [45] | none | could not open | — | entry added (named in the review but missing from the table) |

Valid: C-001 to C-015, C-019 (16 sources). Records of the entries with a DOI or arXiv id were looked up with `verify_citations.py` (C-001 to C-015 match; C-015 carries a correction notice, not read). C-019 was added in this phase because the synthesis relies on the record year of ref. [7]; its abstract was opened. Full-text quotations of C-001, C-002, C-009, C-010, C-014 and C-015 were found in the downloaded copies; abstract quotations of C-003 to C-008, C-011 to C-013 and C-019 were compared with the OpenAlex abstracts and agree (C-007 apart from the markup of the degree sign). For the Major finding and D-06, the relevant sections of C-001 were read: it gives ρ0, A2, B2, Wiedemann-Franz behaviour and no scattering time, as the review said.

A working note (not a phase file) listed DOI 10.1007/BF02422725 for ref. [46]; its record is a different paper (Khan, 1968). The identifier was never in `citations.json` and is not used.

## 2. Numbers

The refit scripts (`dig.py`, `fit.py`, `run1.py`, `run2.py`, `rb.py`) were rerun; they implement the model the methods file describes.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, former I-1 | B2T² ≈ 0.045 µΩ cm; τin ≈ 45 ps | 0.0446; 45.7 | 6.6e-3 × 2.6²; 0.6 × 3.4/0.0446 | yes |
| D-05 | Lorenz ratio 0.989 | 0.989 | (3.4 + 1.2e-3 × 6.76)/(3.4 + 0.0446) | yes |
| Methods Topic 3 table | seven rows | same | script output | yes |
| C-05 | 24.5–26.3 ps; 17–25 ps per frequency; 35–17 ps for n 0.4–0.6 | 24.4–26.3; 17.4–25.1; 35.2–17.0 (near-peak window) | script output | yes |
| C-07 | Δτ/ħ = 4.9, 3.7, 2.4, 1.3 | same | script output | yes |
| C-08 | inverted exponent | confirmed on the page image | Eq. 4 and Δ ∝ (1 − T/Tc)^1/2 | yes |
| D-03 | 42 | 41.7 | 25/0.6 | yes |
| C-09 | vRb/vCs > 1.29 needed | > 1.67 | 10/6, because the prefactor goes as 1/v | no; corrected |
| A-05 | 1 − T/Tc ≈ 0.02 (45 mK) at 1 GHz | 0.025 (65 mK) | (2π × 1e9 × 25e-12)²; × 2.61 K | no; corrected |
| B-01, B-02 | peaks 0.36, 0.34, 0.28, 0.17 Np/cm | 0.37, 0.36, 0.29, 0.19 | vector maxima of Fig. 3a | no; corrected |
| C-10 | peakless fit for any prefactor from 0 to the Cs value | peakless, but at the Cs prefactor and 25 ps the fit is worse (rms 0.056 against 0.042) with a gap of 9.4 kBTc | `rb.py` output | overstated; corrected |

## 3. Quotations

All 40 claim texts were matched with `build_claims.py` against `paper_raw.txt`. Not matched exactly: A-02 (spacing and symbols; checked, verbatim), C-01 (equation; rewritten as printed and checked on the page image), C-08 (radical lost in the text layer; checked on the page image and the √ restored), E-06 (line-break hyphenation; verbatim). D-02 was registered with "two orders of magnitude" but judged only for "much longer"; its text is now the verbatim fragment that was judged, and the size stays with D-03.

## 4. Consistency

`claims.json` was built from the registry and blocks after the changes; all 40 rows of the synthesis table agree with it in verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (Partially Supported, Major) | The abstract says only "comparable". The 26 ps is presented as our estimate from thermal transport, with details in the SI; [51] is cited for the data. The reviewer's own extrapolation of those data gives about 45 ps, which is comparable to 25 ps. We note order-one prefactors. | no: the narrower form offered ("same order") is what the claim says, and the other objection is a missing SI, which is not evidence against the claim | verdict raised to Supported, severity removed; the caveats moved to section 4 and D-04 | Abstract ("comparable"); p. 5 ("This yields an estimate of τin ≈ 26 ps near Tc [51]. Details of this estimate is presented in the SI."); p. 4 below Eq. 4 (order-one prefactors). The conclusion survives because the cited data independently give the same order of magnitude |
| C-08 (Contradicted, Cosmetic) | "∼" is a loose scaling and Eqs. 3 and 4 are right. | yes for severity; no reading of "∼" makes kBTc/Δ scale as the positive root | none; second instance of the same slip on p. 4 added | — |

C-04 (not Major) was also re-judged, from Partially Supported (Minor) to Supported: the claim of agreement is visible in Fig. 4, and p. 4 defers the remaining fit parameters to the SI. The unlisted Tc spread stays as a minor point.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 rated Partially Supported, Major without a narrower statement than the claim itself | Supported | group_D, 06, claims.json | D-05 | yes |
| 2 | Synthesis said the main text does not mention a spread of Tc; the Fig. 2 caption mentions strain broadening of Tc | reworded: not listed as part of the fit | group_C, 06 | C-04 | yes (see above) |
| 3 | C-09 velocity ratio 1.29 | 1.67 | group_C | C-09 | no |
| 4 | A-05 dispersion estimate at 1 GHz | 0.025, 65 mK | group_A, 05, 06 | A-05 | no |
| 5 | Peak heights in B-01, B-02 | 0.37, 0.36, 0.29, 0.19 | group_B | B-01, B-02 | no |
| 6 | C-10 overstated the Rb fit test | qualified | group_C | C-10 | no |
| 7 | D-02 claim text included a size it was not judged on | verbatim fragment registered | 02, group_D | D-02, D-03 | no |
| 8 | C-01 and C-08 equation quotes garbled or missing the radical | restored as printed | 02, group_C | C-01, C-08 | no |
| 9 | "Robust in τN and exponent" omitted the dependence of τN on the exponent | stated | 05, 06 | C-05 | no |
| 10 | D-04 wording assumed "the same sample" | "a similar ρ0" | group_D | D-04 | no |
| 11 | Sources missing from the citations table (refs. [45], [7]) | added C-018, C-019 | citations.json, 06 | references | no |

Final sweep: no source was marked as an error, so none needed removal; the phase files were searched for leftovers of "I-1" and of the old values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (Schmid; C-07 mentions it as not opened), C-017 (Abrikosov and Gor'kov; the remark that its title concerns paramagnetic impurities), C-018 (Tinkham; named only as not opened). No verdict or severity rests on them. Also not read: the correction to C-015, the SI and the data repository.
