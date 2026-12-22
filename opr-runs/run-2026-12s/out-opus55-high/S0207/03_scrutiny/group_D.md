# Phase 3: Group D — Raman spectroscopy (Fig. 4)

Passages re-read: p. 8 (Raman method and results), p. 9 (Fig. 4 and caption) at 300 dpi; Fig. 3 for comparison.

Reviewer's readings and calculations used here:
- Fig. 4b dashed lines, measured in pixels on the 300 dpi crop (0–2400 cm⁻¹ over 691 px, 3.47 cm⁻¹ per px): blue 2M at 1407 ± 7 cm⁻¹, red at 1325 ± 7 cm⁻¹; shift 82 ± 10 cm⁻¹.
- Zeeman energy at H = 5 kOe (0.5 T), g = 2: g μ_B B = 2 × 5.788 × 10⁻⁵ eV T⁻¹ × 0.5 T = 5.8 × 10⁻⁵ eV = 0.47 cm⁻¹ [C-001]. 74 cm⁻¹ = 9.2 meV, ≈160 times larger; 82 cm⁻¹ is ≈175 times larger.
- Stokes wavelengths from 532 nm (18 797 cm⁻¹): 1/(18 797 − 1400) cm = 574.8 nm; 1/(18 797 − 1326) cm = 572.4 nm; Δλ = 2.4 nm.
- Reciprocal Raman shifts: 10⁴/1326 − 10⁴/1400 = 7.541 − 7.143 = 0.40 µm.

### D-01: Raman band assignments and positions

**Claim (verbatim).** "... the one-phonon TO+LO mode (1F) at 438 cm⁻¹, the two-phonon 2TO mode (2F = 2TO) at 631 cm⁻¹, the two-phonon TO+LO mode (2F = TO+LO) at 809 cm⁻¹, and the two-phonon 2LO mode (2F = 2LO) at 1001 cm⁻¹ [51–54]. The most intense band, located at approximately 1400 cm⁻¹, is attributed to two-magnon (2M) scattering." (p. 8)

**Internal evidence.** Fig. 4a shows bands at the stated positions. It does not show 2M as the most intense band: the 1P band at ≈438 cm⁻¹ reaches ≈1020 a.u., the 2M band ≈860 a.u. No excitation wavelength, calibration standard or resolution is stated (P-5).

**Literature.** Kaur et al. [C-005], full text, room-temperature bulk NiO and (111) films: 2TO ≈ 720, TO+LO ≈ 894, 2LO ≈ 1084 cm⁻¹, and "the strongest mode at 1490 cm-1 arises from two-magnon (2M) Raman scattering". The paper's 2P and 2M positions are lower by 89, 85, 83 and ≈90 cm⁻¹, a nearly uniform offset of ≈87 ± 3 cm⁻¹. Kaur et al. also report that film orientation can soften 2M by ≈20 cm⁻¹ while leaving 2P unchanged, which cannot produce a uniform offset in all bands. The ordering and assignment of the bands agree with that source.

**Alternatives.** A uniform offset in all bands suggests the wavenumber axis, not the sample (an untested hypothesis).

**Standard practice.** Calibration against a reference line, stated excitation wavelength (P-5, P-26).

**Strongest reading.** The bands are assigned in the established order, but every 2P and 2M position is ≈85–90 cm⁻¹ below established room-temperature values, without comment, and 2M is not the most intense band in Fig. 4a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; Fig. 4a; C-005
- **Would settle it:** the Raman spectrum of a calibration standard taken with the same set-up, and the excitation wavelength.
- **Summary:** Assignments follow the established order, but all 2P and 2M bands sit ≈87 cm⁻¹ below literature values without comment.

### D-02: the magnetic field "induces a clear shift in the Raman spectrum"

**Claim (verbatim).** "Fig. 4(b) compares Raman spectra measured without an applied magnetic field (blue curve) and under an external magnetic field of H = 5.2 kOe (red curve). The application of the magnetic field induces a clear shift in the Raman spectrum" (p. 8)

**Internal evidence.** Fig. 4b shows two spectra. The 2M peak is at 1407 ± 7 cm⁻¹ at 0 Oe and 1325 ± 7 cm⁻¹ in the field spectrum, a shift of 82 ± 10 cm⁻¹ (the text says ≈74). The phonon bands coincide within their width (D-05), which excludes a uniform calibration drift between the two acquisitions: that check is in the paper's favour. Field value differs between text (5.2 kOe) and legend and caption (5 kOe) (P-16). One spectrum per field; no intermediate fields, no field reversal, no return to zero field, no temperature at the spot, no excitation power, no repeat on another spot or sample (P-3, P-20). Size check (P-15, P-27): the shift is 9–10 meV, about 160–175 times the electron Zeeman energy at 0.5 T (0.06 meV). The 2M band at ≈1400 cm⁻¹ (≈170 meV) is set by exchange; a 5–6% change of it at 0.5 T would need a mechanism that amplifies the field's effect by two orders of magnitude, and none is proposed. That two-magnon pairs carry opposite spin, so that first-order Zeeman shifts cancel, is the reviewer's recollection of standard theory and not verified here; the size bound above holds without it.

**Literature.** No measurement of a field-induced 2M shift in NiO at sub-tesla fields is cited. Kaur et al. [C-005] show that 2M can move by ≈20 cm⁻¹ between films of different orientation while 2P bands stay fixed, so a 2M-only shift is not by itself specific to a field.

**Alternatives.** (a) Different local temperature in the two acquisitions (laser power, electromagnet heating); the dependence of 2M on temperature is recalled, not verified in this run. (b) A different spot on a polycrystalline, textured film, if spots differ in grain orientation: 2M depends on film orientation [C-005], though there by ≈20 cm⁻¹, about a quarter of the observed difference, and spot-to-spot variation on one film was not shown. (c) Sample motion in the field gradient. A uniform spectrometer drift is excluded by the coincident phonons; (a)–(c) are not excluded by any measurement.

**Standard practice.** Field series with repeats, ±H, the same spot verified, temperature at the spot, and a field-free repeat after the field run (P-6, P-8, P-12).

**Strongest reading.** In one pair of spectra, the 2M band in the spectrum labelled 5 kOe lies ≈80 cm⁻¹ lower than at 0 Oe while phonon bands coincide; that the field causes the difference is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; p. 8; C-001; C-005
- **Would settle it:** a field sweep up and down and with H reversed, on a fixed spot with the spot temperature recorded, repeated on a second sample.
- **Summary:** One pair of spectra shows an ≈80 cm⁻¹ 2M difference with phonons fixed; field causation, ≈160× the Zeeman scale, is not tested.

### D-03: shift "approximately 74 cm⁻¹"

**Check.** The dashed lines in Fig. 4b give 82 ± 10 cm⁻¹; 74 cm⁻¹ lies within that reading uncertainty. No uncertainty is quoted (P-3). The value equals, to 0.3 cm⁻¹, the reciprocal-wavenumber difference of the Fig. 3b end points (10⁴/7.14 − 10⁴/7.54 = 74.3 cm⁻¹), which bears on D-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 74 cm⁻¹ agrees with the Fig. 4b dashed-line separation (82 ± 10 cm⁻¹) within reading uncertainty.

### D-04: 74 cm⁻¹ "corresponding to a wavelength variation of about 400 nm", agreeing with Fig. 3

**Claim (verbatim).** "corresponding to a wavelength variation of about 400 nm (Δλ ≈ 400 nm), in good agreement with the results presented in Fig. 3." (p. 8)

**Internal evidence.** A Raman shift is the difference between the incident and scattered photon wavenumbers. With the 532 nm excitation the paper names (p. 4; Fig. 3 caption), Stokes light from a 2M band at 1400 cm⁻¹ is at 574.8 nm and from 1326 cm⁻¹ at 572.4 nm: a 74 cm⁻¹ shift changes the scattered wavelength by 2.4 nm, not 400 nm. The paper's 400 nm is obtained only as 10⁴/1326 − 10⁴/1400 = 0.40 µm, i.e. by treating each Raman shift as the wavenumber of a photon. Those reciprocal values, 7.14 and 7.54 µm, are the end points of Fig. 3b, and the Fig. 3a peak positions equal the reciprocals of the Fig. 4b 2M positions within reading uncertainty (B-02). The "good agreement" is what one expects if both figures carry the same Raman shift on different axes; it is not shown to be agreement between independent measurements (P-13, P-19).

**Literature.** None needed: definition of a Raman shift.

**Alternatives.** For any excitation, Δλ ≈ λ_s² Δν̃; 400 nm from 74 cm⁻¹ needs λ_s = (4.0 × 10⁻⁵ cm / 74 cm⁻¹)^½ ≈ 7.4 µm, which is the reciprocal of the 2M shift itself, not the wavelength of light scattered from a 532 nm laser. The strongest reply for the authors is that 400 nm means the change in vacuum wavelength of a photon carrying the 2M energy, and that a mid-infrared measurement of the same excitation would put its features at these positions. Read so, the conversion is arithmetically right, but the set-up has no source of light at those wavelengths (B-01), and the paper itself divides this Δλ by λ_Laser = 532 nm (p. 7), treating it as a shift of the 532 nm light, for which the variation is 2.4 nm.

**Standard practice.** Conversions shown with their formula (P-17).

**Strongest reading.** None: 400 nm is not a wavelength change of scattered light, and the agreement with Fig. 3 is not shown to be independent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 8; p. 4; Fig. 3b; Fig. 4b
- **Would settle it:** the detected wavelengths of the scattered light in both field conditions, from the spectrometer's own calibrated axis.
- **Summary:** At 532 nm excitation a 74 cm⁻¹ shift is 2.4 nm; 400 nm arises only by treating Raman shifts as photon wavenumbers, so the agreement with Fig. 3 is not shown to be independent.

### D-05: phonon bands unchanged by the field

**Check.** In Fig. 4b, the 1P, 2P and low-wavenumber bands of the two spectra overlie each other within line width and noise. This is shown; it also rules out a uniform spectrometer drift between the two spectra.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Phonon bands coincide in the two Fig. 4b spectra.

### D-06: "No additional shift is observed for magnetic fields above this value"

**Claim (verbatim).** "No additional shift is observed for magnetic fields above this value, indicating saturation of the magneto-optical response." (Fig. 4 caption)

**Internal evidence.** Only 0 and 5 kOe Raman spectra are shown; no spectrum above 5 kOe and no Raman field series.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Show the data on which a saturation statement rests (P-10).

**Strongest reading.** Not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption; Fig. 4b
- **Would settle it:** the Raman field series up to the highest field used.
- **Summary:** Raman saturation above 5 kOe is asserted; no Raman spectra above 5 kOe are shown.

### D-07: "purely of magnetonic origin" and detected via magneto-optical interactions

**Claim (verbatim).** "demonstrating that the effect is purely of magnetonic origin and that its detection arises from magneto-optical interactions [49]." (p. 8–9)

**Internal evidence.** The observation behind it is that only the 2M band differs between the two spectra (D-05). That localises the change to a feature of magnetic origin. It does not identify the field as the cause (D-02), and "purely" excludes nothing that was tested.

**Literature.** [49] was reached only as a bibliographic record (title "Transferring optical characteristics into magnetic matter through magneto-optical interactions", [C-010]); its content was not read. Kaur et al. [C-005] show that 2M can move while 2P bands stay fixed for reasons of film structure, so a 2M-only shift is not specific to a field effect.

**Alternatives.** Spot-to-spot variation of 2M in a textured polycrystalline film, if spots differ in grain orientation (2M depends on film orientation, by ≈20 cm⁻¹ in [C-005]); local temperature differences (recalled, unverified). Neither excluded.

**Standard practice.** The same measurement at several spots, with temperature controlled, and a ±H test (P-8, P-12).

**Strongest reading.** The difference between the two spectra is confined to the 2M band, which is of magnetic origin; its cause is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; p. 8–9; C-005
- **Would settle it:** a ±H and spot-repeat test at controlled temperature showing the 2M shift follows the field and nothing else.
- **Summary:** A 2M-only change localises it to a magnetic feature but neither establishes field causation nor excludes structural or thermal causes.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-07 (E-01, E-02, E-03)
- Registry changes made in this phase: none
