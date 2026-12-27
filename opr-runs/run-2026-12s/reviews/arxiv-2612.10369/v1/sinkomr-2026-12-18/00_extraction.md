# Phase 0: Extraction map

Paper text read in full once (main text, Methods, Supplementary Information in the same 54-page PDF), figures viewed as page images at 300 dpi; values read off plots come from enlarged crops of the panel. Page numbers are PDF pages of `arXiv:2612.10369v1` (main text pp. 1–19, figures pp. 24–27, Supplementary Notes pp. 29–43, Supplementary Figures pp. 48–54).

## 1. Bibliographic header

- **Title:** Ultrafast X-ray tracking of terahertz-driven phonon-polaritons
- **Authors as printed:** N. Kida, T. Togashi, Y. Ikemoto (JASRI; RIKEN SPring-8 Center)
- **Venue:** arXiv preprint, cond-mat.mtrl-sci; "54 pages including Supplementary Information"
- **Identifier:** arXiv:2612.10369, version v1 (submitted 7 Dec 2026). Reviewed version: v1 as downloaded on 2026-12-18.
- **Publicly available:** yes (arXiv).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2612.10369v1) shows no comment other than the page count, no journal reference, no withdrawal, correction or retraction notice, and lists no ancillary files.
- **Abstract on the listing vs. in the paper:** identical text (both contain the misspelling "teraherz-driven").

## 2. Abstract (verbatim)

"Resonant driving of collective modes with strong terahertz electric fields offers a route to ultrafast control of material properties. Yet how the underlying microscopic lattice dynamics govern macroscopic functional responses remains poorly understood. Here we resolve terahertz-driven structural dynamics in the prototypical ferroelectric LiNbO3 by subcycle X-ray diffraction using 10-fs hard X-ray free-electron laser pulses. We observe a transient lattice deformation along the polar axis, yielding an effective converse piezoelectric coefficient of approximately 1 pm/V, together with a coherent phonon-polariton oscillation at 1.7 THz with a decay time of 1.6 ps. Complementary near-infrared and ultraviolet transmission measurements reveal effective electro-optic coefficients exceeding their static counterparts by more than an order of magnitude, suggesting a substantial contribution from the teraherz-driven phonon-polariton. By combining X-ray diffraction and ultrafast second-harmonic generation measurements, we further quantify the effective electrostriction coefficient, revealing a marked departure from static polarization-lattice coupling. Our findings establish a quantitative connection between microscopic collective lattice dynamics and macroscopic functional responses in ferroelectrics, highlighting the role of phonon-polaritons in ultrafast material control."

## 3. Figures, tables and equations

**Fig. 1 (p. 24).** Setup. (a) LiNbO3 structure with P_S along c. (b) z-cut crystal on a diffractometer; p-polarized THz and the XFEL "collinearly focused"; rotation angle φ; scattering angle 2φ drawn. (c) Detector images (MPCCD). (d) THz spot 1.9 mm, XFEL spot 39 µm. In this geometry the THz is incident at 58.6° from the surface normal (c axis), stated in Supp. Note 5 (p. 35).

**Fig. 2 (p. 25).** (0012) rocking curves and reciprocal-space maps.
- 2a: zero-field rocking curve, pseudo-Voigt fit, φ0 = 31.3724°, linewidth parameter 0.007°, η = 0.5 (text p. 4). Weak satellite structure and one isolated spike near φ ≈ 31.378°.
- 2b: curves at ±0.14 MV/cm (the delay at which these fields were taken is not stated; the caption says "fixed delay time"). Inset: peak position vs E_THz with three points (−0.14, 0, +0.14 MV/cm). Read from the enlarged inset: peak positions ≈ 31.3719, 31.3724, 31.3729° (each ± 0.0001°), so the shift is ≈ ±5 × 10⁻⁴° (± 0.5 × 10⁻⁴°), consistent with the text value Δφ0 = 5 × 10⁻⁴ (p. 4; degrees are implied, not stated).
- 2c: I_Odd = I(+E) − I(−E): extrema ≈ −0.3 (at φ ≈ 31.370°) and +0.3 (φ ≈ 31.375°) of the normalized peak height (± 0.05); green line = −2Δφ0 dI/dφ.
- 2d–f: I_Odd maps. Read from the enlarged panels (axes in Å⁻¹): in 2d the positive and negative lobes are centred at Qz ≈ 5.2770 and 5.2760, i.e. separated by ≈ 1.0 × 10⁻³ (± 0.2 × 10⁻³), and the peak contours span Qz ≈ 5.2756–5.2775 (≈ 2 × 10⁻³ wide); the text and Supp. Note 1 give the "corresponding displacement" as "on the order of 10⁻⁴". In 2e the lobes are separated along Qy by ≈ 3.5 × 10⁻⁴ (± 0.5 × 10⁻⁴), matching the 3 × 10⁻⁴ quoted in Supp. Note 1, with the contours ≈ 8 × 10⁻⁴ wide along Qy.

**Fig. 3 (p. 26).** (a) ΔI/I0 vs delay (−0.5 to 8 ps) at φ = 31.373°, with E_THz(t) (peak 0.42 MV/cm), −|E_THz|², the residual (purple circles) with damped-sinusoid fit, and the Eq. (1) fit (red). Read from the plot: the red data swing between about +0.25 and −0.35 of I0 within the first 1 ps (± 0.03); the measured E_THz(t) (green) itself shows multi-cycle ringing at a period ≈ 0.6 ps that continues to the end of the 8 ps window with a slowly decaying envelope. (b) FFT of the residual and of the fit: peak at 1.7 THz (± 0.1 THz; a window of 8 ps gives a frequency spacing of 0.125 THz). (c) FFT of E_THz(t): maximum at 1.7 THz, spanning ≈ 1–2.6 THz at half height (± 0.1 THz). (d) "Phonon-polariton dispersion" (yellow circles) and ε2 (pink) up to 6 THz.

**Fig. 4 (p. 27).** (a–c) 800-nm transmission: ΔT/T0 reaches ≈ −0.028 (peak read; text "−3%") with E_THz(t) peak on the axis ±0.5 MV/cm; panel c is linear up to |E| ≈ 0.42 MV/cm with |ΔT/T0| ≈ 0.034 at the largest point (± 0.002). (d–f) 400-nm: ΔT/T0 ≈ −0.035; panel f has 6 points with scatter of order ± 0.007 about the line. (g–i) SHG: ΔI_SH/I0 ≈ −0.03 at E ≈ −0.3 MV/cm; panel i is a linear fit to ≈ 15 points. The 400-nm ΔT/T0 trace (4e) and the SH trace (4h) have visibly the same shape and the same sign and size at the same field.

**Eq. (1) (p. 7).** ΔI/I0(t) = a E(t) + b E²(t) + A exp(−(t − t_phase)/τ) sin[ω(t − t_phase) + ϑ] H(t − t_on). Free parameters: a, b, A, ω, t_on, t_phase, ϑ, τ (8). E(t) is the free-space waveform measured by EO sampling in GaP "at the sample position".

**Other equations in the main text.** Pseudo-Voigt fit (p. 4); Δc/c = −cot φ Δφ0 (p. 4); Δc/c = d33 E_THz (p. 4); r33(Ω, λ) = −(2/(n(λ)² E_THz(Ω))) Δn(λ)/n0(λ) (p. 11); Δn = (∂n/∂Q_PP) Q_PP with Q_PP(ω) ∝ E_THz(ω)/(ω_pp² − ω² − iγω) and the resonant enhancement r33 ∝ 1/(ω_pp² − Ω² − iγΩ) (pp. 11–12); I_SH ∝ |P_NL|², ΔP_NL/P0 = ½ ΔI_SH/I0 (p. 12); S3 = Q33 P3², ΔS3 ≈ 2 Q33 P_S ΔP3, Q33 = (Δc/c)/(2 P_S ΔP3) (p. 12).

**Values quoted in the text that headline claims rest on.**
- Δφ0 = 5 × 10⁻⁴ (p. 4); lattice strain "~10⁻⁵"; d33 "approximately 1 pm/V" at E_THz = +0.14 MV/cm. Recomputed here: −cot(31.3724°)·(5 × 10⁻⁴° in rad) = −1.43 × 10⁻⁵; divided by 1.4 × 10⁷ V/m = 1.02 pm/V. The tilt "approximately 0.0016°" (p. 6; Supp. Note 1).
- Oscillation: 1.7 THz, τ = 1.6 ps, "approximately 0.6 mÅ at 0.42 MV/cm" (p. 9).
- ΔT/T0 = −3% at 800 nm and −3.5% at 400 nm; Δn/n0 = −4.05% and −4.34%; r33 ≈ 374 pm/V (800 nm) and 483 pm/V (400 nm) (p. 11). The Supp. Note 6 gives the fields: −0.4 MV/cm (800 nm) and −0.3 MV/cm (400 nm).
- ΔI_SH/I0 ≈ −3% at −0.3 MV/cm, ΔP_NL/P0 ≈ −1.5%; Q33 = 2.03 × 10⁻³ m⁴/C² versus static ≈ 1.65 × 10⁻² m⁴/C² (pp. 12–13; Supp. Note 10).

**Supplementary Figures (pp. 48–54).**
- S1: field-even response I_Even vs φ (scatter about ± 0.2, one point at ≈ −0.45), calculated curves; I_Even maps.
- S2: ΔI/I0 for positive and negative THz polarity, 0 to 2 ps, with fit curves.
- S3: reflectivity, ε1, ε2 (c axis), 0–15 THz. The red measured curves start at ≈ 5.0 THz (± 0.3 THz); below that only the green fit curve is drawn.
- S4: polarity reversal of ΔT/T0 at 800 nm. S5: refractive index and r33 vs wavelength: the static r33 curve ≈ 30–35 pm/V across 400–800 nm (± 5 pm/V read), the paper's two points at ≈ 480 and ≈ 370 pm/V. S6: SH power dependence. S7: ΔI_SH/I0(0 ps) vs THz polarization angle: +0.016 at 0°, 0 at 90°, −0.016 at 180° (± 0.003), following cos θ.
- **Table S1:** seven oscillators, (ω, Δε, γ) in THz: (1.3, 1.13, 1.0), (2.4, 1.42, 1.0), (3.4, 0.79, 1.0), (4.1, 0.25, 1.0), (5.63, 4.00, 2.0), (6.92, 6.00, 2.5), (7.4, 8.00, 2.0); ε∞ = 7. Eq. (S4) gives k from ε1, ε2.

## 4. Methods

Samples (p. 13): "commercially available optically polished LiNbO3 crystals"; one x-cut 10 × 10 × 0.5 mm³ crystal for the linear optical, SHG and two-colour transmission measurements; one z-cut 10 × 10 × 0.5 mm³ crystal for X-ray diffraction. Room temperature. No composition (congruent or stoichiometric), supplier or domain state is given in the Methods (Supp. Fig. S5 and Note 8 compare with congruent LiNbO3).

Samples named in each list: abstract: "prototypical ferroelectric LiNbO3"; methods: two crystals (x-cut, z-cut); results: z-cut for Figs. 2–3, x-cut for Fig. 4 and S4–S7 (stated in Supp. Notes 6, 9); conclusion: LiNbO3. Consistent; but different crystals and geometries carry the XRD data and the optical/SHG data.

Instruments and settings (pp. 13–16):
- THz generation by optical rectification in DSTMS pumped by 1550-nm OPA pulses; Ti:sapphire at 60 Hz, XFEL at SACLA 30 Hz; THz focused by three off-axis parabolic mirrors; beam profile with a microbolometer camera; waveform by EO sampling in 170-µm GaP(110); spectrum peak at ≈ 1.7 THz extending to ≈ 4 THz.
- X-ray: BL3 of SACLA, 10 keV, 10 fs, 30 Hz, 39-µm spot on a four-axis Huber diffractometer, MPCCD detector (pixel 50 µm, sample–detector distance 0.82 m); shot-by-shot; arrival-time monitor, timing uncertainty "approximately 20 fs".
- Linear optics: FTIR at SPring-8 BL43IR, E ∥ c, Si bolometer.
- SHG: 800 nm probe (30 fs, 60 Hz) ∥ c, THz ∥ c unless stated, Si detector in transmission with a band-pass filter. Transmission: 800 nm and 400 nm (BBO SHG) ∥ c, THz ∥ c.
- Reciprocal-space mapping from rocking scans with the detector geometry (Methods, p. 16).

Procedures, statistics and processing, as stated: rocking curves fitted with a pseudo-Voigt function; field-odd and field-even differences I(+E) ∓ I(−E); delay scans at fixed φ = 31.373° normalized to the pre-arrival intensity; waveform decomposition by Eq. (1); Kramers–Kronig analysis of reflectivity; Lorentz-oscillator fits (S2, S3).

Sample sizes: not stated anywhere (number of shots per delay or per rocking angle, number of scans, number of crystals, number of repeats).

**Left unstated that a reader would need:**
1. The delay(s) at which the rocking curves of Fig. 2 and the maps were taken, and how the "positive" and "negative" fields were produced (opposite polarity of the source, or different delays of one waveform).
2. Any uncertainty on Δφ0, d33, Q33, r33, ω, τ, or on any plotted point; the number of shots or scans per point.
3. The angle of incidence of the THz in the x-cut experiments and the refractive index and absorption of LiNbO3 at 1.7 THz used to relate the free-space field to the field inside the crystal; whether E_THz in d33, r33 and Q33 is the free-space or the internal field.
4. How the field-odd/even separation was done when the waveform is multi-cycle.
5. Crystal composition (congruent or stoichiometric), domain state, supplier.
6. The photon-energy calibration and Bragg-angle consistency: with λ = 1.23984 Å and φ0 = 31.3724° the paper's own numbers give Q = 5.2765 Å⁻¹, i.e. c = 14.29 Å, whereas a (0012) reflection of LiNbO3 with c ≈ 13.87 Å would sit near 32.4° at 10 keV (see Q-8).
7. Raw data, analysis code (see 6 below).
8. How the amplitude "≈ 0.6 mÅ" was converted from ΔI/I0.

## 5. Supplementary material

Supplied (inside the 54-page PDF): Supplementary Notes 1–10, Figures S1–S7, Table S1, references [S1]–[S34]. The arXiv page lists no ancillary files, and there is no published version yet. Nothing the main text refers to is missing, apart from underlying data.

## 6. Data and code availability

None stated: there is no data-availability or code-availability statement; the paper says supplementary information "contains supplementary material available at" with the address left blank (p. 18).

## 7. Headline claims

1. A transient lattice deformation along the polar axis is observed under THz drive (Abstract; Fig. 2). Tier 2.
2. The effective converse piezoelectric coefficient is approximately 1 pm/V (Abstract; p. 4–6). Tier 2.
3. A coherent oscillation at 1.7 THz with decay time 1.6 ps is present in the diffraction signal (Abstract; Fig. 3a,b). Tier 2.
4. That oscillation is a coherently driven A1 phonon-polariton (Abstract; p. 9). Tier 3.
5. Effective electro-optic coefficients exceed static values by more than an order of magnitude (Abstract; p. 11; Fig. 4). Tier 3.
6. The enhancement suggests a substantial contribution from the THz-driven phonon-polariton (Abstract; pp. 11–12). Tier 3.
7. The effective electrostriction coefficient is ≈ 8 times smaller than the static value, "a marked departure from static polarization-lattice coupling" (Abstract; p. 12). Tier 3.
8. The work establishes a quantitative connection between microscopic lattice dynamics and macroscopic functional responses (Abstract; p. 12). Tier 3.

## 8. Open questions

- Q-1 (p. 4, Fig. 2 caption): At what delay were the rocking curves taken, and how were +0.14 and −0.14 MV/cm obtained for I(+E) and I(−E)?
- Q-2 (p. 4–6): Is the "linear" field dependence of the peak shift (inset of Fig. 2b) tested with more than three points (0, ±0.14 MV/cm)?
- Q-3 (pp. 4–5): No uncertainty is given on Δφ0, Δc/c, d33, Q33, ω, τ, r33. What are they?
- Q-4 (p. 4, Fig. 1b): E_THz is the free-space waveform at the sample position. For p-polarized THz at 58.6° on a z-cut crystal, what is the field along c inside the crystal, and is d33 referenced to it?
- Q-5 (pp. 4, 6, Fig. 2e, Supp. Note 1): The rocking-curve shift mixes lattice strain and tilt about the rotation axis. How much of Δφ0 is strain? Why is the transverse "displacement" (3 × 10⁻⁴ Å⁻¹) taken from lobe separation in I_Odd while the longitudinal one (≈ 10⁻⁴ Å⁻¹) is not, given that the lobes in Fig. 2d are ≈ 10⁻³ Å⁻¹ apart?
- Q-6 (p. 7, Fig. 3a): The measured E_THz(t) rings at ≈ 0.6 ps period through 8 ps. Can a residual at the driving frequency result from an imperfect prompt-response model (free-space instead of internal field, frequency-dependent transfer function)?
- Q-7 (p. 9, Fig. 3d, Supp. Fig. S3): The dispersion is said to be determined from the measured reflectivity, but the measured spectrum starts near 5 THz, and the oscillators at 1.3–4.1 THz in Table S1 are polariton frequencies taken from ISRS studies. Are they lattice resonances?
- Q-8 (p. 4, Methods p. 16): φ0 = 31.3724° and λ = 1.23984 Å give c = 14.29 Å; what is the actual photon energy or c-axis constant?
- Q-9 (p. 11): Which field is used for r33 = 374 pm/V? With ΔT/T0 = −3% at −0.4 MV/cm the stated formula gives 428 pm/V; with −3.5% at −0.3 MV/cm it gives 537 pm/V for 400 nm.
- Q-10 (p. 11, Fig. 4): For a 0.5-mm crystal with THz refractive index ≈ 5 and probe group index ≈ 2.3, how does the response follow E_THz(t) without velocity-mismatch averaging? Was THz absorption in the crystal accounted for?
- Q-11 (p. 12, Fig. 4e vs 4h): The SH signal changes by −3.0% at −0.3 MV/cm, and the 400-nm transmission by −3.5% at the same field. Is ΔI_SH/I0 separable from linear-optical changes at 800 and 400 nm?
- Q-12 (p. 12): Combining Δc/c from a z-cut crystal with ΔP from an x-cut crystal at the same nominal free-space field: are the internal fields the same?
- Q-13 (p. 4): Are the d33 values 6 and 16 pm/V of [37], [38] the right static reference (they differ by a factor 2.7), and clamped or free?
- Q-14 (p. 9): The sentence "oscillations at 1.3 THz, 2.4 THz, 3.4 THz, and 4.1 THz in LiNbO3 detected by 800-nm probe [39]" cites a 1967 reflectivity study. Is the number correct?
- Q-15 (p. 9): "purple line in Fig. 2a" appears to mean Fig. 3a.
- Q-16 (p. 18): The supplementary-material address is blank, and there is no data or code statement.
- Q-17: no control measurement is reported (no THz-pumped reference crystal or empty-beam signal for the optical/SHG channels, no sample-orientation control for the oscillation).

No text addressed to a reviewer or to an AI system was found in the paper.
