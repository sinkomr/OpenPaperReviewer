# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Natelson et al., arXiv:1804.09757 | full_text | error | other | title and authors were placeholders; completed; statement limited to the source's condition |
| C-006 | Kopnin et al., arXiv:0712.3204 | full_text | error | unsupported | placeholder completed; redo B-09 literature and methods Topic 3: the source says the quasi-static limit fails near the gap singularity unless hf is small |
| C-008 | Tucker and Feldman 1985 | none | could not open | other | named but never opened; mention dropped, entry kept as removed |

Valid: C-001, C-002, C-003, C-004, C-007 (5 sources). Records matched by script for C-001 to C-007. Quotations re-checked in the opened text for C-001 to C-006 (C-002 on the publisher page; the PMC page returned a CAPTCHA) and in the OpenAlex abstract for C-007.

## 2. Numbers

The model calculation was written afresh: BCS tunnelling integral with Dynes broadening, time average over V1 sin x + V2 sin(2x+θ), and the Tien-Gordon sum with pn from a Fourier transform.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, Topic 2: I(0) at labelled drive | 578–580 nA | 558 nA (Γ = 0.02 Δ); 578 nA (Γ = 3×10⁻⁴ Δ) | average of I0(V + Vdrive), V = 0 | yes; restated at the paper's Γ |
| Topic 2: Dynes width used | 3×10⁻⁴ Δ | paper's Table 1: 0.02 Δ | the paper's value gives a subgap resistance of the reported order | no; corrected |
| Topic 2: 291/58 row | 0.3 nA, −145, +35 µV | 17 nA, −116, +24 µV (0.3, −146, +31 at sharp Γ) | as above, at ∓50 nA | only at sharp Γ; range now given |
| B-06: printed sign gives mirrored polarity | V − nhf/e agrees | confirmed, numerically and from Eqs. (1), (23), (30) | broadened medians 0.5–2.5 nA (correct sign), 160–960 nA (printed) | yes |
| B-09, Topic 3: sum vs time average | median 6 (or 3–9), max 38 nA | median 0.5–2.5, max 14–31 nA (Γ = 0.02 Δ, σ = 3 µV); unbroadened sharp-Γ maxima near 100 nA | three parameter sets | no; corrected |
| B-07: SI amplitudes reproduce trace | +35, −145 µV | +24 to +35, −116 to −150 µV | depends on Γ, not stated for SI Fig. 12 | approximately; reworded |
| B-04: VBD | 80, 145, 190 µV | 80, 145, 189 µV | 378 − 0.75×397; 378 − (291 − 58); 378 − 0.75×252 | yes |
| A-03 | RN A = 2560 Ω µm², ratio 3.9 | same | 160 × 16; 10000/2560 | yes |
| A-05 | 8.8 GHz; printed expression 22 GHz | 8.77; 22.0 GHz | sqrt(2eI/ħC)/2π; sqrt(eI/πħC) | yes |
| A-05: βC formula powers swapped | swapped | page image shows Isw RN² C | 2π×1.6 µA×160²×1.6 pF/Φ0 = 199 | no; statement removed |
| A-04 | 144 nA, factor 2.9 | 144 nA, 2.9 | 0.090 × 1.6 µA; 144/50 | yes |
| D-02 | sine gives 50 %, 87 % | same; plotted +6 %, +32 % | sin 30°, sin 120° | yes |
| E-05 | about 16 Ω | about 16 Ω | 7 µV / 0.44 µA | yes |
| C-06 | 0.89 at 60 µV | 0.886 | tanh(60/(2×3.1×6.89)) | yes |
| D-06, E-03 | about 25 Ω, 11 µV | 24–27 Ω | 11–12 µV / 0.45 µA | yes |
| A-01 | ratio 0.86 | 0.86 | 256/297 | yes |

## 3. Quotations

All 44 claim texts were matched against the plain text extraction: 41 exact, 2 as words only (A-01, F-02), 1 not found (D-06, split by a figure caption). The three were checked by hand and are verbatim.

## 4. Consistency

After repair, verdict, severity and confidence in the synthesis appendix match `claims.json` for all 44 claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Only relative phase and the fundamental calibration matter to the conclusions | no | severity lowered Major → Minor | Fig. 3c (η_S zero near 0, ±π and extreme at ±π/2) and Figs. 2a,b: reversal is seen and no large phase offset is indicated; Suppl. Fig. 10a calibrates the fundamental. The amplitude conflict stays under B-03 |
| B-03 | Vac is another quantity or a slip; the diode traces stand | partly | answered with Eq. (43) and a second definition; kept Major, because the stated operating condition needs junction amplitudes | — |
| B-07 | The mirror phase follows by symmetry; "all regimes" means the three bias ranges; broadening is declared | partly | wording narrowed; kept Major, because amplitudes differ and are not declared as fitted | — |
| B-09 | Tien-Gordon is the standard quantum description and photon steps are resolved (Suppl. Fig. 10d) | no | answered; confidence High → Medium; kept Major | — |
| C-05 | Semiconductor diodes freeze out, so the comparison is safe | yes | none; kept Major, the Conclusions claim of outperforming Schottky diodes rests on a fitted curve | — |
| D-07 | The effective model reproduces the one-sided branch qualitatively | yes | severity lowered Major → Minor | Fig. 3f; Abstract and Conclusions (p.9) do not use the phase-slip attribution, and the branch itself (D-06) is measured |
| E-05 | It is a proof of concept and p.9 describes the return half-cycle | yes | none; reverse conduction up to Isw is not "strongly suppressed" | — |
| F-03 | "Independently" means each channel is accessible by amplitude | yes | none; headline wording needs narrowing | — |
| F-07 | Quasiparticle efficiency exceeds [4] | yes | none | — |
| F-09 | The sentence is an outlook | partly | none; headline "low-power" has no measurement | — |
| F-10 | Outlook based on a standard junction; dilution-refrigerator use is shown | no | severity lowered Major → Minor | Conclusions (p.9): an outlook sentence; no result depends on it |

Also tested, not Critical or Major: D-03 (with the large voltage jump as criterion η_S would be near zero; p.6 describes the dissipative branch and uses onset of voltage, so Supported at Medium confidence stands); the Fig. 4c reading for E-05 (confirmed on the panel); the sign convention in B-06 (confirmed).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Kopnin cited for the drive being quasi-static | statement rewritten; rests on the numerical check | 03 B, 05, 06, citations | B-03, B-06, B-09 | no |
| 2 | Placeholder references C-005, C-006 | titles, authors, years | citations, 06 | B-09 | no |
| 3 | Dynes width 3×10⁻⁴ Δ instead of the paper's 0.02 Δ; table and differences | recomputed | 05, 03 B | B-03, B-06, B-07, B-09 | no |
| 4 | "βC formula powers swapped" was a misreading of the text extraction | removed | 03 A, 06 | A-05 | no |
| 5 | Fig. 8d said to conflict with a passive junction | described as a likely sign inversion | 03 E | E-02 | no |
| 6 | Severities of B-02, D-07, F-10 | lowered to Minor | 03 B, D, F, 06 | B-02, D-07, F-10 | no |
| 7 | B-09 did not address the resolved photon steps | added; confidence Medium | 03 B, 06 | B-09 | no |
| 8 | Uncited Tucker and Feldman mentioned unopened | mention dropped | 01, 06, citations | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its earlier, unsupported form; C-005 and C-006 are cited only for the narrowed statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-008 is removed and nothing rests on it.
