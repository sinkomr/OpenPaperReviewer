# Phase 0: Extraction

## 1. Bibliographic header

- Title: Terahertz-driven Coherent Magnon Dynamics in a Spin-orbit Coupled Antiferromagnet Sr2IrO4
- Authors as printed: Kwangrae Kim, Yuichi Saito, Rishi Bhandia, Jihoon Seol, B. J. Kim, Kota Katsumi
- Server and identifier: arXiv:2612.23326v1 [cond-mat.str-el], submitted 14 December 2026. 6 PDF pages, 3 figures. Publicly available.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2612.23326v1) shows no withdrawal or correction and no ancillary files.

## 2. Abstract (verbatim, from the arXiv listing; same as the PDF)

Ultrafast manipulation of magnetic order is a central goal in nonequilibrium quantum materials research. Here, we investigate the spin dynamics of the spin-orbit-coupled antiferromagnetic Mott insulator Sr2IrO4 driven by an intense single-cycle terahertz (THz) pulse. Below the Néel temperature, we identify a coherent magnon oscillation after the THz excitation. The magnon amplitude scales quadratically with the THz electric-field strength, indicating excitation through the impulsive stimulated Raman process which is enhanced by the large spin-orbit coupling in Sr2IrO4. Remarkably, the THz-driven magnon amplitude is substantially larger than those previously reported using near-infrared or mid-infrared excitations. This enhancement highlights the advantage of THz driving, which couples efficiently to the spin system while minimizing excess photocarrier generation that can disrupt magnon coherence. Our results establish intense THz pulses as an efficient route to coherently excite collective spin dynamics in Sr2IrO4, highlighting the key role of spin-orbit coupling in this process.

## 3. Figures and equations

Values below marked "vector" were computed from the drawing coordinates in the PDF (pdftocairo -svg), calibrated on the axis ticks; uncertainty about ±1 line width.

- Fig. 1 (p. 2): (a) setup, (b) IrO2 plane and polarization angles, (c) THz E(t), (d) Kerr rotation Δθ(t) at 6 K, (e) FFT of Δθ and of the THz waveform, (f) maximum Δθ vs pump angle.
  - 1c (vector): peak +1.17 / -1.06 MV/cm, trace 0 to 1.10 ps.
  - 1d (vector): maximum 1.04 mrad at 1.03 ps; minimum -0.32 mrad at 2.08 ps; second peak ≈0.46 mrad at 2.9 ps; mean for t ≥ 6 ps 0.093 mrad (s.d. 0.039); mean before the pulse 0.031 mrad (s.d. 0.034).
  - 1e: Δθ peak at 0.52 THz (text); pump spectrum spans about 1 to 5 THz.
- Fig. 2 (p. 3): (a) Δθ(t) at 10, 90, 170, 230 K, (b) FFTs, (c) temperature map, (d) time-integrated amplitude vs T, (e) FFT-peak frequency vs T with power-law curve.
  - 2e (vector): 0.536 THz at 10 K, 0.439 at 110 K, 0.243 at 210 K; the drawn curve reaches zero at 224 to 225 K.
- Fig. 3 (p. 3): (a) FFT spectra at 6 K for 0.22 to 1.3 MV/cm with Lorentzian fits, (b) amplitude vs E with E² curve, (c) linewidth, (d) frequency.
  - 3b (vector), (E in MV/cm, amplitude): (0.16, 0.056), (0.22, 0.128), (0.31, 0.217), (0.44, 0.512), (0.63, 0.684), (0.88, 0.794), (1.25, 0.804).
  - 3a (vector), peak height above its baseline: 0.068, 0.219, 1.303, 1.763, 1.793, 1.461 for 0.22, 0.31, 0.44, 0.63, 0.88, 1.3 MV/cm. Height at zero frequency: 0.13, 0.07, 0.07, 0.46, 2.36, 1.50.
  - 3c (vector), γ in THz: 0.090, 0.085, 0.079, 0.102, 0.120, 0.147 (0.22 to 1.25).
  - 3d (vector), ω0 in THz: 0.592, 0.559, 0.509, 0.487, 0.477, 0.461.
- Eq. (1) (p. 3): I(ω) = Aγ²/((ω−ω0)² + γ²).

## 4. Methods

- Sample: one Sr2IrO4 "single crystal with a thickness of 10 µm ... grown on a SrTiO3 substrate by aerosol-assisted chemical vapor deposition" (p. 2). TN = 230 K "by static MOKE measurements [17]". No other list of samples appears.
- Pump: THz from DSTMS pumped at 1500 nm; waveform by electro-optic sampling in 50 µm GaP. Probe: 800 nm, 50 fs, reflected, half-wave plate and Wollaston, balanced detector; Δθ ≈ ΔI/2(Ix+Iy). Pump 0°, probe 45° to the a axis; both at normal incidence.
- Fluence: "176 µJ/cm2 for 1 MV/cm" (p. 3), method not given.
- Left unstated: spot sizes, repetition rate, field calibration and how the field was varied, number of scans or samples, FFT window and zero padding, any subtraction before the FFT or fit, fit range, uncertainties, probe-polarization dependence, sign of Δθ in Fig. 1f.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Coherent magnon oscillation after THz excitation below TN (abstract). Tier 2.
2. Amplitude scales quadratically with E (abstract, results). Tier 2.
3. Excitation is by impulsive stimulated Raman scattering (abstract, conclusion). Tier 2.
4. The process is enhanced by the large spin-orbit coupling (abstract, conclusion). Tier 3.
5. Amplitude substantially larger than with near- or mid-infrared pumping (abstract, conclusion). Tier 2.
6. THz driving minimizes excess photocarrier generation (abstract, conclusion). Tier 2.
7. Intense THz pulses are an efficient route (abstract, conclusion). Tier 2.

## 8. Open questions

- Q-1 (p. 3): Does Fig. 3b follow from Fig. 3a by the stated definition of amplitude?
- Q-2 (p. 3): Up to what field does the E² law actually hold?
- Q-3 (p. 3): Does 176 µJ/cm² at 1 MV/cm follow from the waveform in Fig. 1c?
- Q-4 (p. 3): Is there really no long-lived component beyond 6 ps?
- Q-5 (p. 4): Why is a = 5.5 Å used in the tunneling threshold, and is E the field inside the film?
- Q-6 (p. 3): What relation between magnon frequency and order parameter gives the exponent 2β?
- Q-7 (p. 2, 4): Is the THz pump resonant with infrared-active phonons?
- Q-8 (p. 4): Refs. [23] and [40] are the same paper.
- Q-9 (p. 4): "central frequency ... around 3 THz (Fig. 1(d))" seems to mean Fig. 1(e).
