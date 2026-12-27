# Group D: Transport, photoconductivity and XAS

### D-01: resistance rises on cooling, as for a semiconductor

**Check.** Fig. 4(a) rises from about 2.5 MΩ at 272 K to 13.5 MΩ at low temperature (the plot stops at 272 K although the text gives 300 K). Semiconducting behaviour agrees with the literature [C-007]. The rise is much weaker than the activated behaviour published there: with Ea = 0.166 eV (Ea/k_B = 1926 K, fitted over 175-300 K), R(175 K)/R(272 K) would be exp(1926 × (1/175 − 1/272)) ≈ 50, against about 3 read from Fig. 4(a) (calculation). A parallel or contact contribution in this device is possible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); C-007
- **Summary:** The sign of dR/dT is semiconducting; the magnitude of the change is far smaller than published.

### D-02: two resistance anomalies, at T* and at TN

**Claim (verbatim).** "it shows two anomalies: one at T*, below which it showed a sudden rise and the second one at TN, below which the resistance becomes temperature-independent." (Section 3C, p. 9)

**Internal evidence.** One cooling trace shows a plateau (about 8.6 MΩ) from about 115 to 145 K, a rise below about 115 K and saturation below about 45 K. The figure draws T* at about 133 K, against 120 K in the text. The trace has jumps between 230 and 270 K. Sample dimensions, contact geometry, number of devices and repeat cooling or warming runs are not given.

**Literature.** The cited single-crystal study reports activated resistivity, but only from 175 to 300 K, so it neither shows nor excludes an anomaly near 120 K [C-007].

**Alternatives.** A change of contact resistance, a parallel conduction path (which would also give the low-temperature saturation), or thermal lag while cooling. None is excluded.

**Standard practice.** Two or more devices, warming and cooling, stated geometry, ln R against 1/T or d ln R/dT to locate anomalies (P-32).

**Strongest reading.** One measured trace of one device has a plateau near 115-145 K and saturates below about 45 K. That these are intrinsic properties tied to T* and TN is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); section 2, p. 3; C-007
- **Would settle it:** R(T) on a second device in four-probe geometry, cooling and warming.
- **Summary:** Features exist in one trace; reproducibility and intrinsic origin are not shown.

### D-03: long-range order makes the resistance temperature-independent

**Claim (verbatim).** "It is to be noted that the long-range spin ordering reduces spin dependent scattering, which is reflected in a decrease in the slope of resistance as a function of temperature below TN, making it almost Tindependent." (Section 5, p. 15)

**Internal evidence.** Only the coincidence of the saturation with a temperature near TN.

**Literature.** None cited.

**Alternatives.** In a semiconductor the resistance is set mainly by carrier number; reduced scattering does not by itself remove an activated temperature dependence. A leakage path does.

**Standard practice.** Magnetoresistance through TN would test a spin-scattering origin.

**Strongest reading.** The saturation is observed; its cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** magnetoresistance and Hall data from 10 to 80 K.
- **Summary:** The mechanism is asserted without a test.

### D-04: photoconductivity drops suddenly around T*

**Claim (verbatim).** "The photoconductivity with temperature also shows a sudden drop around T*, indicating a modification of the electronic structural environment due to octahedral distortion." (Section 5, p. 15)

**Internal evidence.** Fig. 4(b) has data at 150, 100, 70 and 50 K and none between 100 and 150 K. The plotted current difference falls gradually: about 4.6×10⁻⁵ A (150 K), 3.1×10⁻⁵ (100 K), 1.9×10⁻⁵ (70 K), 1.4×10⁻⁵ (50 K). The line is a smooth curve through the points. The I-V curves in Fig. S7 are strongly non-linear and asymmetric, in two-probe geometry, so contacts contribute.

**Literature.** None cited for the anomaly.

**Alternatives.** A smooth thermal dependence of carrier lifetime, mobility or contact barrier gives the same points.

**Standard practice.** Dense temperature sampling and a stated criterion for the anomaly (P-32).

**Strongest reading.** The photocurrent decreases steadily from 150 to 50 K. No sudden drop and no temperature near 120 K can be resolved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); Fig. S7
- **Would settle it:** photocurrent every 5-10 K from 80 to 170 K on the same device.
- **Summary:** A gradual fall between 150 and 50 K is shown; a sudden drop at T* cannot be resolved from the points.

### D-05: octahedral distortion changes transport

**Claim (verbatim).** "The octahedral distortion changes the Cr-S-Cr bond length and angle, which modify the electron hopping strength and hence the electron transport." (Section 5, p. 15)

**Internal evidence.** None: no bond length or angle is measured and no calculation is given.

**Literature.** None cited.

**Alternatives.** As under D-02 and D-04.

**Standard practice.** A measured structural change and an estimate of its effect on the hopping.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: Section 5, p. 15
- **Would settle it:** temperature-dependent bond geometry with a transport model.
- **Summary:** Neither the distortion nor its effect on hopping is measured.

### D-06: XAS shows a changed ligand field at low temperature

**Claim (verbatim).** "Subtle but observable modification in the spectral line shape and broadening at low temperature (~T*) further reveals the modification in the local ligand field environment of the Cr atom." (Section 5, p. 15)

**Internal evidence.** Fig. S8 shows one spectrum at room temperature and one at a nominal 100 K (the SI says the temperature "was expected" to be about 100 K). The differences are comparable to the oscillations of the traces away from the peaks. No difference spectrum, repeat scan or normalisation procedure is given. The energy axis puts the "2p3/2" peak near 585.7 eV.

**Literature.** The Cr L3 peak of CrPS4 is reported at 576.2 eV [C-009]. The plotted axis is about 9.5 eV higher (calculation), so it is not calibrated.

**Alternatives.** Scan-to-scan drift, charging in total electron yield on cooling, surface adsorbates condensing on a cold finger, or normalisation.

**Standard practice.** Energy referencing to a standard, repeated scans, a difference spectrum with its noise, and multiplet calculations before assigning a ligand-field change (P-34).

**Strongest reading.** Two spectra differ slightly in line shape. No ligand-field change is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S8, p. 22; C-009
- **Would settle it:** calibrated, repeated L-edge spectra at several temperatures from 30 to 200 K with difference spectra.
- **Summary:** Two spectra with an uncalibrated axis and noise-level differences cannot show a ligand-field change.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
