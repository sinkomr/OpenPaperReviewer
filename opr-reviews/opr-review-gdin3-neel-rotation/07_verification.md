# Verification log

Done in a fresh context: no. The run had no tool for spawning sub-agents, so the whole method, including this phase, was run by one agent (SKILL.md allows this). To reduce the risk of seeing what was expected, every source was re-opened or re-queried in this phase rather than checked from notes, every number was recomputed by a script, and every claim text was matched by a script against a fresh text extraction of the PDF.
Web access: yes (arXiv, export.arxiv.org, api.crossref.org, api.openalex.org, api.semanticscholar.org reachable; journals.aps.org, sciencedirect.com, pubs.aip.org and hdl.handle.net did not resolve or were refused).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Kletowski et al., Physica B (2000) | metadata | could not open | — | kept as unverified; C-05 is Cannot Evaluate; F-09 rests on the paper's own numbers and C-004, not on C-008 |
| C-009 | Silva et al., Mater. Lett. (2016) | metadata | could not open | — | kept as unverified; G-01 rests on C-006 and the paper's own reference list |
| C-010 | Ramirez, Annu. Rev. Mater. Sci. (1994) | metadata | could not open | — | kept as unverified; C-03 rests on the paper's own MFT and C-002 |
| C-011 | Rastelli, Reatto, Tassi, as cited by the paper | none | could not open | — | record not found as cited; kept as unverified; F-12 rests on C-005 and the paper's own text |
| C-012 | Jensen & Mackintosh (book) | none | could not open | — | kept as unverified; F-10 is Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). `scripts/verify_citations.py citations.json` reports 10 records matching and 2 without identifiers; no correction or retraction on any record. For each valid source the quotation in `citations.json` was found in the opened text (arXiv PDFs converted with pdftotext for C-001 to C-005; OpenAlex abstracts for C-006, C-007).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 | Bc′ = 74 T from stated inputs | 74.18 T | 7 × 5585 / 0.0527 Oe = 7.42 × 10⁵ Oe | yes |
| C-04, C-05 | 2 K slope extrapolations 64 T and 3.5 µB at 32 T | 64.5 T; 3.47 µB | slope 0.76/7 = 0.1086 µB T⁻¹ | yes |
| C-02 | C ≈ 8.1, µeff ≈ 8.0 µB, θ ≈ −108 K from Fig. 3(b) | 8.09; 8.05; −108.6 | C = 250/30.9; √(8C); 300 − 50.5C | yes |
| C-03 | f = 2.29 | 2.286 | 105.16/46 | yes |
| E-02 | j3 = −0.097738 K = −0.008422 meV; j1 + 2j2 = 1.7995 K = 0.15507 meV | −0.097738; −0.0084224; 1.79952; 0.155071 | −(3TN − |θ|)/336; (TN/10.5 + 8j3)/2; × 0.0861733 | yes |
| E-02 | j3 uncertainty ±0.017 K, ±18% | 0.01735, 17.8% | √((3/336)² + (5/336)²) | yes (corrected from ±16%, see §6) |
| E-03 | margin 3TN − |θCW| ≈ 33 K | 32.84 K | 138 − 105.16 | yes |
| F-04 | θD = 120.9 K; phonon β 1.58 and 1.19 mJ mol⁻¹ K⁻⁴ | 120.9; 1.582; 1.187 | (12π⁴·4R/5β)^(1/3); 12π⁴·4R/(5·170³); × 0.75 | yes |
| F-05 | MFT jump 20.15 J mol⁻¹ K⁻¹ | 20.145 | 2.5R × 63/65 | yes |
| F-02 | 87% and 96% of R ln 8 | 86.6%; 96.2% | 1.80/2.079; 2.0/2.079 | yes |
| D-02 | χ(2 K, low B)/χ(TN) ≈ 0.63 | 0.627 | 0.032/0.051 | yes |
| F-07 | γ′T + bT³ gives 0.42, 1.6, 4.3 at 4, 8, 12 K | 0.408, 1.584, 4.296 | 0.07T + 0.002T³ | yes |
| F-07 | 3kBTN/(S + 1) = 30.7 K; ∆/TN = 0.62; 3/(S + 1) = 0.67 | 30.67; 0.618; 0.667 | 138/4.5; 28.45/46; 3/4.5 | yes |
| F-07 | e⁻¹⁴ at 2 K, e⁻⁴·⁴ at 6.5 K | ∆/T = 14.2, 4.38 | 28.45/2; 28.45/6.5 | yes |
| F-07 | MFT Cmag fit with Eq. (19) gives ∆ ≈ 20 K; MFT Cmag 12.5 J mol⁻¹ K⁻¹ at 30 K | 20.2 K; 12.54 | numerical solution of Eqs. (20)-(23), S = 7/2, TN = 46 K; least-squares fit 2-13 K | yes |
| F-08 | gap from Bsf 0.4-0.5 T ≈ 0.54-0.67 K | 0.537; 0.672 | 2 × 0.0578838 meV T⁻¹ × B / 0.0861733 meV K⁻¹ | yes |
| F-09 | ∆/gµB = 21.18 T; 34% below 32 T; factor 1.5 | 21.177; 0.662; 1.511 | 2.4516/(2 × 0.0578838) | yes |
| E-04 | C below A-type when J1 > 4J3 | JA − JC = 4J1 − 16J3 | from Eq. (B1) with q = (0, 0, π/a) | yes |

## 3. Quotations

All 46 claim texts were compared by script with a fresh pdftotext extraction of the PDF (whitespace and line-break hyphenation normalized). One was not verbatim: B-03 omitted the word "band" ("symmetry protected band topology"); corrected everywhere (§6). The remaining non-matches were confirmed by eye as artefacts of extraction (hyphenation at line ends, the stacked fractions "1/2", and column breaks inside the D-02 and F-11 sentences). Quotations from the paper inside the scrutiny blocks (Sec. II B on 4f treatment; "gapless Goldstone excitations"; "only two independent constraints"; "a possible magnetic configuration rather than an experimentally established magnetic structure"; "∼ 45 K"; "experimentally challenging owing to the large neutron absorption cross section"; "requires further targeted investigation") were checked by hand. The registry flattens subscripts and writes "Pm3̄m" where the PDF text layer has "P m3̄m".

## 4. Consistency

Verdict, severity and confidence of every claim were compared between the scrutiny files, Appendix A of the synthesis and `claims.json` (`claims.json` is generated from the scrutiny files by script). No differences after the A-01 change below. Group summary counts were rechecked: A 2/1/0/0/0, B 1/4/0/1/0, C 2/2/0/0/1, D 6/0/1/0/0, E 5/0/0/0/0, F 3/3/5/2/1, G 2/1/1/2/0; totals 21/11/7/5/2 = 46.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-07 | The n = −1/2 fit follows the data over the whole range while the T³ fit visibly fails (Fig. 6(c)). | yes, in F-07: the "T³ fit" is unspecified and has an offset βT³ cannot produce; a γ′T + bT³ form with the same freedom fits the read values; the Fig. 6(a) inset itself shows an excess T³ term | none; confidence kept at Medium because the alternative fit uses values read from the plot |
| F-08 | GdIn3 is cubic and multidomain; the 0.5 T anomaly may be domain reorientation, not an easy-axis spin flop, so the gap need not close at 0.5 T. | yes, in F-08: χ already equals χ⊥ by 1 T, so the Néel vectors in all domains are perpendicular to B by 1 T, which needs only an anisotropy of order 1 K; a 28 K anisotropy gap would hold them until about 21 T. Under either mechanism the paper's own reading (gap lifting the Goldstone mode, Bc = ∆/gµB) is inconsistent with its data | none; confidence Medium because the argument relies on standard spin-wave theory applied to a cubic system |
| F-08 | ∆ may be a gap of a different mode or at a different wavevector. | yes, in F-08 Alternatives: then it is not the Goldstone-lifting anisotropy gap the paper describes, and F-07 still applies | none |
| F-09 | 21 T and 32 T are of the same order, which is all that was meant. | yes: the paper says "close agreement", "quantitative consistency" and "independent experimental validation" | none |
| F-11 | The gap can be weak compared with the exchange (∆ < kBTN) and still be called weak. | yes: weak relative to exchange, but inconsistent with a 0.5 T flop | none |
| C-03 | Frustration here means competing exchange on several shells, which the J1-J2-J3 analysis shows. | yes: that narrower form is what the review says stands ("established in part") | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 claim text missed the word "band" | quotation corrected | 02_claims_registry.md, 03_scrutiny/group_B.md, claims.json | B-03 | no |
| 2 | j3 sensitivity stated as ±0.016 K, ±16% | ±0.017 K, ±18% (in quadrature) | 03_scrutiny/group_E.md, 05_methods.md | E-02 | no |
| 3 | A-01 had been given Partially Supported (Minor) for the unquantified "high-quality". On re-reading for the headline table, the indicators customarily offered for crystal quality are present (sharp single-grain Laue, clean Rietveld fit, free-ion µeff, sharp λ peak); the missing items (composition, growth details) are reporting gaps that do not make the claim false as conventionally meant. Changed on the merits, before the validator was run. | Supported, Medium confidence | 03_scrutiny/group_A.md, claims.json, 06_synthesis.md | A-01 | yes: Partially Supported → Supported |
| 4 | Original G-02 bundled a true part (C-type structure) with a false part (neutron powder) | split into G-02 and G-06 (Phase 3) | 02_claims_registry.md, 03_scrutiny/group_G.md | G-02, G-06 | split |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found to be in error; the five unverified sources are not the basis of any Contradicted verdict or Critical severity).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-008 (Kletowski et al. [15]): C-05 (Cannot Evaluate); mentioned in F-09 as the source of the 32 T value, which the review takes from the paper.
- C-009 (Silva et al. [16]): mentioned in G-01 for its title only.
- C-010 (Ramirez [29]): mentioned in C-03 as the paper's citation; not used for the verdict.
- C-011 (Rastelli et al. [61]): mentioned in F-12 as not found as cited.
- C-012 (Jensen & Mackintosh [27]): F-10 (Cannot Evaluate).
