# Phase 0: Extraction

## 1. Bibliographic header
- Title: Cyclotron-Resonant Control of Phonon Magnetism and Damping in PbTe
- Authors (as printed): Esteban Marulanda, Sofia V. Lopes, Laura O. Dias, Nicolas M. Kawahala, Fuyang Tay, Hongjing Xu, Paulo H. O. Rappl, Eduardo Abramof, Andrey Baydin, Junichiro Kono, Felix G. G. Hernandez
- arXiv:2612.19807v1 [cond-mat.mtrl-sci], submitted 12 Dec 2026; public; 23 pages, Supplemental Material appended. Licence: arXiv non-exclusive distribution.
- Notices on the arXiv abstract page (read 2026-12-26): none found. No ancillary files.

## 2. Abstract (verbatim; the listing's abstract is the same)
"Circularly polarized (axial) phonons can carry magnetic moments far larger than the ionic estimate, but how itinerant carriers modify these moments and the phonon damping remains open. We tune the hole cyclotron resonance of an epitaxial PbTe film through its soft transverse-optical phonon and resolve both circular phonons by terahertz magnetospectroscopy at 1.6 K up to 7 T. At the crossing field of 1.23 T, the phonon that rotates with the holes changes in frequency, linewidth, oscillator strength, and lineshape asymmetry, whereas the counter-rotating phonon shows a weak replica, with about the relative weight set by the elliptical hole orbits of the tilted L valleys. The splitting of the two dressed phonons, expressed as an effective g factor, peaks at 0.25 ± 0.03, six times the value reported at high field. With the measured carrier conductivity of each channel, one coupling constant describes the broadening of the co-rotating phonon below the crossing and the narrowing of the counter-rotating one, and attributes (59 ± 8)% of the zero-field linewidth to the carriers; because the cyclotron resonance is as broad as the phonon frequency, this coupling appears in the damping rather than in the splitting of the two circular phonons. The frequency shifts and lineshape changes require contributions beyond this coupling."

## 3. Figures, tables, equations
- Fig. 1 (p.1): schematic of TO ionic motion and hole orbit.
- Fig. 2 (p.3): (a) geometry; (b) σ1± spectra 0.1–7 T, offset (about 0.3×10^3 Ω^-1 cm^-1 per 0.1 T, from the vector paths); (c) fitted νc± to 3 T with regimes.
- Fig. 3 (p.3): fitted Ωp, Γp, q^-1, νp to 3 T. σ+: Ωp 23→29.7 THz (0.9–1.0 T); Γp 0.062→0.083 (1.1 T)→0.072 (1.4 T)→0.088 (≈2 T); q^-1 −0.1→+0.05→−0.25 (1.2 T); νp minimum 0.459 (1.3 T), recovery to 0.465 (1.5 T). σ−: Γp 0.057→0.038 THz (read ±0.002).
- Fig. 4 (p.4): g*eff to 7 T; 0.25±0.03 at 1.2 T; regime I points 0.10–0.19 with errors ≥0.05.
- Eq. (1) (p.4): νp± − iΓp±/2 = ν0 − iΓ0/2 − iΛσD±(νp±).
- Fig. S1 (p.11): Gaussian windows σ = 3.35–3.85 ps, centred on the reference maximum; spread of σ1 among 60 windows, up to about ±0.2×10^3.
- Fig. S2 (p.12): σ1± with fits, 0.1–2.3 T; data points spaced about 0.059 THz.
- Table S2 (p.13): mc 0.0645 me; γ 0.345–0.445 THz; µ 1.0–1.3×10^4 cm²/Vs.
- Eqs. S9–S13 (p.14): valley orbits; b/a 0.424, f+ 0.859, f− 0.141.
- Table S3 (p.18): fits by regime; Λ = 0.0088±0.0009; regime III ΔΓ excess 0.0459±0.0007 THz; gL, c0, c1, resonant term (|G|² etc., χ²/dof 1.19).
- Figs. S3–S6, Table S4 (pp.17–22): carrier conductivity at the phonon; ∆ν and ∆Γ fits; λ values; anticrossing model.

## 4. Methods
- One sample: 520 nm PbTe on 1 mm BaF2(111), MBE (p.10). "The low-temperature hole density is 10^17 cm−3, consistent with the thickness-independent density reported for films from 300 nm [55] up to 1.6 µm [32]." Hole mobility about 10^4 cm²/Vs from CR width. All figures use this film.
- THz-TDS (TeraFlash Pro), 1.6 K, Faraday, B‖[111], 0.1–7 T (fields to 7 T in 0.1 T steps, both polarities), analyzer ±45°; even Ex and odd Ey in B (p.11).
- Reference: bare BaF2 substrate at B = 0. Gaussian window then FFT; thin-film formula, d = 520 nm, ns = 2.6. Mean over 60 windows. Fits use the real part only (p.11).
- Fit: per channel and field, one magneto-Drude term plus a Fano term (7 parameters), independent fits.
- Regime fits of parameters versus field (Table S3).
- Unstated: frequency step and record length; fit frequency range (plots show 0.2–2 or 2.8 THz); noise level; weighting; number of scans or repeated cool-downs; thickness uncertainty; how the zero-field (B = 0) sample spectrum looks; polarization-analyser calibration (the channel-leakage level).

## 5. Supplementary material
Appended (Secs. S1–S9). No missing items.

## 6. Data and code
"available from the authors upon reasonable request"; no code statement.

## 7. Headline claims
| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Co-rotating phonon changes in all four lineshape parameters at the 1.23 T crossing | abstract, conclusions | 2 |
| H2 | Counter-rotating phonon shows a weak replica with the elliptical-orbit weight | abstract | 2 |
| H3 | Splitting g* peaks at 0.25±0.03, six times the high-field value | abstract | 3 |
| H4 | One coupling constant describes the width changes | abstract, conclusions | 2 |
| H5 | 59±8% of the zero-field linewidth is due to carriers | abstract | 2 |
| H6 | The coupling appears in damping, not splitting, because the CR is broad | abstract, conclusions | 2 |
| H7 | Shifts and lineshape changes need more than this coupling | abstract | 1 |

## 8. Open questions
- Q-1: Do fitted widths, asymmetries and centres depend on the time window beyond the 3.35–3.85 ps range tested? (p.11)
- Q-2: Is the stated hole density, 10^17 cm^-3, compatible with σ1 of about 2×10^3 Ω^-1 cm^-1 near 0.47 THz? (p.10, p.4)
- Q-3: Why does σ− show a distinct CR at high field if the elliptical weight is 0.14? (Fig. 2b)
- Q-4: Why does the σ− Γp and Ωp show no replica? (p.20)
- Q-5: Linear CR law crosses the phonon at 1.07 T, fitted νc+ at 1.23 T: which is the crossing? (p.13)
- Q-6: Line maxima are split 0.0022 THz at 1.2 T and more at 0.4–0.7 T: how robust is the peak? (p.17)
- Q-7: Where is the longitudinal-valley CR in regimes II and III? (p.14)
- Q-8: Imaginary part measured but not fitted; does it agree? (p.11)
- Q-9: c0 is called the field-linear part in the main text and unassignable in S8. (p.4, p.23)
- No text addressed to a reviewer or AI system was found.
