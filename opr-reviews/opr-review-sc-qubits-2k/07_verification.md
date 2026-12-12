# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so every phase, including this one, was run by the same agent that wrote the review. To limit the effect, the checks below were done mechanically where possible: quotations were matched by script against the extracted text, verdicts were compared by script across files, records were re-checked with `verify_citations.py`, and every derived number was recomputed from its inputs.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Kushnir et al. 2009 [32] | metadata | could not open | none | kept as unverified; only A-04 mentions it, and only to say the ξNb value is unverified |
| C-013 | Wheatley et al. 1968 [12] | metadata | could not open | none | kept as unverified; H-01 given Low confidence |
| C-014 | Wikus and Niinikoski 2010 (DOI of [13]) | metadata | could not open | none (the error is the paper's: its ref. [13] gives the wrong author, volume, pages and year for this DOI and title) | kept as unverified; the miscitation is reported as a cosmetic point |
| C-015 | Burnett et al. 2019 [61] | metadata | could not open | none | kept as unverified; triage only |
| C-016 | Sears et al. 2012 [39] | metadata | could not open | none | kept as unverified; triage only |
| C-017 | Clerk and Utami 2007 [40] | metadata | could not open | none | kept as unverified; triage only |
| C-018 | Blais et al. 2021 [51] | metadata | could not open | none | kept as unverified; triage only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-012 (11 sources). Each was opened as full text (arXiv versions) in this run, and the supporting quotation in `citations.json` was taken from the opened text. `verify_citations.py` on `citations.json`: 17 records match. The one "mismatch" is C-006, where the script compared the arXiv record (2017) with the journal year (2018); the journal record has no DOI in the paper's list.

Checks of what each source is cited for:
- C-001: Appendix H Eq. (1) has the [1 + coth(ħωq/2kT)] heating term and Eq. (2) the quasiparticle term; the abstract gives "unaffected by quasiparticles up to 1 K"; "11–24 GHz" and "up to approximately 250 mK" are in the text. Confirmed for C-02, C-03, C-04, H-03, H-05.
- C-002: abstract gives 62 µs and 0.16 K; Fig. 2 caption gives 2Δ = 2.89 meV; the text says "waveguide resonator for dispersive readout". Confirmed for A-01, A-05, D-04, G-03, H-02, H-07.
- C-003: abstract quotation confirmed for H-04.
- C-004: Eq. (3.11) and ζ = −g⁴/Δ³ confirmed; the model is a two-level qubit (Jaynes-Cummings). Confirmed for F-02.
- C-005: Eq. (1) thermal plus residual density and Eq. (2) gap-difference activation; residual fraction 10⁻⁹-10⁻⁵ in the introduction. Confirmed for C-03.
- C-006: Table I (Al Tc 1.21 K, σN 180 /µΩ m) and γB definition. Confirmed for A-02, A-04.
- C-007: common gap, ξ values, γBN = 2.7 fit for Nb STJs. Confirmed for A-03, A-04, A-05.
- C-008: abstract on Tc calculation compared with Ti-Al data. Confirmed for A-03 and P-54.
- C-009: Nb Tc 9.2 K and ρ = 8.8 µΩ cm. Confirmed for A-04.
- C-011: circle fit with diameter correction. Confirmed for E-01.
- C-012: Eqs. (4)-(6) decompose the frequency shift into TLS and quasiparticle terms. Confirmed for E-06.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | bulk Nb gap 1.398 meV | 1.398 meV | 1.764 × 8.617 × 10⁻⁵ eV/K × 9.2 K = 1.3985 meV | yes |
| A-02 | 0.85 × 1398 µeV | 1188 µeV | 0.85 × 1398 | yes |
| A-04 | σNb | 1.14 × 10⁷ S/m | 1/(8.8 × 10⁻⁸ Ω m) | yes |
| A-04 | ξAl for 10 nm film | ≈73 nm | √(10 × 1600 / 3) = √5333 = 73.0 nm | yes |
| B-01, F | g²/Δ | 1.802 MHz | 73.3² / 2981.5 = 5372.9 / 2981.5 | yes |
| B-02 | α and two-photon line | −130 MHz, 8.690 GHz | 8.625 − 8.755; (8.755 + 8.625)/2 | yes |
| B-03 | Purcell limit | ≈2.9 ms | κ = 2π × 5.7735 GHz / 6.4 × 10⁴ = 2π × 90.2 kHz; (g/Δ)² = 6.04 × 10⁻⁴; 1/(5.67 × 10⁵ s⁻¹ × 6.04 × 10⁻⁴) = 2.92 ms | yes |
| C-03 | thermal QP fraction at 450 mK | ≈2 × 10⁻¹⁴ | kT = 38.78 µeV; Δ/kT = 1188/38.78 = 30.6; √(2π × 38.78/1188) = 0.453; 0.453 × e^−30.6 = 0.453 × 5.1 × 10⁻¹⁴ = 2.3 × 10⁻¹⁴ | yes |
| C-03 | heating-only T1 at 200, 300, 400, 450 mK | 1.69, 1.45, 1.26, 1.17 µs | T1 = 2 × 1.93/(1 + coth(0.2101/T)); coth values 1.279, 1.655, 2.076, 2.295 | yes (1.255 rounds to 1.26) |
| E-02 | photons at −120 / −140 dBm at chip | ≈880 / ≈9 | Qc = 1/(1/6.4 × 10⁴ − 1/1.45 × 10⁶) = 6.70 × 10⁴; QL²/Qc = 6.11 × 10⁴; ħω² = 1.387 × 10⁻¹³ J/s; n = 2 × 6.11 × 10⁴ × P/1.387 × 10⁻¹³ = 882 at 10⁻¹⁵ W | yes |
| E-02 | loss implied by 4-8 photons | 80-83 dB | n = 4 → P = 4.5 × 10⁻¹⁸ W = −143.4 dBm; n = 8 → −140.4 dBm; minus −60 dBm | yes |
| E-03 | dressed / decoupled ratios | 15-50 | 0.99/0.04 ≈ 25; 2.2/0.04 ≈ 55; at 1.2-1.25 K 1.37/0.04-0.07 ≈ 20-34, 2.95/0.15-0.19 ≈ 16-20 | yes (rounded to 15-50 in the synthesis; E-03 block states ≈50 and ≈15-20) |
| E-06 | Nb QP factor at 1 K | ≈9 × 10⁻⁸ | Δ/kT = 1398/86.17 = 16.2; e^−16.2 = 9.2 × 10⁻⁸ | yes |
| E-09 | ffit vs fq | 6% | 9.3/8.755 = 1.062 | yes |
| F | ζ/2π | −1.09 kHz | (1.802 MHz)²/2981.5 MHz = 1.089 × 10⁻³ MHz | yes |
| F | transmon χ | −82 kHz | 1.802 × (−130/2851.5) = −0.0822 MHz | yes |
| F | nr at 1.0 and 1.25 K | 3.13, 4.03 | hfr/kB = 5.7735 × 10⁹ × 4.799 × 10⁻¹¹ = 0.2771 K; 1/(e^0.2771 − 1) = 3.13; 1/(e^0.2217 − 1) = 4.03 | yes |
| F-02 | ζ-term shift at 1.0 / 1.25 K | 6.8 / 8.8 kHz | 2 × 1.089 kHz × 3.13; × 4.03 | yes |
| F-02 | measured shift at 1.0 / 1.25 K | ≈57 / ≈79 kHz | 0.99 × 10⁻⁵ × 5.7717 GHz; 1.37 × 10⁻⁵ × 5.7717 GHz (values read from Fig. 6b) | yes |
| F-02 | fraction explained | ≈12%, ≈11% | 6.8/57; 8.8/79 | yes |
| F-02 | |1⟩-state pull | ≈165 kHz | g²/Δ − 2g²/(Δ + α) = 1.802 − 3.768 = −1.966 MHz vs −1.802 MHz for |0⟩: difference 0.164 MHz | yes |
| F-03 | critical photon number | ≈414 | (2981.5 / (2 × 73.3))² = 20.34² | yes |
| F-04 | loss-to-shift ratios | 2.2 and 4.4 | 2.95/1.37 = 2.15; 7.6/1.73 = 4.39 (read from Fig. 6b-c) | yes |
| F-05 | ffit sim vs data | ≈7% | 9.97/9.3 = 1.072 | yes |
| F-07 | retained thermal weight, 12 Fock states | 0.964 at 1 K; 0.81 at 2 K | 1 − (3.13/4.13)¹² = 1 − 0.0359; 1 − (6.73/7.73)¹² = 1 − 0.190 | yes |
| G-03, H-11 | qubit occupations | 2.0 (Al, 0.5 K); 4.3 (Nb, 2 K) | 4.215 GHz → 0.2023 K; 1/(e^0.405 − 1) = 2.00; 0.4202/2 = 0.2101 → 1/(e^0.2101 − 1) = 4.28 | yes |
| H-11 | nr at 2 K | 6.7 | 1/(e^0.1385 − 1) = 6.73 | yes |
| Synthesis | 2 K vs 50 mK | 40× | 2/0.05 | yes |

## 3. Quotations

All 51 claim texts in `claims.json` (and the registry and scrutiny blocks, which carry the same text) were matched by script against the paper's extracted text, after removing line-break hyphens and page numbers. All 51 match. One note: F-02 omits the superscript "−1" that the PDF extraction places mid-sentence (it is the exponent of the bracket that follows); the words quoted are otherwise verbatim. Locations were checked by hand for the 14 headline claims. Quotations from sources in `citations.json` were copied from the opened texts; superscripts are rendered as plain characters (for example "10^5", "g4/∆3").

## 4. Consistency

Verdict, severity and confidence of every claim were compared by script between the scrutiny blocks (from which `claims.json` is built) and the synthesis Appendix A table: no differences. The synthesis headline table (section 9) matches the verdicts (Supported → established; Partially Supported → established in part). Totals: 34 Supported, 9 Partially Supported, 7 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| H-06 (Major) | "Quantitative characterisation" refers to the study as a whole: Fig. 5 is a quantitative punchout map at 2 K, and the fits stop where the resonance becomes too broad to fit reliably. | yes, in H-06: a map without extracted values is not a quantitative characterisation of the temperature dependence; the reply itself concedes that fitted values stop near 1.25 K. The narrower form stands, so Major per the rubric. | none |
| F-02 (Major, Contradicted) | The paper never claimed the third-order term acts alone: it names the Lindblad occupations as well (Sec. 1, Sec. 5 p. 16) and warns against assigning mechanisms exclusively (p. 16); the QuTiP model, not Eq. (9), is the evidence. | yes, in F-02 and F-05: the review judges only the analytic statement that the shift is proportional to resonator thermal occupancy through ζ, which the paper's own numbers contradict in size and sign; the simulation-based claim F-05 is Supported. | none |
| F-02 (sign) | The sign convention for σz might be the opposite. | yes: the sign argument is tied to the observed sign of the Lamb shift (dressed line below bare, B-01), whatever the convention; the magnitude argument (about 12%) does not depend on sign at all. | none |
| F-02 (magnitude) | The resonator may hold more than thermal-equilibrium photons (hot input lines). | partly: extra photons from the lines would be roughly temperature independent and absorbed into the 50 mK baseline (as the paper itself says); to give 57 kHz they would have to grow by about 26 photons with temperature, and the sign would still be wrong. Added here; no change needed in F-02. | answered with evidence |
| C-03 (Minor) | Eq. (2) of [38] uses a non-equilibrium density activated over the gap difference δΔ between electrodes, not the full gap, so quasiparticles can matter at 0.2-0.45 K. | yes, in C-03: this route is acknowledged; the paper gives neither δΔ nor the density, and a heating-only model fits equally, so the attribution is Unsupported, not Contradicted. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 first draft gave ≈170 photons at −120 dBm (arithmetic slip) | recomputed: ≈880 at −120 dBm, ≈9 at −140 dBm; implied line loss 80-83 dB | 03_scrutiny/group_E.md, 06_synthesis.md | E-02 | no |
| 2 | D-04 first draft cited C-001 for the punchout readout scheme, which the opened text of [5] was not checked for | citation to C-001 removed from D-04; C-002 kept, whose text names dispersive readout | 03_scrutiny/group_D.md | D-04 | no |
| 3 | F-05 first draft mentioned [48] and [51] as not opened | sentence rewritten so the verdict depends on no outside source | 03_scrutiny/group_F.md | F-05 | no |
| 4 | Registry note said thirteen headline claims | corrected to fourteen | 02_claims_registry.md | none | no |
| 5 | Methods close-out used "complies in part", not an allowed answer | replaced with complies, departs or not enough detail to tell | 05_methods.md | none | no |

No verdict was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found in error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-010 [32]: the Nb coherence length ξ = 6.7 nm in Table 1 (A-04 notes it as unverified; no verdict rests on it).
- C-013 [12] and C-014 [13]: the T² scaling of dilution-refrigerator cooling power (H-01, Supported with Low confidence on standard knowledge).
- C-015 to C-018 ([61], [39], [40], [51]): named in the reference triage only; no verdict rests on them.
