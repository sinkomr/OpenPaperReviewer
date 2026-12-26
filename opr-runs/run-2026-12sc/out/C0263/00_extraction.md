# Phase 0: extraction

## 1. Bibliographic header

- **Title:** Time domain non-linear quantum interferometry
- **Authors (as printed):** C. Fruy, A. Théry, B. Hue, W. Legrand, L. Jarjat, J. Craquelin, M.R. Delbecq, A. Cottet, T. Kontos
- **Server and version:** arXiv:2609.13749v1 (quant-ph), submitted 12 Sep 2026; PDF dated September 15, 2026. Publicly available.
- **Published version:** the listing gives journal reference Phys. Rev. A 113, 023706 (2026), doi:10.1103/f252-64sy, and the comment "Minor differences with published version". The published text was not opened; this review is of arXiv v1.
- **Notices:** none shown on the arXiv abstract page (fetched 2026-12-26). The publisher's page was not checked for errata.
- **Ancillary files:** none listed.

## 2. Abstract (verbatim)

"Interferometry is a powerful method for studying many fundamental phenomena ranging from gravitational waves to anyon excitations. Besides loss of coherence in the interferometer paths, quantum mechanics sets an incompressible bound for linear interferometry arising from the quantum noise of the light beam, called the shot noise limit. Here, we implement a non-linear quantum interferometer that uses a microwave cavity and a magnetic field resilient anharmonic superconducting quantum circuit made of granular aluminum. The circuit enables interferometry beyond the shot noise limit. A direct application of our findings is the detection of dark matter (axions or dark photons), high-frequency gravitational waves or astronomical masers."

The listing's abstract is the same.

## 3. Figures, tables and equations

- **Fig. 1 (p. 2):** setup; (b) circuit frequency f_q against cavity photon number n_a: about 5.875 GHz at low n_a, about 5.77 GHz at n_a = 1e5 (read ±0.005 GHz), 5.62 GHz at 2.5e5; (c) phase-space cartoon; (d) Ramsey fringes in drive frequency, depth about 2.4°.
- **Eq. (1) (p. 3):** Δf_q = K_aq |√n_a + √n_w e^{iφw}|².
- **Fig. 2 (p. 4):** (a) fringes against phase voltage at n_w = 0.6; (b) phase against φ_w at 5.836 GHz, about 5° peak to peak; (d) I-Q spots at n_w = 1, circle radius about 0.4 mV, N = 5000.
- **Fig. 3 (p. 5):** (a) protocol B phase against φ_w for n_w from 10 to 0.1; (b) n_w,limit against t for A and B, from about 5e-2 near 2e-4 s to about 1e-5 near 0.8 s; (c) d_IQ,max against n_w at 400 ms (protocol A): floor of dashed fit 6.3e-5 mV, shaded baseline 5.9e-5 mV, 8.8e-4 mV at n_w = 0.14, dashed vertical line n_w,limit ≈ 1.3e-5 (read ±5 % in value, ±0.1 decade in n_w). Inset: I-Q circles, largest diameter about 0.8 mV.
- **Fig. 4 (p. 6):** (a) d_IQ,max against n_w for the 5.065 GHz mode: floor about 1.1e-4 mV, points from 8e-5 to 1.7e-4 mV below n_w ≈ 0.3, line n_w,limit ≈ 5e-3; (b) fringes against n_m; (c) interferometer contrast (green, peak near n_m ≈ 4e4) and Ramsey amplitude (blue, peak near 2.5e4), read ±3e3.
- **Fig. 5 (p. 8):** 100 mT, protocol B: (a) Δφ against φ_w, about 1.5° peak to peak at n_w ≈ 1; (b) Δφ against n_w, dashed √n_w fit, baseline 0.02°, vertical line at about 3e-5; caption gives 5e-4.
- **Figs. 6-8 (pp. 9-11):** wiring, calibration of phase shifters and attenuator, pulse sequences.
- **Eqs. (2)-(14) (pp. 12-14):** photon-number estimate; Eq. (14) n = 8π P κ_p/(ħω κ²); κ_a/2π = 5.2 MHz, κ_p,a/2π = 1.32 MHz, mode at 6.193 GHz; κ_m/2π = 12.8 MHz, κ_p,m/2π = 1.37 MHz, mode at 5.065 GHz.
- **Eqs. (15)-(24) (pp. 14-15):** linear classical model of the Ramsey response; not compared with data.
- **Fig. 9, 10 (pp. 16-17):** d_IQ against n_a, about 2.18 mV at low n_a, 2.44 mV at 1e5, 2.12 mV at 2e5.
- **Fig. 11 (p. 18):** circuit-free calibration at T = 4 µs: floor 1.3e-2 mV; data visibly above floor from n_w of a few; line n_w,lim ≈ 0.3; text says "around 10 photons"; fit δn = 1.21e5, B = 2.77e-3.
- **Fig. 12 (p. 19):** protocol A details; (d) n_w,limit = A/t with A = 9.17e-6.
- **Fig. 13 (p. 20):** protocol B at 200 µs, 2 ms, 40 ms, 800 ms; (f) n_w,lim = A/t with A = 5.422e-6.
- **Figs. 14-17 (pp. 21-23):** working-point, n_q, readout frequency and P_m dependence.

## 4. Methods

**Stated.** One grAl circuit (the sample of Ref. [24]) in a 3D cavity, 18 mK (p. 9). Cavity mode 6.193 GHz; signal A_w a continuous tone at the same frequency, phase set by two analogue phase shifters, amplitude by a variable attenuator plus fixed attenuation (p. 9: 69 dB; Fig. 7 caption and p. 19: 93 dB). HEMT amplifier. Sequence length 4 µs; cavity pulse 2 µs; t_meas 0.3 µs; t_Ramsey 150 ns and pulse 25 ns (Fig. 1, p. 11), 250 ns and 30 ns (p. 16); n_q = 3e4 (pp. 11, 16). Protocol A: d_IQ = average of the ten largest distances in the I-Q circle; threshold |f−σ|/f < 5 % (pp. 5, 16, 19). Protocol B: max minus min of phase over a φ_w scan; threshold where A√n_w meets the baseline (p. 20). Integration times 100 µs to 800 ms; optimal value stated as 600 ms (p. 19) against 400 ms shown.

**Samples.** The abstract, introduction and conclusion name one kind of circuit (grAl); no sample list; one device is implied.

**Not stated.** Coherence times T1, T2 of this device; dispersive shift used; an independent calibration of photon number; the number of φ_w points and repetitions per point in protocol B; uncertainties on any threshold, photon number or power sensitivity; direction of the 100 mT field; how the 1.2e-22 W/√Hz was computed; a sensitivity measurement with the circuit replaced or idle at the same integration times; drift and stability over long averages.

## 5. Supplementary material

The "Supplementary" is the appendices of the arXiv PDF (pp. 9-23) and was available. The text's labels "Fig. S8" refer to Fig. 8. The statement that the √n_w scaling for Fig. 4 is "shown in the supplementary" has no figure labelled for it; Fig. 17 is the closest.

## 6. Data and code availability

None stated.

## 7. Headline claims

1. A non-linear quantum interferometer with a cavity and a field-resilient anharmonic grAl circuit is implemented (abstract). Tier 2.
2. The circuit enables interferometry beyond the shot noise limit (abstract; Sec. V). Tier 3.
3. Weak cavity signals detected down to 1e-2 photon in 400 µs and 1e-5 in 400 ms (p. 2). Tier 2.
4. Detection below n_w = 1 in 200 µs, "one of the main results" (p. 5). Tier 2.
5. Direct application to dark matter, gravitational-wave and maser detection (abstract). Tier 2.

## 8. Open questions

- Q-1: Where is shot-noise-limited performance computed or measured, to compare with? (pp. 1, 7)
- Q-2: Do the drawn thresholds satisfy the stated 5 % criterion? (Figs. 3c, 4a, 11)
- Q-3: Does d_IQ rise above the scatter at the quoted thresholds? (Figs. 3c, 4a)
- Q-4: Why does the circuit-free amplifier calibration scale to a threshold comparable with or below that with the circuit? (Fig. 11)
- Q-5: Is K_aq = 200 kHz consistent with the frequency shift per photon of Fig. 1b? (p. 3)
- Q-6: How was 1.2e-22 W/√Hz obtained, given n_w,limit ∝ 1/t? (p. 6)
- Q-7: Fig. 5 line near 3e-5 or caption 5e-4? (p. 8)
- Q-8: Which of n_m ≈ 2.5e4 or 4e4 is the optimum of the interferometer contrast? (Fig. 4c)
- Q-9: Is Eq. (14) consistent with κ given as 2π × MHz? (p. 14)
- Q-10: 69 dB or 93 dB of fixed attenuation? (pp. 9, 10, 19)
- Q-11: Is n_q = 3e4 quanta compatible with a 200 kHz self-Kerr? (p. 11)
- Q-12: Can an axion field of 0.1-1 ms coherence be integrated coherently for 400 ms? (p. 2)
- Q-13: Did both cited SMPD experiments use a TWPA? (p. 6)
- Q-14: Fig. 4 is protocol A in the text and protocol B in the caption: which? (p. 6)
- Q-15: Is protocol B "independent of measurement time", as p. 20 says, when Fig. 13 shows 1/t?
