# Phase 3: Group B — Magneto-optical spectroscopy (Fig. 3)

Passages re-read: p. 4–5 (set-up), p. 6 (results), Fig. 3 and caption (p. 7) at 300 dpi, p. 8 (Raman comparison), Fig. 4b at 300 dpi.

Reviewer's calculations used in this group (all with CODATA 2022 constants [C-001]):
- Photon energy at 532 nm: 1239.84 eV·nm / 532 nm = 2.33 eV. At 7.14 µm: 0.174 eV.
- Reciprocals of the Fig. 4b 2M peak positions: 10⁴/1407 cm⁻¹ = 7.11 µm; 10⁴/1325 cm⁻¹ = 7.55 µm. Fig. 3a peaks: 7.14 ± 0.02 and 7.56 ± 0.02 µm.
- Reciprocal-wavenumber difference of the Fig. 3b end points: 10⁴/7.14 − 10⁴/7.54 = 1400.6 − 1326.3 = 74.3 cm⁻¹, the paper's "approximately 74 cm⁻¹".
- Wavelength of Stokes light for a 1400 cm⁻¹ shift from 532 nm: 1/(18797 − 1400) cm = 574.8 nm; for 1326 cm⁻¹, 572.4 nm; difference 2.4 nm.

### B-01: 532 nm laser with spectrometer and mid-infrared photodiode

**Claim (verbatim).** "Our magneto-optical magnetometry setup employs a laser with a wavelength of 532 nm and an output power of 5 mW as the light source ... The reflected signal is analyzed using a spectrometer coupled to a photodetector (mid-infrared photodiode)." (p. 4–5)

**Internal evidence.** The only light source named is a 532 nm laser (p. 4; Fig. 3 caption). The spectra said to come from this set-up (Fig. 3a) are plotted from 4 to 12 µm, 8 to 23 times the laser wavelength. Elastically reflected light from a 532 nm laser is at 532 nm; no broadband infrared source, monochromator range, grating or detector spectral range is described that would yield a reflectance spectrum at 4–12 µm. "Relative reflection" is not defined relative to anything. Angle of incidence, field direction and polarisation geometry are not given (P-18, P-24).

**Literature.** None cited for the set-up.

**Alternatives.** (a) An unmentioned broadband IR source was used, and the description is incomplete. (b) The plotted "wavelength" is not the wavelength of detected light but a derived quantity; see B-02 and D-04, where the Fig. 3a peak positions coincide with the reciprocals of the Raman 2M positions. Nothing in the paper distinguishes these.

**Standard practice.** Source, spectral range, detector, wavelength calibration and the reference for "relative" reflectance are normally stated (P-5, P-24).

**Strongest reading.** A 532 nm laser, polarisation optics, an electromagnet and a spectrometer with a mid-IR detector were used; how they produce a 4–12 µm reflectance spectrum is not stated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 4–5 set-up description; Fig. 3a axis (4–12 µm) and caption ("laser excitation wavelength … 532 nm")
- **Would settle it:** the light source, spectrometer range and detector actually used for Fig. 3a, with the raw detector output and the wavelength-axis calibration.
- **Summary:** The only stated source is a 532 nm laser, yet Fig. 3a is a "reflection" spectrum at 4–12 µm; the measurement producing it is undescribed.

### B-02: field-induced shift in the Fig. 3a reflectance spectrum

**Claim (verbatim).** "In the spectra presented in Fig. 3 (a), the blue curve corresponds to the relative reflectance spectrum measured without an applied magnetic field, while the red curve represents the spectrum obtained under an external magnetic field of H = 5.2 kOe. The application of the magnetic field produces a measurable shift in the spectral features" (p. 6)

**Internal evidence.** Fig. 3a shows two curves, one per field, whose peaks (dashed lines) are at 7.14 ± 0.02 and 7.56 ± 0.02 µm, a displacement of 0.42 ± 0.03 µm; a weak feature near 10 µm is common to both. That displacement is visible in the plot. What the curves are is not established (B-01). The two peak positions equal, within reading uncertainty, the reciprocals of the 2M Raman peak positions in Fig. 4b (7.11 and 7.55 µm), and the weak 10 µm feature sits at the reciprocal of the 2LO phonon (1001 cm⁻¹ → 9.99 µm). The paper presents Fig. 3 and Fig. 4 as separate measurements (P-19); the coincidence of three feature positions on a reciprocal axis means either that Fig. 3a is Raman-shift data replotted as 1/ν̃, or that an independent IR measurement happens to reproduce the Raman band positions. Digitised curve shapes are similar near the 2M band (correlation 0.92–0.96 over 1150–1800 cm⁻¹) but differ in relative heights elsewhere, so the review does not conclude that the curves are the same data. Size check: a field-induced shift of 0.42 µm in a 7 µm feature is a 6% change in photon energy (≈10 meV) at 0.52 T, where the electron Zeeman energy g μ_B H is ≈0.06 meV [C-001].

**Literature.** No measurement of a comparable field-induced reflectance shift is cited for a NiO or Py film (see B-05).

**Alternatives.** Replotted Raman data (above); heating by the electromagnet or laser; drift of spectrometer calibration between two acquisitions; a change of measurement spot; magneto-optical response of the Py layer. None is excluded by a measurement: one spectrum per field, no zero-field repeat after the field run, no field reversal, no reference sample (P-6, P-8, P-20).

**Standard practice.** Repeated spectra, a ±H comparison, a non-magnetic reference and stated processing (P-9, P-10).

**Strongest reading.** Two curves of unestablished physical identity, one labelled 5.2 kOe, have peaks 0.42 µm apart on the plotted axis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: Fig. 3a; Fig. 4b; p. 4–5; p. 8
- **Would settle it:** raw spectrometer output for both fields with the light source and wavelength calibration, repeated with the field reversed and on a non-magnetic reference.
- **Summary:** The plotted shift exists, but the curves' identity as reflectance spectra is not established; their peaks sit at the reciprocals of the Raman 2M positions.

### B-03: shift of up to ~400 nm, monotonic, saturating

**Claim (verbatim).** "A systematic and monotonic spectral shift of up to ~ 400 nm is observed as the applied magnetic field increases, saturating at higher fields." (Abstract)

**Internal evidence.** Fig. 3b: 20 points rising linearly from 7.142 to 7.521 µm at uniform 0.25 kOe steps, then 9 points on a plateau at 7.542 µm from ≈5.0 to ≈6.8 kOe; Δλ = 0.40 ± 0.01 µm. The plotted values do show "up to ~400 nm" and saturation near 5 kOe. Three problems with the claim as a measured optical shift. (1) The quantity plotted inherits the unresolved identity of Fig. 3a (B-01, B-02). (2) The paper's own conversion of the Raman shift (D-04) gives 400 nm only as 10⁴/1400 − 10⁴/1326 cm⁻¹ = 0.40 µm, i.e. by treating a Raman shift as a photon wavenumber; the end points of Fig. 3b reproduce the paper's 74 cm⁻¹ to 0.3 cm⁻¹ (74.3 cm⁻¹). The light actually scattered with those shifts from 532 nm differs in wavelength by 2.4 nm. So the 400 nm figure is what one gets from reciprocal Raman shifts, which are not wavelengths of any light in the experiment. (3) Scatter (P-23): residuals of the 20 ramp points from a straight line are rms 0.0008 µm and at most 0.0015 µm, at the digitisation limit, while the Fig. 3a spectra are ≈1 µm wide and visibly noisy. No error bars, no extraction method, no repeat sweep. Data that follow a line this closely call for a statement of how the positions were obtained, or whether the plotted points are a calculated curve; the paper gives none.

**Literature.** None cited for a shift of this size.

**Alternatives.** As in B-02; and for the linear-then-flat shape, an electromagnet heating or a power-supply limit near 5 kOe would also be monotonic with field. Nothing excludes them.

**Standard practice.** Error bars from fits, up and down sweeps, stated extraction (P-2, P-3, P-11).

**Strongest reading.** A plotted quantity labelled wavelength rises by 0.40 µm with field and flattens above ≈5 kOe; that it is an optical wavelength shift, and its uncertainty, are not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-01, B-02
- **Basis:** paper: Fig. 3b; p. 8 ("74 cm⁻¹, corresponding to a wavelength variation of about 400 nm"); Fig. 4b; C-001
- **Would settle it:** the raw spectra for every field step, with the extraction procedure and uncertainties, and the wavelength of the detected light.
- **Summary:** The 400 nm equals the reciprocal-Raman-shift conversion of a 74 cm⁻¹ shift, not a measured optical wavelength change; points lack scatter and error bars.

### B-04: monotonic field dependence "ruling out" thermal variations

**Claim (verbatim).** "This monotonic behavior demonstrates a direct correlation between the applied magnetic field and the optical response of the system, ruling out random or thermally induced spectral variations." (Fig. 3 caption)

**Internal evidence.** Monotonic dependence on field shows correlation with the field set-point, not causation by the field. Electromagnet coil heating grows monotonically with current, and therefore with field; a thermally induced shift would also be monotonic. The strongest reply from the paper's own Fig. 3b is that the position stays flat from ≈5.0 to ≈6.8 kOe, which coil heating that kept growing with current would not give. That weighs against coil heating if the field really rises above 5 kOe, but it is not the reason the caption gives, and it excludes neither a temperature difference set by the laser or surroundings nor a spot change. No sample temperature is measured or controlled; the only statement on heating is that 5 mW was "chosen to minimize laser-induced heating" (p. 4), without a measured temperature rise. No field reversal (a shift even in H would differ from one odd in H) and no zero-field return after the sweep is shown.

**Literature.** None cited.

**Alternatives.** Coil heating, field-dependent spot displacement from magnetic forces on the holder, and instrument drift with time if fields were stepped in one direction. None excluded by measurement (P-8).

**Standard practice.** A temperature sensor at the sample, a ±H and up/down sweep, and a non-magnetic reference in the same field (P-6).

**Strongest reading.** The plotted position correlates with the field set-point in one sweep.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption; p. 4
- **Would settle it:** the same sweep with the sample temperature recorded, the field reversed, and a non-magnetic reference sample measured.
- **Summary:** A monotonic field dependence does not exclude heating or drift, which also grow monotonically; no temperature, reversal or reference data are given.

### B-05: consistent with surface magnons in metallic plasmonic crystals [44–50]

**Claim (verbatim).** "This behavior is consistent with previous experimental studies on the band structure of surface magnons in metallic plasmonic crystals composed of a magnetoplasmonic layer, a dielectric spacer, and paramagnetic films [44–50]." (p. 6)

**Internal evidence.** No comparison of numbers, spectral ranges or field scales is made.

**Literature.** Of the seven cited works, two were opened: [44] is a theory of a THz antiferromagnetic spin Hall nano-oscillator [C-006] and [47] reports thermally injected spin current through NiO or CoO [C-007]; neither concerns plasmonic crystals or surface magnons. [50] has the record title "Magnon dispersion relations in the noncollinear antiferromagnet …" and [49] "Transferring optical characteristics into magnetic matter through magneto-optical interactions" (metadata only, [C-009], [C-010]); [45] (= [23]) "Experimental Observation of a Magnetic Interfacial Effect" (metadata only); [46] and [48] were not identified.

**Alternatives.** Not applicable.

**Standard practice.** A cited comparison names the cited result and shows the agreement.

**Strongest reading.** None of the cited works that could be checked reports the behaviour the sentence attributes to them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007; paper: p. 6
- **Would settle it:** the specific cited studies of magnetoplasmonic crystals and the quantity in them that agrees with Fig. 3.
- **Summary:** The two cited works that were opened are about spin-torque oscillators and spin current, not plasmonic crystals; no agreement is shown.

### B-06: shift originates from a "related magneto-optical mechanism"

**Claim (verbatim).** "The analogous behavior observed here suggests that the magnetic-field-induced spectral shift in the Py/NiO bilayers originates from a related magneto-optical mechanism, despite the antiferromagnetic insulating nature of NiO." (p. 6)

**Internal evidence.** The sample contains no noble metal or plasmonic structure. The preceding sentence says that in magnetoplasmonic structures "the magneto-optical activity is primarily governed by the ferromagnetic component", which in this sample is the Py layer, while the paper later attributes the effect to NiO (E-01). The analogy is not developed into any prediction.

**Literature.** As for B-05.

**Alternatives.** A Py magneto-optical (Kerr) contribution, which is the ferromagnetic component in this stack.

**Standard practice.** A proposed mechanism normally comes with a predicted spectral or field dependence that the data test.

**Strongest reading.** A hedged suggestion of an analogy, with no test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** a model of the proposed mechanism that predicts the size and field dependence of the shift, tested against a Py-only and a NiO-only sample.
- **Summary:** The magnetoplasmonic analogy is hedged and untested, and the cited mechanism would point to the Py layer rather than NiO.

## Group B summary

- Verdicts: 0 Supported, 0 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03 (C-05, D-04, E-02, E-03, E-04)
- Registry changes made in this phase: none
