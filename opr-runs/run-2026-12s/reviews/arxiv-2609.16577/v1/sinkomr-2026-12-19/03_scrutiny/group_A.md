# Group A: Samples, devices and method statements

### A-01: EDS stoichiometry

**Claim (verbatim).** "all compositions are found to be stoichiometric, within error." (Sec. II.A, p. 2)

**Internal evidence.** Asserted. No EDS spectrum, atomic percentages or error is given, and the number of crystals measured is not stated.

**Literature.** None cited. Ref. [2] (C-005) describes EDS on CuScP2S6 crystals from another group but says nothing that settles this sample.

**Alternatives.** Not an interpretive claim. EDS is semi-quantitative for light elements such as S and P, so "within error" is only as tight as an error the paper does not state.

**Standard practice.** A table of measured atomic ratios with uncertainty (P-3, P-1). Missing here.

**Strongest reading.** The authors report that EDS on their crystals gave Cu:Sc:P:S consistent with the nominal ratio.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A, p. 2 (no values given)
- **Would settle it:** the EDS table with ratios and errors, and the number of crystals measured.
- **Summary:** Stoichiometry is stated, but no EDS values or errors are shown.

### A-02: Raman and PL replicate earlier studies; phase purity

**Claim (verbatim).** "Raman and PL spectra show features that replicate previous studies[1, 2], confirming the flakes to be phase pure and suitable for device fabrication." (Sec. III.A, p. 3)

**Internal evidence.** Raman (Fig. A1) shows the P2S6 internal and external modes (about 100 to 640 cm-1). The PL (Fig. 1a) is dominated by two broad defect bands at 1.32 and 2.01 eV. The XRD said to probe the structure (p. 2) is not shown.

**Literature.** Ref. [2] (C-005, opened) reports a PL peak at about 1.95 eV on CuScP2S6 and attributes it to defect states; it does not report a 1.3 eV band in the part read. Ref. [1] could not be opened (C-006), so the Raman match to it is not checked.

**Alternatives.** A Raman match to earlier spectra shows the right main phase; it does not exclude minor secondary phases, which XRD would show. A PL spectrum dominated by defect emission says little about purity.

**Standard practice.** Phase purity by XRD (shown or in a supplement) (P-1, P-12).

**Strongest reading.** The flakes show a Raman spectrum labelled as matching the literature and a defect PL band near 2 eV like the one in [2]. That the flakes are phase pure is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. A1, Fig. 1a, Sec. II.A p. 2; C-005
- **Would settle it:** the XRD pattern with a phase analysis.
- **Summary:** Raman identity and the 2 eV defect PL agree with earlier work; "phase pure" is not shown.

### A-03: I-V of the lateral device

**Claim (verbatim).** "show behavior consistent with Schottky contact formation and strong defect trapping as evidenced by significant divergence from the exponential I-V relationship associated with ideal diode behavior" (Sec. III.A, p. 3; Fig. 1b)

**Internal evidence.** One I-V sweep from -8 to 8 V (Fig. 1b): non-linear, current in the 100 pA range, a step near -7 V, oscillations between -4 and 4 V. The paper reads the slow rise and oscillation as trap charging.

**Literature.** [2], [15] to [17] are cited for traps and sulfur vacancies; [2] (C-005) attributes a PL redshift to defect states. None of them tests this device.

**Alternatives.** Non-ideal I-V with slow transients also arises from mobile ions (Cu+ is mobile in several Cu thiophosphates; not verified by a source opened in this run), from surface or contact effects, or from the instrument settling on a small current. The paper tests none by sweep-rate or temperature dependence.

**Standard practice.** Sweep-rate dependence, forward and reverse sweeps, and a dark-versus-light comparison to link the transient to trapping (P-7).

**Strongest reading.** The I-V is non-ideal and time-dependent, as expected for back-to-back Schottky contacts with slow processes. Trapping is one possible cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, p. 3
- **Would settle it:** I-V at several sweep rates and temperatures.
- **Summary:** Non-ideal, slow I-V is shown; assigning it to trapping rather than ions is not tested.

### A-04: n-type Schottky contact from illumination near the positive electrode

**Claim (verbatim).** "An increased photocurrent is obtained for this configuration compared to focusing the light near a negatively biased electrode, an indication of n-type Schottky contact formation." (Sec. III.A, p. 3)

**Internal evidence.** The comparison is stated but not shown. The schematic (Fig. 1b centre) shows a depletion region but its polarity cannot be read.

**Literature.** None cited.

**Alternatives.** Derivation (standard device physics, no source opened): for an n-type semiconductor between two Schottky contacts, the contact held negative relative to the semiconductor is reverse biased and carries most of the field, so photocurrent is larger with light near the negative electrode; for p-type it is the positive one. A larger response near the positive electrode therefore points to p-type (hole-barrier) behaviour, or to something else, and not to n-type. If the inference is reversed, the conclusion "n-type" is not established. Photocurrent near the electrodes also depends on the position of the spot relative to the metal edge.

**Standard practice.** Gate or Hall measurement of the carrier type, or a scan of photocurrent between the electrodes (P-9).

**Strongest reading.** The photocurrent depends on which electrode the spot is near. The carrier type is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, p. 3 (comparison not shown)
- **Would settle it:** a photocurrent line scan between the electrodes at both bias polarities, or a Seebeck or Hall measurement of carrier type.
- **Summary:** The n-type inference is not shown and appears reversed by standard Schottky-diode reasoning.

### A-05: Asymmetric Schottky junctions in the vertical device

**Claim (verbatim).** "IV measurements show the formation of asymmetric Schottky junctions at the graphite- CuScP2S6 interfaces. ... The asymmetry likely arises due to differences in the top and bottom contact area." (Sec. III.C, p. 4; Fig. 1c)

**Internal evidence.** Fig. 1c shows a strongly asymmetric, hysteretic I-V (about +550 nA at about +4 V on one sweep direction against about -150 nA at -4 V).

**Literature.** None cited.

**Alternatives.** The asymmetry can come from contact area, from different barrier heights or interface quality at the top and bottom, or from a built-in polarization of the crystal itself (the paper's premise is a polar structure). Only the area explanation is offered, as "likely".

**Standard practice.** Compare contact areas and I-V of devices with different areas (P-6).

**Strongest reading.** The vertical device is a back-to-back Schottky structure with an asymmetric, hysteretic I-V. The cause of the asymmetry is not determined. This matters because an asymmetric junction pair is the standard route to a zero-bias photovoltaic current (see D-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c, p. 3 to 4
- **Would settle it:** I-V and zero-bias photocurrent of devices with different top and bottom contact areas.
- **Summary:** The I-V is asymmetric as stated; the area explanation is untested.

### A-06: Monochromator bandwidth

**Claim (verbatim).** "the full-width-half-max (FWHM) associated with the linewidth of the monochromated light is <1.75 nm across the entire spectrum used for the measurement." (Sec. II.D, p. 2)

**Internal evidence.** Appendix 3 (p. 7 to 8) says the standard deviation σ is "<1.75 nm at all wavelengths", and Fig. A4 (panel with σ, about 1.5 nm from 250 to 550 nm, peak about 1.7 nm near 560 nm) shows σ of this size. For a Gaussian, FWHM = 2.355 σ, so σ up to 1.75 nm is FWHM up to 4.1 nm. The Fig. A4 caption also swaps its panels b and c.

**Literature.** None.

**Alternatives.** The quantity in Fig. A4 may be mislabelled (a FWHM called σ). Either the Methods or the Appendix is wrong.

**Standard practice.** One definition of the bandwidth, with the value (P-15, P-4).

**Strongest reading.** The monochromatic linewidth is at most about 3.5 to 4 nm FWHM if Fig. A4 shows σ, which is about 30 meV at 400 nm and 80 meV at 250 nm. That is small against the spacing of the DB and IB features (0.2 eV or more) but comparable to the differences of up to 0.1 eV between PL, ΔR/R and PR energies in Table I (B-02), so the bandwidth belongs in the uncertainty of the PR peak energies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D p. 2; Appendix 3 p. 8; Fig. A4 p. 10
- **Would settle it:** a statement of which quantity Fig. A4 shows, and the bandwidth in meV.
- **Summary:** Methods and Appendix disagree by a factor 2.355 on what "1.75 nm" means.

### A-07: Polarization extinction ratio

**Check.** Fig. A6 gives 5.83e-4 W at maximum and 6.48e-8 W at extinction: 5.83e-4 / 6.48e-8 = 8997, i.e. 9000:1 as stated. The measurement was taken after the 40x objective with the analyzer in place. Whether this characterizes the laser diode with the Glan-Thompson and plate polarizers, or only the analyzer, is not spelled out, but the value is correct as defined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The extinction ratio follows from the two powers in Fig. A6.

### A-08: Structural premise for the vertical geometry

**Claim (verbatim).** "The vertical device geometry is essential for measurement of BPVE photocurrents in CuScP2S6 as its structure displays an out of plane breaking of inversion symmetry due to non-symmetric Cu site occupation." (Sec. III.C, p. 4)

**Internal evidence.** None shown. XRD is mentioned in Methods (p. 2) and no pattern or refinement is shown. The cited sources are a conference abstract [3] and a dissertation [4]; neither could be opened (C-007, C-008).

**Literature.** Ref. [2] (C-005, opened) describes the crystal as "monoclinic C2/c", a space group with inversion symmetry, "consistent with earlier reports"; the paper under review states Cc (no inversion). The two can be reconciled (disorder, average against local structure, or a different refinement), but the paper does not mention the difference. Whether a polar monoclinic cell with an in-plane mirror gives only an out-of-plane polar axis is also not shown (Cc is point group m, which allows in-plane polar components).

**Alternatives.** Statistical inversion symmetry on average, with local polar domains; or a polar axis that is not purely out of plane, in which case lateral devices would also show BPVE.

**Standard practice.** The structure evidence that a symmetry argument rests on (diffraction, refinement, SHG) should be shown or reachable (P-1, P-12).

**Strongest reading.** The authors report that earlier work of theirs found a non-centrosymmetric structure. This review could not read that work, and another opened source reports a centrosymmetric space group.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. III.C p. 4, Sec. II.A p. 2; C-005; C-007, C-008 not opened
- **Would settle it:** the Rietveld refinement (Cc against C2/c) and polarization-resolved SHG on the same crystals, with θ referenced to crystal axes.
- **Summary:** The inversion-symmetry premise rests on sources not available, and an opened source gives C2/c.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05 (D-04), A-08 (C-02, D-05, D-09, D-11, E-01)
- Registry changes made in this phase: none
