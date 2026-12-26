# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Could not open beyond the bibliographic record:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Hermann et al., Physica C 209, 199 (1993) | metadata | could not open | — | stays unverified; no verdict of Contradicted or Critical rests on it |
| C-012 | Hussey et al., Nature 425, 814 (2003) | metadata | could not open | — | stays unverified; D-04 uses the paper's plot of it |

Valid: C-001 to C-007, C-009, C-011, C-013, C-014 (11 sources). Record lookup (`verify_citations.py`): 13 matches of 13. C-001 (quotation and its context) and C-002 (Fig. 2, Methods, sample table) were reread; C-004, C-005, C-006 and C-009 abstracts were fetched again; the quotations of C-003, C-007 and C-011 were matched in the downloaded copies. C-013 and C-014 rest on the Phase 4 quotations.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-1 | 10 K: 3100 vs 3350, 7 % low | 7.5 % low | 3100/3350 = 0.925 (Fig. 5, 400 dpi) | yes |
| E-02 | 30 K: 3950 vs 6250, 36 % low | 37 % low | 3950/6250 = 0.632 | corrected |
| E-02 summary | 60 % upturn | 58 % | 6250/3950 = 1.58 | yes |
| E-01 | ratios 2 to 4 | 2.2 to 4.9 | 2700/1250 = 2.2; 3450/1250 = 2.8; 2700/700 = 3.9; 3450/700 = 4.9 | corrected to 2 to 5 |
| E-04 | [16] within 25 % of the 10 K estimate | 16 % below it; about 45 % below the estimate at 20 K | 2800/3350 = 0.84; 3300 + 2900 × 10/16 = 5110; 2800/5110 = 0.55 | framing corrected |
| E-06, I-1 (added) | doping ratio | 1.27 measured, 1.87 calculated | 3950/3100; 6250/3350 | added |
| D-04 | 2.6 to 3.3 | 2.6 to 3.3 | 465/180; 465/140 (Fig. 4c, 300 dpi) | yes |
| C-01 | bulk band "about 2-fold", devices inside it | nearest-Tc differences 5 to 24 % (device 1) | Fig. 3b at 900 dpi: 0.421/0.445, 0.249/0.296, 0.096/0.127 at 300, 200, 100 K | corrected |
| C-03 | nH 0.22 from the Fig. 3c slope | 0.20 to 0.22 | n = B/(eρH), ρH = 5.0-5.5 µΩ cm at 10 T; × 173.4 Å³ | corrected |
| D-05 | Table III sums to 24; 35 K row is a mean of 390, 419, 443 | sum 24; mean 417.3 ± 15 | 2+2+3+3+2+1+1+4+4+1+1; other rows reproduce from Table II | yes, "equals" softened |
| D-05 | 25 K spread 17 % | 15-16 % | (357−307)/307 = 0.16 | corrected |
| D-08 | RRR about 20 | about 21 | 518/25 (Fig. 4c) | yes |

D-02's pixel widths were not recomputed.

## 3. Quotations

All 33 claim texts were matched against `raw.txt`: 32 exact. D-07 is split by a page break; checked by hand in the layout text, verbatim. The Rourke quotation was compared with the published PDF and is verbatim. The sentence from p.6 added to I-1 was compared with the paper.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` were found before the corrections. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Major) | p.6 already calls the 30 K match only "plausible" and the dashed lines an extrapolation | in part | quoted in the block and I-1; severity kept: the abstract and Discussion ignore the limit | — |
| E-05 (Major) | the sentence says "suggests"; [19] supports isotropic scattering at low T | yes | none: shown for one doping only | — |
| E-06 (Major) | earlier data really did lie below the estimate, and the doping dependence was the open problem | in part | answered with the measured 30 K to 10 K ratio (1.3 against 1.9) | — |
| E-04 (Major) | both curves in Fig. 5 lie below the estimate at their doping; comparing the 20 K data of [16] with the 10 K estimate mismatches doping | no | verdict raised to Supported, severity removed | Fig. 5: [16] labelled Tc = 20 K, estimates at 10 and 26 K; the curve is below both, so the statement holds wherever in that range it is compared |
| B-04 (Major) | Ga+ FIB at −60 °C, used for the STEM lamellae, was also used for devices, and is warmer than the Xe+ route | no | verdict raised to Supported, severity removed; the homogeneity sentence split off as B-05 (Minor) | Methods p.8 ("Devices were also fabricated using a Ga+ FIB … −60 °C") and p.9; Fig. 2 shows intact structure after that route |
| C-01 (Major) | the grey curves' transitions show their Tc; the spread is doping, and the devices follow curves of similar Tc | no | verdict raised to Supported, severity removed; kept as a note | Fig. 3b: transitions near 57 and 80 K beside the devices at about 55 and 78 K; differences up to about 25 % leave the reproduction, and the exclusion of a threefold error, standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 omitted that devices were also made with the Ga+ −60 °C route | block, issue, methods and headline table rewritten; B-05 added | group_B, registry, 05_methods, 06 | B-04, B-05 | B-04 Partially Supported → Supported; B-05 new, Partially Supported |
| 2 | C-01 treated the bulk doping spread as sample scatter | block rewritten; issue removed | group_C, 05_methods, 06 | C-01 | Partially Supported → Supported |
| 3 | E-04 compared 20 K data with the 10 K estimate | block rewritten; removed from I-1 | group_E, ref_9, 05_methods, 06, citations | E-04 | Partially Supported → Supported |
| 4 | numbers in section 2 above | corrected | group_C, group_D, group_E, 06 | C-03, D-05, E-01, E-02 | no |
| 5 | C-002: values read from Fig. 2 slightly off; recorded quotation was about the Tc criterion, not the Hall data; supplement statement on disorder generalised beyond LSCO | values, quotation and wording fixed | group_C, group_F, ref_32, citations | C-03, F-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (bulk ρc values and transition widths: D-02, D-07) and C-012 (bulk ρc curve in Fig. 4c: D-04, D-07), both as the paper reports them.
