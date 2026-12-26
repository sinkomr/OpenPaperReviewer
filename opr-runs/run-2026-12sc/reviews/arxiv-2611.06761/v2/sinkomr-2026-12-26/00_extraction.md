# Extraction: arXiv:2611.06761v2

## 1. Bibliographic header

- **Title:** Near-Quantum-Limited Readout for the Princeton Axion Search using a sub-GHz Kinetic Inductance Traveling Wave Parametric Amplifier
- **Authors (as printed):** Joe Wiedemann, Roman Kolevatov, Jianyang Fu, Joëlle-Marie Bégin, Nate Otto, Felix St-Amour, Lyman Page, Henry LeDuc, Peter Day, Saptarshi Chaudhuri
- **Server:** arXiv [quant-ph], 2611.06761v2 (submitted 23 Nov 2026; v1 4 Nov 2026), 18 pages. Publicly available.
- **Notices:** the abstract page https://arxiv.org/abs/2611.06761v2 shows no withdrawal, correction or retraction. Comment: "18 pages, 12 figures, V2: Updated acknowledgements". No ancillary files.

## 2. Abstract (verbatim; the listing matches)

"Parametric amplifiers are a workhorse for near-quantum-limited measurements above 1 GHz. However, amplifier development has been more limited below 1 GHz. We present a kinetic inductance traveling-wave parametric amplifier (KI-TWPA) operating over 300-700 MHz, with gain exceeding 30 dB and pump powers of a few hundred nanowatts. The system noise performance, as measured by a variable-temperature noise source, is 2.5-3.5 quanta. This device is a versatile new tool for precision measurements of sub-GHz signals, with applications including readout of semiconductor spin qubits, superconducting detector arrays, and searches for new physics beyond the Standard Model. We characterize aspects of the amplifier performance relevant to axion searches, including gain drift, compression point, amplifier noise at various operating temperatures, readout with an input circulator, and magnetic field insensitivity."

## 3. Figures, tables and equations

Values marked "vector" were read from the line vertices of the PDF's vector figure, calibrated on its gridlines; the plotted curve is exact to better than 0.05 quanta or 0.1 dB, and binning as printed (composites: 1 MHz).

- **Fig. 1 (p. 4):** true gain vs signal frequency, 100–1000 MHz, 11 pump frequencies and composite. Caption: pump 300–500 nW at device input. Composite (vector): median 22 dB at 280–300 MHz, 23–24 dB at 300–340, 27–28 dB at 340–380; ≥30 dB continuously 383–471 MHz, intermittently 471–610, continuously 617–756; 24.8 dB median at 780–800 (minimum 22.6). 69 % of points in 380–800 MHz exceed 30 dB.
- **Fig. 2 (p. 7):** noise-measurement schematic. Signal line 30 (4 K) + 10 (still) + 30 dB (VTS, on cold plate); 70 dB total. VTS heater, RuOx, 80–315 mK. Reference plane VTS output; diplexers (d), (e) and cable between VTS and TWPA; HEMT LNF-LNC1.2 3.5A at 4 K.
- **Fig. 3 (p. 9):** added system noise N_ex^FT vs frequency, 8 pumps (1.25–1.6 GHz) and composite; SQL 0.5. Composite (vector), 300–700 MHz: range 2.42–4.89, median 3.00; 89 % of points within 2.5–3.5, 9 % above 3.5 (300–315 MHz up to 4.9; 573–591 up to 3.9; 694–700 MHz and above up to 4.4 at 700–710). At 290–300 median 5.8.
- **Fig. 4 (p. 9):** noise at 1.3 GHz pump for −1, −0.5, 0, +0.5, +1 dB pump power; baseline ≈ 300 nW. Minimum ≈ 5 quanta at −1 dB, ≈ 2.6 at +0.5 and +1 dB.
- **Fig. 5 (p. 9):** noise at MXC 10, 50, 100 mK, 1.3 and 1.325 GHz pumps. 100 mK curves ≈ 0.5–0.7 quanta above 10 mK.
- **Fig. 6 (p. 11):** noise with and without input circulator at 10 and 50 mK; composite of the two circulator traces; PXS target 7.5 quanta. Circulator composite (vector): ≤ 7.5 quanta over 359–457 MHz (10 mK) and 367–457 MHz (50 mK); median 5.6 (10 mK) and 6.1 (50 mK) near 420 MHz; 9.7 and 10.6 near 460 MHz; above the plot range by 470–475 MHz.
- **Fig. 7 (p. 11):** raw power vs VTS temperature (a) and vs input quanta (b), 400 MHz (1.3 GHz pump) and 630 MHz (1.5 GHz pump); 11 distinct points visible. Unweighted refit of points read from (b): N ≈ 3.1 and 2.6 quanta (± 0.2 reading).
- **Figs. 8–12 (pp. 13–16):** gain set-up; JPL vs Princeton testbed gain at 1.4 GHz pump (Fig. 9); second device before and after replacing stainless cables (Fig. 10); photographs of cables (Figs. 11, 12).
- **Eqs.:** (1) idler occupation; (2) 2ν_P = ν_S + ν_I; (3) phase matching; (4) G_true = S21_on − S21_thru; (5), (6) P_out = G[n + 1/2 + N_ex] hν Δν; (7) N = b/m; (8) σ_n; (9) σ_N.

## 4. Methods

- **Devices.** One KI-TWPA (TiN 320 nm × 50 nm, a-Si dielectric, Nb skyplane, 450 mm on 2.5 × 25 mm chip; same wafer as Faramarzi et al. [41]) gives Figs. 1, 3–7, 9. A second, same-wafer or similar device gives the two-cryostat reproducibility statement, Fig. 10 and (a "similar" device) the 1.5 mT test. The abstract and conclusion name one device.
- **Gain** (p. 3, App. A1): 10 mK; VNA E5063A; pump N5183B combined at room temperature; through-line reference (SMA barrel) from a separate cooldown; 10 001 points 100 MHz–4 GHz, 70 kHz IF, 500 averages.
- **Compression** (p. 3–4): VNA power sweep; output P1dB −56 to −49 dBm "over a variety of pump conditions".
- **Drift** (p. 4): hourly traces ≥ 4 h; consecutive days (1.5 GHz, 33 dB); five days (1.3 GHz, 30 dB); two cooldowns three months apart (1.35, 1.4 GHz, 13 dBm, ≈ 30 dB).
- **Noise** (pp. 5–8): FT mode, idler read on Signal Hound SM200C, RBW 5 kHz; VTS 6 steps up, 5 intermediate down, "12 temperature set points", 20 min each, 4 h per pump condition; pump set for 20–23 dB peak gain in the idler band; ODR fit; no magnetic shield.
- **Magnetic** (p. 8): two-layer µ-metal shield around vacuum can, warm to 19 K, re-cool; 1.3 GHz at 10 and 50 mK, 1.4 GHz at 10 mK. Separate 1.5 mT gain test on another device.
- **Circulator** (p. 8): Quinstar unit, insertion loss −1.3 to −2 dB, isolation 15–20 dB at 400–450 MHz; 1.3 and 1.325 GHz pumps; 10 and 50 mK; ≈ 600 mm copper cable.
- **Uncertainty** (pp. 10–11): RuOx ± 4 mK, controller 1 % in resistance, in quadrature; power amplitude 0.05 dB taken from VNA gain-drift residual; N uncertainty 0.25–0.33 quanta; R² ≥ 0.99 for > 99 %; reduced χ² ≤ 10⁻³.
- **Left unstated:** signal gain at the noise operating points; how pump power at device input was determined; how resistance uncertainty was converted to temperature; number of pump conditions behind the compression range and which gain; the data for the shield test, the 1.5 mT test, the two-cryostat comparison, the reproducibility of noise (5 %) and the 300 mK gain test; VTS thermal gradient.

## 5. Supplementary material

None referred to; none exists on the listing. Appendices A and B are part of the paper.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Gain performance: > 30 dB (abstract; p. 3; conclusion). Tier 2.
2. Operating band 300–700 MHz with system noise 2.5–3.5 quanta (abstract; p. 6; conclusion). Tier 2.
3. Pump powers of a few hundred nanowatts (abstract; p. 3). Tier 1.
4. Noise measured by a variable-temperature source in frequency-translating mode (abstract; conclusion). Tier 1.
5. Magnetic-field insensitivity (abstract; conclusion: unaffected by Earth's field). Tier 2.
6. Noise rises only modestly up to 100 mK (conclusion). Tier 2.
7. With a circulator the noise doubles but meets PXS DFSZ requirements (conclusion). Tier 2.
8. Versatile tool for sub-GHz precision measurements (abstract). Tier 2.

## 8. Open questions

- Q-1 (p. 1, 4): Where exactly does the composite gain exceed 30 dB, given ≈ 22 dB at 300 MHz and ≈ 25 dB at 790 MHz?
- Q-2 (p. 6, 9): Does the 2.5–3.5 quanta range hold at 300–315, 575–590 and 700 MHz?
- Q-3 (p. 6): What signal gain applied during the noise measurements, and are > 30 dB and 2.5–3.5 quanta obtained at the same operating point?
- Q-4 (p. 8, 11): Over which part of the PXS band does the circulator set-up meet 7.5 quanta, and is 7.5 quanta flat in frequency the right target?
- Q-5 (p. 8): Do the measured circulator noise values follow from the quoted insertion loss?
- Q-6 (p. 8): Where are the data for the shield and 1.5 mT tests?
- Q-7 (p. 10): Is the 1 % resistance uncertainty converted to temperature with the sensor sensitivity, and is a correlated temperature error treated as independent per point?
- Q-8 (p. 10): Why does a VNA gain-drift residual constrain the spectrum analyzer's linearity?
- Q-9 (p. 6): "12 temperature set points (repeat 0 V)": the described 0 V, 6 up, 5 down sequence and 11 visible points in Fig. 7.
- Q-10 (p. 3, 12): Power combiner part number printed as ZFRSC-123-S+ (p. 3) and ZFRC-123S+ (p. 12).
- Q-11 (p. 8): Is the noise above the SQL from loss before the TWPA or from the TWPA itself; what does the MXC temperature dependence already say?
