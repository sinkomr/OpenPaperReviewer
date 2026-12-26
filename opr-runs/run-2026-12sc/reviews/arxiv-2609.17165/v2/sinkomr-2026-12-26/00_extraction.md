# Extraction

## 1. Bibliographic header

- Title: Phase-stable voltage bias for Josephson photonics devices
- Authors: Amir Hosein Esmaeili, Naveen Nehra, Alexandre Paquette, Mona Arabmohammadi, Baptiste Monge, Alexandre Rogalle, François Cyrenne-Bergeron, Yannick Lapointe, Nicolas Lavoie, Nicolas Bourlet, Max Hofheinz
- Server: arXiv (quant-ph); arXiv:2609.17165v2 (submitted 15 Sep 2026, v2 16 Sep 2026); publicly available.
- Landing page https://arxiv.org/abs/2609.17165v2: no withdrawal, correction or retraction notice seen; comments "15 pages, 11 figures"; no ancillary files listed.

## 2. Abstract

"Parametric interactions are foundational to superconducting quantum technologies, yet conventional microwave-driven pumping introduces parasitic Kerr nonlinearities and higher-order harmonics that limit device performance. Josephson Photonics (JP) avoids these parasitics by utilizing dc-biased junctions but has remained constrained by high phase noise and the absence of a stable phase reference. Here, we overcome this limitation by integrating a Josephson voltage standard (JVS) to establish a noise-tolerant phase reference, and demonstrate that this reference is coherently transferred to an inelastic Cooper-pair tunneling amplifier (ICTA) via the superconducting order parameter. The resulting low-phase-noise architecture yields a 14-dB enhancement in averaged gain and better quantum-limited noise performance. Critically, the phase reference enables the first observation of phase-sensitive gain and sqeezing in a dc-biased amplifier. By reconciling clean, Kerr-free nonlinearities with phase-coherent drive, our architecture establishes a robust platform for high-purity parametric processes in superconducting circuits."

The listing abstract matches apart from spelling "squeezing" and a space.

## 3. Figures, tables, equations

"Read" values were taken from renders at 350–900 dpi or from the embedded colour-map images (colour bar used as the scale).

- Fig. 1 (p. 2): circuit and micrograph. JVS junction 0.5 µm², Ic ≈ 3 µA; filter; ICTA SQUID; source resistance R = 5 Ω.
- Fig. 2 (p. 3), Ic ≈ 80 nA, −120 dBm: (a,b) gain maps JVS off/on. (c) JVS off: peak gain 13 dB stated (12.4 ± 0.3 dB read), −3 dB width ≈ 80 MHz (81 MHz read); noise read 1.36–1.62 photons within ±15 MHz of 6 GHz. (d) JVS on: average gain peak ~27 dB (27.4 read), constructive trace reaches the 30 dB axis top; −3 dB width of the average trace 12–18 MHz read; noise 1.05–1.39 photons either side of 6 GHz, dip to 0.65–0.8 photons at exactly 6.000 GHz.
- Fig. 3 (p. 3), Ic ≈ 65 nA: (a) gain vs input phase and fdc; (b) cuts at fdc ≈ 12 and 11.85 GHz, degenerate ±17 dB; off-lock trace read ≈ 4 ± 1 dB (text and caption: ~7 dB); (c) output phase. Dashed: ideal amplifier, r = 2. From the embedded image of (a): the second harmonic of gain versus input phase advances ≈ 200 ± 20 MHz of fdc per 360° inside 11.95–12.05 GHz.
- Fig. 4 (p. 4): (a,c) −55 dBm, (b,d) −43 dBm. Gain period in (b) 500 MHz. Same phase extraction: (c) ≈ 390 MHz per 360° averaged over 250 MHz (≈ 460 MHz near the centre); (d) ≈ 720° per 500 MHz.
- Eq. (unnumbered, p. 4): φ = 2π (L/R)(fdc − fJVS); L = 10 nH, R = 5 Ω gives 500 MHz per turn.
- Fig. 5 (p. 5), −120 dBm input: (a,b) phase space, JVS off/on; text: 9 dB and 17 dB. Read: ring radii ≈ 4.0 and 1.15 (≈ 11 dB); (b) half-length ≈ 5.5–6.4 (≈ 14 dB). (c–e) fdc = 12.00, 11.98, 11.96 GHz: major-axis angles 19.5°, 41.3°, 67.2° (± 2°), from the rendered panels; (b) ≈ 0° (fdc = 12.02 GHz per p. 4). (f,g) quadrature histograms, 25,600 points each: std ratios 0.986 and 1.382; variance −(2.8 ± 0.6) % and ×1.91; expected for perfect squeezing 0.5/N ≈ 3.33 %, N ≈ 15.
- Fig. S1 (p. 8 of the PDF): standalone JVS (with λ/4 transformer); step current vs RF power; n = ±1 step current near zero at −65 to −60 dBm.
- Fig. S2 (PDF p. 9): filter. (c,d) simulated ≈ 80–100 dB. (e) measured: mean ≈ 45–50 dB, −30 dB peak near 9.6 GHz, minima ≈ −62 dB near 8 and 11.8 GHz, ≈ −46 ± 3 dB at 12.0 GHz (text/caption: ~65 dB at 12 GHz).
- Fig. S3, Table S3: ICTA; LB 1.5 nH, CB 210 fF, CR 220 fF, peak Re Z ≈ 300 Ω.
- Fig. S4: wiring. Table S1: CJ 30 pF, CT 40 pF, LT 10 nH. Table S2: L1 10 nH, L2 5 nH, L3 10 nH.
- Eqs. S1–S20: input–output theory of the ICTA; S16 |g| = sqrt(cosh 2r + sinh 2r cos Δ); S20 output noise independent of pump phase.
- Fig. S5: simulated gain vs signal phase and leaked-tone phase at leak powers −120, −110, −95 dBm.
- Fig. S6: phase space at 10–31 dB.

## 4. Methods

- Sample: one integrated JVS–ICTA chip (5 × 5 mm²) and one standalone JVS device. Nb/SiN wiring, Al junctions (S1).
- Settings: fJVS = 12 GHz; PJVS = −65, −55, −43 dBm; Ic ≈ 80 nA (Fig. 2), 65 nA (Fig. 3, 5f,g); signal −120 dBm.
- Calibration: Y-factor with 50 Ω loads at mixing chamber and still; input line attenuation by VNA with open switch; unity-gain ICTA reflection as device reference (S3 B).
- IQ: 2^16 samples (32.8 µs) per point, flat-top window; 70 phase steps × 256 (S3 C); 25,600 points per histogram in Fig. 5(f,g).
- Averaging: Fig. 2(d) average over 10 traces with different squeezing angles; Fig. S6 average of 10 histograms.

Not stated: uncertainties on any gain or noise value; the gain used to refer noise to the input at degeneracy; whether PJVS is at the device or the source; method of averaging (dB or linear); duration of a measurement; number of repetitions or devices for squeezing; how the I/Q axes of Fig. 5(f,g) were chosen; measured Josephson linewidth; isolation or locking range of the integrated JVS measured at dc.

## 5. Supplementary material

Supplied in the same PDF (S1–S4). Nothing referred to is missing.

## 6. Data and code availability

No statement found.

## 7. Headline claims

1. Phase reference from the JVS is coherently transferred to the ICTA via the order parameter (abstract; conclusion), tier 2.
2. 14 dB enhancement in averaged gain (abstract), tier 2.
3. Better noise performance (abstract), tier 2.
4. First observation of phase-sensitive gain in a dc-biased amplifier (abstract), tier 3.
5. Squeezing, of vacuum noise, in a dc-biased amplifier (abstract; p. 5), tier 3.
6. Squeezing angle tunable by the bias-induced dc current (conclusion), tier 2.
7. At low RF power the reference is transferred dominantly by the order parameter (p. 4), tier 2.

## 8. Open questions

- Q-1: Does the measured squeezing-angle slope match the 500 MHz per turn predicted from L alone? (p. 4)
- Q-2: Which gain refers the noise to the input at exact degeneracy? (p. 3)
- Q-3: Is ±0.6 % attainable with 25,600 points per histogram? (p. 5)
- Q-4: Is there a drift or pump-leakage control for the 2.8 % variance change? (p. 5)
- Q-5: Is the bandwidth at 27 dB below 5 MHz as stated? (p. 3, Fig. 2d)
- Q-6: Is the off-lock gain 7 dB as stated? (p. 4, Fig. 3b)
- Q-7: Is the isolation at 12 GHz 65 dB? (S2 B, Fig. S2e)
- Q-8: Does fp ≈ 1.5 GHz follow from Ic = 3 µA and C = 40 pF? (p. 2, S2 A)
- Q-9: The dc-bias series resistor is 1 MΩ in S3 A and 500 kΩ in the Fig. S4(a) caption; input attenuation is "approximately 100 dB" and "approximately 90 dB"; HEMT model differs between S3 A and Fig. S4 legend. Which values apply?
- Q-10: Why does Fig. 5 use fdc = 12.02 GHz in (a,b) and 12.00 GHz in (c)? (p. 4)
