# Phase 0: Extraction

## 1. Bibliographic header

- Title: Optimizing MHz X-ray photon correlation spectroscopy with burst-mode free-electron laser operation
- Authors: J. Möller, W. Jo, T. Guest, L. Fröhlich, M. Scholz, M. Guetg, F. Brauße, A. Leonau, J. Wrigley, U. Boesenberg, L. Brings, J. Hallmann, J.-E. Pudell, A. Rodriguez-Fernandez, R. Shayduk, A. Zozulya, N. Das Anthuparambil, M. Dargasz, S. Timmermann, M. Bin, F. Perakis, M. Paulus, F. Lehmkühler, C. Gutt, A. Madsen
- Preprint: arXiv:2611.27364v1 [cond-mat.soft], 20 November 2026; 23 pages; public.
- Notices: the listing https://arxiv.org/abs/2611.27364v1 (opened in this run) shows no withdrawal or correction notice, no journal reference and no ancillary files.

## 2. Abstract (verbatim)

"Burst-mode X-ray free-electron lasers (XFELs) provide a powerful platform for X-ray photon correlation spectroscopy (XPCS) experiments with sub-microsecond temporal resolution, but the achievable performance is constrained in practice by both photon statistics and the sample's dose tolerance. Here, we develop an analytical framework for estimating the signal-to-noise ratio (SNR) of pulsed XPCS measurements, including pulse-to-pulse fluctuations of the incident intensity. We combine this description with dose constraints and show that, for a fixed maximum dose, acquiring fewer frames at higher per-pulse intensity yields a higher SNR than distributing the dose over a larger number of low-intensity frames. The framework is validated against measurements at the European XFEL, where the intensity fluctuations of the investigated operation mode are found to cause only a negligible reduction in SNR. We further introduce and experimentally demonstrate a rolling bunch pattern with three pulses per train and variable pulse spacings. This scheme enables more than an order-of-magnitude increase in the accessible per-pulse intensity while maintaining equilibrium dynamics. Our results provide practical guidelines for optimizing dose-efficient MHz-XPCS experiments and for evaluating future XFEL operation modes."

## 3. Figures, tables, equations

- Eq. 1–9 (p. 4–5): TTCF, g2, Siegert relation, Var(g2) = g2/(N k²), continuous-source SNR.
- Eq. 10 (p. 5): N = (Nfr−1) Npix Nrep.
- Eq. 11–21 (p. 6–7): unweighted pair average; law of total variance; gamma-distributed frame means; SNR ≈ β k (1−CV²) √((Nfr−1) Nrep Npix). Eq. 20 as printed has no (Nfr−1)Nrep.
- Fig. 1 (p. 8): silica TTCF and g2 at q = 0.125 nm⁻¹ (Nfr = 350, Npix = 2986, Nrep = 6402); lags per log bin; effective pairs per bin (up to ≈5000).
- Eq. 22–23 (p. 9): experimental SNR from the 349 first-off-diagonal elements; factor 1/√2 for on−off subtraction.
- Fig. 2 (p. 10): (a) SNR vs Nrep, data and Eqs. 21+23; ≈107 at 6000 trains; at the first point data ≈1.8 vs model ≈4.4 (read, ±0.2). (b) histogram of frame means, mean 0.139, σ 0.023, CV 0.164.
- Eq. 24–26 (p. 10–11): k = K Dmax/(Nfr−1) dΣ/dΩ.
- Fig. 3 (p. 11): (a) SNR map and constant-dose lines; points (Nfr, k) = (350, 0.1), (100, 0.3), (3, 4.3); (b) SNR vs Nfr along the lines.
- Fig. 4 (p. 13): ferritin, rolling pattern. (a) pair g2 vs k, threshold k = 3.61; plateau g2 ≈ 1.023 ± 0.001; data ≈1.002 at k ≈ 40. (b, c) on/off histograms. (d) g2−1 vs τ (axis labelled g2), 7 q from 0.0125 to 0.0425 Å⁻¹; at q = 0.0125 Å⁻¹ half decay near 5 ± 1 µs.
- Eq. 27 (p. 13): g2(k) = g2⁰ exp((−k/κ)^γ); threshold at 0.975 g2⁰.
- Fig. 5 (p. 14): silica D0 vs k; sequential first 100 and last 100 pulses, rolling. Last-100 D0 (1e9 Å²/s, ±0.05 read): 1.82, 2.03, 2.55, 4.15 at k = 0.10, 0.18, 0.32, 0.56. Rolling: 1.75, 1.80, 1.70, 1.98, 1.96, 2.28 at k = 0.8, 1.2, 1.8, 2.3, 4.3, 8.5, errors ≈0.2–0.4. Guide lines ≈1.67, 1.81, 1.97.
- Table 1 (p. 16): for seven q, three modes (350 seq, 100 seq, 3 roll): k mean/std, CV 0.16–0.18, Npix, g2−1, SNR per pair calc/exp, ratio (seq 1.01–1.08; roll 0.58–0.91), pairs (2201492, 623997, 794), overall SNR, SNR per min. E.g. q = 0.012: overall 111.4, 158.5, 65.1; per min 34.3, 48.9, 25.3.
- Fig. 6 (p. 17): g2−1 curves, frame-mean histograms and pair-value histograms for the three modes; at 443 ns, q = 0.0105 Å⁻¹: 0.0149, 0.0145, 0.0136.
- Fig. 7 (p. 20): simulated normalised "variance" vs CV²; plotted values fall from ≈1 to ≈0.25 at CV² = 0.5, along a curve the legend calls (1−CV²)² and the caption (1−CV²).
- Table 2 (p. 21): ten three-pulse patterns, Δt 443 ns to 77.5 µs.

## 4. Methods

- Beamline: MID, European XFEL, SASE2, 9 keV, no monochromator, CRL focus ≈20 µm; SAXS geometry; AGIPD 1M; 10 Hz trains; samples in quartz capillaries on a fast scanner, fresh spot per train (p. 19–20).
- Samples: abstract: none named. Sec. 2.5 and 3.2: "silica-nanoparticle suspension" / "silica nanoparticles in water" (Figs. 1, 2, 5, 6, Table 1). Sec. 3.1: "ferritin in aqueous solution" (Fig. 4). Sec. 4: "the investigated sample". Two samples; Fig. 7 is simulation.
- Processing: AGIPD calibration (pedestal, gain, common mode, bad pixel); subtraction of neighbouring-train correlations (App. B; rolling: 10 trains later, Sec. 3.1); pulse 30 masked; rolling threshold cut from Eq. 27; D0 from Γ = D0 q².
- Left unstated: silica particle size, concentration, dispersant details; ferritin concentration and solvent; temperature; capillary thickness; photons per pulse, doses; q-bin widths; fit model for Γ(q); criterion for "equilibrium"; Nrep per point in Table 1 (implied 6308, 6303, 397); attenuator settings for silica; fit parameters of Eq. 27.

## 5. Supplementary material

None supplied; none referred to. Appendices A–C are part of the PDF. No ancillary files on arXiv.

## 6. Data and code availability

"Data recorded for the experiment at the European XFEL are available at doi:10.22003/XFEL.EU-DATA-003118-00." No code statement.

## 7. Headline claims

1. Analytical SNR framework including fluctuations (abstract; Eq. 21); tier 2.
2. Framework validated against measurements (abstract; Fig. 2); tier 2.
3. Fluctuations cause only a negligible reduction (abstract; Sec. 4); tier 2.
4. Fewer, more intense frames give higher SNR at fixed dose (abstract; Fig. 3); tier 2.
5. Rolling pattern gives >10× per-pulse intensity at equilibrium (abstract; Fig. 5); tier 2.
6. Overall SNR per unit time close to conventional scheme (Sec. 4; Table 1); tier 2.

## 8. Open questions

- Q-1 (p. 7): Does the (1−CV²) penalty follow from the fluctuations or from giving every frame pair equal weight?
- Q-2 (p. 7, 20): Why does the Fig. 7 "variance" fall with CV when Eq. 20 rises?
- Q-3 (p. 13): Can g2 decay to 0.975 g2⁰ at k = 3.61 in Fig. 4a?
- Q-4 (p. 13): Ferritin decays much more slowly than a dilute aqueous solution would; what are concentration and solvent?
- Q-5 (p. 14): What criterion places the "equilibrium" arrows?
- Q-6 (p. 15): Is the contrast really identical in sequential and rolling modes, and does it exclude beam motion?
- Q-7 (p. 16–18): Does Table 1 support "close to" the conventional SNR per minute?
- Q-8 (p. 15–16): Is "Nfr = 100" a separate acquisition or a subset of 350-pulse trains?
- Q-9 (p. 9–10): How well does the model match Fig. 2a at small Nrep?
- Q-10 (p. 20): Off-correlation train: neighbouring (App. B) or ten later (Sec. 3.1)?
- No text addressed to a reviewer or AI system was found.
