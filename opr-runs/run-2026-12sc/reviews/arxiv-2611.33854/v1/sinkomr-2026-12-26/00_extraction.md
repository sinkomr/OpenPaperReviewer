# Extraction

## 1. Bibliographic header

- **Title:** Reproducible distributions of energy-relaxation times in superconducting qubits from broadband SWAP spectroscopy
- **Authors:** Joaquin Minguzzi, John Clai Owens, Maximilien F. Debbas, Ana Valdés-Curiel, Ming-Han Chou, Haifeng Qiao, Shahriar Aghaeimeibodi, Oskar Painter, Matthew H. Matheny, Loren J. Swenson
- **Server / identifier:** arXiv:2611.33854v1 (quant-ph), submitted 25 November 2026; manuscript dated 26 November 2026; 9 pages including Supplemental Material. Publicly available.
- **Notices:** none found on the arXiv abstract page (https://arxiv.org/abs/2611.33854v1), opened 2026-12-26.
- **Ancillary files:** none listed on the abstract page.

## 2. Abstract (verbatim)

"The distribution of the qubit energy-relaxation time (T1) in a superconducting quantum processor affects its logical error rates. However, reports on qubit fabrication quality focus on the median or best-case T1 from measurements that are not reproducible due to resonant coupling to two-level system (TLS) defects whose frequencies fluctuate in time. Here, we sweep the frequency f01 of a flux-tunable qubit over several GHz with SWAP spectroscopy, quoting the quality factor Q = 2πf01T1 to make T1 comparable across frequencies. We show that the cumulative distribution of Q pooled over the sweep is reproducible across four thermal cycles spanning 326 days, up to the reshuffling of strongly coupled TLSs. In contrast to repeated measurements at a single frequency, the medians of the broadband Q distributions spread by an order of magnitude less over 3 days. The distance between the cumulative distributions of repeats comes close to its sampling floor only for the broadband sweeps. The broadband Q distribution further resolves small coherence differences between identically designed qubits on two dies of the same wafer. These results establish the broadband Q distribution as a reproducible metric for qubit fabrication quality."

The arXiv listing abstract is the same text.

## 3. Figures and tables

Values "read" are from 300–900 dpi crops.

- **Fig. 1** (p. 1). (a) P1(delay, f01) over ~2.75–5.39 GHz, T1 spectrum, Q spectrum. T1 baseline ~100 µs at the low end, ~50 µs at the top; dropouts to ~1 µs (p. 2). (b) Q spectra, two thermal cycles 211 days apart. (c) Their CDFs.
- **Fig. 2** (p. 2). Eight repeats at 9 h intervals over 3 days of: single frequency (3000 repetitions), 50 MHz sweep, 2.7 GHz sweep. (a) Q traces; (b) CDFs; (c) box plots (box IQR, bar median, whiskers 10th/90th). Single-frequency medians read ≈1.42, 0.78, 1.45, 2.24, 2.32, 2.06, 2.08, 2.28 M (±0.05).
- **Fig. 3** (p. 3). 17 broadband sweeps, TC#1–#4 (2, 3, 8, 4 sweeps), 2.80–5.39 GHz; gaps 157, 35, 112 days. (a) Q maps; (b) CDFs; (c) box plots. Medians read (±0.03 M): TC#1 1.22, 1.23; TC#2 1.25, 1.16, 1.13; TC#3 1.16–1.23; TC#4 1.41, 1.41, 1.42, 1.38. TC#3 average 10th/25th/75th/90th ≈ 0.32/0.73/1.67/2.08 M; TC#4 ≈ 0.57/0.95/1.90/2.34 M.
- **Fig. 4** (p. 4). (a) Wafer map, dies d1 and d2, qubits q1–q3 each. (b) 12 Q spectra, 2.74–5.56 GHz, two days. (c) CDFs per die and day (three qubits pooled). (d) Box plots. Medians read (±0.02 M), day 1 / day 2: d1 q1 1.09/1.09, q2 1.22/1.24, q3 1.20/1.21; d2 q1 1.07/1.07, q2 1.22/1.18, q3 1.16/1.10.
- **Fig. S1** (p. 8). FFA SWAP pulse sequence.
- **Fig. S2** (p. 8). The two sweeps of Fig. 1b under χ²r < 20 and χ²r < 2.
- **Table S1** (p. 8). Fraction discarded Δn and median shift Δµ from χ²r<20 to χ²r<2: TC#1 14 %, +0.11 M; TC#2 30 %, +0.24; TC#3 30 %, +0.23; TC#4 8 %, +0.07.
- **Table S2** (p. 8). Median spread TC#1–#4: 1.13–1.43 M (24 %) → 1.33–1.50 (12 %); TC#1–#3: 1.13–1.25 (10 %) → 1.33–1.45 (8 %). KS D within TC#3 0.03/0.03, within TC#4 0.03/0.03, TC#3 vs TC#4 0.13/0.06.
- **Fig. S3** (p. 8). KS distances among 28 repeat pairs. Median D 0.57, 0.17, 0.03; permutation floor ≈0.02; ratios 26, 8.3, 1.4. (d–f) D against point count.
- **Fig. S4** (p. 9). One TC#3 and one TC#4 sweep; D in a 500 MHz sliding window, 0.03–0.44, maximum at 3.80 GHz; D = 0.04 in 4.48–4.98 GHz; D = 0.11 over the full band; D/σ0 = 4.1 (full), 0.7 (window). Away from the maximum, D reads ≈0.2 near 3.05 GHz and ≈0.17 near 4.55 GHz.
- **Equations:** Q = 2πf01T1; σ0 = √(1/n + 1/m); Kolmogorov median 0.83 σ0.

## 4. Methods

- **Devices:** Al-on-Si flux-tunable transmons. Fig. 1–3: one qubit (d1 q2, inferred from Fig. 4 caption: "the two rows of d1 q2 are the TC#1 block"). Fig. 4: six qubits, two dies, one wafer, one thermal cycle (TC#1).
- **Sample statements:** abstract: "a flux-tunable qubit" and "identically designed qubits on two dies of the same wafer"; main text: "identically designed qubits between two dies of the same wafer" (p. 2), "two dies of the same wafer (Fig. 4a), each hosting three identically designed qubits" (p. 3); conclusion: "Between qubits on two dies of the same wafer" (p. 5).
- **Sequence:** FFA SWAP (ref. 21): DC bias sets f01, two net-zero fast-flux pulses (IIR+FIR predistorted) for preparation and readout; 48 log-spaced delays, 4 ns – 500 µs; exponential fit.
- **Filters:** fits with χ²r < 20 and T1 uncertainty < T1.
- **Sampling:** 3000 points per sweep or per single-frequency series.
- **Thermal cycles:** warm-up to room temperature between cycles except TC#2→TC#3 (3.6 K); TC#4 in a different dilution refrigerator.
- **Statistics:** two-sample KS distance, median over pairs; permutation floor (300 replicates) on points passing the filters in all eight sweeps; box plots.

**Left unstated:** wall-clock duration of a sweep; number of averages/shots per delay; frequency step (≈0.9 MHz broadband, ≈17 kHz narrowband, from band/3000); qubit geometry, gap, junction size, process; base temperature; SPAM and P1 fit model (offset, amplitude free or fixed); how χ²r is normalised; fraction of points removed by χ²r<20 and T1-uncertainty filters; whether the Fig. 4c CDFs are cut to the common band.

## 5. Supplementary material

Supplemental Material (S1–S4, Figs. S1–S4, Tables S1–S2) is in the PDF. No referenced item is missing.

## 6. Data and code availability

No statement found.

## 7. Headline claims

1. Broadband Q CDF is reproducible across four thermal cycles spanning 326 days, up to reshuffling of strongly coupled TLSs (abstract) — tier 2.
2. Broadband medians spread an order of magnitude less than single-frequency over 3 days (abstract) — tier 2.
3. Repeat KS distance comes close to its sampling floor only for broadband sweeps (abstract) — tier 2.
4. Broadband distribution resolves small coherence differences between qubits on two dies (abstract) — tier 2.
5. These establish the broadband Q distribution as a reproducible metric for fabrication quality (abstract) — tier 2.
6. Stationary within and across thermal cycles (conclusion, p. 5) — tier 2.

The conclusion also says single-frequency or narrowband measurements would have masked the die differences (p. 5); the abstract does not depend on it, so it is registered as not headline.

## 8. Open questions

- Q-1 (p. 3, Fig. 3c): TC#4 is higher than TC#3 at every quantile by a similar amount. Is that what removing a few TLS resonances would do?
- Q-2 (p. 3): TC#4 was in a different refrigerator. What separates a setup change from TLS reshuffling?
- Q-3 (p. 8, Tables S1–S2): χ²r < 2 removes 30 % of TC#3 and 8 % of TC#4 points. How much of the convergence of medians follows from truncating different fractions?
- Q-4 (p. 9): Does D away from the 3.80 GHz window really vanish?
- Q-5 (p. 3–4): Die-to-die KS distance (0.04 on day 1) equals one die's own 1-day repeat (0.04). What resolves a die difference?
- Q-6 (p. 4): "the two dies differ by 10% at a fixed qubit index" — for which index?
- Q-7 (p. 5): No single-frequency or narrowband data are shown for the six-qubit study. What supports "would have masked"?
- Q-8 (p. 2): What is the duration of one sweep, and is it shorter than for the alternatives it is said to improve on?
- Q-9 (p. 9): Permutation floor uses points passing in all eight sweeps. How many are removed?
- Q-10 (p. 1): Do refs. 13, 17–20 require long measurement times?

No text addressed to a reviewer or AI system was found.
