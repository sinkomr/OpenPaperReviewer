# Group B: The 102 meV feature in TLG/hBN

Re-read: p. 2 (both columns), Fig. 1(c)-(d) at 250 dpi, Eq. (1), Fig. 3(b); sources C-002, C-004, C-005, C-008, C-009, C-010, C-013, C-014, C-015.

Unit conversion used throughout: 1 meV = 8.0655 cm⁻¹. 102 meV = 822.7 cm⁻¹; E0 = 101.93 meV = 822.1 cm⁻¹; 825 cm⁻¹ = 102.3 meV; 760 cm⁻¹ = 94.2 meV.

### B-01: Pronounced peak near 102 meV in the moiré device

**Claim (verbatim).** "A pronounced peak near 102 meV appears only in the moiré device" (Fig. 1 caption)

**Internal evidence.** In Fig. 1(c) the red trace rises from about 0.42 to 0.69 a.u. at 102.0 meV and falls to about 0.31 a.u. by 104-105 meV. The peak height is about 0.3 a.u. above the local background, roughly a doubling of the photocurrent, and the full width is about 1.5 meV. The surrounding ripples are about 0.03-0.05 a.u., so the signal-to-noise is high. The five traces in Fig. 1(d) differ in their ripple structure, so they are separate measurements (P-6), and each shows the peak at 101.9-102.2 meV. "Only in the moiré device" restates B-02 and is judged there.

**Literature.** Not needed for the observation itself.

**Alternatives.** A spectrometer or beamline artefact at a fixed energy would also appear in the moiréless device's spectrum. The grey trace in Fig. 1(c) has no peak there, which argues against this, provided the two were measured on the same set-up (not stated).

**Standard practice.** The raw spectrum is shown (P-15). The energy calibration and resolution are not stated (P-27). That is a gap for the widths and shifts (B-06), not for the existence of the peak.

**Strongest reading.** A strong, sharp photocurrent peak at about 102 meV is present in the aligned TLG/hBN device.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), Fig. 1(d)

### B-02: No peak in the moiréless TLG device

**Claim (verbatim).** "In contrast, no peak at this energy is observed in the moiréless TLG device." (p. 2)

**Internal evidence.** The grey trace of Fig. 1(c) is flat at about 0.34 a.u. between 101 and 104 meV, with bumps of about 0.03 a.u. at 98 and 105.5 meV. No peak of the red trace's size (about 0.3 a.u.) is present. The paper does not describe this device: whether it is ABC or ABA, its hBN thicknesses and twist relative to hBN, and the D, n and temperature of the trace. It does not say whether the two traces are normalized the same way. It is one device (P-17, P-43).

**Literature.** The paper adds that an earlier hBN-encapsulated BLG device [41] showed no feature (D-02). That source could not be opened (C-003).

**Alternatives.** If the control differed in dielectric environment (hBN thickness, gate geometry) or in D and n, the absence could reflect those differences and not the absence of a moiré (P-26). The text gives no information to exclude this, but the claim as written is only that no peak was observed.

**Standard practice.** A null control should match the test device in everything but the variable of interest, and its conditions should be reported (P-7, P-26). This is a gap in documentation, which matters for B-07 and E-03, rather than a defect in the observation.

**Strongest reading.** In the one TLG device without a moiré that is shown, no peak appears at 102 meV.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)

### B-03: ZO mode silent under in-plane polarized light

**Check.** This is the standard selection rule. Out-of-plane optical vibrations of hBN carry no in-plane dipole. The out-of-plane polar mode is infrared-active only for a field along c; Caldwell et al. place its TO and LO frequencies at 760 and 825 cm⁻¹ (C-013). Hu et al. report that the "out-of-plane structure vibrational mode at ∼820 cm−1 cannot be detected using the conventional infrared microscopy" at normal incidence (C-009). [52] was read at abstract level only (C-004) and [51] at record level only (C-015), so the support rests on C-009 and C-013. The claim is limited to "under in-plane polarized illumination" and is correct as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Asymmetric line shape well described by the Fano form

**Claim (verbatim).** "the EPC-induced spectral change has an asymmetric line shape (Fig. 1(d)), well described by the Fano line shape [53, 54]" (p. 2)

**Internal evidence.** In Fig. 1(d) the dashed Fano curves follow the main peak and the shallow dip on its high-energy side in all five traces. The fitted q values are −3.3 to −5.3. Since |q| > 3, the line is mostly Lorentzian with modest asymmetry: in Eq. (1), |q| ≫ 1 gives a peak, and q ≈ 0 a dip. The fit is made after removing "a smooth background" whose form is in the SM. No residuals or parameter uncertainties are shown for Fig. 1(d) (P-37, P-39). Residual ripples of about 0.03-0.05 a.u., periodic over about 2-3 meV, are left unfitted in the 104-110 meV range.

**Literature.** Tang et al. fit the same Fano form to an EPC-dressed phonon in gated bilayer graphene, after subtracting a third-order polynomial background, and report negative q (C-005). The analysis follows that established practice.

**Alternatives.** With |q| ≈ 3-5, a modest asymmetry can be created or removed by the choice of background. The red trace of Fig. 1(c) has a rising slope below the peak, which a background choice must absorb. Without the SM procedure, the sensitivity of q to the background cannot be judged (P-16, P-28).

**Standard practice.** Report the background function and window, show residuals, and give uncertainties on q, γ and EΩ (P-35 to P-39). The line shape claim needs only that the fits describe the data, which the figure shows. The rest is good practice.

**Strongest reading.** After background removal, the peak is well described by Eq. (1) with large negative q, that is, a predominantly peak-like line with weak asymmetry.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d), Eq. (1); C-005

### B-05: The asymmetry implies interference of the dressed ZO phonon with EHPs

**Claim (verbatim).** "The asymmetric Fano resonance peak implies quantum interference between the dressed ZO phonon and EHPs near E ≈ 102 meV." (p. 2)

**Internal evidence.** A Fano line shape shows that a discrete mode interferes with a continuum that is present in the same optical channel at the same energy. The paper identifies the continuum as TLG electron-hole pairs, and the model places moiré EHPs I1-I9 across the 0-150 meV range (Fig. 2b-c). The D-dependence of γ (B-06) shows that the width is set by something that changes with the gates, which favours an electronic continuum. However, the asymmetry is modest (|q| ≈ 3-5; B-04) and is extracted after a background removal that is not described.

**Literature.** In bilayer and few-layer graphene, Fano asymmetry of IR phonons is attributed to interference with interband electronic transitions (C-005, C-006, C-007), which makes the proposed mechanism a natural one. In non-moiré graphene/hBN, Maia et al. describe gate-tunable coupling "between the continuum graphene plasmons and the discrete hyperbolic phonon polaritons of hBN as described by an extended Fano model" (C-014, abstract). That is a different continuum that also gives Fano shapes in this energy range.

**Alternatives.** (i) Interference with the graphene intraband (Drude) or plasmonic continuum rather than with interband moiré EHPs. The two cannot be distinguished from the line shape alone, and both depend on D and n. (ii) A line shape distorted by the frequency dependence of the hBN dielectric function near its out-of-plane LO frequency (825 cm⁻¹ = 102.3 meV; C-013), entering through the photocurrent responsivity (P-31, P-32). (iii) An artefact of background subtraction (B-04). The model's agreement with γ(Δ) (C-05) is the evidence against (i). Nothing in the main text tests (ii) or (iii).

**Standard practice.** Separating a Fano interference with interband EHPs from these alternatives would need q(D, n) tracked across conditions where the interband continuum crosses the phonon energy, or a comparison with absorption measured directly (P-9).

**Strongest reading.** The feature is an asymmetric resonance between the 102 meV mode and a gate-tunable continuum. Identifying that continuum with moiré EHPs rests on the model comparison (C-05, C-07) and not on the line shape.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d), Eq. (1), Fig. 3(b); C-005; C-013; C-014
- **Would settle it:** q, γ and EΩ tracked through the Δ range where the model places a strong EHP resonance at the phonon energy (predicted dip-like, q ≈ 0), with the background procedure and its variations reported

### B-06: Slight shift and growing broadening with |D| for D < 0

**Claim (verbatim).** "For D < 0, the phonon peak shifts slightly while its broadening increases gradually with |D|." (p. 2)

**Internal evidence.** Fig. 3(b), negative Δ: γ goes from about 0.52-0.60 meV at Δ ≈ −40 to −60 meV to about 0.72-0.77 meV at Δ ≈ −90 to −100 meV, a rise of about 0.2 meV. The error bars are about ±0.05 meV, so the rise is larger than the stated uncertainty. EΩ stays at 102.05-102.3 meV, a shift of about 0.2 meV. These shifts and widths are below 1 meV (about 2-8 cm⁻¹), so the instrument resolution matters (P-27, P-40). It is not stated, and the widths were not deconvolved. A fixed resolution would add a constant contribution and would not by itself produce the trend. In Fig. 1(d) the |D| = 0.38-0.71 V/nm traces show peaks at about 102.0-102.2 meV. How the error bars were obtained is not stated (P-39).

**Literature.** Not needed.

**Alternatives.** If the change of D also changed n or the photocurrent mechanism, the apparent width could change through the background removal. The trend is gradual and monotonic, which makes a random processing artefact unlikely.

**Standard practice.** The resolution and the fit uncertainty method (P-27, P-39, P-40) should be stated. They are optional for a trend of this size against the stated error bars.

**Strongest reading.** As shown, the fitted width increases by about 0.2 meV with |D| for D < 0, and the peak energy changes by about 0.2 meV.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. 1(d)

### B-07: The peak is the nominally silent hBN ZO phonon, activated by moiré hybridization

**Claim (verbatim).** "we detect the nominally silent hexagonal boron nitride (hBN) out-of-plane optical (ZO) phonon as a pronounced absorption peak" (abstract)

**Internal evidence.** The energy matches the hBN out-of-plane optical branch at Γ: E0 = 101.93 meV, with references [33, 59-61]. The control device has no peak (B-02), and the D dependence (B-06) involves the graphene electrons. The paper calls the mode "nominally silent" and attributes its activity to moiré hybridization with EHPs (Fig. 1 caption). It does not discuss bulk hBN symmetry. In bulk hBN the out-of-plane optical branch at Γ gives an IR-silent mode and an IR-active (for E ∥ c) polar mode. The polar mode's LO frequency is 825 cm⁻¹ = 102.3 meV (C-013), within 0.4 meV of E0. Neither mode couples to in-plane light directly (B-03), so this does not contradict the assignment. It does mean that two routes are open: hybridization with in-plane EHP dipoles (the paper's), or direct coupling of the polar out-of-plane mode to out-of-plane field components (P-32).

**Literature.** The ZO energy is supported by [59] (ZO "≈103 meV", C-008), [60] (out-of-plane mode at "∼820 cm−1", C-009) and [61] (DFT Γ-point out-of-plane mode at 102.5 meV, C-010). [33] reports that "optically silent hBN phonons emerge in Raman spectra" through resonant coupling to WSe2 transitions (C-002, abstract), a precedent for interlayer activation. Hu et al. make the ~820 cm⁻¹ out-of-plane mode visible in graphene/hBN through graphene plasmon near fields, without a moiré (C-009). This is a demonstrated non-moiré route.

**Alternatives.** (i) Out-of-plane near fields at metal contacts, edges or graphene plasmons exciting the polar out-of-plane mode. The device in Fig. 1(a) has many contacts within a 3-µm region. (ii) An epsilon-near-zero response of hBN at its out-of-plane LO frequency, changing the local field and hence the photocurrent. The single moiréless control argues against both only if its geometry and doping match, which is not documented (B-02). The D dependence (B-06) argues for an electronic role, but a plasmon-mediated route would also depend on D and n.

**Standard practice.** A band assignment should consider all modes allowed near that energy and exclude the competing activation routes (P-29, P-30, P-32). For example: polarization dependence, an aligned versus non-aligned pair matched in hBN thickness and contacts, or a spatial map showing the signal is not localized at contacts.

**Strongest reading.** The feature is at the hBN out-of-plane optical phonon energy, appears in an aligned TLG/hBN device and not in one moiréless TLG device, and its width depends on D. That the mode is activated by moiré hybridization with EHPs, rather than by direct coupling of the polar out-of-plane mode to out-of-plane near fields, is the authors' interpretation and is not tested by a measurement in the main text.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c), p. 2-3; C-008; C-009; C-010; C-013
- **Would settle it:** a matched pair of aligned and non-aligned devices (same hBN thicknesses, contacts and gates) measured under identical conditions, with a spatial or polarization dependence that excludes contact and edge near fields

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05, B-06, B-07 (C-06, D-04, E-01, E-04)
- Registry changes made in this phase: none
