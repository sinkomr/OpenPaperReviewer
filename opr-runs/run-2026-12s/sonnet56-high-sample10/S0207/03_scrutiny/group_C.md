# Group C: Field-dependent reflection spectra (Fig. 3)

### C-01: heating

**Check.** 5 mW is stated, but no spot size, absorbed power or temperature estimate is given. The power choice is described; that heating is negligible is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** a Stokes/anti-Stokes or power-dependence check.
- **Summary:** The laser power is stated; its thermal effect is not estimated or tested.

### C-02: two reflection spectra between 4 and 12 μm

**Claim (verbatim).** "the blue curve corresponds to the relative reflectance spectrum measured without an applied magnetic field, while the red curve represents the spectrum obtained under an external magnetic field of H = 5.2 kOe." (p. 6, Fig. 3a)

**Internal evidence.** (1) The only light source described is a 532 nm laser. Light reflected from a sample keeps its wavelength, so this setup gives no reflectance at 4–12 μm (a photon at 7.14 μm has 0.17 eV; the laser photon 2.33 eV). No infrared source, reference spectrum or detector range is stated; "mid-infrared photodiode" is named without any account of what it receives. (2) Comparing the embedded traces, the red one is, in shape, the blue one moved by about +0.43 μm: after that rigid shift the correlation over the whole window is r ≈ 0.998. The same shift, 0.41–0.45 μm, is found separately in 4.3–6.3 μm and 9.0–11.4 μm (r ≈ 0.88–0.89, straight line removed), where the broad undulations of the flanks and baseline move too. Finer detail there does not single out a shift at this resolution, so shared noise is not shown for Fig. 3a.

**Literature.** None is cited for a spectrum of this kind.

**Alternatives.** A wavelength-axis offset between the two acquisitions translates a whole spectrum, baseline included; nothing in the paper excludes it. Thermal emission from a heated sample could put light in the mid-infrared, but would not be a reflectance. An undescribed broadband source would answer the first objection and not the second.

**Standard practice.** Source spectrum, reference measurement, wavelength calibration, raw counts, repeat at zero field after the field run (P-7, P-15, P-20).

**Strongest reading.** The paper plots two curves of the same shape displaced by about 0.4 μm. What light they record is not established, and the displacement is not specific to any spectral feature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 4 (setup), Fig. 2a, Fig. 3a
- **Would settle it:** the raw spectra with the light source, reference and calibration identified, and a zero-field repeat.
- **Summary:** No described source gives 4–12 μm light, and the two traces differ by a nearly rigid shift of the whole spectrum, broad baseline undulations included.

### C-03: a monotonic shift that saturates at 5 kOe

**Claim (verbatim).** "A clear and systematic shift of the wavelength toward higher values is observed as the magnetic field increases from 0 to 5 kOe and saturates above this value." (p. 7)

**Internal evidence.** Fig. 3b has 20 points from 0 to 4.75 kOe and a plateau from 5 kOe. The 20 points lie on a straight line with rms residual 0.8 nm, about half a pixel of the figure, and the plateau is equally flat. The peak they locate has a full width at half maximum of about 1.09 μm and two or more maxima 0.1–0.2 μm apart (Fig. 3a). Holding its position to under 1 nm, 0.07% of the width, through 28 field settings would need an extraction method and signal-to-noise that are not described and that the plotted spectra (with visible noise) do not suggest. A fitted position can be far more precise than the peak width, so this is a warning sign, not proof. No error bars, no intermediate spectra, no return sweep. The end points, 7.142 and 7.542 μm, equal 1/1400 cm⁻¹ and 1/1326 cm⁻¹ (7.1429 and 7.5415 μm), the Raman positions of Fig. 4.

**Literature.** No mechanism in the cited works predicts a linear shift with a sharp saturation at 5 kOe.

**Alternatives.** A field-proportional effect on the instrument; drift correlated with sweep order; a plotted line of fit values in place of measured positions. None is excluded.

**Standard practice.** Raw spectra at several fields, stated peak-fitting rule, uncertainties, up and down sweeps, both field polarities (P-7, P-16, P-18, P-19).

**Strongest reading.** The paper plots a linear rise and plateau; it does not show the measurements behind it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 3a, Fig. 3b, Fig. 4b
- **Would settle it:** spectra at every field with fitted positions and uncertainties, for increasing and decreasing field.
- **Summary:** The plotted points have essentially no scatter for a 1 μm wide peak, with no spectra, errors or return sweep behind them.

### C-04: a 400 nm shift

**Claim (verbatim).** "The magnitude of the wavelength shift reaches approximately Δλ ≈ 400 nm" (p. 7)

**Internal evidence.** Fig. 3b gives 400 nm. Fig. 3a's dashed lines are 0.43 ± 0.03 μm apart and its traces are displaced by about 0.43 μm; the highest maxima of the two traces are 0.57 μm apart. The number depends on which feature is called the peak, and no rule is given. 400 nm is also exactly 1/1326 cm⁻¹ − 1/1400 cm⁻¹ (see D-06). It is not the wavelength change of any light in a 532 nm experiment.

**Literature.** None cited for a comparable value.

**Alternatives.** As for C-02.

**Standard practice.** A stated peak definition, an uncertainty, a calibration (P-3, P-4, P-11).

**Strongest reading.** Two plotted curves differ in position by about 0.4–0.45 μm.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 3a, Fig. 3b, p. 8
- **Would settle it:** the measurement of C-02 repeated with a calibration line recorded at each field.
- **Summary:** The number rests on spectra whose origin and calibration are not established.

### C-05: monotonic behaviour rules out thermal variation

**Claim (verbatim).** "This monotonic behavior demonstrates a direct correlation between the applied magnetic field and the optical response of the system, ruling out random or thermally induced spectral variations." (p. 7)

**Internal evidence.** A single ramp in one direction. A smooth dependence on field argues against uncorrelated noise. The paper's further point, saturation above 5 kOe (Fig. 3b), argues against steady warming or drift, which would not stop at one field. It does not exclude a disturbance that follows the magnet and itself saturates (a magnetizable part of the mount or optics), and the plateau, like the rise, is shown only as positions, with no spectra or acquisition times.

**Literature.** None needed.

**Alternatives.** Listed above; none tested.

**Standard practice.** Return sweep, randomized field order, field reversal, a non-magnetic reference sample (P-5, P-6).

**Strongest reading.** The plotted position correlates with the set field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** a down-sweep and a control sample measured the same way.
- **Summary:** A one-way ramp with a plateau, shown without spectra or return sweep, cannot exclude thermal or instrumental field effects.

### C-06: a field-induced shift showing strong magneto-optical coupling

**Claim (verbatim).** "magneto-optical magnetometry measurements on Py/NiO bilayers reveal a pronounced magnetic-field-induced wavelength shift, demonstrating strong magneto-optical coupling in this antiferromagnetic system." (Abstract)

**Internal evidence.** Rests on Figs. 3 and 4. The first does not establish what was measured (C-02 to C-04); the second shows a 5 kOe trace that is not demonstrably an independent spectrum (D-05). "Strong" has no model, coefficient or comparison behind it.

**Literature.** A measured field effect on NiO magnons exists at the low-frequency antiferromagnetic resonances [C-011]; it does not transfer to a claim of this size.

**Alternatives.** Instrumental axis shift, heating, processing of one spectrum; none excluded.

**Standard practice.** A control on a sample without NiO, a field-reversal test and independent confirmation (P-5, P-8, P-9).

**Strongest reading.** Not established in a narrower form either: no spectrum shown is demonstrably a field-shifted signal of this bilayer.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-03, C-04, D-05
- **Basis:** paper: Fig. 3, Fig. 4b
- **Would settle it:** independently acquired raw spectra at 0 and 5 kOe on the bilayer and on a Si/Py control, repeated.
- **Summary:** The shift on which the coupling claim rests is not established.

### C-07: agreement with plasmonic-crystal studies

**Claim (verbatim).** "This behavior is consistent with previous experimental studies on the band structure of surface magnons in metallic plasmonic crystals composed of a magnetoplasmonic layer, a dielectric spacer, and paramagnetic films [44–50]." (p. 6)

**Internal evidence.** None; no result of those studies is quoted.

**Literature.** What the cited works report: [44] theory of a spin-Hall oscillator [C-004]; [46] Zeeman shifts in yttrium iron garnet films [C-007]; [47] spin current through NiO or CoO [C-021]; [48] three-magnon dynamics in yttrium iron garnet [C-010]; [49] transfer of optical characteristics to magnetic matter [C-006]; [50] magnon dispersion in IrMn3 [C-008]. None, by abstract (full text for [44]), studies plasmonic crystals of that structure. Ref. [45] was not opened.

**Alternatives.** The intended references may have been lost in renumbering.

**Standard practice.** Cite the studies and state the result compared.

**Strongest reading.** Magneto-optical and magnonic effects exist in other systems.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-007; C-021; C-010; C-006; C-008
- **Would settle it:** the reference that reports the described plasmonic-crystal result.
- **Summary:** The cited works opened do not study the described plasmonic crystals.

### C-08: a mechanism by analogy

**Claim (verbatim).** "The analogous behavior observed here suggests that the magnetic-field-induced spectral shift in the Py/NiO bilayers originates from a related magneto-optical mechanism" (p. 6)

**Internal evidence.** An analogy only. In the magnetoplasmonic structures the paragraph describes, the response is attributed to a ferromagnet switched by weak fields and coupled to plasmons in a noble metal. The bilayer here has no noble metal, no plasmon resonance is shown, its ferromagnet saturates below 0.1 kOe (Fig. 1d) while the shift is said to grow to 5 kOe.

**Literature.** See C-07.

**Alternatives.** Instrumental and thermal explanations of C-03 and C-05.

**Standard practice.** A model that predicts size and field dependence (P-8).

**Strongest reading.** A speculation, worded as a suggestion. The Abstract and Summary (p. 9) do not rest on it, so it is rated Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 6, Fig. 1d
- **Would settle it:** a calculation of the expected spectral shift for this stack.
- **Summary:** The analogy does not fit: no plasmonic element, and the field scale is that of no layer shown.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
