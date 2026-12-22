# Group E: Direction-resolved coupling and anharmonicity

### E-01: Hardening then softening

**Check.** HO N3 rises from 48.0 to about 55 cm-1 at 60 K and keeps rising to 56.4 cm-1 at 180-300 K; it does not soften. HO N6 and VO N3, N6 do turn over, between about 40 and 100 K. The dashed lines labelled 61 K in Fig. 7a,b sit near 82 K and 121 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7a,b
- **Would settle it:** Correct the text and the marker positions.
- **Summary:** HO N3 does not soften above the transition.

### E-02: Fitted coupling constants

**Claim (verbatim).** "The extracted effective mode-resolved e-ph coupling constant for N3 Raman mode is found to be (λ) ~ 10.44 (HO) and ~ 2.48 (VO)" (Sec. 2.6, p. 10)

**Internal evidence.** The tabulated values reproduce the curves (with the (1+2n) convention). λ is in cm-1: it is the amplitude of a tanh(ħω0/4k_BT) frequency shift, not a dimensionless coupling constant. HO and VO give the 'same' N3 at 48 and 58 cm-1 at 3.5 K but 56.4 and 57.1 cm-1 at 300 K.

**Literature.** Light polarisation enters Raman scattering through the Raman tensor, which sets intensity [C-016]; it does not change the frequency of a given zone-centre mode (elementary lattice dynamics). A difference of 10 cm-1 therefore means the two fits follow different spectral features or one is confounded. Ref. 48 attributes Raman changes in MoTe2 to an electron-phonon term in the self-energy [C-010]; its abstract does not give the fitting form. Earlier thin-flake work reports that all modes of this compound shift linearly down on warming [C-006].

**Alternatives.** The paper labels the very strong HO peak near 48 cm-1 at 3.5 K as N3 (Fig. S3a), and Fig. S4a shows a broad ridge running from it to 56 cm-1 at 300 K, so the authors can argue it is one mode. VO has no comparable strong peak there (Fig. S3a lists a broad folded mode Z'1 near 45 cm-1). The HO peak may therefore be a different, CDW-related excitation that merges with N3 on warming (hypothesis). Laser heating differences are a further, smaller possibility.

**Standard practice.** Joint fit of both polarisations with shared frequencies and widths (P-13).

**Strongest reading.** The HO low-frequency feature near 48 cm-1 moves toward 56 cm-1 on warming; its identity is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 7a, S3a, S4d, Tables S2-S3; C-016
- **Would settle it:** Fit HO and VO spectra at each temperature with common peak positions, including the 45-48 cm-1 feature as a separate peak.
- **Summary:** The fit parameters exist but do not measure a coupling constant of one mode along two axes.

### E-03: Comparison with strongly coupled systems

**Check.** Ref. 49 reports a dimensionless λ≈2.6 from optical spectra of R5Ir4Si10 [C-008]; the paper's λ is a frequency amplitude in cm-1, so the numbers cannot be compared. Ref. 39's abstract gives a dimensionless spin-phonon value of about 0.234 and was not read in full.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008; paper: Tables S2-S3
- **Would settle it:** Convert to a dimensionless λ (for example from linewidths) before comparing.
- **Summary:** A cm-1 amplitude is compared with dimensionless coupling constants.

### E-04: Fivefold anisotropy

**Claim (verbatim).** "e–ph coupling strength along intrachain b-axis exceeding five times than along interchain c-axis" (Abstract)

**Internal evidence.** The paper's own values give λ(HO)/λ(VO) = 10.44/2.48 = 4.21 for N3 and 5.25/1.84 = 2.85 for N6. With the quoted fit errors the N3 ratio is 4.2±0.6 and the N6 ratio 2.9±0.7. No mode gives more than five. The body says 'nearly five-fold'.

**Literature.** Polarisation enters through the Raman tensor [C-016]; it does not change a mode's self-energy (elementary lattice dynamics).

**Alternatives.** See E-02: the two orientations follow different features at low temperature.

**Standard practice.** A directional coupling needs a direction-resolved quantity, for example coupling of q along b against q along c; polarisation of a zone-centre probe does not provide it.

**Strongest reading.** No anisotropy factor of e-ph coupling is established.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Tables S2, S3
- **Would settle it:** Calculate or measure momentum-resolved coupling along b* and c*.
- **Summary:** The tabulated ratios are 4.2 and 2.9, not above five, and do not measure directional coupling.

### E-05: Anisotropic coupling in the bc plane

**Claim (verbatim).** "The nearly five-fold enhancement of λ along the b-axis relative to the c-axis provides clear evidence of highly anisotropic e-ph coupling within the bc-plane." (Sec. 2.6, p. 10)

**Internal evidence.** The inference equates light polarisation with the direction of the coupling. Both geometries probe the same zone-centre phonons with momentum fixed by backscattering.

**Literature.** Raman intensity anisotropy in this compound was reported before and discussed as electron-photon and electron-phonon effects [C-006]; that concerns intensities, not phonon self-energy of one mode.

**Alternatives.** Misassigned or overlapping peaks; heating that differs with polarisation; neither is excluded.

**Standard practice.** Shared-frequency fits and momentum-resolved probes.

**Strongest reading.** Raman intensities, including which weak modes are visible, depend strongly on polarisation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2.6, Figs. 4, 5a; C-016
- **Would settle it:** Same as E-02, plus momentum-resolved coupling.
- **Summary:** Polarisation-dependent fits of one Ag mode cannot give a directional coupling strength.

### E-06: Threefold anharmonicity along c

**Claim (verbatim).** "lattice anharmonicity is enhanced by threefold along c-axis" (Abstract)

**Internal evidence.** δ(VO)/δ(HO) is 0.29/0.098 = 3.0±1.4 for N3, but 0.54/0.839 = 0.64 for N6, the other mode analysed the same way. For N14, N16, N19 the ratios are 1.32, 1.21 and 1.31. The N3 HO δ has a 47% uncertainty.

**Literature.** δ, like λ, is a property of the phonon; polarisation enters only through the Raman tensor [C-016].

**Alternatives.** Differences between orientations reflect fit and peak-identification uncertainty: for N14, N16 and N19, whose HO and VO frequencies agree within 1 cm-1, the two δ values agree within about 1.6 combined standard errors. The authors could reply that δ is larger in VO for four of five modes; that does not give threefold, and is not a directional property of one mode.

**Standard practice.** All analysed modes should be reported together, with uncertainties.

**Strongest reading.** One of five fitted modes has a threefold larger δ in VO, with large uncertainty.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Tables S2, S3
- **Would settle it:** A joint polarisation fit, and calculated phonon lifetimes by direction of decay.
- **Summary:** The paper's other fitted modes show 1.2-1.3 times or less than one.

### E-07: Agreement with transport

**Check.** Ref. 13 reports that ρb/ρc rises rapidly at 60 K on cooling [C-007], consistent with a steeper fall of ρc. The sentence ends with 'interchain ρb', which should read intrachain. Transport anisotropy does not by itself test a Raman-derived coupling anisotropy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** Consistent with the source abstract.

### E-08: Comparison with PdS2 and PdTe2

**Check.** Ref. 50 is a calculation on pentagonal PdX2 monolayers [C-009]. Its abstract discusses direction-resolved thermal conductivity and high-order scattering but does not state that anharmonicity is larger along a distorted direction; the full text was not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** Read ref. 50's full text.
- **Summary:** The abstract does not settle what the paper cites it for.

### E-09: Linewidth maxima

**Check.** The fitted HO N3 width peaks at 12 cm-1 at 60 K. The next sentence, that N6 behaves similarly, is weaker: N6 peaks at 100-150 K. The N3 width peak is also what an unresolved pair of peaks fitted as one would give (see E-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c
- **Summary:** The fitted width does peak at 60 K.

### E-10: Fano asymmetry

**Claim (verbatim).** "The pronounced Fano asymmetry of the N3 mode, together with its temperature evolution shown in Supporting Information Figure S5a, provides strong evidence that this mode is coupled to the electronic continuum" (Sec. 2.6, p. 10)

**Internal evidence.** Fig. S5a fits one BWF peak in 35-60 cm-1. The line is nearly symmetric at 4 K (q=-8.9) and 300 K (q=-11), and broad and skewed at 60-100 K. The HO window also holds N2 (~36-44 cm-1) and the strong low-temperature feature near 48 cm-1.

**Literature.** No outside source settles this.

**Alternatives.** The paper's own Fig. S3a fits this HO window at 3.5 K with separate Lorentzians for N2 (about 44 cm-1) and N3 (about 48 cm-1), while Fig. S5a uses a single BWF line. A weak mode plus a strong neighbour losing intensity on warming gives the same skew; a sloping background does too. Neither is excluded.

**Standard practice.** Multi-peak fit with stated background and a comparison of models (P-17).

**Strongest reading.** The fitted line is asymmetric around the transition.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5a, S3a
- **Would settle it:** Compare a two-peak Lorentzian model with the single BWF fit, using both polarisations.
- **Summary:** Overlapping peaks are a ready explanation that is not excluded.

### E-11: Maximum of 1/|q|

**Check.** Fig. S5b peaks at 100 K (0.57); at 60 K it is 0.44. The maximum is about 40 K above the transition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5b
- **Would settle it:** State the maximum at about 100 K and explain it.
- **Summary:** The maximum is at 100 K, not near 61 K.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 4 Unsupported, 4 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05, E-06
- Registry changes made in this phase: none
