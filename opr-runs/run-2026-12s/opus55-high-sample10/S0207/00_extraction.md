# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Detecting a large magneto-optical shift in Py/NiO bilayers
- **Authors as printed:** Adrielson Dias, Maria Clara, Ozéas Rodrigues, Gabriel Henrique, José Lucas, and José Holanda
- **Venue:** arXiv preprint (cond-mat.mes-hall; cross-lists cond-mat.mtrl-sci, physics.app-ph, physics.optics)
- **Identifier:** arXiv:2609.27106
- **Version reviewed:** v1, submitted Tue, 22 Sep 2026 22:02:40 UTC (874 KB); 13 pages (PDF), Word-generated.
- **Publicly available:** yes (https://arxiv.org/abs/2609.27106v1).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2609.27106v1, fetched 2026-12-22) shows a single version, no comments field, no ancillary files, and no withdrawal, correction or retraction notice. No published version or DOI is given.
- **Text addressed to reviewers or AI systems:** none found in the paper or on the listing.

## 2. Abstract (verbatim, PDF p. 1)

"Here, magneto-optical magnetometry measurements on Py/NiO bilayers reveal a pronounced magnetic-field-induced wavelength shift, demonstrating strong magneto-optical coupling in this antiferromagnetic system. A systematic and monotonic spectral shift of up to ~ 400 nm is observed as the applied magnetic field increases, saturating at higher fields. Quantitative analysis shows that the associated magneto-optical energy variation is on the order of 10^7 eV, comparable to the magnon energy scale in NiO. Owing to the large NiO thickness, the observed effect originates from magnons intrinsic to the antiferromagnetic NiO layer rather than from spin currents injected by the Py underlayer. These results provide direct experimental evidence for magnetic-field control of antiferromagnetic magnon energies via magneto-optical interactions, establishing Py/NiO bilayers as a promising platform for optically probing and manipulating antiferromagnetic spin dynamics."

Note on the exponent: in the PDF the exponent is printed as a superscript "7" with no minus sign (checked on a 300 dpi crop of p. 1; the "−15" in h on p. 5 does carry a minus sign). pdftotext gives "107 eV". The arXiv listing abstract also reads "on the order of 107 eV". The listing abstract is otherwise identical to the PDF abstract.

## 3. Figures, tables and equations

There are no tables and no numbered equations. Inline equations are listed under the figure they belong to.

**Fig. 1 (p. 4).** (a) NiO fcc unit-cell sketch with spin directions; (b) XRD θ–2θ pattern of NiO on Py; (c) EDS spectrum rendered in perspective on a sample image; (d) "room-temperature magnetic hysteresis loop" (text p. 3 calls it MOKE) of Py and Py/NiO.
- 1b: peaks labelled NiO(111) at ≈37°, NiO(200) at ≈43°, Si at ≈56°, NiO(220) at ≈63°, NiO(311), NiO(222) at ≈75–79°, NiO(400) ≈94°. (111) is the strongest (≈33 counts/s) and (200) next (≈24 counts/s), read from the 300 dpi crop, ±1 count/s.
- 1c: inset table legible at 300 dpi: Ni ≈46.1, O ≈25.7, Si ≈24.6, C ≈3.6, Fe ≈0.1 (weight %, labelled "Peso%"). Peak labels Ni, O, Si, C, Fe visible. Axis numbers largely illegible because of the perspective rendering.
- 1d: x axis −0.10 to +0.10 kOe. Py loop switching fields ≈ −0.016 and +0.016 kOe (centred at 0 within ±0.003 kOe). Py/NiO loop switching fields ≈ +0.037 and +0.067 kOe, so H_EB ≈ +0.052 ± 0.004 kOe and coercive half-width ≈ 0.015 kOe. Both loops saturate below |H| ≈ 0.07 kOe. Field direction and MOKE geometry not stated.

**Fig. 2 (p. 5).** (a) 3-D rendering of the set-up: laser, lenses 1 and 2, analyzer/polarizer, iris, magnets, sample, photodetector, spectrometer, computer. (b) "magnon dispersion relations of antiferromagnetic NiO at T = 300 K near the Brillouin zone center": α and β branches, frequency in THz vs n = k/k_m from 0 to 0.06. The text (p. 5) says these are "illustrated schematically"; the source of the curves is not stated.
- 2b, read at 300 dpi: f_α(n = 0) ≈ 1.07 ± 0.03 THz, f_β(n = 0) ≈ 0.13 ± 0.03 THz, so Δf_αβ ≈ 0.94 ± 0.05 THz at n = 0.
- Text p. 5, inline: "ΔE αβ = hΔfαβ = ΔEmagnons = 2.6 x 10^7 eV, where h is Planck's constant, h = 4.3 x 10-15 eVs."
- Text p. 5: spin-current decay length "approximately 7 nm for NiO" (Ref. [32]); attenuation factor "exp(−200/7)".

**Fig. 3 (p. 7).** (a) "relative optical reflection spectra" (a.u.) vs "Wave-length (µm)" from 4 to 12 µm, H = 0 Oe (blue) and H = 5.2 kOe (red), with vertical dashed lines at the two peaks; caption: "The laser excitation wavelength used in the experiment was 532 nm." (b) "spectral position" (µm) vs magnetic field (kOe), axis 0 to 7.2 kOe.
- 3a, dashed-line positions measured in pixels on the 300 dpi crop: blue 7.14 ± 0.02 µm, red 7.56 ± 0.02 µm; Δλ ≈ 0.42 ± 0.03 µm. A weak broad feature near 10 µm is common to both curves. Visible noise on the curves is of order a few per cent of the peak height. One spectrum per field.
- 3b: 20 points on a straight ramp from 7.142 µm at 0 kOe to 7.521 µm, at uniform steps of 0.25 kOe, then 9 points on a plateau at 7.542 µm from ≈5.0 to ≈6.8 kOe; vertical dashed line at ≈5.0 kOe. Slope ≈ 0.080 µm/kOe. Residuals of the 20 ramp points from a straight line: rms 0.0008 µm, max 0.0015 µm, at the digitisation limit (1 px ≈ 0.001 µm). No error bars. Δλ = 0.40 ± 0.01 µm.
- Text p. 7, inline: "ΔEM-O = γhΔλΔH/λLaser = 1.1 x 10^7 eV [41-50], which yields ΔEM-O = 1.6 x 10^7 eV. In this expression, γ = 2π x 2.8 MHz/kOe is the gyromagnetic factor [21-30], λLaser = 532 nm is the laser wavelength, Δλ = 400 nm is the measured spectral shift, ΔH = 5.2 kOe is the applied magnetic-field variation, and h = 4.3 x 10-15 eVs is Planck's constant." (exponent of 10^7 printed without minus sign).

**Fig. 4 (p. 9).** Raman spectra, intensity (a.u., 600–1100) vs wavenumber 0–2400 cm⁻¹. (a) one spectrum with labels 1P(TO+LO), 2P(2TO), 2P(TO+LO), 2P(2LO), 2M. (b) H = 0 Oe (blue) and "H = 5 kOe" (red); dashed lines at the 2M peaks; arrow labelled H pointing to lower wavenumber.
- Text p. 8: bands at 438 (1P), 631 (2TO), 809 (TO+LO), 1001 (2LO) and ≈1400 cm⁻¹ (2M).
- 4b, dashed-line positions measured on the 300 dpi crop: blue 1407 ± 7 cm⁻¹, red 1325 ± 7 cm⁻¹; shift ≈ 82 ± 10 cm⁻¹. Text and caption: "approximately 74 cm⁻¹", "corresponding to a wavelength variation of about 400 nm". Phonon bands of the two curves coincide within line width. One spectrum per field.
- Text p. 8 gives the Raman field as H = 5.2 kOe; legend and caption give 5 kOe. Caption: "No additional shift is observed for magnetic fields above this value"; no spectra above 5 kOe are shown.

## 4. Methods (as stated)

- **Samples (p. 3):** Si substrates 6 mm × 2.5 mm, 0.5 mm thick, "native SiO2 surface layer approximately 200 nm thick"; Py 20 nm by dc magnetron sputtering at ambient temperature over the whole substrate; NiO 200 nm by rf magnetron sputtering on Py, with a 300 Oe in-plane field transverse to the strip's long axis during NiO deposition.
- **Sample lists, verbatim:**
  - Abstract: "Py/NiO bilayers".
  - Methods p. 3: "Si/Py (20 nm)/NiO (200 nm) bilayer"; MOKE on "the Py and NiO/Py samples".
  - Results p. 6: "Py (20 nm)/NiO (200 nm) bilayer samples".
  - Conclusion p. 9: "Py/NiO bilayers".
  - Number of samples is never stated. Figures 1b, 1c, 2–4 show data for the Py(20)/NiO(200) bilayer; Fig. 1d also shows a single Py film (thickness and substrate not stated). No NiO-only sample and no non-magnetic reference sample is shown.
- **Characterization:** XRD (instrument and geometry not stated); SEM/EDS (beam energy not stated); MOKE (wavelength, geometry, field direction not stated).
- **Magneto-optical "magnetometry" (p. 4–5):** 532 nm laser, 5 mW, "a power level chosen to minimize laser-induced heating"; lenses, iris, polarizer/analyzer, static field set-up; "The reflected signal is analyzed using a spectrometer coupled to a photodetector (mid-infrared photodiode)." Field values 0–≈6.8 kOe (Fig. 3b). Spectral position extraction method not stated.
- **Raman (p. 8):** "commercial confocal Raman microscopy system", coupled to an external field, analyzers/polarizers, "following the methodology described in Refs. [39] and [50]". Excitation wavelength, power, spot size, objective, grating, calibration not stated.
- **Analysis:** ΔE_M-O expression (p. 7), constants as quoted above; magnon splitting value (p. 5).
- **Statistics:** none stated; no error bars; no repeat measurements reported.

**Left unstated, needed by a reader:**
- the light source and detector that produce a spectrum at 4–12 µm (Fig. 3a), and what "relative reflection" is relative to;
- angle of incidence, polarisation configuration, field direction (in-plane or out-of-plane) and field calibration for Fig. 3 and Fig. 4;
- how the "spectral position" in Fig. 3b was extracted, and uncertainties;
- Raman excitation wavelength, laser power at the sample, spot size, wavenumber calibration, acquisition time, temperature at the spot;
- whether the spectra in Fig. 3a and Fig. 4b are raw or processed (background, normalisation, smoothing);
- number of samples and of repeated measurements; field sweep direction; field-reversal (±H) data;
- any control measurement on a Py-only film, a NiO-only film, or a non-magnetic reference in the optical set-up;
- derivation and source of the ΔE_M-O expression;
- source of the Fig. 2b dispersion curves.

## 5. Supplementary material

None is referred to in the main text, and none was found: the arXiv listing has no ancillary files, and no published version exists.

## 6. Data and code availability

"Data will be made available on reasonable request." (p. 10). No code is mentioned.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | "Detecting a large magneto-optical shift in Py/NiO bilayers" / "pronounced magnetic-field-induced wavelength shift" | Title; Abstract s1; p. 6 | 3 |
| H2 | "A systematic and monotonic spectral shift of up to ~ 400 nm ... saturating at higher fields" | Abstract s2; Fig. 3b caption p. 7 | 3 |
| H3 | magneto-optical energy variation "on the order of 10^7 eV" | Abstract s3; p. 7 | 2 |
| H4 | that energy is "comparable to the magnon energy scale in NiO" | Abstract s3; p. 8 | 2 |
| H5 | the effect "originates from magnons intrinsic to the antiferromagnetic NiO layer rather than from spin currents injected by the Py underlayer" | Abstract s4; p. 8 | 3 |
| H6 | "direct experimental evidence for magnetic-field control of antiferromagnetic magnon energies via magneto-optical interactions" | Abstract s5; p. 6, 8 | 3 |
| H7 | field-induced shift of the two-magnon Raman band by ≈74 cm⁻¹ at 5 kOe, phonons unchanged | p. 8; Fig. 4b | 3 |
| H8 | "unequivocal evidence of strong magneto-optical coupling in the Py/NiO system" | Abstract s1; Conclusion p. 9 | 3 |
| H9 | "establishing Py/NiO bilayers as a promising platform for optically probing and manipulating antiferromagnetic spin dynamics" | Abstract s5 | 2 |

## 8. Open questions

- Q-1 (p. 1, 5, 7): The energies are printed as 10^7 eV (positive exponent). Is a negative exponent intended, and does either reading follow from the inputs given?
- Q-2 (p. 7): The same expression is said to equal 1.1 × 10^7 eV and to "yield" 1.6 × 10^7 eV. Which value is meant, and can either be recomputed from γ, h, Δλ, ΔH and λ_Laser as stated?
- Q-3 (p. 7): Is γ = 2π × 2.8 MHz/kOe the intended value for the electron gyromagnetic ratio?
- Q-4 (p. 5): Is ΔE_αβ = 2.6 × 10^7 eV consistent with the Δf_αβ ≈ 0.94 THz the paper's own Fig. 2b shows at n = 0?
- Q-5 (p. 4–5, Fig. 3a): With a 532 nm laser as the only stated source, what produces a reflectance spectrum at 4–12 µm, and what does the mid-infrared photodiode detect?
- Q-6 (p. 7, 8): The ΔE_M-O formula divides a Δλ measured near 7 µm by λ_Laser = 532 nm. Is that the intended normalisation?
- Q-7 (p. 8): How does a Raman shift of 74 cm⁻¹ correspond to "a wavelength variation of about 400 nm"? For Stokes light from a 532 nm laser it is about 2.4 nm.
- Q-8 (Fig. 3a vs Fig. 4b): The Fig. 3a peak positions (7.14 and 7.56 µm) equal the reciprocals of the Fig. 4b 2M positions (1407 and 1325 cm⁻¹ → 7.11 and 7.55 µm) within reading uncertainty. Are Fig. 3 and Fig. 4 independent measurements?
- Q-9 (Fig. 3b): The 20 ramp points deviate from a straight line by ≤ 0.0015 µm while the spectra in Fig. 3a are visibly noisy and ≈1 µm wide. How were the positions extracted, and what is their uncertainty?
- Q-10 (Fig. 4b): Is a 74–82 cm⁻¹ (9–10 meV) shift of the 2M band at 0.5 T consistent with the Zeeman energy scale (g μ_B H ≈ 0.06 meV ≈ 0.5 cm⁻¹)? Was the temperature at the laser spot controlled or measured in both spectra?
- Q-11 (p. 8 vs Fig. 4): Raman field given as 5.2 kOe in the text and 5 kOe in legend and caption; saturation "above this value" is asserted with no spectra above 5 kOe shown.
- Q-12 (p. 5, 8): Does the spin-current argument (exp(−200/7)) bear on an optical measurement whose 532 nm probe can reach the Py layer through NiO (Fig. 1d measures the Py loop optically through the bilayer)?
- Q-13 (p. 5): Does Ref. [32] (Wadley et al., Science 2016, on CuMnAs) report a 7 nm spin diffusion length for NiO?
- Q-14 (p. 8): Raman band positions (631, 809, 1001, ≈1400 cm⁻¹) are each ≈85 cm⁻¹ below commonly reported room-temperature NiO values. Is the wavenumber axis calibrated?
- Q-15 (p. 3): A native SiO2 layer "approximately 200 nm thick" from "natural oxidation" — is this the thickness meant, and was it measured?
- Q-16 (References): [3] and [4] are missing from the list; [12]/[24], [14]/[22], [17]/[48], [20]/[29], [23]/[45] are duplicates; several in-text citation ranges point to works on other subjects (e.g. "[32–36]" for non-reciprocal optics).
- Q-17 (p. 4–6): No control sample (Py-only, NiO-only, non-magnetic) is measured in the optical set-up; no field reversal or temperature monitoring is reported.
- Q-18 (Fig. 2b): Are the dispersion curves calculated, measured or taken from another work?
