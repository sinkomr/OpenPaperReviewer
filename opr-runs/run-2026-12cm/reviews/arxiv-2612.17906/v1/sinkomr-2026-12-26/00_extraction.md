# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Designing cryo-compatible ferroelectric hafnia devices through electrode and interface control
- **Authors (as printed):** Chaehyeong Ha, Jeongmin Han, Jeong Hwan Han, Hye Ryeong Lee, Taehwan Moon, Yoon Jang Chung
- **Venue:** arXiv cond-mat.mtrl-sci; listing gives journal reference Mater. Today Chem. 53, 103581 (2026), doi:10.1016/j.mtchem.2026.103581
- **Version reviewed:** arXiv:2612.17906v1 (11 Dec 2026), 26 pages. Publicly available.
- **Notices:** none seen on the arXiv abstract page or in the OpenAlex record of the published article. The publisher's page could not be opened (HTTP 403), so it was not checked there.

## 2. Abstract (verbatim, from the PDF)

"Ferroelectric hafnium zirconium oxide (HZO) is a promising material for next-generation electronic devices due to its excellent scalability and compatibility with complementary metal-oxide-semiconductor processing. As quantum and cryogenic memory applications demand reliable low-temperature performance, the development of stable cryogenic ferroelectrics is becoming increasingly critical. To address this need, we propose a ferroelectric capacitor architecture optimized for cryogenic compatibility. Electrical characterization of asymmetric Pt/HZO/TiN and symmetric Pt/HZO/Pt capacitors show that devices with TiN electrodes experience severe degradation below –125 °C, including asymmetric coercive voltage shifts and collapsed polarization-voltage hysteresis profiles, while Pt/HZO/Pt symmetric devices maintain stable switching down to –175 °C. X-ray photoelectron spectroscopy revealed a TiOxNy interlayer at the HZO/TiN interface, absent in Pt devices. This oxidized TiN layer exhibits carrier freeze out at low temperatures, causing the anomalous behavior. Our findings highlight the importance of electrode materials and interface chemistry for achieving reliable cryogenic ferroelectric devices, guiding future strategies to optimize performance for low-temperature environments."

The listing abstract differs only typographically ("metal/oxide/semiconductor", "polarization voltage").

## 3. Figures, tables, equations

Values read from plots were taken from crops rendered at 400–600 dpi.

- **Fig. 1a** (p. 15): the two stacks and fabrication sequence.
- **Fig. 1b** (p. 15): room-temperature PUND I–V and P–V. TiN BE measured to about ±3 V, Pt BE to about ±4 V. Current peaks: TiN +2.45 and −1.30 V; Pt +2.8 and −1.95 V (±0.1 V). P = 0 crossings agree within 0.1 V. Text (p. 9): 2Pr = 21.8 (TiN) and 19.4 µC/cm² (Pt).
- **Fig. 1c** (p. 15): GIXRD; a peak at the o(111)/t(011) position and a weaker one at m(−111) in both stacks; TiN stack peak sharper.
- **Fig. 2a** (p. 16): one P–V loop per stack at ±4 V, temperature not labelled (the text, p. 10, assigns it to −175 °C). Pt loop closed, about ±7.5 µC/cm². TiN loop open: the positive branch changes P by about 14 µC/cm² (−7 to +7), the negative branch by about 8.5 µC/cm² (+7 to about −1.7) (±0.5).
- **Fig. 2b** (p. 16): I–V at −25, −75, −125 °C. TiN negative-side peak near −1.0 V at −25 °C, near −2.0 V at −75 °C, no peak inside the window at −125 °C; positive-side peak present at all three. Pt peaks on both sides at all three, height falling.
- **Fig. 2c** (p. 16): coercive field (MV/cm; numerically equal to volts for 10 nm) at −25, −50, −75, −100, −125, −150, −175 °C (±0.1):
  - TiN positive: 3.0, 3.05, 3.0, 2.75, 2.65, 2.55, 2.3
  - TiN negative: −0.95, −0.9, −2.0, −2.8, −3.65, −3.7, −3.9
  - Pt positive: 3.3, 3.0, 2.8, 2.9, 2.95, 2.95, 3.35
  - Pt negative: −1.75, −1.75, −1.55, −1.35, −1.45, −1.35, −0.95
- **Fig. 3a,b** (p. 17): schematics. **Fig. 3c:** Ti 2p fit (Ti–N 56.4 %, Ti–OxNy 25.0 %, Ti–O2 18.7 %) and Pt 4f fit (Pt0 85.4 %, Pt2+ 14.6 %); Pt0 4f7/2 near 71.6 eV.
- **Fig. 4** (p. 18): sheet resistance, one point per condition, no error bars, temperature of "Cryo" not labelled. Read (±0.1 decade): TiN as-deposited ≈ 46 (RT), 55 (cryo) Ω/sq; TiN oxidized ≈ 11 (RT), 9×10¹⁰ (cryo); Pt as-deposited ≈ 0.4, 0.7; Pt oxidized ≈ 1.8, 2.2.
- **Fig. 5** (p. 19): schematic of the proposed bias-dependent depletion.
- **Eq. (p. 9):** E_int = (Φ_TE − Φ_BE)/(t·q), with Φ_BE = 4.75 eV (TiN), Φ_TE = 5.65 eV (Pt).
- **Eq. (p. 13):** R_total = 2R_c + R_s L/W.
- **Eq. (p. 13):** R2/R1 = (T1/T2)^(−1/2) exp(−(E_c−E_f)(1/kT1 − 1/kT2)); R2/R1 = 8.2×10⁹ (298 K to 98 K); result E_c−E_f ≈ 0.294 eV.
- **Series-capacitor estimate (p. 14):** V_HZO = 0.94 V, |ΔVc| = 1.86 V, C_tot = 0.48 nF at 100 kHz, A = 3.9×10⁻⁸ m², ε = 5; d ≈ 2.4 nm.

## 4. Methods (pp. 7–9)

- Bottom electrodes: 20 nm TiN (hollow-cathode PEALD, 300 °C, TiCl4/NH3); 20 nm Ti / 30 nm Pt sputtered on Si.
- HZO: 10 nm, thermal ALD, 300 °C, CpHf(NMe2)3, CpZr(NMe2)3, ozone. Top Pt: sputtered through a shadow mask. RTA 500 °C, 1 min, Ar.
- Electrical: AFG 2021 and MSO44B; LN2 vacuum probe station M5VC; ~100 wake-up cycles; PUND with prepoling.
- GIXRD: Empyrean. XPS: PHI 5000 VersaProbe, Al Kα; "Charging correction was not applied" (p. 8), while p. 11 says spectra were calibrated to C 1s 284.6 eV.
- TLM (p. 12): electrode-only films given the ALD ozone sequence without precursors, then RTA 500 °C; Al pads, W = 300 µm, L = 10–200 µm.
- **Sample list.** Abstract, methods, results and conclusion all name the same two capacitor stacks, Pt/HZO/TiN and Pt/HZO/Pt; TLM adds TiN and Pt films, as-deposited and oxidized. No number of devices or samples is given anywhere.
- **Left unstated:** PUND amplitude, rise/fall time, delay and frequency; how leakage was handled; number of devices and of cool-downs; thermometry at the sample; thermal history order; Vc definition; how the buried interface was exposed for XPS; TLM temperatures, raw R–L data and fits; conditions under which C_tot was measured; area used for each electrical result.

## 5. Supplementary material

Referred to: Fig. S1 (I–V from −25 to −175 °C in 25 °C steps), Fig. S2 (cross-sectional HRTEM). Neither is in the PDF or in arXiv ancillary files; the publisher's page returned HTTP 403. Not available. "Data not shown" appears for the reversed-bias test (p. 10) and the cycling-order measurement (p. 11).

## 6. Data and code availability

"All data presented in the manuscript is available on request to the corresponding authors."

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | A capacitor architecture optimized for cryogenic compatibility is proposed | Abstract | 2 |
| H2 | TiN-electrode devices degrade severely below −125 °C | Abstract, Sec. 3.2 | 2 |
| H3 | Pt/HZO/Pt devices switch stably down to −175 °C | Abstract, Sec. 3.2 | 2 |
| H4 | XPS shows a TiOxNy interlayer at HZO/TiN, absent in Pt devices | Abstract, Sec. 3.3 | 2 |
| H5 | The oxidized TiN layer undergoes carrier freeze-out | Abstract, Sec. 3.4 | 2 |
| H6 | That freeze-out causes the anomalous behaviour | Abstract, Secs. 3.5–3.6 | 2 |
| H7 | Electrode material and interface chemistry matter for cryogenic HZO devices | Abstract, Sec. 4 | 1 |

## 8. Open questions

- Q-1: Why does the nominally symmetric Pt/HZO/Pt device show offset coercive voltages (p. 15)?
- Q-2: Where does the Vc shift start: below −125 °C as in the abstract, or already at −75 °C as in Fig. 2c (p. 16)?
- Q-3: Is the Pt negative coercive change from −1.75 to −0.95 "negligible" (p. 11)?
- Q-4: Was charge correction applied to XPS (pp. 8 and 11)?
- Q-5: How can oxidized TiN have a lower room-temperature sheet resistance than as-deposited TiN and yet be a nondegenerate semiconductor (p. 18)?
- Q-6: How was the buried bottom interface reached by XPS (p. 11)?
- Q-7: At what temperature and bias was C_tot = 0.48 nF measured (p. 14)?
- Q-8: How many devices were measured?
- Q-9: Why does the TiN loop in Fig. 2a not close (p. 16)?
- Q-10: Are refs [12], [13] cited anywhere, and does [14] support the sentence it follows (p. 3)?

No text addressed to a reviewer or an AI system was found.
