# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Gruenke-Freudenstein et al. 2025 | full_text | error | unsupported | The review called the SC1 step a "short dip"; the source gives no duration. Wording patched in A-03 and ref_9.md; the argument (the imaged 3 nm layer had seen an SC1 dip) stands. Status corrected. |
| C-009 | Volk and Wöhlecke 2008 (book) | none | could not open | — | Stays unverified; D-08 remains Cannot Evaluate. |
| C-010 | Journal version of the reviewed paper | metadata | could not open (record only) | — | Stays unverified; used only to say that it exists. |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-011 (8 sources). Notes: C-008 was given an arXiv identifier (2014 preprint) with a 2015 journal reference; the identifier is now the journal DOI, which matches on lookup; it was read as an abstract only. C-011 (Yuksel et al., ref. 11 of the paper) had been relied on in A-04 without a table entry and was added. The quotations of C-001 to C-007 match the downloaded source texts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | κi 7.5 ± 2.1 Hz; 21 ms | same | 32.5 − 25; √(0.7² + 2²); 1/(2π·7.5) | yes |
| B-04 | 13 to 64 ms; 14–47 ms | 12.7 to 63.7; 13.7–47.5 | κi = 12.5 or 2.5 Hz; 7.5 ∓ 1.96×2.12 | yes |
| B-04 | other 4760 nm devices 2.6–7.5 ms; mean T1/Te 0.50 | 2.6–7.5; 0.50 | 1/(1/T1 − 1/Te) on points re-read from Figs. 1c and 11; one point reads 2.2–2.5 ms (3.8–4.8 ms inferred) | yes, within reading error |
| B-05 | 95 % limit about 7 ms (if 1 s.d.) | 7.1 ms | 1/(2π·22.4 Hz) | yes, but the premise "1 s.d." was not stated by the paper (see 6) |
| B-06 | 2.1×10^8; 8.7×10^17; about 3×10^8 | 2.1×10^8; 8.7×10^17; 3.1×10^8 | 2π·3.35 GHz·10 ms; 2.43×10^8·3.6 GHz; 3.6 GHz/11.65 Hz | yes |
| B-06 | 20–40 times bulk-TLS Q | 21–44 | (2.4 to 5)×10^8 × 8.78×10^-8 | corrected to about 20–45 |
| D-03 | about 100 and 200 times | 98, 204 | 4.9×10^10 / 5×10^8, / 2.4×10^8 | yes |
| D-04 | 50–370 times | 54–363 | 0.189 / 3.5×10^-3, / 5.2×10^-4 | yes |
| D-05 | about 2000 times | 2400 | 5×10^8 / 2.1×10^5 | yes (order) |
| E-08 | T2 about 9 µs; 1/500 | 9.4 µs; 1/520 | 2/(2π·34 kHz); /4.9 ms | yes |
| A-07 | 480 | 479 | 11 970 / 25 | yes |
| E-03 | 35, 233 | 34, 233 | 1.26×10^5 and 8.6×10^5 over 3.69×10^3 | yes |
| E-05 | 11; 83 | 10.8; 83 | 11 ms / 1.02 ms; / 132 µs | yes |
| E-04 | f·Q factor about 500–1500 | about 400–1000 | (8.7×10^17 to 10^18) / (9.7×10^14 to 2×10^15) | no, corrected |
| B-02 | dip 1.5×10^-3, 0.013 dB | 1.47×10^-3, 0.013 dB | 2×25/34 000 | yes |

## 3. Quotations

All 43 claim texts were matched against the paper's text by program. 38 match exactly. B-03 and E-02 match as words only (symbols and powers of ten); B-06, B-07 and E-01 are not matched because a page break, a table or a superscript interrupts the extracted text; all five were checked by hand and are verbatim. E-01 had dropped the square in k2eff ("keff = …"); it was corrected in the registry and the block. Other quotations from the paper in the synthesis and blocks were matched; those not found are the review's own wording, or the three sentences above.

## 4. Consistency

The 43 rows of the synthesis table agree with the scrutiny blocks as built into `claims.json` in tier, verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | SC1-treated devices are clearly better, and Table IV variants 4 and 5 are a matched test of the SC1 clean | partly | answered with evidence: the matched pair supports a benefit, not removal of an amorphous layer; severity stays | — |
| B-02 | Spectra look Lorentzian; the simulation recovers κe up to Γϕ/κ of 10^4 (App. B) | yes, B-02 | none: only fast noise and the 2800 nm spectrum are covered | — |
| B-04 | The value is given for the 4760 nm device with its uncertainty, abstract says "up to", and Fig. 1c plots all six | yes, B-04 | none: κe for that device is still not shown | — |
| B-05 | Both tabulated wide-gap devices exceed 10 ms, and Fig. 1 states 95 % intervals for lifetimes | partly | answered: coverage wording corrected; "our resonators" still has to be narrowed | — |
| B-06 | Abstract ties Qi > 4×10^8 to the best inferred lifetime; devices are MgO-doped, so bulk congruent-LN loss need not apply | partly | answered with the MgO caveat; the bound remains one device at high power | — |
| B-07 | For the devices in Table I the ratios are 0.98 and 0.77 | yes, B-07 and B-08 | none: at 4760 nm the population mean is 0.50 (Table IV) and the abstract's conclusion does not carry it | — |
| B-08 | T1 follows Te over three orders of magnitude, and the 360 nm excess is assigned to metal, not material | yes, B-08 | none: about half the decay at 4760 nm is still not into the circuit | — |
| B-10 | One device at each wide spacing keeps over 80 % of its T1 at single phonons (Fig. 1c) | yes, B-10 | none: only one of the two is in milliseconds | — |
| C-02 | The claim is about the package, and variants 4 and 5 isolate the SC1 clean | partly | answered with evidence: C-02, A-03 and I-7 now credit the matched pair; the shadow-mask part is still not isolated | — |
| D-03 | The text names the best silicon nanomechanical resonators of ref. 2, electrically operated | yes, D-03 | none: the abstract says "best mechanical materials", and ref. 1 is far higher | — |
| D-04 | k2eff near 10^-3 is what Sec. I calls strong, about a thousand times electrostatic silicon; values are stated in Sec. IV | partly | none: the measured 5×10^-4 is below the paper's own range and 50–370 times below earlier LN crystals | — |
| D-05 | The sentence says "in principle" and names routes | yes, D-05 | none | — |
| D-06 | The new devices do sit far off the earlier trend in Fig. 3 | yes, D-06 | none: not at high coupling, and T2 was not measured | — |
| D-07 | Same platform, new process, far longer lifetimes (App. H) | yes, D-07 and C-02 | none: electrode placement and substrate also changed | — |
| E-08 | An outlook sentence; App. B states that dephasing dominates the linewidth | yes, E-08 | none: the conclusion does not carry the dephasing forward | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The 10 ms and Qi bounds were said to be at one standard deviation; the paper states no coverage for κe, and Fig. 1 calls stated lifetime uncertainties 95 % intervals | Coverage given as unstated; the one-standard-deviation figures made conditional | group_B, 05_methods, 06_synthesis | B-04, B-05, B-06 | no |
| 2 | SC1 step of C-003 called "short" | "Duration not stated" | group_A, ref_9, citations.json | A-03 | no |
| 3 | Matched test (variants 4 and 5) missing from A-03 and the synthesis, and understated in C-02 | Added | group_A, group_C, 06_synthesis | A-03, C-02 | no |
| 4 | Bulk-LN benchmark given without its congruent-LN context; range 20–40 | Caveat added; about 20–45 | group_B, 06_synthesis | B-06 | no |
| 5 | f·Q factor range 500–1500 | About 400–1000 | group_E, 06_synthesis | E-04 | no |
| 6 | Claim text of E-01 dropped the square of k2eff | Fixed | 02_claims_registry, group_E | E-01 | no |
| 7 | Ref. 11 preprint relied on without an entry | C-011 added | group_A, citations.json, 06_synthesis | A-04 | no |
| 8 | C-008 identifier pointed to the preprint year | Journal DOI | citations.json | B-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (D-08, which is Cannot Evaluate; the recollected antisite density there is marked unverified) and C-010 (the synthesis's note that a journal version exists and was not reviewed).
