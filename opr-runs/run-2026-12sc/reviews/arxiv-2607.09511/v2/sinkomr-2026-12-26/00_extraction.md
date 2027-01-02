# Extraction

## 1. Bibliographic header

- Title: Coherent parity oscillations in coupled minimal Kitaev chains
- Authors (as printed): Francesco Zatelli, Bart Roovers, Nick van Loo, Antonio Lombardi, Juan D. Torres Luna, Sebastian Miles, Vincent P.M. Sietses, Florian J. Bennebroek Evertsz', Pablo Cova Fariña, Alberto Bordin, Ghada Badawy, Erik P.A.M. Bakkers, Michael Wimmer, Leo P. Kouwenhoven
- Identifier: arXiv:2607.09511, version v2 (24 Nov 2026), 39 pages, publicly available. A published version exists with a matching record (doi:10.1038/s41586-026-11309-6, Nature, 2026); it was not opened.
- Notices: none shown on the arXiv abstract page (https://arxiv.org/abs/2607.09511v2); the record lookup of the published DOI reported none. No ancillary files.

## 2. Abstract (verbatim)

"Majorana zero modes provide a route to fault-tolerant qubits by encoding information non-locally in fermion parity. Their sensitivity to noise is expected to decrease exponentially with increasing separation between the Majoranas, a suppression known as topological protection [1]. Kitaev chains engineered in quantum dot–superconductor arrays provide a tunable platform in which separated Majorana zero modes can emerge at the ends of the chain [1, 2], even in two-site chains [3]. These minimal-chain modes are known as poor man's Majoranas and retain characteristic Majorana properties, including near-zero energy and equal electron–hole character, but have only limited protection [3–5]. A key outstanding challenge is to move beyond identifying such modes in electrical transport measurements and achieve coherent qubit control in the time domain. Here, we demonstrate a Majorana parity qubit by realizing coherent coupling between two-site Kitaev chains [3, 6–8]. Since total fermion parity is conserved, the system separates into global even and odd parity manifolds. We observe coherent parity oscillations in both manifolds with equal oscillation frequencies at the Majorana sweet spot, as predicted for isolated Majorana zero modes [6]. We further show that the oscillation frequency and coherence depend systematically on inter-chain coupling and quantum-dot detunings, in close agreement with our model for short, partially protected chains. Our results establish the first coherent control of a Majorana qubit, encoded in the fermion parity of Majorana zero modes in minimal Kitaev chains."

The arXiv listing abstract has the same wording.

## 3. Figures, tables, equations

- Eq. (1), (2), p. 2: H_even = (ε12+ε34)Z + ε23 cos(φ/2)X; H_odd with ε12−ε34.
- Fig. 1, p. 3: schematic, device, pulse sequence, pulsed charge-stability diagrams (f: right chain for three V_RH; g: left chain).
- Fig. 2, p. 5: (a) four conditional probabilities vs duration and V_C; (b) linecut at V_C = 9.8 mV, leakage ≈ 0.05; text: T2Rabi = 26 ± 2 ns, f = 106.7 ± 0.4 MHz; (c) f from ≈ 50 MHz (8.5 mV) to ≈ 480 ± 10 MHz (11.2 mV), read from the panel; (d) T2Rabi: ≈ 79, 21, 15, 100, 13, 55 ns at 8.5–9.0 mV (±3 ns reading), ≈ 25–40 ns at 9.1–10.1 mV, falling to ≈ 3 ns at 11.2 mV; (e) B⊥ dependence, frequency suppressed near 11 and 16 mT.
- Fig. 3, p. 7: (a) p(eo|eo) vs duration and V_C; (b) (f_odd−f_even)/(f_odd+f_even), mostly between 0 and +0.04, extremes ≈ −0.045 and +0.084 (±0.003, read from panel); (c) hybrid-gate maps at 18 ns; (d–g) cuts; (h) sweet spot, f_even = 113.4 ± 0.5 MHz, f_odd = 117.7 ± 0.4 MHz; (i, j) off-diagonal points.
- Fig. 4, p. 8: p(ee|ee) vs duration and dot detuning at V_C = 9.8 mV: single dots (a–d), same chain (e, f), one dot in each chain, outer (g) and inner (h).
- Fig. ED1–ED3, p. 11–13: wiring, ramp-time dependence, readout and lifetimes (ED3 lifetimes of order 8–24 ms; ED2 26–59 ms).
- Fig. ED4–ED6, p. 14–16: pulsed charge-stability diagrams across sweet spot, both manifolds, coupler amplitude and φ.
- Fig. ED7, ED8, p. 17–18: full probability matrices; ED7m fit f = K/(V0−V_C), K = 156.6 ± 0.3 MHz·mV, V0 = 11.285 ± 0.002 mV for V_C < 10.8 mV; ED7n and ED8g–i: Q, f, T2Rabi.
- Fig. ED9, p. 19: second tuning, even manifold only.
- Fig. ED10, ED11, p. 20–21: noise-averaged simulations. ED12: zero-splitting lines.
- Table 1, p. 28: t = Δ = 20 µeV, µ_C = 130 µeV, t_LC = t_CR = 7.5 µeV, σ(µ_αi) = 1.5 µeV, σ(µ_C) = 4.5 µeV, σ(t, Δ) = 0.07 µeV.

## 4. Methods

- Device (p. 22): InSb nanowire (diameter ≈ 85 nm), 15 nm Al shadow-wall strips, Ti/Pd bottom gates. One device. "The data shown in Fig. ED6 and Fig. ED9 were acquired in a different cooldown" (p. 24). Base temperature ≈ 20 mK, B∥ = 150 mT (p. 4).
- Tune-up (p. 23–24): transport tune-up after ref. [30] (data not shown), pinch-off, coupler calibration, pulsed charge-stability diagrams, hybrid-gate scans; "the device is retuned before each two-dimensional sweep". A phase jump and a charge jump occurred before Fig. 2e.
- Readout (p. 24–25): 500 µs integration, Gaussian-mixture thresholds, lifetimes "≳ 8 ms".
- Pulses (p. 25–26): 25 ns ramp; 2000–4000 repetitions per point.
- Fits (p. 26–27): exponentially damped cosine, scipy curve_fit, absolute_sigma = False; f = K/(V0−V_C).
- Simulation (p. 27–28): four chain dots plus coupler, quasistatic Gaussian noise, "No fitting procedure is performed"; lever arms assumed α_C ≈ 0.1, α_i ≈ 0.03.
- Left unstated: readout fidelity; calibration of lever arms (only assumed values); measured values of t, Δ and dot-coupler coupling; how representative traces were chosen; how many retunes preceded each panel.

## 5. Supplementary material

None referred to. Methods and Extended Data are inside the PDF.

## 6. Data and code availability

Raw data, processing and theory code at https://zenodo.org/records/21280458 (record exists, CC-BY 4.0; figure datasets downloaded and used in this review).

## 7. Headline claims

B-01 oscillations between parity states (tier 2); C-01 oscillations in both manifolds (tier 2); C-02 equal frequencies (tier 2); E-01 close agreement with model (tier 2); E-03 demonstration of a Majorana parity qubit (tier 3); E-04 first coherent control (tier 3); E-05 encoding in Majorana zero modes (tier 3).

## 8. Open questions

- Q-1: Do even and odd frequencies differ systematically (Fig. 3b, 3h; p. 6–7)?
- Q-2: Is the frequency really inversely proportional to coupler detuning over the whole resolved range (p. 5, ED7m)?
- Q-3: Are the long T2Rabi values at low V_C (Fig. 2d) from traces with resolvable oscillations?
- Q-4: Does the model reproduce the dot-detuning dependence quantitatively (Fig. 4, ED10)?
- Q-5: Does the Fig. 4g,h scan reach detunings at which the chains reduce to a double dot (p. 9)?
- Q-6: Is a second control axis demonstrated (p. 2, p. 9)?
- Q-7: Does f = (ε23 ± ε14)/h (Methods XI) agree with Eqs. (9) and (24)?
