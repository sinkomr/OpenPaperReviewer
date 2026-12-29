# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by the network proxy during the record lookup)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | de Rooij et al., ref. 18 | full_text (arXiv v2) | error in one statement | other (a parameter reported as the gap broadening) | patched D-04; D-04 verdict and severity unchanged |
| C-007 | Read and Altman, ref. 69 | metadata | could not open | | kept as unverified; only D-09 (Cosmetic) rests on it |
| C-009 | Kaplan et al., ref. 37 | none | could not open | | kept as unverified; only the D-03 recomputation (Minor) rests on it |

Valid: C-002, C-003, C-004, C-005, C-006, C-008 (6 sources).

Record lookup: 7 matches and 2 year mismatches (C-001, C-008), which are the arXiv year against the journal year. The journal DOIs of refs. 9, 18, 20, 22, 23, 33 and 35 were looked up separately and all matched on first author and year, including ref. 23, whose lookup had failed in Phase 1. Refs. 34 and 48 had been described in B-06 and A-03 without being opened; both sentences now say so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 normalised curves | 0.0071 and 0.0090 at 75–100 µs; about 28% | 0.00705, 0.00905; 1.28 | vector paths of Fig. 3(b), mean over window divided by peak | yes; the four curves agree again at 150–200 µs, so a constant baseline offset does not explain the mid-time order |
| B-05 early times | 0.31 to 0.27 at 5 µs | 0.307 to 0.267 | same | yes |
| B-04 height per energy | 0.274–0.285 rad/eV | same | peak / photon energy | yes |
| C-01 initial decay times | 3.4, 3.2, 2.7, 2.0 µs | same | log-linear fit 1–5 µs, Fig. 4(b) paths | yes |
| C-01 late values | 0.0083, 0.0039, 0.0064, 0.0023 | same | 50–75 µs mean / peak | yes |
| B-09 tail against fluctuations at 120 mK | 75 and 110 µs against 20 µs | about 77 and 109 against 20–21 µs | read from Fig. A1 at 300 dpi | yes |
| B-10 values below 100 mK | about 95–150 and 150–190 µs | about 98–155 and 150–195 µs | same figure | yes, within reading error |
| D-02 counts | 8 × 10³ made, 4 × 10² resident | 8.2 × 10³, 3.6 × 10² | 0.59 × 1.84 eV / 132 µeV; 36 µm³ × 10 µm⁻³ | yes |
| D-03 times | 0.096, 7.0, 24 µs, 0.77 ns | 0.096, 7.03, 23.9 µs, 0.77 ns | numerical integral of the recalled emission formula, τ0 = 81 ns, 100 mK | yes (formula itself unverified) |
| A-03 density | 230 µm⁻³; n0 120 or 460 µm⁻³ | 229; 122, 463 | Eq. (3); 1/(2Rτ), with and without the 3.8 factor | yes |
| A-06 time | about 60 ps | 64 ps | (44 nm)² / (2 × 0.151 cm²/s) | yes |

## 3. Quotations

All 34 claim texts were matched mechanically against the paper's text: 34 exact. Quoted phrases of three or more words in the synthesis, methods file and scrutiny files were also searched. One in synthesis finding I-3 was a shortened form of the paper's sentence in Sec. V B; it now gives the full wording. The other non-match is the title of ref. 69, which is not paper text.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json` (34 compared).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The differences are invisible on the plotted log scale and far smaller than a pairwise term would give. | yes, in part: the review says so and still finds 15–28% differences with no overlay or uncertainty | none | — |
| B-06 | A higher photon energy gives more quasiparticles, so self-recombination must change the shape (Sec. V A). | yes: this assumes local density grows with energy | none | — |
| B-07 | One absorption site and a width independent of energy (Sec. II C) make density grow with energy. | yes: that is a model assumption, not tested; the clustered alternative is a judgement, hence Medium confidence | none | — |
| B-09 | Appendix A itself says the times differ below 130 mK. | yes: Sec. V B and Sec. VI state the equivalence without the range, so the conclusions go on to ignore the caveat | none | — |
| C-01 | Only a faster initial decay is claimed, and it follows the volume in data and model (Sec. IV B). | yes: the trend is granted; the cause is not tested by energy dependence on the small device | none | — |
| C-03 | "Validated" means the volume trend. Sec. IV B already says the model does not describe the data. | yes: Sec. VI claims validation of model and parameters despite that | none | — |
| D-01 | It is offered as a hypothesis needing more modelling (Sec. V B). | yes: the partner shortage is not stated by the paper, and Sec. V C attributes the decay to this mechanism | none | — |
| D-02 | Localisation sites are numerous (ref. 18), and a non-equilibrium population could fill them. | partly | answered with evidence: ref. 18's site density is not an occupant density, and it takes the read-out excess to be small (added to D-02) | — |
| D-05 | Appendix A states that the low-temperature tail is unexplained. | yes: Sec. VI says it is consistent with equilibrium with no temperature range | none | — |
| E-04 | Fast decays in several disordered films are known (Sec. I), and absorption against resistivity is established (ref. 73). | yes: disorder is not varied here and the materials differ | none | — |

No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 18's parameter of order 10⁻⁵ was called the broadening; the gap broadening it gives is 8.9 × 10⁻⁴Δ0 | Replaced | group_D.md, ref_18.md | D-04 | no |
| 2 | Refs. 34 and 48 described without having been opened | Reworded as the paper's citations, not opened | group_A.md, group_B.md | A-03, B-06 | no |
| 3 | Thermal density near 110 mK given as "a few tens" | "Roughly 10–30", with ref. 18's site density added | group_D.md, ref_18.md | D-02 | no |
| 4 | Shortened quotation in finding I-3 | Full wording | 06_synthesis.md | D-02 | no |
| 5 | Unverified sources not marked at D-03 and D-09; citation status pending | Marked; table and header updated | 06_synthesis.md | D-03, D-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. 69 concerns tantalum film structure, judged from its title; D-09). C-009 (scattering-time formula recalled, not read; D-03). Curve readings come from the published figures, not from the data deposit, which was not opened.
