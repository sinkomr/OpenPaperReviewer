# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (verify_citations.py): all records match. Every recorded quotation was compared with the downloaded source text; C-006, C-007, C-014, C-016 and C-017 did not match mechanically (symbols, two-column layout) and were checked by hand.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Girod et al. 2020 | full_text | error | unsupported | The synthesis said the study allows open bands "without nodes". It does not say so. Reworded; C-02, C-06 verdicts unchanged |
| C-016 | Vishik et al. 2010 | full_text | error | unsupported | The review used 1.8 eVÅ as a near-nodal Bi2212 velocity; it is the 30–40 meV velocity, and the near-nodal one falls with underdoping. B-09 rewritten; verdict unchanged |
| C-021 | Correction notice for Ref. 50 | metadata | could not open | — | Kept as unverified; publisher page returned HTTP 403. No claim rests on it |

C-020 (Hassinger et al., the paper's Ref. 33) was added: the review said it was not opened although an arXiv copy had been downloaded. Read in this phase.

Valid: C-002 to C-015, C-017 to C-020 (18 sources). C-011 supports what the review cites it for; its own remark that quantum oscillations give 200 Å for Hg1201 disagrees with the work it cites (85 Å for Hg1201, 200 Å for YBCO), and the review does not use that number.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | Eq. 2 intercept 14.37, γB 5.33 meV | 14.34, 5.32 | least-squares fit to 15.2, 17.1, 19.9, 22.7 at 1, 3, 8, 15 T | yes |
| B-02 | √B intercept 12.6; rms 0.06 against 0.25 | 12.58; 0.03 against 0.19 | same points, rounded to 0.1 | intercept yes; rms depends on the rounding, ordering same |
| B-07 | 22.6 ± 2.8; √B gives 19.9 | 22.5 ± 2.8; 19.9 | 14.3, 1.75, 12.6 divided by 0.634 | yes |
| B-03, B-06 | 0.12; 0.46 | 0.121; 0.461 | (5.3/(0.61×25))²; ×25/6.55 | yes |
| B-03, I-2 | 1040 Å gives 0.12 | 0.121 | ħvF/2ℓ = 0.79 meV; /6.55 meV | yes |
| B-06, I-2 (added) | 85 Å gives 0.4 | 0.41 | F = 847 T, m* = 2.7: vF = 6.9×10^4 m/s; ħvF/2ℓ = 2.66 meV; /6.55 | new |
| B-06, I-2 (added) | 18 K gives 0.7 | 0.74 | π×18/76 | new |
| I-2 | 30–40 % excess gives 15–17 | 16–17; 15 at 50 % | 14.3/1.3, /1.4, /1.5, divided by 0.634 | yes |
| C-01, I-1 | ≈ 23 | 23.0 | ħ×2.5×10^5×0.7×10^10/(2×25 meV) | yes |
| C-01, I-1 (added) | YBCO about 27 | 26.9 | same with Δ0 = 4kB×62 K = 21.4 meV | new |
| C-01 | 22.5 ± 2 | 22.5 ± 2.0 | 18×95/76; 1.6×95/76 | yes |
| C-04 | 4.0; 3.0 times | 4.02; 2.99 | 1.49×2.7; 12/4.02 | yes |
| C-05 | ±2.2, ±2.4 | 2.18, 2.39 | quadrature of 1.75 or 2 with 1.3 | yes |

## 3. Quotations

All 25 claim texts were matched against plain.txt: 22 exact. A-02, B-03 and B-09 are split by figure text or symbols and were checked by hand against paper.txt; all three are verbatim and correctly located.

## 4. Consistency

Before this phase no difference was found between blocks and synthesis (no claims.json existed). claims.json was built from the blocks. B-05 confidence and C-07 severity were changed in both the block and the synthesis.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | Thermal Hall, quantum oscillations and Nernst show cleanliness, and the cited studies themselves call the rise slight | partly: the reply rested on 1040 Å alone and left out much shorter quantum-oscillation paths | evidence added on both sides; verdict and Major kept | — |
| B-07 | The claim is conditional on one node, and ±3 covers the √B value (19.9) | partly | noted that model choice alone barely leaves the interval; Major rests mainly on the scattering term and is kept | — |
| C-01 | At equal doping other cuprates give about 10 (Fig. 3), so one node at 23 is hard to explain | partly | answered: the review now says the Tc-based scaling fails for YBCO, and that the paper's Hg1201 ARPES point is already high; verdict and Major kept | — |
| C-02 | The wording is "points to", and the specific heat independently requires extra states | yes, in I-1 and C-03 | none: the specific heat does not locate nodes | — |
| C-06 | "While the details … need to be clarified", "most naturally" is a hedged judgement | yes, in I-1 | none: the hedge does not address an unmeasured vΔ | — |
| C-07 | The sentence is hedged and qualified by the next one; no conclusion depends on it | no | severity lowered Major → Minor | Sec. IV, p. 5: "in principle … modulo any complication" and "Having said this, the detailed Fermi surface … may well differ". The conclusions about Hg1201 do not use the generalization |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The scattering discussion offered the 1040 Å path as a reply and omitted the quantum-oscillation rates in the paper's Refs 13 and 14, which agree more with the fit | Added 85 Å (about 0.4) and 18 K (about 0.7), with their limits | group_B, 05_methods, synthesis, citations | B-03, B-04, B-06, B-07 | no |
| 2 | Bi2212 velocity misdescribed; "ARPES finds no smaller vF" overstated (the Hg1201 sample is at Tc = 95 K) | Rewritten | group_B, synthesis, citations | B-09 | no |
| 3 | "Open bands without nodes" attributed to Girod et al. | Reworded | synthesis, citations | C-02, C-06 | no |
| 4 | Single-node estimate presented without noting that the same scaling fails for YBCO ("accounts for the measurement exactly") | Caveat added | group_C, synthesis | C-01 | no |
| 5 | Ref. 33 reported as not opened; sources' own wording ("slight", "modest") not mentioned | Opened (C-020); wording noted | group_B, synthesis, citations | B-05 | no; confidence High → Medium |
| 6 | C-07 rated Major although hedged, qualified and not relied on | Minor; I-3 moved to section 4 | group_C, synthesis | C-07 | no; severity Major → Minor |
| 7 | Correction notice on Ref. 50 cited without a table entry; Le Tacon title incomplete | C-021 added; title fixed | citations, synthesis | none | no |
| 8 | Source remark on quantum-oscillation path and √vΔ dependence of the thermal-Hall path not recorded | Note added | 04_references/ref_24 | B-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-021, the correction notice on the paper's Ref. 50 (record only). Only the Phase 1 note that such a notice exists rests on it.
