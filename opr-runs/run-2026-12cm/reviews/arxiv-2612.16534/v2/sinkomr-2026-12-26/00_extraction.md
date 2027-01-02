# Extraction

## 1. Bibliographic header

- Title: The Tasaki-Crooks fluctuation theorem for the heavy Fermi polaron
- Authors as printed: Tobias Krom, Michael Rautenberg, Olivier Bleu, Eugen Dizer, Eleonora Lippi, Tilman Enss, Richard Schmidt, Manfred Salmhofer, Lauriane Chomaz, Matthias Weidemüller
- Server: arXiv:2612.16534v2 [cond-mat.quant-gas], submitted 10 Dec 2026, v2 14 Dec 2026 (PDF dated 15 December 2026). 21 pages: letter, end matter, supplemental material. Publicly available.
- Notices: none on the arXiv abstract page (opened in this run). No journal reference or ancillary files listed there.

## 2. Abstract (verbatim)

"We demonstrate the Tasaki–Crooks fluctuation theorem for heavy Fermi polarons formed by cesium impurities in a degenerate lithium Fermi gas. This theorem connects the work distributions of forward and time-reversed processes through the free-energy difference between their initial equilibrium states. Injection and ejection spectroscopy of the Fermi polaron are identified with the forward and backward processes, respectively. The measured work distributions satisfy the theorem across a broad range of interactions. Using the theorem, we extract the polaron free energy and find agreement with static-impurity theory. Our results establish the Tasaki–Crooks theorem as a means to access the equation of state of a many-body system."

The listing abstract is the same.

## 3. Figures, tables, equations

- Fig. 1, p.2: protocol sketch; injection (1) and ejection (2) spectral maps; (3) ejection spectra at 1/kFa = 0.48(5) for hold times 0, 1, 3, 5 ms.
- Eq. (1), p.1: PF(W)/PB(−W) = exp[β(W−ΔF)].
- Fig. 2a, p.3: unitarity (1/kFa = −0.01(4) injection, −0.03(4) ejection). Points are single shots; blue line = smoothed injection × exp[−β(W−ΔFfit)], orange = smoothed ejection × exp[+β(W−ΔF̃fit)]. Vector points extracted in this run: 211 injection, 120 ejection. Lines span W/EF = −0.68 to 0.56 (blue), −0.95 to −0.15 (orange).
- Fig. 2b, p.3: nine pairs of ΔFfit, ΔF̃fit (vector coordinates read; reading uncertainty below 0.005 EF): 1/kFa −1.03: −0.168(39), −0.027(28); −0.74: −0.111(52), −0.016(52); −0.53: −0.231(43), −0.046(26); −0.30: −0.309(51), −0.176(43); −0.02: −0.392(23), −0.302(28); +0.19: −0.61(5), −0.45(20); +0.31: −0.77(5), −0.64(14); +0.51: −1.10(4), −1.02(10); +0.73: −1.15(36), −1.04(34). Theory (T = 0.2 TF) at the same points: −0.176, −0.221, −0.266, −0.339, −0.472, −0.621, −0.732, −0.955, −1.277.
- Eq. (2), p.4: ΔF = −TΔS − μΔN − ħ²C/(16π mr a).
- Fig. 3a, p.4: 13 contact values C/(2 NCs kF), e.g. 5.29(33) at 1/kFa = 0.54 (theory 8.3), 12.6(1.3) at 0.69 (theory 9.9), 9.6(0.9) at 0.96 (theory 12.9, T = 0 dimer line 13.5); inset: plateau ≈ 0.3.
- Fig. 3b: theory decomposition. Fig. 3c: nine ΔN values: 0.19(7), 0.24(7), 0.19(6), 0.29(5), 0.37(2), 0.52(11), 0.58(8), 0.88(6), 0.37(27) against theory 0.24, 0.29, 0.33, 0.40, 0.49, 0.56, 0.60, 0.66, 0.71.
- Eqs. S1–S4 (SM p.2–3): desaturation f(α) = α/(1−(α/C0)^C1)^(1/C1), C0 = 0.615(3), C1 = 2.46(4); P EF = f(α) 4EF/(2πξħΩ²τ), ξ ≈ 0.3.
- Fig. S1: saturation collapse. Fig. S2 (SM p.5): all nine interaction strengths with transformed lines. Fig. S3: simulated systematics. Fig. S4: ΔF(W) from Eq. S9 on simulated spectra. Fig. S5: contact from ∂ΔF/∂(1/a). Fig. S6: theory vs temperature.
- SM p.7: experimental mean ΔF̃fit−ΔFfit = 0.13 EF, simulated 0.05 EF.

## 4. Methods

- Sample (all statements): p.2 "around 1.8 × 10^5" Li; Appendix A 1.72(15)×10^5 (injection), 1.77(15)×10^5 (ejection); fewer than 1×10^3 Cs; T = 0.19(3) TF; TF = 1.5(2) µK; impurity density about eight times smaller than Li.
- Interaction: Li–Cs Feshbach resonance near 888.6 G; R* = 65.2 a0; 1/kF = 3000(200) a0; Cs↓ scattering length ≈ −41 a0.
- Spectroscopy: Raman, Blackman pulses 372 µs (injection), 230 µs (ejection); FWHM 4.42 and 7.15 kHz; Ω = 2π×3.2 kHz (injection), 2π×4.2 to 12.8 kHz (ejection). Sympathetic cooling >500 ms at 170 a0; ejection waiting time 3 to 15 ms.
- Analysis: Gaussian filter (σ = resolution/1.7); desaturation applied for α ≤ 0.58; one-parameter least-squares fit ΔF in a threshold-defined window; bootstrap over shot noise, temperature and ten thresholds; typically five shots per frequency.
- Contact: fit of the (−W)^−3/2 tail. ΔN = −(ΔF + ħ²C/(16π mr a))/μ, μ = 0.97(1) EF.
- Left unstated in this paper: number of shots per spectrum at each interaction; the tail-fit range; how often injection and ejection runs were interleaved; goodness of fit of the Crooks transformation.

## 5. Supplementary material

Supplied (in the PDF). Referenced companion papers [17] (arXiv:2612.11477) and [74] (arXiv:2608.27322) are public and were opened.

## 6. Data and code availability

No statement found.

## 7. Headline claims

A-01 TCFT demonstrated for heavy Fermi polarons (abstract 1; tier 2). B-04 measured distributions satisfy the theorem across a broad range (abstract 4; tier 2). C-01 free energy extracted and agrees with static-impurity theory (abstract 5; tier 2). E-04 TCFT established as means to access the equation of state (abstract 6; tier 2). Plus B-01 (identification of injection/ejection with forward/backward, abstract 3; tier 1).

## 8. Open questions

- Q-1: Do the transformed spectra agree with the measured ones within the drawn uncertainties (Fig. 2a, S2)?
- Q-2: What exponent do the data prefer if β is not fixed?
- Q-3: Why do ΔFfit and ΔF̃fit differ by 0.13 EF when simulation gives 0.05 EF?
- Q-4: Are the errors on ΔN consistent with the difference between the two ΔF values it averages?
- Q-5: Is the contact at 1/kFa > 0.5 consistent with theory and the dimer limit?
- Q-6: Is Eq. (2) valid for any bath with short-range interactions, as the SM says?
- Q-7: Is the normalization ∫P dW = 1 satisfied by the measured spectra? (Not testable from the plotted window because of the tails.)
