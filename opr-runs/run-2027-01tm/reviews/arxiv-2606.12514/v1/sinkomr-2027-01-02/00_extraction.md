# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Cyclotron mass-selective de Haas–van Alphen measurements using temperature modulation
- **Authors as printed:** Michelle Hollricher, Andreas Bauer, Leo Maximov, Louw Feenstra, Christian Pfleiderer, Marc A. Wilde
- **Server:** arXiv, cond-mat.str-el. **Identifier:** arXiv:2606.12514, version v1 (submitted 10 June 2026; paper dated 12 June 2026). Publicly available.
- **Listing:** https://arxiv.org/abs/2606.12514v1. Comments: "7 pages, 4 figures, supplementary material is appended to main article". No journal reference, withdrawal, correction or ancillary files on the page fetched.
- **Length:** 16 PDF pages: main text pp. 1–7, supplementary material (SM) pp. 8–16.

## 2. Abstract (verbatim, p. 1)

"We present a temperature-modulated de Haas–van Alphen measurement technique that allows selective addressing of quantum oscillations with different effective masses m∗ using a non-monotonic amplitude evolution with temperature and magnetic field, governed by the temperature derivative of the Lifshitz-Kosevich factor. The technique relies on harmonic modulation of the sample temperature and phase-sensitive detection of quantum oscillations in the voltage induced in a pick-up coil. We use a set of frequencies with strong Zeeman-driven harmonic content in the compensated topological semimetal MoSi2 as a natural linear mass comb ranging from 1 m∗ to 13 m∗ to demonstrate the tunability of the mass-dependent quantum oscillation amplitudes experimentally. The technique allows to reliably isolate weak contributions of heavy orbits that are inaccessible in conventional de Haas–van Alphen frequency spectra because their frequency peaks overlap with much stronger frequency peaks of lighter orbits."

The arXiv listing abstract has the same text.

## 3. Figures, tables, equations

- **Eq. (1)–(5), p. 2:** LK expansion; x = 2π²p m* k_B T/(ħeB); T = T0 + ΔT cos 2πft; U_ind ∼ −(∂M/∂T) f ΔT sin 2πft; U_i ∼ fΔT Σ_p M0 |∂R_T/∂T|; |∂R_T/∂T| = x(x coth x − 1) csch x / T.
- **Fig. 1, p. 2 (calculated):** R_T and |∂R_T/∂T| against T at 10 T and against B at 300 mK, m* = 1, 2.5, 5, 10, 20 m_e. No data.
- **Fig. 2, p. 3:** schematic and cutaway of the setup (14 × 15 × 13.3 mm³ overall).
- **Fig. 3, p. 3:** raw demodulated voltage U against 1/B at T0 = 690 mK, ΔT = 16 mK, f = 22.08 Hz, with a polynomial background line; inset Fermi surface with orbits α1, α2, β. Axis runs from 1/B = 0.075 (13.3 T) to 0.425 T⁻¹. Peak |U| ≈ 10 µV at high field.
- **Fig. 4(a), p. 4:** FFT, window 1/15–1/2 T⁻¹, 690 mK. α1 labelled p = 1–10, 12, 13; α2 labelled p = 1–10, 12; β, 2β.
- **Fig. 4(b), (c):** FFTs in a 1/30 T⁻¹ window at 1/B_m = 1/4 and 1/12 T⁻¹, 690 mK. In (b) the fundamentals are ≈ 0.35 and 0.43 (arb. u.), second harmonics ≈ 0.16 and 0.20. In (c) fundamentals ≈ 0.17 and 0.2, harmonics p = 2, 3, 5 ≈ 0.4–0.7.
- **Fig. 4(d):** as (c) at 4.05 K. Fundamentals ≈ 0.5 and 0.6, second harmonics ≈ 0.7 and 1.0, third ≈ 0.33 and 0.39 (±0.03).
- **Fig. 4(e):** normalized IFFT amplitude against B (2–15 T) at 690 mK, α1, p = 1–10, 12, 13. Values taken from the vector paths of the PDF (reading uncertainty ≈ ±0.02 T, ±0.005): peak fields 4.93, 6.80, 8.70, 9.88, 10.43, 10.68, 11.58, 12.03, 12.07, 12.46, 12.82, 13.25 T; values at 15 T 0.17, 0.37, 0.43, 0.40, 0.56, 0.62, 0.55, 0.31, 0.69, 0.64, 0.68, 0.71.
- **Fig. 4(f):** normalized IFFT amplitude against T0 at 1/12 T⁻¹ for 1, 5, 10 m*α1: 28 points each from 0.49 to 10.14 K; connecting lines pass through the points; no fitted curve is drawn. 1×: 0.24 at 0.49 K, 0.48 at 0.98 K, maximum at 3.54 K, 0.49 at 10.14 K. 5×: maximum at 1.07 K, 0.11 at 4.05 K. 10×: maximum at 0.52 K, 0.52 at 1.07 K, 0.08 at 1.97 K.
- **Values in text (p. 5):** m_α1 = (0.362 ± 0.009) m_e, m_α2 = (0.372 ± 0.009) m_e, m_β = (1.32 ± 0.05) m_e. Frequencies: α1 723 T, α2 819 T (p. 3), β 5.60 kT (p. 4).
- **Conclusion (p. 5):** "harmonics with masses in the range ≈ 0.3 me − 4 me".
- **SM Fig. 1, p. 11 (simulation):** two orbits, 0.1 and 10 m_e, F = 1 kT, conventional dHvA. **SM Fig. 2, p. 13 (simulation):** the same in TM-dHvA at 0.02–25 K; fits give 9.98 and 0.10 m_e.

## 4. Methods

- **Sample:** one 1 mm cube of single-crystal MoSi2, faces along c, a, b (pp. 3, 8). Main text p. 3: "A 1 mm cube of single-crystal MoSi2"; SM p. 8: "The sample used in the experiment is a 1 mm cube". All data figures are for this sample, B ∥ c.
- **Growth (SM I):** Mo 3N8, Si 6N, arc melting, rod casting, floating zone 10 mm/h, 10 bar Ar; Laue orientation.
- **Calculations (SM II):** WIEN2k, PBE-GGA with spin-orbit coupling, a = 3.2064 Å, c = 7.8478 Å.
- **Heater/thermometer:** Lake Shore RX-102A RuO2 chip, film cut into two parts, sapphire thinned to ≈ 200 µm, 30 µm manganin leads, Apiezon grease (p. 3).
- **Pick-up coil:** ≈ 2100 turns, 36 µm Cu wire.
- **Cryostat:** Oxford HelioxVL ³He, ≈ 40 µW at 300 mK.
- **Analysis:** FFT over 1/15–1/2 T⁻¹; moving windows of width 1/30 T⁻¹, rectangular, spectra normalized to ΔT; IFFT of individual peaks isolated with a rectangular window; ∂R_T/∂T fits for masses.
- **Left unstated:** heating power; ΔT at other temperatures and fields; whether ΔT and T0 were constant during field sweeps; in-field calibration of the RuO2 thermometer; field sweep rate and direction; lock-in time constant and phase; thermal time constant; number of sweeps and repeats; field step and interpolation; ranges, fit windows and model factors used in the mass fits; the orbit data behind m_α2 and m_β; Dingle temperature.

## 5. Supplementary material

Appended to the PDF (pp. 8–16) and read. No item referred to in the main text is missing.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | The technique selectively addresses oscillations of different m* via amplitude evolution with T and B governed by ∂R_T/∂T | Abstract | 2 |
| H2 | MoSi2 harmonics as a mass comb 1–13 m* demonstrate tunability experimentally | Abstract | 2 |
| H3 | The technique reliably isolates weak heavy-orbit contributions hidden under stronger light-orbit peaks | Abstract | 2 |
| H4 | The non-monotonic field dependence can be ascribed to ∂R_T/∂T | p. 4–5 | 2 |
| H5 | Temperature dependence fits give m_α1, m_α2, m_β | p. 5 | 2 |
| H6 | A field window or temperature selects mass ranges | p. 5 | 2 |
| H7 | Low temperatures isolate and enhance weak heavy-orbit oscillations that may be unresolved or below the detection limit | p. 5 | 2 |
| H8 | TM-dHvA allows isolation of heavy-mass from light-mass orbits, not possible in conventional dHvA | Conclusion | 2 |
| H9 | A TM-dHvA setup was built that detects ∂M/∂T oscillations with negligible background | pp. 3, 5 | 1 |

## 8. Open questions

- Q-1: Do the field positions of the Fig. 4(e) maxima agree with |∂R_T/∂T|(B) at 690 mK and p × 0.362 m_e, given that other factors are said to increase with B? (p. 4)
- Q-2: Do the 5× and 10× curves of Fig. 4(f) follow ∂R_T/∂T with masses 5 and 10 × 0.362 m_e? (pp. 4–5)
- Q-3: Does the 1× curve of Fig. 4(f) follow ∂R_T/∂T up to 10 K, and how does the fitted mass depend on the range? (p. 5)
- Q-4: Where are the data and fits behind m_α2 and m_β, and the fitted curves said to be in Fig. 4(f)? (p. 5)
- Q-5: Is "≈ 0.3 me − 4 me" consistent with p up to 13 (13 × 0.362 = 4.7 m_e)? (p. 5)
- Q-6: Is the decay of the 1× amplitude "≈ 20%" below 1 K, or only at the lowest point, 0.49 K? (p. 5)
- Q-7: Is any overlapping heavy/light pair isolated experimentally? (abstract, SM III)
- Q-8: Is there a conventional dHvA measurement to compare with? (abstract, p. 5)
- Q-9: Could magnetic interaction (Shoenberg effect) contribute to the harmonics used as a mass comb? (p. 1, abstract)
- Q-10: Does "no upper bound" on ∂R_T/∂T give a signal enhancement at finite ΔT? (p. 2)
- Q-11: Do ΔT or the thermometer reading change with field? (pp. 3–4)
- Q-12: "data in Fig. 3(a)" (Fig. 4 caption): Fig. 3 has no panel (a). α2 13th harmonic is not marked although only p = 11 is said to be missing. "Polynominal" in the Fig. 3 legend. (pp. 3–4)
- Q-13: Do SM simulations hold with Dingle damping, noise and reachable temperatures? (SM III)

No text addressed to a reviewer or an AI system was found.
