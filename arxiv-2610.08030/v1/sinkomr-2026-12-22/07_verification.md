# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Record lookup (`verify_citations.py`): 14 matches, 2 without identifier (C-012, C-013). Notices: correction on C-008 (already noted), addendum on C-016. Recorded quotations were matched against the saved full texts (C-001, C-004 to C-008) or re-read in abstracts fetched now (C-002, C-003, C-009, C-010, C-011).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Artman et al. 1965 | abstract | could not open (value used not seen) | — | stays unverified |
| C-012 | Sherman and Waite 1985 | none | could not open | — | stays unverified |
| C-013 | Morrish 1994 | none | could not open | — | stays unverified |
| C-014 | Callen and Callen 1966 | metadata | could not open | — | stays unverified |
| C-015 | JCGM 100:2008 | metadata | could not open | — | stays unverified |
| C-016 | Wilkinson et al. 2016 | metadata | could not open | — | stays unverified |

Valid: C-001 to C-010 (10 sources).

## 2. Numbers

Fig. 2 and Fig. 5 positions were re-read from the PDF's vector coordinates, scaled by the axis tick marks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, Fig. 5 zero field, q-FM (a–d) | 244, 243, 246, 245 GHz | 244.7, 243.6, 244.9, 244.0 | half ± separation × 300 GHz / 15.94 pt | yes, within ±3; block updated |
| D-01, q-AFM (a–d) | 287, 308, 290, 309 | 287.4, 308.1, 289.1, 309.4 | same | yes |
| D-01, gaps | 43, 65, 44, 64 | 43, 64, 44, 65 | difference | yes (b, d swapped by rounding) |
| D-01, quoted values against Fig. 2c | match | 281.6/249.4 (280 K), 300.7/246.0 (300 K), k = 0 147/177 | marker coordinates | yes |
| D-01, crossing fields | 5.3, 6.6 T plotted; 4.6, 6.0 quoted | 5.4, 6.65 T where plotted branches cross; 4.6–4.7, 6.0–6.2 | γ/2π 29–28 GHz/T | yes |
| E-04, HK1 at 300 K from 309 GHz | −19 mT | −18.6 mT | f0² = 308.6² − 243.6²; γ/2π = 29 | yes |
| E-04, HK1 from k = 0 | not computed | −9.8, −16.0 mT | f0 = 147, 177 GHz | added |
| C-02, k = 0 range | to 4 T and 2.5 T | upper branch to 6.5 T and 5.0 T | Fig. 3a,b markers | no; corrected |
| B-03 | ratio 3.0 | 2.97 | 20.7/7.0 | yes |
| A-02 | 6.22×10^5 cm^-1 | 6.216×10^5 | 4π·3.13/632.8 nm | yes |
| E-09 | 20.3, 12.5, 2.1 mT | 20.3, 12.5, 2.1 | HK1 + HK2 − HD²/2HE | yes |
| B-07 | 23.3 km/s | 23.3 | v0²k/(2πf) | yes |
| C-05 | 22.8 km/s | 22.8 | Eq. (5), then v0²k/(2πf) | yes |

## 3. Quotations

All 32 claim texts were compared with `paper_raw.txt`: 21 exact, 6 matching as words only (A-01, A-02, B-04, B-07, C-05, E-01), 5 not found (A-04, C-01, D-02, E-05, E-06). None of these eleven belongs to a Critical or Major finding, and they were not checked by hand. D-01, the Contradicted claim, matched exactly.

## 4. Consistency

After the corrections, `claims.json` was rebuilt from the registry and blocks. Synthesis table rows for C-02, D-01, E-04 and E-10 were updated to the same values.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Partially Supported, Major) | Both wavevectors are measured up to spin-flop, so v0(H) is not assumed there | no; the review said k = 0 stopped near 4 and 2.5 T | verdict lowered to Supported; severity Major → none | Fig. 3a,b lower panels: upper k = 0 branch to 6.5 and 5.0 T. v0 stays at 25.4–25.7 km/s at 120 K; above spin-flop Eq. (5) with constant v0 fits (Sec. II.3) and exchange theory expects no change |
| D-01 (Contradicted, Major) | The numbers are the zero-field temperature series; no conclusion depends on the field runs' offset | partly | verdict kept (Fig. 5 is the evidence for the passage and disagrees); severity Major → Minor | Fig. 2c and Sec. II.2 give the quoted values; in both data sets q-AFM hardens and the gap widens, and the stated crossing fields (Sec. II.4) match Fig. 5, so a corrected number leaves every conclusion standing |
| E-04 (Partially Supported, Major) | HK1 matches the directly measured zone-center mode | no | answered with evidence in part; severity Major → Minor | Sec. II.1 (177 GHz at 300 K), Fig. 2c (147 GHz at 280 K); HK1 is negative and falling with either data set, so the sign and trend stand |
| E-10 (Partially Supported, Major) | Fig. 6 gives error bars; frequencies are measured; the offset changes no trend | no; error bars of Fig. 6 were not mentioned | verdict lowered to Supported; severity Major → none | Fig. 6a,c and caption ("one standard deviation"); Figs. 2–5. The remaining gaps are caveats recorded under D-01, E-04 and Sec. 4 of the synthesis |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | k = 0 range under field misread | C-02 rewritten; method note fixed | group_C, 05_methods, 06_synthesis | C-02 | yes, Partially Supported → Supported |
| 2 | Severity of the Fig. 5 discrepancy exceeded the rubric's test | D-01, E-04 Minor | group_D, group_E, 06_synthesis | D-01, E-04 | no |
| 3 | E-10 omitted the error bars in Fig. 6 and the zone-center agreement | rewritten; "Blocked by" removed | group_E, 05_methods, 06_synthesis | E-10 | yes, Partially Supported → Supported |
| 4 | Temperature offset said to explain the discrepancy; it does not explain all of the q-FM offset | stated in D-01, synthesis, Topic 2 | group_D, 05_methods, 06_synthesis | D-01 | no |
| 5 | D-03 did not say that Eq. (B1) agrees with the plot at 300 K | added | group_D | D-03 | no |

No source was marked as an error, so no sweep for one was needed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (E-05, the HMD(0) value), C-012 (A-04, the 1.98 eV assignment), C-013 (reference check only), C-014 (E-07, the power law), C-015 and C-016 (method standards, Topics 3 and 5). No Contradicted verdict and no Major or Critical severity rests on them.
