# Group C: Two-photon absorption photocurrent

Values below marked "from Figs. 2a and A5" were read from 300-dpi crops: PR from Fig. 2a (±0.05 nA/W, taking the lower edge of the trace for baselines), laser power P from the log panel of Fig. A5 (wavelength ±3 nm, power ±5 %). The implied photocurrent is I = PR x P, since the paper defines PR as photocurrent divided by power (Secs. II.D, II.E).

### C-01: 2PA-induced photocurrent

**Claim (verbatim).** "Here we report one-photon absorption (1PA) and two-photon absorption (2PA) induced photocurrents in CuScP2S6" (Abstract; 2PA part)

**Internal evidence.** A lateral device at 3 V is illuminated with a 140 fs, 80 MHz Ti:sapphire laser from 680 to 1080 nm; the photocurrent divided by the average power is plotted as "2PA PR" (Fig. 2a). The paper shows no power series at any wavelength, no raw photocurrent, and no dark current. Defining PR as I/P is the responsivity of a linear process. For a quadratic process I ∝ P², so I/P ∝ P and the plotted curve would carry the shape of the laser power spectrum (Fig. A5) times the two-photon coefficient and the pulse parameters.
From Figs. 2a and A5: between 1.25 and 1.45 eV (total energy 2.5 to 2.9 eV) PR is 0.28 to 0.40 nA/W while P rises from 6.4 to 31.5 mW (a factor 5), so I rises from about 1.8 to about 12 pA, in proportion to P. A quadratic response would raise PR in proportion to P, by a factor near 5 at constant coefficient, and the two-photon coefficient is expected to increase, not decrease, as 2ħω moves further above the gap (standard direct-gap behaviour; no source opened). Observed rise of PR: at most 1.4 times. From 1.6 to 1.8 eV, I is about 21 to 25 pA throughout while P falls from 26 to 7.4 mW, so the rise of PR there (0.85 to 3 nA/W) follows 1/P.
The overlay with the 1PA PR (Fig. 2a, doubled energy axis) shows the 2PA PR rising where the 1PA edge is (total energy 3.2 to 3.6 eV), which is what a two-photon process predicts but is not a test.

**Literature.** The authors cite [22] and [27] for 2PA photocurrent in other 2D materials; neither was opened (Phase 1 P-23 benchmark unverified).

**Alternatives.** (i) 1PA through defect or band-tail states: the paper itself places a defect state at 1.30 to 1.32 eV (SG1) and the 1PA spectrum of Fig. 1a is plotted on a µA/W axis, on which a 0.3 nA/W response at 1.2 to 1.5 eV would be invisible; (ii) a P-independent offset current (dark-current drift or leakage) divided by P (see C-04); (iii) a photothermal response. Nothing in the paper excludes these.

**Standard practice.** Log-log photocurrent against power with slope 2, at several wavelengths, and normalization by P² (P-23, P-9).

**Strongest reading.** A pA-level sub-gap photocurrent is recorded under femtosecond excitation, and its spectral rise follows the 1PA edge at about twice the photon energy. A two-photon origin is plausible there, but the data shown are also consistent with a linear sub-gap response over 1.25 to 1.45 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. A5, Secs. II.E and III.C; no power dependence shown
- **Would settle it:** photocurrent against power at several wavelengths (log-log, expecting slope 2), with the raw current spectrum and a CW sub-gap 1PA measurement at equal sensitivity.
- **Summary:** Sub-gap photocurrent is seen, but a two-photon origin is not shown and the baseline scales like a linear response.

### C-02: Cc symmetry as the explanation of strong 2PA

**Claim (verbatim).** "Strong 2PA PR in CuScP2S6 can be explained by a recently reported inversion symmetry breaking (space group Cc) as demonstrated via strong second harmonic generation (SHG) and X-ray diffraction (XRD) Rietveld refinement methods." (Introduction, p. 1)

**Internal evidence.** Citation only. No SHG or XRD data are shown.

**Literature.** [3] and [4] could not be opened (C-007, C-008). Ref. [2] (C-005) reports C2/c (see A-08).

**Alternatives.** Derivation: the third-order susceptibility that governs 2PA is non-zero in every crystal class, including centrosymmetric ones; broken inversion symmetry relaxes parity selection rules (states can be both one- and two-photon active) but is not required for 2PA. So inversion breaking does not "explain" a strong 2PA response; the paper's own explanation later in Sec. III.C is excitonic enhancement.

**Standard practice.** A causal claim should be tied to a measurement (P-7). None offered.

**Strongest reading.** The authors consider the crystal non-centrosymmetric, from earlier work this review could not read. A link to the 2PA strength is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1; C-005
- **Would settle it:** a 2PA comparison on a centrosymmetric reference crystal under the same conditions.
- **Summary:** 2PA does not need broken inversion symmetry, and no evidence ties the two here.

### C-03: 2PA signal down to 1.15 eV

**Check.** Fig. 2a shows a trace beginning at 1.15 eV; 2 x 1.15 = 2.30 eV as stated. The 1PA PR rises from about 2.2 eV (Fig. 1a), so the arithmetic comparison holds. The laser power there is only 0.4 to 0.7 mW, and the first data points sit at the extreme of the scan (see C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The trace reaches 1.15 eV and the total-energy arithmetic is right.

### C-04: Narrow features at 1.15, 1.23 and 1.31 eV

**Claim (verbatim).** "Distinct from the 1PA PR spectrum, three strong, narrow linewidth features, centered at 1.15 eV, 1.23 eV, and 1.31 eV, labeled peaks 1, 2, and 3, respectively, can be observed in the 2PA PR spectrum" (Sec. III.C, p. 5)

**Internal evidence.** The three features are present in the plotted PR (Fig. 2a): about 3.0, 1.15 and 0.85 nA/W above a baseline of 0.3 to 0.4 nA/W. Compared with the laser power spectrum of Fig. A5 (log panel): the three deepest local minima of P are at 1.322 eV (2.2 mW), 1.228 eV (0.87 mW) and 1.156 eV (0.44 mW), and the neighbouring maxima are 7.5 mW (1.263 eV) and 5.1 mW (1.190 eV). The PR peaks lie within 0.012 eV of those minima (reading uncertainty about 0.004 eV). Multiplying back, the photocurrent at peak 1 is about 1.3 pA and at peak 2 about 1.0 to 1.4 pA, no larger than at the neighbouring wavelengths (1.18 to 1.20 eV: 0.9 to 2.4 pA; 1.25 to 1.28 eV: 1.4 to 2.7 pA, with ±0.5 pA reading uncertainty); peak 3 leaves at most a bump of about 1 pA (upper edge of the trace 3.4 pA against 1.9 to 2.7 pA beside it). A constant offset current divided by the local P gives a spike at each power minimum; from the curvature of Fig. A5 near 1.23 eV the width of such a spike is about 20 meV, similar to the observed 20 to 30 meV. Peak 1 sits at the first data point of the scan, so its centre cannot be determined. Peaks 4 and 5 (1.40, 1.49 eV) lie where P is smooth (20 and 30 mW) and are bumps of about 0.1 nA/W (about 2 to 3 pA), a few times the reading uncertainty.

**Literature.** None.

**Alternatives.** An artefact of dividing a small, P-independent current by a small P is the simplest reading for peaks 1 and 2; a real narrow response is the paper's. Laser-wavelength-dependent pulse width or mode quality can add structure of its own (not characterized).

**Standard practice.** Show the raw photocurrent, the power at each wavelength and a repeat with different power settings; normalize a quadratic process by P² (P-9, P-10, P-23, P-26). Not done.

**Strongest reading.** Narrow features appear in the plotted ratio of photocurrent to power. For peaks 1 and 2 they coincide with minima of the laser power and disappear when the photocurrent is recovered, so they are not shown to be features of the sample. Peaks 4 and 5 are small bumps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. A5, Sec. II.E, Table II
- **Would settle it:** the raw photocurrent against wavelength, and spectra repeated with a different (flattened) power spectrum or with a power-dependent normalization.
- **Summary:** The features coincide with laser-power minima in the I/P plot and are not visible in the implied photocurrent.

### C-05: Excitonic origin of the narrow 2PA peaks

**Claim (verbatim).** "The narrow linewidth and proximity of these peaks to the band edge is consistent with them arising from exciton transitions" (Sec. III.C, p. 5; Abstract "sub-band gap multiphoton excitonic transitions")

**Internal evidence.** The evidence is the width and the energy of the peaks. The paper offers no polarization, gate, temperature or power-dependence data, and writes that "our work cannot conclusively determine the exact origins of peaks 1-5" (p. 5). Total energies are 2.30, 2.46, 2.62, 2.80, 2.98 eV. Peak 2 (2.46 eV) has no counterpart in PL, ΔR/R or 1PA PR (the paper says so), and the paper offers three readings of peak 1 (exciton with Eb about 50 meV, dark exciton, 1PA by a large-Eb exciton or defect). The Eb of 50 meV equals 2.35 - 2.30 eV, so it follows from assuming that peak 1 is the exciton and DB1 the free gap (C-09). Peak 3 (1.31 eV) sits on the SG1 defect level (1.30 eV in ΔR/R, 1.32 eV in PL) and peak 2 (1.23 eV) is 0.08 eV below it; a defect-mediated 1PA response would show up at these energies for that reason and would scale linearly with P.

**Literature.** [19] to [27] describe exciton-enhanced nonlinear responses in other materials (records of [19], [22], [23], [25] to [27] match; none opened). A literature precedent shows that such enhancement is possible, not that it is what happens here.

**Alternatives.** (i) Normalization artefact (C-04); (ii) sub-gap 1PA via defects; (iii) vibronic or phonon structure; (iv) interference or mode structure of the laser. None is tested, and the paper does not claim to have excluded any.

**Standard practice.** A tier-3 assignment needs measurements that differentiate it: polarization or field dependence, temperature, power law, and a calculation of the 2PA spectrum (P-7, P-11, P-12).

**Strongest reading.** The paper presents the excitonic origin as a hypothesis ("consistent with"); nothing measured discriminates it from the alternatives, and the peaks themselves are not established as sample features (C-04).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Sec. III.C p. 5, Fig. 2a, Fig. A5, Table II; paper's own statement that origins are not conclusively determined
- **Would settle it:** the same spectrum with raw photocurrent, polarization and temperature dependence, and a calculation of the excitonic 2PA spectrum.
- **Summary:** The excitonic assignment has no discriminating test, and the peaks coincide with laser-power minima.

### C-06: Slope of the peak-position line

**Check.** From Table II (peak energies 1.15, 1.23, 1.31, 1.40, 1.49 eV against peak number 1 to 5), a least-squares line gives 85.0 meV per peak with a standard error of 1.5 meV (residuals 4, -1, -6, -1, 4 meV). The paper quotes 85.4 ± 2.2 meV; the small difference is within the quoted uncertainty and comes from rounding of the tabulated energies. The slope is a fit to five points, one of which (peak 1) sits at the edge of the scan and two (4 and 5) are small bumps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed slope 85.0 ± 1.5 meV agrees with the quoted 85.4 ± 2.2 meV.

### C-07: Phonon-sideband origin of the peak spacing

**Claim (verbatim).** "consistent with the peaks arising from multiple higher order phonon side band transitions ... which corresponds to the energy of the involved phonon modes." (Sec. III.C, p. 5; Conclusions "indicative of phonon-mediated transitions")

**Internal evidence.** The spacing of 85 meV is in photon energy. In a two-photon process the transition energy is 2Eph, so the spacing in transition energy is about 170 meV (1370 cm-1). The paper's Raman spectrum (Fig. A1, axis to 700 cm-1) has no feature above about 640 cm-1 (79 meV). Neither 85 meV (686 cm-1) nor 170 meV matches a mode in Fig. A1. A sideband ladder with a phonon of ħΩ would give a spacing of ħΩ/2 in Eph, that is about 40 meV for the 79 meV top mode, not 85. IR-active modes are not shown; none above 700 cm-1 would be expected for P2S6 units, but no source for this was opened. The paper does not discuss the factor 2. Separately, the laser power spectrum has structure with a similar spacing: the minima at 1.322, 1.228 and 1.156 eV are 94 and 72 meV apart (mean 83 meV), the same as the peak spacing (C-04). Peak intensities fall with number, as the paper says, but peaks 4 and 5 are small bumps whose reading uncertainty (0.05 nA/W) is comparable to their height above the baseline.

**Literature.** None cited for this claim.

**Alternatives.** Laser power structure (C-04); a coincidence of three or five unrelated peaks; equal spacing is expected from sidebands of a single mode, but the numbers do not fit the modes the paper shows.

**Standard practice.** A sideband assignment should state the mode energy in the units of the transition and match it to a measured or calculated phonon of the material (P-25, P-14).

**Strongest reading.** Five features are roughly evenly spaced by 85 meV in photon energy. That spacing does not match a phonon energy in the paper's own Raman data under either reading of the photon-energy axis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 2c, Table II, Fig. A1, Fig. A5
- **Would settle it:** the phonon dispersion or IR spectrum of CuScP2S6 compared with ħΩ = 2 x 85 meV, and the raw photocurrent spectrum.
- **Summary:** An 85 meV step in photon energy is 170 meV in transition energy, above any mode in the paper's Raman spectrum.

### C-08: Total energies "within the range" of DB transitions

**Claim (verbatim).** "The associated total transition energy of peaks 1,3, 4, and 5 is within the range of DB1, DB3, DB4, and DB5, respectively." (Sec. III.C, p. 5)

**Internal evidence.** Table II total energies are 2.30, 2.62, 2.80, 2.98 eV for peaks 1, 3, 4, 5. The ranges of the paired transitions in the text and Table I: DB1 2.34 to 2.38 eV (2.33 to 2.38 with PR); DB3 2.80 to 2.88; DB4 3.02 to 3.13; DB5 does not exist (Table I ends at DB4). Peak 1 is 0.03 to 0.08 eV below DB1; peak 3 (2.62) is 0.18 eV below DB3; peak 4 (2.80) is 0.22 eV below DB4. With a shifted pairing (1 with DB1, 3 with DB2, 4 with DB3, 5 with DB4) only peak 4 lies in range (DB3, 2.80 eV), and peaks 1, 3 and 5 miss by 0.03 to 0.04 eV (peak 1 vs DB1 at 2.33 to 2.34, peak 3 vs DB2 at 2.59, peak 5 vs DB4 at 3.02).

**Literature.** None.

**Alternatives.** A typographical error in the labels; even so, the energies do not match.

**Standard practice.** Table energies and text statements should agree (P-15, P-16).

**Strongest reading.** One of the four peaks (peak 4 with DB3) falls in a DB range. The rest of the statement is not borne out by Tables I and II.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Table II, p. 5
- **Would settle it:** a corrected statement of which peaks match which transitions.
- **Summary:** Tables I and II do not put peaks 1, 3, 4 and 5 in the ranges of DB1, DB3, DB4, DB5; DB5 is undefined.

### C-09: Exciton binding energy of about 50 meV

**Claim (verbatim).** "an exciton with moderate binding energy (Eb) of ≈ 50 meV associated with the energy bands involved in DB1 may be a more likely explanation."

**Internal evidence.** No derivation is given. The number equals the distance of peak 1 (2.30 eV total) below DB1 (2.35 eV), so it assumes peak 1 is the exciton ground state and DB1 the free-carrier gap. DB1 is itself a PL and reflectance feature that could be excitonic, in which case the quasi-particle gap and Eb are larger. Peak 1 sits at the edge of the scan (C-04).

**Literature.** None.

**Alternatives.** Circular reasoning; an unconstrained Eb with no stated uncertainty.

**Standard practice.** Eb from a Rydberg series, a magneto-optical or temperature measurement, or a calculation (P-3, P-7).

**Strongest reading.** A 50 meV offset between peak 1 and DB1 is observed. Calling it a binding energy is an assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C p. 5, Tables I and II
- **Would settle it:** a measured excitonic series or a calculation of Eb for this material.
- **Summary:** The 50 meV is the offset between two energies, with no independent determination of an exciton.

### C-10: Dark exciton under relaxed 2PA selection rules

**Claim (verbatim).** "this exciton could be a dark exciton that is undetectable via 1PA based techniques but becomes detectable under the more relaxed selection rules governing 2PA."

**Internal evidence.** Stated as a possibility, with no symmetry analysis, polarization dependence or calculation.

**Literature.** [28] to [30] (selection rules of 2PA; [28] record matches, none opened).

**Alternatives.** Any state that is allowed in 2PA and forbidden in 1PA in a centrosymmetric crystal; in the paper's own non-centrosymmetric Cc structure parity does not forbid it.

**Standard practice.** Polarization-resolved 2PA, which the paper lists as future work (P-7).

**Strongest reading.** A hypothesis that the paper marks as such ("could").

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C p. 5 (no test offered)
- **Would settle it:** polarization-resolved 2PA photocurrent compared with a symmetry analysis.
- **Summary:** A stated possibility with no supporting measurement.

### C-11: "Strong" 2PA photocurrent

**Claim (verbatim).** "Spectrally-resolved PR shows strong 2PA photocurrent" (Conclusions, p. 7)

**Internal evidence.** The 2PA PR peaks at about 3 nA/W (Fig. 2a) against about 3.5 µA/W for the 1PA axis; the implied currents are 1 to 25 pA with 0.4 to 30 mW of average power. "Strong" is not defined and not compared with another material or with a 2PA coefficient. The quantity PR = I/P is not an intrinsic measure for a quadratic process (C-01).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** A figure of merit such as I/P² or β, with a reference material (P-3, P-13).

**Strongest reading.** Photocurrents of order 1 to 25 pA are recorded under focused femtosecond excitation. No measure of strength is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. A5
- **Would settle it:** a 2PA figure of merit with a stated comparison.
- **Summary:** "Strong" is undefined and not compared with anything.

### C-12: Secondary edge near 3.0 eV

**Claim (verbatim).** "the 2PA PR spectrum shows a secondary transition edge at ≈ 3.0 eV that can be attributed to a higher energy transition for which the probability of 2PA is enhanced."

**Internal evidence.** Fig. 2a shows PR rising from about 0.5 nA/W at 1.5 eV to about 3 nA/W at 1.8 eV photon energy. Whether "3.0 eV" is a total or a photon energy is not stated. From Figs. 2a and A5 the implied photocurrent rises from about 12 pA at 1.45 eV to about 22 pA at 1.6 eV and then stays at 21 to 25 pA to 1.8 eV; the steep rise of PR at 1.6 to 1.8 eV is largely the fall of P from 26 to 7.4 mW (C-01). The edge in I is near total 3.0 to 3.2 eV, close to the stated value.

**Literature.** None.

**Alternatives.** The IB1 feature (3.35 to 3.40 eV) in 1PA; normalization effects.

**Standard practice.** Units stated; photocurrent shown with the same normalization as for 1PA (P-15, P-17).

**Strongest reading.** A rise of the 2PA-region signal near a total energy of 3.0 to 3.2 eV is present; its attribution and its exact shape depend on the normalization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. A5
- **Would settle it:** raw photocurrent and energy units.
- **Summary:** A rise is present near a total energy of 3.0 to 3.2 eV; the PR shape there partly comes from P(λ).

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (E-01, E-02, E-04), C-04 (C-05, C-07)
- Registry changes made in this phase: none
