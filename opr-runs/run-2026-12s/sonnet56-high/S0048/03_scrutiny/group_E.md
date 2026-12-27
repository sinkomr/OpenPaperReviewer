# Group E: Photoluminescence and electron-phonon coupling

The paper gives no PL experimental section: excitation wavelength, power, spectrometer, detector and spectral correction are not stated (P-31).

### E-01: the PL is the 2E to 4A2 transition of Cr3+

**Check.** The assignment of the near-infrared emission above 1.24 eV to the Cr³⁺ doublet, with quartet contributions at higher temperature, agrees with the cited studies [C-004, C-016]. A later analysis attributes much of the low-temperature fine structure to exchange-mediated magnon sidebands of the same transition [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-016; C-013
- **Summary:** Standard assignment, consistent with the cited work.

### E-02: at 300 K non-radiative decay dominates, so the PL is weak

**Claim (verbatim).** "At 300 K, electrons de-excite dominantly via non-radiative transition and therefore the PL spectrum is very weak." (Section 3D, p. 10)

**Internal evidence.** Fig. S11 shows a weak signal at high temperature. No lifetime or quantum yield is measured.

**Literature.** The cited study finds that at high temperature the emission moves to a broad quartet fluorescence band centred at 1.13 eV [C-004], largely below the 1.24 eV limit of this measurement.

**Alternatives.** Weak signal in the measured window because the emission has moved outside it.

**Standard practice.** Integrate the whole emission range or measure lifetimes.

**Strongest reading.** The signal in the measured window is weak at 300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S11; C-004
- **Would settle it:** spectrally complete PL with lifetimes against temperature.
- **Summary:** Weakness is shown; its attribution to non-radiative decay alone is not.

### E-03: overtones on cooling show strong, enhanced electron-phonon coupling

**Claim (verbatim).** "The observed overtone features with the lowering temperature indicate strong vibronic coupling, indicating enhanced electron-phonon coupling strength." (Section 3D, p. 10)

**Internal evidence.** Fig. 5(b),(c) and Fig. S11 show structure that sharpens on cooling, fitted with Gaussians.

**Literature.** Vibronic structure in this emission is reported [C-004]. One analysis finds a progression of 37 meV with S of about 0.5, "not strong", and assigns much of the fine structure to magnon sidebands [C-013].

**Alternatives.** Thermal broadening falls on cooling and resolves replicas whose strength has not changed. Magnon sidebands add structure. The emission also changes from quartet fluorescence to doublet phosphorescence over this range [C-004].

**Standard practice.** Quantify the coupling with one model at all temperatures; appearance of structure is not a measure of coupling strength (P-30).

**Strongest reading.** Vibronic structure is present and becomes resolved on cooling. That coupling is enhanced does not follow from its appearance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b),(c); C-004; C-013
- **Would settle it:** linewidth-deconvolved fits giving S against temperature, with the same components throughout.
- **Summary:** Resolved replicas show vibronic coupling, not an increase of its strength.

### E-04: the Huang-Rhys factor rises suddenly at T*

**Claim (verbatim).** "Interestingly, it also showed a sudden rise at~T*." (Section 3D, p. 10; "it" is the Huang-Rhys factor S)

**Internal evidence.** Fig. 5(f): S is 0.72-0.87 from 40 to 140 K and 0.23-0.38 from 170 to 300 K. It is unchanged through 120 K (0.73 at 100 K, 0.82 at 120 K, 0.81 at 140 K); the step lies between 140 and 170 K, with no points between, and the panel's "T*" label is at about 150 K. Section 1 defines T* as "around 120-140 K", so a step just above 140 K is not by itself an objection. The quantity is. For the high side the only decomposition shown (300 K, Fig. 5(e)) is two broad bands about 85 meV apart, not replicas 29 meV apart, and the 170 and 200 K spectra are featureless (Fig. S11). No decomposition, constraint or uncertainty is shown for 170-270 K.

**Literature.** In the cited study the structured doublet emission is negligible above 150 K and a broad quartet band at 1.13 eV takes over [C-004]; this is where S steps. The paper's 300 K band peaks near 1.35 eV, so which state emits in this sample is not settled.

**Alternatives.** A change in what is fitted (resolved replicas below, broad bands above), or of the emitting state, between 140 and 170 K. Neither is excluded.

**Standard practice.** One line-shape model across the range, or a moment analysis, with uncertainties (P-30, P-10).

**Strongest reading.** The fitted ratio is higher below 140 K than above 170 K. The high-temperature values are not shown to come from a zero-phonon line and its replica, so no rise of the Huang-Rhys factor, and hence of coupling, is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(e),(f); Fig. S11; C-004
- **Would settle it:** S every 10 K from 100 to 200 K from a single model, with the emitting state identified by lifetime.
- **Summary:** The step at 140-170 K compares resolved replicas with broad bands, so it is not shown to be a rise of the Huang-Rhys factor.

### E-05: the 29 meV progression is carried by the B4 shear mode

**Claim (verbatim).** "The average vibronic spacing is found to be 29 meV which indicates that the octahedral shear vibrational mode (Raman mode B4) with wavenumber of 234 cm-1 is responsible for the vibronic progression" (Section 5, p. 15)

**Internal evidence.** Spacings read from the Gaussian centres in Fig. 5 are about 29-36 meV at 40 K and 25-31 meV at 120 K (±2 meV), in fits of broad, overlapping components. Within that spread lie A4 (26.7 meV), B4 (28.7 meV), B5 (31.6 meV) and A5 (33.0 meV) (calculation from Table S1). Table S1 gives B4 as 231 cm⁻¹, the text 234 cm⁻¹.

**Literature.** A non-totally-symmetric mode such as B4 has no displacement between the two minima by symmetry and does not form an ordinary Franck-Condon progression; it can appear only through vibronic coupling, with a different intensity pattern [C-012]. Other studies assign the CrPS4 progression to different modes: about 32 meV [C-004] and 37 meV (A6) [C-013].

**Alternatives.** A totally symmetric mode of similar energy, several modes together, or magnon sidebands [C-013].

**Standard practice.** Match energy within resolution and test symmetry, for example by polarisation (P-29).

**Strongest reading.** The spacing is of the order of several optical phonons. No mode is identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; Table S1; C-012; C-013
- **Would settle it:** polarised, high-resolution PL at 4 K with replica positions fitted to better than 1 meV.
- **Summary:** Energy alone cannot select B4, and its symmetry argues against a Franck-Condon progression.

### E-06: earlier absorption work showed a similar rise of S at T*

**Claim (verbatim).** "Earlier optical absorption studies showed a similar enhancement of S around T* [30]." (Section 5, p. 15)

**Internal evidence.** Asserted by citation.

**Literature.** Only the abstract of the cited work was accessible; it does not mention a Huang-Rhys factor [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Section 5, p. 15; C-003
- **Would settle it:** the relevant figure of ref. 30.
- **Summary:** The full text of the cited source was not accessible.

### E-07: distortion changes the Cr-S length and the configuration coordinate

**Claim (verbatim).** "Around T*, the octahedral modification in CrS6 leads to changes in the effective Cr-S bond length ( ∆𝑟 ) which leads to changes in the configurational coordinate" (Section 5, p. 15)

**Internal evidence.** Fig. 5(d) is a schematic. Δr is not measured or estimated. The relation given, ΔQ = √6 m Δr, is not dimensionally that of a mass-weighted coordinate (which would be √(6m) Δr). Such a coordinate describes the totally symmetric breathing motion, whereas the paper assigns the progression to a shear mode (E-05).

**Literature.** No source gives a Δr for CrPS4.

**Alternatives.** As under E-04.

**Standard practice.** Estimate ΔQ from S and the mode energy and compare with a measured or calculated structure.

**Strongest reading.** A qualitative hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-07, E-04
- **Basis:** paper: Section 5, p. 15; Fig. 5(d)
- **Would settle it:** a measured or calculated temperature dependence of the Cr-S distance with the implied S.
- **Summary:** No bond-length change is measured and the formula and mode assignment do not fit together.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04
- Registry changes made in this phase: none
