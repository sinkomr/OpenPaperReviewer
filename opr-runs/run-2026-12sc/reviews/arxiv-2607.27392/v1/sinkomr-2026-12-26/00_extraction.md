# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Anomalous Microwave Response in YBCO Resonators beyond the Two-Level-System Model
- **Authors (as printed):** Kaiwen Zheng, Nathan J. Johnson, Nathan T. Thobaben, Sidharth Duthaluru, Haochen Shen, Denae T. Cherry, David S. Wisbey, Kater W. Murch
- **Server / identifier:** arXiv:2607.27392v1 [cond-mat.supr-con], submitted 29 Jul 2026 (PDF dated July 31, 2026). Publicly available.
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2607.27392v1) on 2026-12-26; no ancillary files.
- **Journal version:** a record with the same title exists, doi:10.1103/j3j9-hngq (Physical Review Applied, 2026). It was not opened. This review is of arXiv v1; findings may not apply to the journal version.
- **Scope check:** the paper reports new measurements (ten CPW resonators on two YBCO chips). Experimental, so in scope.

## 2. Abstract (verbatim, from the PDF)

"We report the microwave response of coplanar-waveguide (CPW) resonators fabricated from YBa2Cu3O7−δ (YBCO) thin films over temperatures from approximately 70 mK to 40 K. The resonators exhibit internal quality factors Qi in the range of 4×103 to 104 at 70 mK, which increase to a maximum of approximately 8 × 103 to 1.2 × 104 near 6 K. At low temperatures, both Qi and the fractional shift of the resonance frequency ∆fr/fr increases with temperature, qualitatively resembling behavior commonly associated with two-level-system (TLS) defects. However, neither response saturates on the temperature scale set by the resonator frequency, and the loss exhibits no observable microwave-power dependence. We show that low-temperature frequency upturn may be better described by an additional paramagnetic response associated with defect-induced local moments or Andreev bound states, while the low-temperature loss follows an approximately logarithmic temperature dependence whose microscopic origin remains unresolved. These measurements establish the millikelvin performance of patterned YBCO resonators and show that their low-temperature response cannot be understood within the conventional TLS framework alone."

The arXiv listing abstract is the same apart from TeX markup.

## 3. Figures, tables, equations

Values marked "vector" were read from the figure's vector paths in the PDF (pdftocairo -svg, axes calibrated on the tick marks); reading uncertainty is well below the marker size.

- **Fig. 1 (p. 2):** (a) resonator layout; (b) |S21| with fit; (c) complex-plane circle fit. Caption: −130 dBm. Text (p. 3) says Fig. 1(b, c) is at −120 dBm.
- **Fig. 2(a) (p. 2):** Qi vs drive power, −130 to −80 dBm, 10 resonators. Temperature not stated in caption. Vector values, −130 → −80 dBm (×10³): chip 1: 8.83→8.69, 6.89→6.66, 5.55→5.94, 5.31→5.37, 5.00→4.83; chip 2: 10.39→10.00, 7.97→7.48, 7.41→5.85, 6.69→7.91, 5.57→5.02. Error-bar half-heights on the 7.41 and 6.69 points: 0.35 and 0.26.
- **Fig. 2(b) (p. 2):** ∆fr/fr vs T at −80 dBm, offsets added. Chip 1 rise from 0.086 K to maximum (6.3 K): 0.16–0.27 ×10⁻³.
- **Fig. 2(c) (p. 2):** Qi vs T at −80 dBm. Vector values: first points (0.071–0.086 K) 4.76–10.00 ×10³, equal to Table A1 Qi,base; maxima 6.83–16.56 ×10³ at 5.6–6.3 K (chip 1) and 7.1–7.9 K (chip 2).
- **Fig. 3 (p. 3):** ∆fr/fr of a "representative resonator": TLS+quasiparticle (dashed) and paramagnetic+quasiparticle (solid). (b) data flat (0.000 ×10⁻³) from 0.085 to 0.15 K, maximum 0.266 ×10⁻³ at ≈6 K. Vector rms residual over 54 points to 10.4 K: dashed 0.037, solid 0.0081 ×10⁻³.
- **Fig. 4(a) (p. 5):** effective σ1 vs T above the Qi maximum: chip 1 ≈0.65–1.3, chip 2 ≈1.65–3.9 ×10⁶ S/m.
- **Fig. 4(b) (p. 5):** Qi vs T (0.085–5 K) of one resonator (matches Table A1 resonator 1C), "TLS fit" (dashed) and "Logarithmic fit" (solid). Data 5.42 ×10³ at 0.085 K, 7.91 ×10³ at 4.95 K.
- **Fig. A1 (p. 6):** λab(0) per resonator: chip 1 228–240 nm, chip 2 147–169 nm.
- **Table A1 (p. 6):** fr, Qi,max, Qi,base, fit a, β, c (K), θ (K), A, B for 10 resonators. c = 0.82–1.55 K, θ = 8.1–10.8 K (chip 1); c = 0.45–0.63 K, θ = 5.3–6.2 K (chip 2). Qi,max 6831–16564. 1C: fr 4.9279 GHz, A = 6.963×10³, B = 6.51×10².
- **Eq. 1:** S21 fit model. **Eq. 2:** TLS frequency shift (digamma). **Eq. 3:** kinetic-inductance shift. **Eq. 4:** L'k = Gµ0λ coth(d/λ). **Eq. 5:** λ(T) = λ(0)[1 + a(T/Tc)^β]. **Eq. 6:** L'k with µr = 1 + c/(T+θ). **Eq. 7:** Qqp. **Eq. 8:** σ1. **Eqs. 9–10:** QTLS = 1/(FδTLS' tanh(hfr/2kBT)). **Eq. 11:** Qi = A + B ln(T/1 K). **Eq. A1:** L'k from fs, fr.

## 4. Methods

- Films: Ceraco GmbH; S-type (slight Cu excess, chip 1) and M-type (excess Y, chip 2); 200 nm Au / 210 nm YBCO / 10 nm CeO2 / r-plane sapphire; Tc ≈ 87 K; RRR ∼3 (p. 2).
- Patterning: Au removed with KI/I2 etchant except small bond regions; e-beam lithography; 0.5–1 % H3PO4 wet etch (p. 2).
- Resonators: fr 4–6 GHz; shared feedline; 18 µm trace, gap ∼14 or ∼50 µm (p. 6).
- Cryogenics: ADR, base ∼65 mK; 70 dB input attenuation, IR filter, two circulators, HEMT; stainless coax (p. 2); GE varnish mounting.
- Analysis: Eq. 1 fit; λab iteration with HFSS (fs) and Q3D (L'g) and sheet-impedance sweep (G), AFM/SEM dimensions (p. 6); fits of ∆fr/fr with Eqs. 3, 5, 6; Qi with Eq. 11.
- **Sample lists:** abstract: "coplanar-waveguide (CPW) resonators"; Sec. II: "two devices, with chip 1 patterned from an S-type film and chip 2 from an M-type film"; Table A1: 1A–1E and 2A–2E. Figures: 2(a–c), 4(a), A1 show all ten; 1, 3, 4(b) show one each.
- **Unstated:** temperature of the power sweep; whether drive power is at the device or the source; photon number; Qc values; which resonators have which gap; fit ranges and weights for Figs. 3 and 4(b); value of G, L'g, fs, α; magnetic shielding/residual field; how Fig. 4(b) "TLS fit" includes any background loss.

## 5. Supplementary material

None referred to; none on arXiv.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Qi = 4×10³–10⁴ at 70 mK (abstract; tier 2).
2. Qi rises to a maximum of 8×10³–1.2×10⁴ near 6 K (abstract; tier 2).
3. Neither Qi nor ∆fr/fr saturates on the hfr/kB scale (abstract; tier 2).
4. No observable power dependence of the loss (abstract; tier 2).
5. ∆fr/fr upturn described by an additional paramagnetic response from local moments or Andreev bound states (abstract, conclusion; tier 2).
6. Low-T loss approximately logarithmic in T (abstract, conclusion; tier 2).
7. Response cannot be understood within conventional TLS alone (abstract; tier 2).

## 8. Open questions

- Q-1: Does the paper's Eq. 2 predict saturation of the frequency shift above hfr/kB at all? (pp. 3, 5)
- Q-2: Does Eq. 10 alone predict saturation of Qi, and is the dashed curve of Fig. 4(b) Eq. 10? (p. 5)
- Q-3: Is the solid curve of Fig. 4(b) Eq. 11? (p. 5)
- Q-4: Are the fitted c and θ physically compatible with "dilute" moments? (pp. 4, 6)
- Q-5: Does Fig. 2(a) show "no observable" power dependence for chip 2? (p. 2)
- Q-6: Do the −80 dBm values of Fig. 2(a) agree with Table A1 Qi,base? (pp. 2, 6)
- Q-7: Why does the abstract give maximum Qi 8×10³–1.2×10⁴ when Table A1 and p. 5 give ≈7×10³–1.7×10⁴? (pp. 1, 5, 6)
- Q-8: Are the uncertainties on λab(0) only resonator-to-resonator scatter? (pp. 4, 6)
- Q-9: Can one chip per film type attribute the λ difference to growth? (p. 6)
- Q-10: Is τ ≈ 1 ps what refs. [18, 36] report? (p. 5)
- Q-11: Do refs. [14, 35] give a microwave power scale for suppressing the Andreev response? (p. 5)
- Q-12: Do refs. [19, 21, 22] report Qi at millikelvin temperatures? (p. 3)
- Q-13: Is the Qi at high T compared with any model of τ(T)? (pp. 1, 5)
- Q-14: Appendix A lists a fit parameter "n" that appears nowhere else; is it β? (p. 6)
- Q-15: a = 0.54 ± 0.16 for 2E against ±0.01–0.02 elsewhere: typo? (p. 6)
- No text addressed to a reviewer or an AI system was found.
