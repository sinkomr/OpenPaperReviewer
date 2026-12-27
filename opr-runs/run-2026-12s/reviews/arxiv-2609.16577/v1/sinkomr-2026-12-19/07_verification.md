# Verification log

Done in a fresh context: yes (a separate agent, Claude Sonnet 5.5, claude-sonnet-5-5, effort high as reported by get_session; it had the phase files and the paper but not the reasoning behind the review)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Cook et al. [34] | full_text | valid, but the review misdescribed the values it quotes | other | The 0.1 to 10 mA/W peak responsivities are, per [34]'s own reference list (refs 13 to 15, 30: first-principles calculations), calculated values; the review's wording ("reviews ... for known materials", "measured") was corrected in D-09, ref_34 and the synthesis, and the comparison is labelled context only. No verdict changed. |
| C-007, C-008 | Siebenaller [3], [4] | none | could not open | | A-08, D-05 stay Cannot Evaluate; E-01 stays Partially Supported at Low confidence. A web-search snippet that hinted the CLEO abstract calls the crystal centrosymmetric was not opened and is not used. |
| C-027 to C-030 | Hanamura [20], [21]; Birge [29]; Rumi and Perry [30] | none | not in the table | | Added as unverified (the review mentions [19] to [27] and [28] to [30] as groups). |

Valid and confirmed: C-001, C-003, C-004, C-005 (full text opened; quotations found verbatim: Tan et al. "proportional to light intensity" and the shift/drift sign-change passage; Liang et al. linear-to-square-root passage, reversed-polarity symmetry control, no mention of recombination; Zhou et al. "transition from linear to square-root dependence", calculated spectrum in Fig. 5d; Ghosh et al. "monoclinic C2/c structure", PL at ~1.95 eV), and C-002 (quotation found; see above). Record lookups matched for 22 further sources (C-006, C-009 to C-026), none opened, all unverified. 5 sources have no identifier.

## 2. Numbers

Readings were redone by digitizing the 300-dpi crops (axis frames calibrated from the plot box).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04: minima of laser power (Fig. A5 log panel) | 2.2, 0.87, 0.44 mW at 1.322, 1.228, 1.156 eV | 2.19, 0.87, 0.44 mW at 1.322, 1.228, 1.156 eV (938.1, 1009.6, 1072.7 nm) | digitized curve, local minima | yes |
| C-04: PR peaks vs minima | within 0.012 eV | peak 1 about 1.153 vs 1.156; peak 2 about 1.226 vs 1.228; peak 3 apex about 1.314 vs 1.322 (0.006 to 0.012 eV off); P at peak 3 is 2.7 to 3.0 mW | Fig. 2a apex positions | yes (peak 3 is the loosest; stated) |
| C-04: I = PR x P at peaks | peak 1 about 1.3 pA, peak 2 1.0 to 1.4 pA, neighbours 0.9 to 2.4 and 1.4 to 2.7 pA | peak 1 0.3 to 1.7 pA (3.0 nA/W x about 0.5 mW = 1.5); peak 2 1.15 x 0.87 = 1.0 pA, window 0.3 to 1.3; neighbours at 1.19 eV 1.3 to 2.2 pA, at 1.263 eV 2.0 to 3.1 pA; peak 3 0.86 x 2.7 = 2.3 pA against 1.5 to 2.7 pA beside it | PR from Fig. 2a (labels "1" "2" "3" sit above the traces and were excluded) | yes, within reading uncertainty |
| C-01: 1.25 to 1.45 eV | PR 0.28 to 0.40 nA/W, P 6.4 to 31.5 mW, I about 1.8 to 12 pA (factor about 5) | PR 0.26 to 0.37 (lower edge); P 6.40 to 31.49 mW; I 1.6 to 11.6 pA, a factor 5 to 7 | PR x P | yes |
| C-12 / C-01: 1.6 and 1.8 eV | I about 21 to 25 pA | 19.8 to 22.7 pA at 1.6 eV; 19.3 to 22.5 pA at 1.8 eV | PR x P (0.76 to 0.87 x 26.05; 2.62 to 3.05 x 7.37) | yes (review's 21 to 25 is slightly high at the top; immaterial) |
| C-06 | slope 85.0 ± 1.5 meV | 85.0 ± 1.53 meV, residuals 4, -1, -6, -1, 4 | least squares on (1,1150) ... (5,1490) | yes |
| C-07: 2 x 85 meV | 170 meV = 1370 cm-1 | 85 meV = 685.6 cm-1; 170 meV = 1371 cm-1 | x 8.0655 cm-1/meV | yes |
| C-07: Raman maximum (Fig. A1, page 7) | nothing above about 640 cm-1 (79 meV) | highest modes: nu-PS3 group at about 555 and 580 cm-1, bracket ends near 630 cm-1; trace flat to 700 cm-1 | read from the figure at 220 dpi | yes (the bound 640 is conservative; strongest high mode about 580 cm-1 = 72 meV) |
| C-07: spacing of power minima | 94 and 72 meV, mean 83 | 94 and 72 meV, mean 83 | 1.322-1.228; 1.228-1.156 | yes |
| A-07 | 5.83e-4 / 6.48e-8 = 8997 (9000:1) | 8997 | division | yes |
| C-08: Table II totals vs Table I ranges | peaks 1, 3, 4, 5 not in DB1, DB3, DB4, DB5; DB5 absent | totals 2.30, 2.46, 2.62, 2.80, 2.98; ranges DB1 2.34 to 2.38, DB2 2.53 to 2.59, DB3 2.80 to 2.88, DB4 3.02 to 3.13: with the stated pairing only peak 4 total (2.80) lies in any range, and it is DB3's lower edge, not DB4's | comparison | yes. One correction: the "shifted pairing" misses were given as 0.03 to 0.15 eV; they are 0.03 to 0.04 eV (peak 1 vs 2.33/2.34; peak 3 vs DB2 2.59; peak 5 vs DB4 3.02). Corrected in group C. Verdict stays Contradicted (the statement as written), Minor. |
| D-09: responsivity ratio | 1.5e4 to 1.5e6 | 1e-4 / 6.6e-9 = 1.5e4; 1e-2 / 6.6e-9 = 1.5e6 | division | yes (the quoted values are calculated; see section 1) |
| D-08: Fig. 3d local slopes and fits | 0.8 below 60, 0.57 at 60 to 100, 0.52 at 100 to 165; rms 0.24 pA for three forms; single power law n about 0.7 | 0.77 to 0.87 below 60; 0.55; 0.51; rms 0.26, 0.26, 0.27 pA for aP/(1+bP), a(1-exp(-bP)), aP/sqrt(1+bP); power law n = 0.68 (rms 0.28) | red points digitized, text labels removed, 3 W/cm2 bins | yes |
| D-10: a/b | about 17 pA (theta 0) | 0.085/0.0047 = 18 pA from my fit of the 60 to 165 window (the review's fit used the whole range, b = 0.0053) | fit | yes within reading noise |

## 3. Quotations

All 52 claim texts were matched against the paper text by build_claims: 32 exact, 14 matching as words only (symbols, subscripts, degree signs), 6 not found (A-06, B-11, C-01, D-03, D-06, D-07). Hand check of those six, and of the Critical and Major claims: A-06 and B-11/C-01 differ only by the line-break hyphenation of the pdftotext output ("fullwidth-half-max", "twophoton"); the B-11/C-01 sentence is the Abstract sentence and is correctly located; D-03 ("consistent with a reversal in the sign of Δχcv as different Eph probe different regions of the Brillouin zone", p. 5 to 6), D-06 and D-07 differ only in the symbols ∆, ∇k, ϕ, the degree sign and sub/superscripts. The Critical and Major claim texts (C-01, C-04, C-05, C-07, D-04, D-09, D-11, E-01, E-02, A-08) were found exact or as words only; the quotation "cannot conclusively determine the exact origins of peaks 1-5" and "further theoretical studies are required to clarify the precise origin" were found in the paper text. The other claim texts that matched only as words were not checked further. No mislocated quotation was found.

## 4. Consistency

Before this phase, verdict, severity and confidence agreed between the scrutiny blocks, Appendix A of the synthesis and the claims.json built from them. After the severity changes in section 5, the blocks, Appendix A and the regenerated claims.json agree again (claims.json built by build_claims --write after the edits: 31 Minor, 11 none, 7 Major, 3 Critical; 23 Partially Supported, 15 Unsupported, 11 Supported, 2 Cannot Evaluate, 1 Contradicted). Rubric rules checked: headline claims judged Unsupported are Critical (C-05, C-07); headline Partially Supported are Major (C-01, D-09, E-01, E-02); severity is empty for Supported; the Contradicted claim (C-08) and the Critical claims have a basis in the paper (Fig. 2a, Fig. A5, Tables I and II, Fig. A1).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | "PR = I/P is the standard normalization, the peaks are narrow and reproducible in the scan, peaks 4 and 5 are away from power minima, and the paper itself says the origin is not conclusive." | yes: the review multiplies back by P; peaks 1 to 3 at the three minima vanish into 1 to 2.7 pA; peaks 4 and 5 are called small bumps | none; Critical kept (if the peaks are not sample features, headline claims C-05 and C-07 stand in no form) | Fig. 2a with Fig. A5 (log panel); Sec. II.E (normalization by the power spectrum) |
| C-05, C-07 (Critical) | "We state 'consistent with' and 'cannot conclusively determine'; sidebands of an exciton need not match a single Raman mode." | yes (hedged wording noted; no discriminating test; 170 meV in transition energy vs highest Raman mode about 580 to 640 cm-1) | none | Sec. III.C p. 5; Fig. A1 |
| C-01 (Major) | "2PA is excited by the fs laser; PR rises at total energy above 3 eV where 2PA to the 1PA edge is expected." | yes (PR flat while P rises fivefold at 1.25 to 1.45 eV: response proportional to P) | none | Fig. 2a, A5 |
| D-04 (Major) | "The polarization-dependent sign reversal at fixed photon energy cannot come from fixed-direction junction fields; peaks of similar size argue against a simple junction effect." | partly: the review itself says the polarization reversal is the stronger bulk argument and is not tied to a bulk-only mechanism; no control (contact swap, mapping, second device, dark/drift current) separates bulk from interface | none; Major kept (the paper gives only a peak-size argument, p. 6) | Sec. III.D p. 6, Fig. 1c, Fig. 3a, 3b |
| D-09, D-11 (Major) | "'Consistent with' is the claim; p. 6 says further theory is required." | yes (verdict Partially Supported, "consistent with" accepted only in the weak sense) | none | Abstract; p. 6 |
| D-03 (Major) | "Written as 'consistent with'; the paper says further theory is required; Δχ is the standard shift-vector term." | partly | severity lowered Major to Minor; verdict unchanged (Unsupported) | p. 6: "further theoretical studies are required to clarify the precise origin"; the weak "consistent with" reading of D-09 survives; interface alternative is carried by D-04 |
| D-08 (Major) | "The curve goes from slope 0.8 to 0.5 and is fit analytically; we claim only that it is consistent with the shift-current model." | yes (verified: slopes 0.77 to 0.87, then 0.51 to 0.55; three saturating forms fit alike) | severity lowered Major to Minor; verdict unchanged (Partially Supported) | Abstract and p. 6 ("consistent with"); Fig. 3d shows a sub-linear transition; D-09 stands as written without the precise exponent |
| A-08, E-01 (Major) | "The structure is reported by us in [3, 4] with SHG and Rietveld; the abstract's wording follows it." | yes (sources could not be opened; [2] gives C2/c; the paper does not show or discuss the difference) | none; Cannot Evaluate (A-08) / Partially Supported at Low confidence (E-01) kept | p. 1 and p. 4 citations only |
| E-02 (Major) | "'Establish' refers to the several measured behaviours." | yes | none | Abstract last sentence |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [34]'s 0.1 to 10 mA/W peak responsivities were described as reviewed/measured values for known materials; they are first-principles calculated values | wording corrected and the comparison labelled context only | group_D.md (D-09), 06_synthesis.md (I-2), ref_34.md, citations.json (C-002 note) | D-09, D-13 | no |
| 2 | Defence pass: D-03 and D-08 rated Major although a caveat leaves D-09 standing as written | severity Major to Minor; synthesis problem I-3 moved to the minor list, D-03 removed from the I-2 heading, Appendix A rows updated, section 8 reference changed | group_D.md, 06_synthesis.md, claims.json | D-03, D-08 | no (severity only) |
| 3 | C-08: shifted-pairing misses given as 0.03 to 0.15 eV | 0.03 to 0.04 eV, with the pairs named | group_C.md | C-08 | no |
| 4 | Missing citation entries for references the review mentions as groups | C-027 to C-030 added (unverified) and added to Appendix B | citations.json, 06_synthesis.md | C-05, C-10 | no |
| 5 | C-007 note | search snippet recorded as not opened | citations.json | A-08, E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the phrases "reviews peak shift-current", "reviews for known" or "0.03 to 0.15", and no other source marked as an error is in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [3] and [4] (C-007, C-008: A-08, D-05, C-02, E-01), [1] (C-006: B-01, B-06, B-08), [40] (C-009: D-12), and C-010 to C-030 (record only or not looked up: E-04, E-06, B-05, C-01, C-05, C-10, D-12, D-13 and checklist items). No Contradicted verdict or Critical severity rests on an unverified source (C-08 rests on Tables I and II; C-04, C-05, C-07 on Figs. 2a, A1, A5).
