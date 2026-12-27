# Phase 0: Extraction

## 1. Bibliographic header

- Title: Towards Cryogenic AI Hardware: Over 99% Precision In-Memory Computing at 4 K with 3-bit Ferroelectric Hf0.5Zr0.5O2 Capacitors
- Authors as printed: Ella Paasio, Simon Thomann, Rikhard Ranta, Ruhan Kartik, Sozaraj Rasappa, Andrea Padovani, Hussam Amrouch, Sayani Majumdar
- Preprint: arXiv:2611.23489v1 (cond-mat.mtrl-sci), submitted 17 November 2026; 15 pages; publicly available.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2611.23489v1) on 2026-12-27. No ancillary files listed.
- Scope check: the paper reports new electrical measurements on fabricated HZO capacitors, so it is in scope. Its compute-in-memory and HDC results are simulations fed by those measurements.

## 2. Abstract (verbatim)

"High-accuracy cryogenic hyperdimensional computing (HDC) is demonstrated using Hf0.5Zr0.5O2 (HZO) ferroelectric capacitors (FeCAPs) as multilevel analog memories for capacitive compute in-memory (CIM) architectures. On the ISOLET spoken-word dataset, FeCAP-stored vectors achieve up to 92 % classification accuracy at 4 K, while charge-domain matrix–vector multiplication (MVM) exhibits near-ideal behaviour with linearity of 1 and error probability below 1% for 4×4 and 4×8 configurations, operating below 3 V. Unlike the performance at 300 K, HDC and CIM at 4 K remains resilient to electric-field-cycling-induced fatigue, thanks to enhanced cryogenic device characteristics, including reduced state variability, strongly suppressed leakage current and stable retention, as well as 78% faster switching. Furthermore, these multibit FeCAPs exhibit endurance beyond 10^9 cycles with polarization degradation below 8%, preserving multilevel integrity. Benefits can also be observed at 300 K, following cooldown and wake-up pulsing at 4 K and subsequent warming up. These results establish multibit FeCAPs as a highly reliable, ultra-low-energy, and accurate analog CIM platform for future cryogenic AI-computing hardware."

The arXiv listing abstract agrees with this apart from typesetting.

## 3. Figures and tables

- Fig. 1 (p. 3): schematic of Cryo-CIM applications.
- Table I (p. 3): benchmark. FeCAP row: "MVM error at 4 K 0.7%, Linearity: 1 (2×3-bit), 1.1 TOPS/W. HDC at 4 K with 92 % accuracy (20 states)", endurance >10^9, retention >10^5 s. "9.1 s at 4K" appears in the "SRAM, Cryo-RNN" row (refs [15, 16]); the eDRAM row [14] says "Volatile".
- Fig. 2 (p. 4): stack TiN (30 nm)/HZO (10 nm)/Al2O3 (1 nm)/Ti/Au, RTA 400 °C; SEM; wafer photo.
- Fig. 3 (p. 5), wake-up (WU) at 4 K: (a) I–V, (b) P–V at 4–300 K, Pr ≈ ±16 µC/cm²; (c) 2Pr vs pulse amplitude, curves for all T nearly coincide; (d) 2Pr vs T for 1.2–3.0 V, about 33 µC/cm² at 3 V.
- Fig. 4 (p. 7): (a) Gaussian state distributions, 8 states between 2Pr ≈ 9 and 24.5 µC/cm², 4 K narrower; (b) normalized switched polarization vs pulse width, "78.2%" arrow at ordinate ≈ 0.6 from ≈10 µs to ≈2 µs, curves merge near saturation; (c) leakage, 4–300 K; (d) ΔMW < 15 % (≈14.6 % at 1 V, ≈1 % at 3 V).
- Fig. 5 (p. 8): (a) P–V at 300 K: Pr ≈ 23.6 ± 0.5 (WU 300 K) and 16.5 ± 0.5 µC/cm² (WU 4 K); (b) normalized Pr vs voltage for four (measurement T, WU T) pairs. "4K WU:4K" and "300K WU:4K" coincide; "4K WU:300K" is flat up to ≈1.8 V.
- Fig. 6 (p. 8): (a) retention at 4 K, ±24 µC/cm² (3 V) and ±9.5 µC/cm² (2 V); points from ≈70 s to ≈6×10^4 s (log axis, ±10 %); (b) C–V at 4 K, 28–33 fF/µm², zero-bias values ≈32.1 and ≈30.9 fF/µm² (window ≈1.2 ± 0.1 fF/µm²).
- Fig. 7 (p. 9): (a) endurance, caption "with 2 V": 4 K Pr ≈ +8.8/−8.8 at start, +9.4/−10.4 (±0.3) µC/cm² at 10^9; 300 K diverges near 10^7; (b) 4 K intermediate states to 10^6 cycles; (c) 300 K states before and after 10^7; (d) 4 K states before and after 10^8, curves shift. Panels c, d label the axis Pr with values reaching ≈47 and ≈31 µC/cm².
- Fig. 8 (p. 11): (a) 8×8 confusion matrices; (b) error probability, linearity score, R². 4 K wake-up → fatigued error: 4×4 ≈0.5 → 9 %, 4×8 ≈1 → 24.5 %, 4×16 ≈26 → 62.5 %, 8×8 ≈22 → 53 %. 300 K wake-up: ≈12.5, 41, 70, 70.5 %. R² at 300 K after WU ≈100 %; at 4 K fatigued ≈99.1 %.
- Fig. 9 (p. 12): (a) σ/µ of 2Pr vs programming voltage; (b) 4×8 metrics vs T after 4 K WU, red crosses WU 300 K; (c) HDC accuracy with bit flips in "both", "class", "test" vectors. Medians (±1 %): test: 300 K 91.3, 300 K fatigued 88.3, 4 K 91.5, 4 K fatigued 92.0; class: ≈42, 23, 48, 70; both: ≈40, 21, 47.5, 69.5. Dashed line ≈92.3.
- Equations (p. 12, inline): E = ½CV² ≈ 0.37 pJ/device with C ≈ 3 pF, V = 0.5 V, A = 50×50 µm²; program energy A∫V dP = 1 pJ/cell; 1.1 TOPS/W for 2×2 with 8-bit SAR ADCs, 32×32 crossbar.

## 4. Methods

As stated (pp. 4, 6, 10, 12): Aixacct 2000E and Keysight B1500A in an ARS-PS-CC10 cryogenic probe station; WU by 10^3 bipolar 1 kHz square pulses at 3 V; PUND with triangular pulses at 1 kHz; endurance pulsing at 100 kHz with a P–V loop after each decade; retention by PUND-like unipolar reads; temperature series taken on warming from 4 K; state distributions from "10 pulses for 20 intermediate states"; CIM by Monte Carlo sampled V−C products and an ADC with equidistant boundaries; HDC by bit-flip injection into ISOLET class and/or test hypervectors with fixed-point HDC [12]; metrics "def. in [10]".

Sample list: the paper gives no identifiers or device count anywhere. Device area 50 × 50 µm² is given only in the energy paragraph.

Left unstated: number of devices and which device gives which figure; thermometry and sample temperature accuracy; capacitance measurement AC amplitude; mapping from measured polarization distributions to capacitance levels; read voltage set used in the Monte Carlo; which voltage range is "most linear"; the number of Monte Carlo samples; HDC dimension, bit width and number of runs; ADC power model; pulse shape and widths for Fig. 4b.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Title: over 99 % precision at 4 K with 3-bit capacitors (tier 2).
2. FeCAPs used as multilevel analog memories for capacitive CIM (p. 1) (tier 2).
3. High-accuracy cryogenic HDC demonstrated (p. 1) (tier 2).
4. Up to 92 % ISOLET accuracy at 4 K (p. 1) (tier 2).
5. MVM with linearity 1 and error < 1 % for 4×4 and 4×8 (p. 1) (tier 2).
6. HDC and CIM at 4 K resilient to fatigue, unlike 300 K (p. 1) (tier 2).
7. 78 % faster switching (p. 1) (tier 1).
8. Endurance beyond 10^9 with degradation below 8 % (p. 1) (tier 2).
9. Multilevel integrity preserved (p. 1) (tier 2).
10. Benefits at 300 K after 4 K wake-up (p. 1) (tier 2).
11. Highly reliable, ultra-low-energy, accurate analog CIM platform (p. 1) (tier 2).

## 8. Open questions

- Q-1 (p. 8): Do the retention data reach 10^5 s?
- Q-2 (pp. 8–9): Was endurance cycling at 3 V (text) or 2 V (caption)?
- Q-3 (p. 9): Is the change in polarization at 10^9 below 8 %?
- Q-4 (pp. 8–9): Is linearity at 4 K tested to 10^7 (text) or 10^8 (caption), and is it constant?
- Q-5 (p. 7): Does "28 % higher Pr" follow from Fig. 5a?
- Q-6 (p. 12): Does 3 pF agree with Fig. 6b and the stated area?
- Q-7 (p. 12): Does 1 pJ program energy agree with 2Pr, area and voltage?
- Q-8 (p. 11): Is every metric at 4 K fatigued better than at 300 K after WU?
- Q-9 (p. 10): Were capacitance levels for the multiplication measured?
- Q-10 (p. 12): What is the error-free HDC accuracy?
- Q-11 (p. 8): Which wake-up condition do the ±24 µC/cm² retention data belong to?
- Q-12 (p. 9–10): The sentence "In the current experiments, we see that" is unfinished.
- Q-13 (p. 6): MW is cited as Fig. 4c but shown in Fig. 4d.
- Q-14 (p. 9): Do Fig. 7c,d plot Pr or 2Pr?
