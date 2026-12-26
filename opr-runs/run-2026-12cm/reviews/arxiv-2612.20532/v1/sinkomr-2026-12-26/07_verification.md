# Verification log

Done in a fresh context: yes
Web access: yes

Pages were read with WebFetch (a small model answers from the page) and curl; no sub-agent was launched in Phase 7. nature.com was not fetched.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Megdiche et al. 2014 ([50]) | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-006 | Hanen et al. 2020 ([59]) | metadata | could not open | — | stays unverified; E-01 rests on the paper's own numbers |
| C-007 | Waerenborgh et al. 2003 ([12]) | metadata | could not open (not tried beyond the record) | — | added to the table; only a remark on the title rests on it |

Valid: C-001, C-002, C-003, C-004 (4 sources).

- Record lookup: C-001, C-002, C-003, C-005, C-006 match; C-004 lacked the year in its reference text (added: 2025).
- C-001: re-read on PMC (PMC3569630): P21cn cell, irreversible P2/c above ~848 K, 1.59 eV edge. The record carries a correction notice (doi:10.1038/srep01723) that Phase 1 did not report. The notice could not be opened (PMC browser check; Europe PMC HTTP 500), so whether it touches these statements is unknown.
- C-002: abstract only. A fetch of the Crossref record returned a summary with 1.69 and 2.17 eV, volume 18, article 26; a direct request got HTTP 429. The recorded quotation and URL stand.
- C-003: re-read on PMC (PMC8948261): 1.67 eV, Fe 2p3/2 710.63 eV, Bi 4f7/2 157.6 ± 0.5 eV, K 2s 376.60 eV; no K 2p.
- C-004: arXiv v1 PDF text read: QMT n independent of temperature (~0.81), CBH decreasing, OLPT minimum then rise.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, I-1 | Eg 1.39/0.53 eV (ln), 0.604/0.232 (log10) | 1.40/0.53; 0.608/0.232 | 600 dpi: 1 kHz line (1.292, −2.89)–(1.610, −4.01); 1 MHz (1.294, −2.53)–(1.626, −2.98); Eg = 2kB × slope × (ln 10) | yes |
| E-01, I-3 | ANC 1.00 to 0.975×10⁻⁶; 1/Δf × 0.999–0.974 | 1.004 to 0.984×10⁻⁶; × 1.003–0.983 | 600 dpi: ticks are 1.005, 1.000, … 0.985×10⁻⁶ shown rounded; 1/999 kHz = 1.001×10⁻⁶ s | **no**, corrected |
| F-02, I-2 | −3.3 %/K secant; 2.1; 1.3, 2.6, 1.6, 1.1 | −3.26 to −3.33; 2.09; 1.34, 2.63, 1.56, 1.10 | (33−268)/(100×72); ln(268/33)/100; ln of adjacent ratios/50 | yes |
| F-03 | β ≈ 7.35×10³ K; Sf 1.46; 110 K per 5 % | 7.35×10³; 1.44–1.46; 111 K | ln(525/19)/(4.515×10⁻⁴); log10(525/18 to 19); 0.05/4.515×10⁻⁴ | yes |
| F-03 (new) | Ea/kB = 7.47×10³ K | 7.47×10³ K | 0.644/8.617×10⁻⁵ | yes |
| D-11 | 49, 39, 85, 69 Å | 49.2, 38.8, 85, 68.7 Å | Eq. 10 with χ, NF, T; ×9^¼; (3/8)χ(TF/T)^¼ | yes |
| D-10 | Ea(298 K) 0.400 eV | 0.4002 | 0.25 kB (4.5×10⁹)^¼ 298^¾ | yes |
| A-02 | 265.32, 264.53, 259.9 Å³ | same | a·b·c (× sin 94.43°) | yes |
| A-04 | Qmax 5.24 Å⁻¹ | 5.244 | 4π sin 40°/1.5405 | yes |
| D-09 | TF ≈ 4×10⁹ K; NF 7.75×10¹⁷ | 4.2×10⁹; 7.75×10¹⁷ | slope of ln σ against T^−¼ from Fig. 5b; Eq. 8 | yes |

## 3. Quotations

All 33 claim texts were matched against the paper text: 32 exactly; F-05 failed only on a line-break hyphen and was checked by hand (verbatim, in the Abstract; the "Sec. 4" in its location was wrong and was removed). Quoted fragments in the scrutiny blocks and synthesis were matched mechanically; the only one not found is the quotation from source C-002.

## 4. Consistency

No differences found before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | Edges differ from the cited ones, so Mn changed something | no | answered; confidence High → Medium (outside source abstract only) | — |
| C-05 | Edge lies within "1.6–2 eV"; Mn is mixed valent | partly | answered with evidence (Sec. 3.3 puts Mn2+ in a minor impurity phase) | — |
| D-07 | The axis is logarithmic, the formula standard | yes | none | — |
| D-08 | "Same range" is loose wording | yes (Sec. 3.6 gives two frequencies) | none | — |
| E-01 | ANC does fall, and Eq. 12 is from the literature | partly | numbers corrected; conclusion unchanged | — |
| E-02 | n(T) also changes trend near 150 °C | no | answered; confidence High → Medium | — |
| F-02 | TCR is local, α is a two-point fit | no | answered with evidence; unchanged | — |
| D-05 | Upper ranges follow QMT and CBH trends | no | verdict raised from Unsupported to Partially Supported; severity Critical → Major | Fig. 5c, Sec. 3.6: n flat at 150–300 °C, falling above; agrees with C-004's QMT and CBH trends, so a narrower form survives |
| A-02 | Monoclinic KBFO is reported; c = 5.59 is a typo | yes | none | — |
| A-03 | The paper states a minor impurity phase | no | severity Major → Minor | Sec. 3.3, "some minor impurity phase as also seen in XRD"; the conclusion claims phase formation, not a single phase |
| D-10 | Sec. 3.6 says Table 2 is from Eqs. 9, 10 | no | answered; unchanged (abstract and Sec. 4 present it as a result) | — |
| D-11 | The decrease stands | yes | none (the quoted lengths are in Sec. 4) | — |
| E-03 | Fig. 6e shows the fit following the data | partly | none; the separation still has no element values | — |
| F-01 | The range is 300–500 °C and DC data agree there | no | verdict Partially Supported → Supported; severity Major → none; confidence High → Medium | Sec. 3.6, Figs. 5a, 5b and Fig. 6e: conductivity rises and arcs shrink over the range, so NTC holds independently of the 1 kHz choice |
| F-03 | β equals Ea/kB from DC data | no | verdict Partially Supported → Supported; severity Major → none | Sec. 3.6, Fig. 5b, Ea = 0.644 eV (7.47×10³ K) |
| F-04 | NTC and β are sound | partly | unchanged (Major); wrong wording "DC behaviour not shown" removed | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | ANC range misread from rounded axis labels | 1.004–0.984×10⁻⁶; ratio statement and Eq. 12 reading restated | group_E, synthesis | E-01 | no |
| 2 | Review said no DC R(T) was shown; σdc at 473–673 K is in Fig. 5b | wording removed | group_F, synthesis | F-01, F-04 | F-01 yes |
| 3 | Independent support for β overlooked | added | group_F, synthesis | F-03 | yes |
| 4 | QMT/CBH agreement with C-004 not stated | added | group_D, synthesis | D-05 | yes |
| 5 | Paper's own impurity statement not weighed | added | group_A, group_C, synthesis | A-03, C-05 | no (A-03 severity) |
| 6 | Correction notice on C-001 not reported | noted | citations, synthesis | A-02, C-05 | no |
| 7 | [12] used but not in the citations table | C-007 added | citations, synthesis | — | no |
| 8 | C-004 year; used_for of C-005, C-006 | fixed | citations | D-05, E-01 | no |
| 9 | F-05 location | "Abstract" | group_F, registry | F-05 | no |
| 10 | Replies and confidence from the defence pass | added | group_C, group_D, group_E, group_F, synthesis | C-04, D-10, E-02, F-02 | no |

Final sweep: after corrections, no source is marked as an error, so none is in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 ([50], cited by the paper for OLPT; no verdict rests on it); C-006 ([59], cited for Eq. 12; no verdict rests on it); C-007 ([12], only the remark that its title names a different compound). Also open: the content of the correction to C-001, and the full text of C-002.
