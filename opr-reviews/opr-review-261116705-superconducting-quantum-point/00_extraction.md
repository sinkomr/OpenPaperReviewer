# 00 Extraction: A superconducting quantum point contact in Ge

## 1. Bibliographic header

- **Title:** A superconducting quantum point contact in Ge
- **Authors (as printed):** Anna Tacchini (1, equal contribution), Inga Seidler (1, equal contribution), Isabell Grandt-Ionita (1), Thibault Thuegaz (1), Stephen W. Bedell (2), Fabrizio Nichele (1)
- **Affiliations (as printed):** (1) IBM Research Europe – Zurich, Säumerstrasse 4, 8803 Rüschlikon, Switzerland; (2) IBM Research, T. J. Watson Research Center, 1101 Kitchawan Road, Yorktown Heights, New York 10598, USA
- **Venue:** arXiv preprint, cond-mat.mes-hall
- **Identifier:** arXiv:2611.16705 (arXiv DOI 10.48550/arXiv.2611.16705, registration pending)
- **Version reviewed:** v1, submitted 12 Nov 2026 (paper dated 12 November 2026); 16 pages, main text pp. 1–10, Supplementary Information pp. 11–16 in the same PDF.
- **Public:** yes (arXiv, CC BY 4.0 licence shown on the abstract page).
- **Notices:** The arXiv abstract page (https://arxiv.org/abs/2611.16705, opened 2026-12-12) lists only v1 and shows no withdrawal, correction or other notice. No journal version was found.

## 2. Abstract (verbatim)

"Hybrid superconducting-semiconducting circuits provide a versatile platform for investigating coherent transport in mesoscopic weak links. Superconducting quantum point contacts (SQPCs) are particularly interesting in this context, as their supercurrent is carried by a discrete number of ballistic transport modes. Here, we investigate a gate-tunable superconducting quantum point contact realized in Ge/SiGe. By incorporating the QPC into a highly asymmetric superconducting quantum interference device (SQUID), we gain access to its current-phase relation (CPR) and switching current, enabling phase-sensitive studies of few-mode superconducting transport. We observe a direct correspondence between conductance quantization and switching-current quantization, linking the normal-state transport modes to the superconducting response. In addition, we demonstrate strong gate tunability of the effective transmission near the onset of the first conductance plateau. Under microwave irradiation, the QPC exhibits photon-assisted multiple Andreev reflections at lower transparencies and Shapiro replicas in the high-transparency, few-mode regime."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract | p. 1 | Summary as above. |
| I. Introduction | p. 1 | Motivation: ABSs, SQPCs, Ge/SiGe as a hybrid platform; outline of results. |
| II.A Individual Junction Characterization | pp. 1–3 | Device A layout; normal-state conductance quantization of the SQPC at 700 mK; zero-bias enhancement at 7 mK; reference-junction switching current; induced gap from tunnelling and from temperature-dependent MAR. |
| II.B Gate-Tunable Switching Current and CPR | pp. 3–5 | Asymmetric-SQUID CPR measurement; ΔI*_SW plateaus vs gate; three-mode short-junction fits giving effective τ_n; temperature dependence; discussion of the factor between measured steps (~5 nA) and eΔ/ħ ≈ 18 nA. |
| II.C Microwave-Driven Supercurrent Dynamics | pp. 5–6 | Device B: Shapiro steps (incl. half-integer) in the reference junction; SQPC resistance under irradiation at three gate voltages (MAR splitting; Shapiro replicas); CPR under irradiation at 2 and 11.5 GHz compared with adiabatic theory. |
| III. Conclusions | pp. 6–7 | Summary and outlook. |
| Acknowledgments, funding, author contributions, competing interests | p. 7 | No competing interests declared. |
| Materials and Fabrication | p. 7 | Heterostructure, PtSiGe contacts, ALD oxide, Ti/Pd gates. |
| Measurement Setup | p. 7 | Fridges, lock-in voltage/current bias, ramped switching-current measurement, averaging, microwave line. |
| References [1]–[81] | pp. 7–10 | |
| SI S1 Additional characterization | pp. 11–12 | Figs. S1–S4: devices B, C, second cooldowns of A and B. |
| SI S2 MAR in device C | p. 13 | Fig. S5. |
| SI S3 CPRs of additional devices | pp. 13–14 | Figs. S6–S8. |
| SI S4 Switching statistics | p. 15 | Fig. S9, Eq. (S1). |
| SI S5 Microwave irradiation at 3 GHz | p. 16 | Fig. S10. |

## 4. Figures, tables and equations

- **Fig. 1 (p. 2), device A.** (a,b) false-colour SEM of an identical device; (c) G vs V_G, V_SD at 700 mK; (d) zero-bias G vs V_G at 700 mK, plateaus near 1, 2, 3 × 2e²/h; (e) same as (c) at 7 mK, zero-bias enhancement; (f) reference-junction dV/dI vs I_SD, V_REF. Basis of conductance quantization and of the mode count used later.
- **Fig. 2 (p. 3), device A.** (a) G at the onset of the first plateau; (b) line cut at V_G = −0.472 V with peak separation labelled 2Δ* (Δ* ≈ 55 µeV); (c) dV/dI vs V_SD and T at V_G = −0.6 V (colour bar labelled "T (mK)" with ticks 0–0.5); (d) MAR peak positions n = 1–3 vs T with BCS fits giving Δ*_0 = 76 µeV, T_c = 550 mK. Supplies the gap used for the 18 nA estimate.
- **Fig. 3 (p. 4), device A.** (a) ΔI_SW vs V_G and flux; (b) line cuts with three-mode fits; (c) ΔI*_SW vs V_G with plateaus at ≈5, 10, 15 nA; (d) fitted τ_1–τ_3 vs V_G (maximum ≈ 75–85 %); (e) CPR vs T at V_G = −0.65 V; (f) ΔI*_SW vs T for one, two and three modes. Main evidence for switching-current quantization, effective transmissions and their gate tunability. Per SI S1, panels (e,f) were measured in a different cooldown; the caption does not say so.
- **Fig. 4 (p. 5), device B.** (a–c) reference junction under 2.25 GHz drive: Shapiro fan, V_DC plateaus, voltage histogram with integer and half-integer steps; (d–i) SQPC dV/dI vs V_SD (in units of Δ*/e or hf/2e) and power at V_G = −570, −580, −650 mV. Evidence for photon-assisted MAR and Shapiro replicas.
- **Fig. 5 (p. 6), device B (second cooldown).** CPR vs microwave power at 2 GHz (a) and 11.5 GHz (b), traces offset vertically (offset not stated), with adiabatic-theory fits; arrows mark deviations. Evidence for non-adiabatic microwave effects.
- **Eq. (1) (p. 3):** short-junction single-channel ABS supercurrent, I_ABS(φ) = (eΔ/2ħ) τ sin φ / sqrt(1 − τ sin²(φ/2)), from [2].
- **BCS relation (p. 3):** Δ*(T) = Δ*_0 tanh(1.74 sqrt(T_c/T − 1)), from [65].
- **Adiabatic formula (p. 6):** φ(t) = φ_0 + 2α cos(2πft), α = eV_MW/hf; I_ad = Σ_n J_0(2nα) I_n sin(nφ).
- **Eq. (S1) (p. 15):** escape rate from the switching-probability distribution.
- **Figs. S1–S4 (pp. 11–12):** single-junction characterization of device B (two cooldowns), device C and device A (second cooldown). Devices B and C (80 nm gate width) show two resolved plateaus.
- **Fig. S5 (p. 13):** device C tunnelling gap Δ* ≈ 30 µeV and MAR gap Δ* = 82 µeV, T = 560 mK.
- **Figs. S6–S8 (pp. 13–14):** CPR / ΔI*_SW / τ fits for device A cooldown 2 (three modes), device B cooldown 2 and device C (two modes). Evidence for reproducibility.
- **Fig. S9 (p. 15):** switching statistics of the reference junction of device A: SPDs, escape rates, mean I_SW ≈ 2.35 µA at base, σ ≈ 10 nA at base, ≈ 4 nA at 100–180 mK, 13–20 nA at 190–200 mK.
- **Fig. S10 (p. 16):** same as Fig. 4 at 3 GHz.

No tables.

## 5. Methods summary

- **Material:** Ge/SiGe heterostructure grown by RPCVD on Si [78]; strain-relaxed Ge, graded SiGe buffer, ~20 nm compressively strained Ge quantum well ~48 nm below the surface; 2D hole gas. Carrier density and mobility of the wafer are not stated.
- **Fabrication:** e-beam lithography following [36]; BHF dip; Pt evaporation, RTA at 350 °C forming PtSiGe contacts; 12 nm ALD SiO_x; Ti/Pd (5/80 nm) gates.
- **Devices:** A: QPC length 500 nm, gate width 100 nm; reference JJ length 500 nm, width 1.4 µm. B: QPC length 400 nm, gate width 80 nm. C: gate width 80 nm (length not stated). Flux line for SQUID phase. SEM in Fig. 1(a) is of "an identical device", not the measured one. Loop dimensions and loop inductance not stated.
- **Measurement:** two dilution refrigerators (~10 mK base); device A in one, B and C in the other. Voltage bias: DC + 5 µV AC (< 1 kHz) lock-in; current via transimpedance amplifier (10⁸ V/A); voltage via differential amplifier (×1000); G = I_AC/V_AC. Current bias: 5 nA AC + DC. Switching current: two synchronized opposite-polarity sawtooth ramps, 133–373 Hz, oscilloscope; SPDs from 10 000 ramps per temperature; CPR traces averaged over 16–128 ramps. Microwave: signal generator via line with 47 dB attenuation to a cryogenic bias-T on gate S1; powers quoted at the generator.
- **Analysis:** subband spacing ΔE = 2 meV (method and lever arm not stated); Δ* from tunnelling peak separation and from MAR peak temperature dependence with a BCS fit; ΔI_SW = SQUID I_SW minus reference I_SW measured with the SQPC depleted at V_G = −420 mV; ΔI*_SW = half the peak-to-dip amplitude; CPR fits: sum of three short-junction modes (Eq. 1) with a gate-independent amplitude scaling factor, τ_n sorted by magnitude; microwave CPR fits with the adiabatic formula (whether α is free per trace is not stated).
- **Not stated:** uncertainties on any fitted value (τ_n, Δ*, T_c, ΔE); the value of the scaling factor; how flux was converted to phase; whether series/contact resistance was subtracted from the conductance; the electron temperature; V_REF during the SQUID measurements; whether the reference-junction baseline was re-measured at each microwave power and at each temperature; the Δ* used to normalize the bias axis of Fig. 4 for device B; the vertical offset in Fig. 5.

## 6. Supplementary material

Supplied: the SI (S1–S5, Figs. S1–S10) is included in the same PDF (pp. 11–16). The arXiv abstract page lists no ancillary files. Every supplementary item the main text refers to (S2, Fig. S9, and by implication S1, S3, S5) is present. No raw data are supplied.

## 7. Data and code availability

The paper contains no data-availability or code-availability statement.

## 8. Headline claims

| # | Claim (short quote) | Location | Tier |
|---|---|---|---|
| H1 | "Three conductance plateaus were observed … The zero-bias conductance plateaus correspond to integers of 2e²/h" | p. 2, Fig. 1(c,d) | 1 |
| H2 | "We observe a direct correspondence between conductance quantization and switching-current quantization" | Abstract; p. 3, Fig. 3(c) | 2 |
| H3 | "the stepwise evolution of ΔI*_SW demonstrates that the supercurrent is controlled by opening and closing successive modes in the SQPC" | p. 4 | 2 |
| H4 | "we demonstrate strong gate tunability of the effective transmission near the onset of the first conductance plateau" | Abstract; Fig. 3(d) | 2 |
| H5 | "The unconstrained three-mode fits reproduce the mode occupation inferred independently from normal-state conductance quantization" | p. 5, Fig. 3(d) | 2 |
| H6 | "the observed forward skewness of the CPR is characteristic of highly transmitting channels" | pp. 3–4 | 2 |
| H7 | "the QPC exhibits photon-assisted multiple Andreev reflections at lower transparencies" | Abstract; Fig. 4(d,e) | 2 |
| H8 | "… and Shapiro replicas in the high-transparency, few-mode regime" | Abstract; Fig. 4(h,i) | 2 |
| H9 | "microwave-induced CPR changes beyond the adiabatic response, reflecting the occupation of excited Andreev states" | p. 1; Fig. 5 | 2 |
| H10 | "Together, our results establish Ge/SiGe SQPCs as a promising platform for studying mode-resolved superconducting transport …" | p. 7 | 1 |

## 9. Open questions

- Q-1. What uncertainties attach to the fitted τ_n, Δ*_0, T_c and ΔE? None is given.
- Q-2. The CPR fits use one gate-independent amplitude scaling factor, yet the paper reports Δ* ≈ 55 µeV near pinch-off and 76 µeV at higher transmission (p. 3). Would a gate-dependent Δ* change the fitted τ near the onset of the first plateau (the regime of the abstract's tunability claim)?
- Q-3. Is the agreement between the fitted mode count and the conductance plateaus independent of the amplitude quantization, given that the fit fixes the amplitude per mode by a single scaling factor and allows at most three modes?
- Q-4. In Fig. 2(b), the inner peaks (±~55 µV) are labelled as separation 2Δ*. For tunnelling between two proximitized regions (S–QPC–S), quasiparticle peaks are expected at eV = ±2Δ*; are the ±~120 µV peaks the gap edges and the inner ones a MAR feature? The same question applies to device C (Δ* ≈ 30 µeV vs 82 µeV from MAR).
- Q-5. Fig. 3(f) shows the three-mode amplitude at ≈13 nA at base temperature, while Fig. 3(e) at the same V_G shows peaks of ≈15.5 nA and Fig. 3(c) gives ≈15 nA on the third plateau. Which quantity is plotted in Fig. 3(f)?
- Q-6. In Fig. 3(f), the mode-3 values are identical (≈9.7 nA) at eight temperatures from ≈137 to 200 mK, and the mode-1 point at 200 mK (≈3.5 nA) breaks the trend; the text says measurements are limited below 200 mK. Are these points fit artefacts?
- Q-7. The 500 nm QPC length versus the superconducting coherence length in the channel: is the short-junction model (Eq. 1) justified? Finite length also reduces the step height and changes skewness.
- Q-8. Was the loop inductance of the asymmetric SQUID, which can distort the measured CPR shape, estimated?
- Q-9. Fig. S9: the reference junction's SPD width (σ ≈ 10 nA at base) is comparable to the 5 nA steps; with 16–128 averages, what is the statistical uncertainty of each ΔI_SW point?
- Q-10. S3 states that the skewness yields "transmission probabilities above 75% for each mode" for devices B and C; in Fig. S7(d) τ_2 stays at zero and τ_1 reaches ~75 % only at the end of the sweep, and in Fig. S8(d) τ_2 stays below ~70 %. Is the statement consistent with these panels? Fig. S7(c) also shows no clear plateau.
- Q-11. Fig. 4(a) shows the reference junction's zero-resistance region closing near −27 dBm at 2.25 GHz, while for Fig. 5 the reference junction is said to keep I_SW > 0.5 µA up to −18 dBm at 2 GHz (a different cooldown). Was the reference baseline measured at each power?
- Q-12. Fig. 4 bias axes for device B are in units of Δ*/e, but Δ* for device B is not reported. Which value was used?
- Q-13. The text says MAR features "shift to bias voltages beyond the measured range" at higher transmission. MAR positions 2Δ/n do not depend on transmission; what causes the shift?
- Q-14. In the adiabatic fits of Fig. 5, is α a free parameter per trace? If so, the reduction in amplitude is reproduced by construction; does the fitted α scale as 10^(P/20)?
- Q-15. Fig. 2(c) colour bar is labelled "T (mK)" with ticks 0, 0.25, 0.5 (units appear to be K).
- Q-16. Are the conductance plateaus in Fig. 1(d) corrected for series/contact resistance? They sit slightly above integer values without stated correction.
- Q-17. SI S4 says σ "increases approximately linearly" above ~150 mK; Fig. S9(d) shows a flat σ up to ~180 mK and a jump at 190–200 mK.
- Q-18. The paper says the unconstrained fit does not constrain "the number" of modes, while also stating "We consider three modes across the full gate-voltage range." Is the number constrained?

No text addressed to a reviewer or an AI system was found.

## 10. Summary

The authors build a gate-defined quantum point contact in a Ge/SiGe hole gas with superconducting PtSiGe contacts and place it in a SQUID with a much larger reference junction. In the normal state the QPC shows up to three conductance plateaus. In the superconducting state, the flux modulation of the SQUID switching current, taken as the QPC's current–phase relation, grows in steps of about 5 nA that line up with the conductance plateaus. Fitting the CPR shapes with a three-channel short-junction model gives effective transmissions up to about 0.8, tunable by the gate, especially near the first plateau. The measured steps are smaller than the ideal 18 nA, which they attribute to finite transmission, temperature and switching dynamics. Under microwaves they report photon-assisted MAR, Shapiro replicas, half-integer Shapiro steps in the reference junction and CPR changes not captured by an adiabatic model.
