# Group C: Magnetoresistance, hopping and DOS

### C-01: Holds except that In2O3 region I positive MR grows with VGS

**Claim (verbatim).** "In regions I and II, the positive MR appears at high 𝐵𝐵 and is suppressed with increasing VGS, whereas only a negative MR occurs in region III" (p. 9, Fig. 4)

**Internal evidence.** Regions II and III behave as stated. In In2O3 region I (Fig. 4b) the 14 T MR rises from about 0.045 at -1.50 V to 0.145 at -1.36 V, and IZO region I (Fig. 4f) also rises with VGS.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Show B sweeps in both directions and state symmetrization (P-12).

**Strongest reading.** Positive high-field MR exists in I and II, is suppressed with VGS in II, and is absent in III.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,f
- **Would settle it:** Restrict the suppression statement to region II.
- **Summary:** Holds except that In2O3 region I positive MR grows with VGS.

### C-02: Sign and rough size fit weak localization, but no fit is shown

**Claim (verbatim).** "The MR in region III at high VGS can be well explained by the weak localization of free electrons" (p. 9)

**Internal evidence.** Negative cusp-like MR of -0.1 to -0.25 (Fig. 4d,h). No weak-localization formula, fit or phase-coherence length is given. An estimate, (e^2/2 pi^2 hbar) ln(B/Bphi) over sigma = e n mu at VGS = 3 V (n about 4e13 cm-2, mu about 70 cm2/Vs), gives 1.2e-5 S x 5 / 4.5e-4 S, about 0.14, the same order as observed.

**Literature.** Ref. 22 reports weak localization in ZnO nanoplates [C-009].

**Alternatives.** Electron-electron corrections or two-terminal contact contributions.

**Standard practice.** Fit with the Hikami-Larkin-Nagaoka form (P-7).

**Strongest reading.** The data are compatible with weak localization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,h; C-009
- **Would settle it:** A weak-localization fit with its phase-coherence length.
- **Summary:** Sign and rough size fit weak localization, but no fit is shown.

### C-03: Negative low-field MR occurs in all regimes

**Claim (verbatim).** "The sign and magnitude of MR are used as direct evidence to distinguish the dominating transport mechanisms between hopping conduction and free-electron conduction" (Abstract)

**Internal evidence.** The sign at low field is negative in all three regions (Fig. 4), so sign alone does not separate them. The high-field positive term appears at low gate voltage.

**Literature.** Ref. 20 treats negative MR from interference turning positive through orbital shrinkage in 2D hopping [C-001]. A 2D Mott study used both R(T) and the T^-1 scaling of the quadratic MR prefactor to identify the mechanism [C-002].

**Alternatives.** Classical two-carrier or inhomogeneity MR, contact MR in a two-terminal geometry, or spin effects also give positive MR; none is tested.

**Standard practice.** R(T) at fixed VGS and MR at several temperatures (P-19). MR is shown at 2 K only, although the abstract says various temperatures.

**Strongest reading.** At 2 K, a positive high-field MR at low VGS suggests localized transport.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001; C-002
- **Would settle it:** R(T) and MR(T) at fixed VGS in regions I and II.
- **Summary:** Negative low-field MR occurs in all regimes; only the high-field positive part differs, and no temperature law is tested.

### C-04: Suggested at 2 K in Hall bars

**Claim (verbatim).** "hopping conduction dominates the electron transport in the transition and subthreshold regions of OS transistors" (p. 3)

**Internal evidence.** MR is measured only at 2 K on Hall bars. The transition region and VTR are defined for 2 um transistors at 300 K (Fig. 5f). Nothing measures the transport mechanism at 300 K.

**Literature.** A percolation analysis of IGZO transport argues that hopping is unlikely to be the dominant mechanism in amorphous oxide semiconductors, arguing from the high mobilities measured [C-013]; it does not address 2 K subthreshold data.

**Alternatives.** Thermally activated band conduction with trapping at 300 K, the usual subthreshold picture; SS follows roughly the thermal slope above 150 K (Fig. 2c,d).

**Standard practice.** Temperature-dependent resistance analysis (P-19).

**Strongest reading.** At 2 K, low-gate-voltage transport in these Hall bars is consistent with hopping.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, 5f; C-013
- **Would settle it:** R(T) from 2 to 300 K at gate voltages in regions I and II.
- **Summary:** Suggested at 2 K in Hall bars; not tested for transistors at operating temperature.

### C-05: Avoiding loading is sound, but the two-terminal MR then includes contacts and VDS is not stated

**Claim (verbatim).** "so that the small subthreshold currents could be measured accurately without the loading effect of the lock-in amplifier input impedance" (p. 9, S4)

**Internal evidence.** Fig. S4 shows a two-terminal source-measure configuration. Transfer curves reach 3e-13 A/um smoothly.

**Literature.** Not needed.

**Alternatives.** Contact resistance and its field dependence, leakage, and non-ohmic hopping at finite VDS enter R(B).

**Standard practice.** State VDS, show I-V linearity and leakage (P-21).

**Strongest reading.** Small currents were read without lock-in loading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Would settle it:** State VDS and show ohmic I-V at 2 K.
- **Summary:** Avoiding loading is sound, but the two-terminal MR then includes contacts and VDS is not stated.

### C-06: Eq. 3 as printed equals -1 at B = 0, and eq. 6 carries a 3D exponent in a 2D analysis

**Claim (verbatim).** "The total MR is obtained by summing the two contributions" (p. 9, eqs. 2-6)

**Internal evidence.** Eq. 3 is -(2/pi) integral of ln[...] minus 1. At B = 0 the logarithm is zero, so Delta R/R(0) = -1, not 0. Eq. 6 has (T0/T)^(3/4), while T0 = 14/(DOS a^2) and rc ~ (T0/T)^(1/3) are two-dimensional. The orbital correction scales as rc^3 a / lB^4, so with rc ~ a (T0/T)^(1/(d+1)) the exponent is 3/(d+1): 1 in 2D, 3/4 in 3D.

**Literature.** A 2D Mott VRH study writes the quadratic MR with (T_Mott/T)^1 [C-002]. Ref. 20 is a 2D single-scatterer theory [C-001]; its equations were not available to check term by term.

**Alternatives.** Both may be transcription errors, with correct expressions used in the fit; the paper does not allow a check.

**Standard practice.** Give correct expressions and code (P-2, P-20).

**Strongest reading.** A sum of an interference term and a shrinkage term is a reasonable model; the printed formulas are not it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: eqs. 3 and 6; C-002
- **Would settle it:** Publish the fitting code.
- **Summary:** Eq. 3 as printed equals -1 at B = 0, and eq. 6 carries a 3D exponent in a 2D analysis.

### C-07: The fitted curves follow the plotted points, but those points do not match Fig. 4 at the stated gate voltages

**Claim (verbatim).** "the MR in regions I and II can be well described by the VRH-induced MR model based on the single-scattering-path approach" (p. 9, Fig. 5a,b)

**Internal evidence.** 14 T values, Fig. 5 'Experiments' against Fig. 4 at the same VGS. In2O3 (+-0.01): -0.8 V -0.175 vs -0.215; -1.0 V -0.075 vs -0.12; -1.2 V 0.08 vs 0.04; -1.4 V 0.21 vs 0.12; -1.5 V 0.085 vs 0.045. The points at -1.3 and -1.4 V (0.17, 0.21) exceed every curve in Fig. 4b,c (maximum 0.145). IZO region I (-1.8 to -2.0 V) agrees with Fig. 4f. The IZO points labelled -1.2 to -1.7 V disagree with Fig. 4g at those voltages (-1.2 V: +0.13 vs -0.22, also -0.22 in Fig. 4h), but at 10 and 14 T they coincide within 0.05 with the six Fig. 4g curves for -1.50 to -1.70 V (0.04 V steps). Near 3 T they lie up to 0.07 lower. This points to wrong gate-voltage labels in Fig. 5b, which the paper does not state.

**Literature.** Not applicable.

**Alternatives.** For IZO, mislabelling of Fig. 5b or of the Fig. 4g step. For In2O3, another sweep, device or processing; none is stated.

**Standard practice.** Fitted points are the measured points shown, under the same labels (P-6, P-13).

**Strongest reading.** A two-term curve with three free parameters follows the plotted MR(B) shapes in regions I and II, with visible residuals in IZO. The printed expressions (C-06) do not show that this curve is the stated model, and the labels and In2O3 values need correction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c,f,g,h against Fig. 5a,b
- **Would settle it:** Overlay the raw Fig. 4 curves and the fits at identical VGS, with the data files.
- **Summary:** Curve shapes are reproduced, but In2O3 points differ from Fig. 4 by up to 0.09 and six IZO gate-voltage labels appear wrong.

### C-08: The extraction is not shown to work: the printed model and the plotted parameters are inconsistent

**Claim (verbatim).** "we develop a subgap density of states (DOS) extraction method based on the MR measurements at low temperature, considering both the interference and orbital shrinkage effects" (Abstract)

**Internal evidence.** Three free parameters (a, DOS, V0) per curve, V0 never reported, no uncertainties or correlations. Plotted values in eq. 6 with T0 = 14/(kB DOS a^2) at 2 K and 14 T give Delta R/R of about 1e3 for IZO at its peak (DOS 7.4e13, a = 120 nm, T0 = 15 K) and about 85 for In2O3 (DOS 4.7e11, a = 9.5 nm), against measured MR of at most 2 and 0.25. For IZO the factor before (T0/T) is already 230, so changing the exponent does not remove the mismatch. The IZO peak also has rc/a about 1 (variable-range hopping needs rc much larger than a) and a far above the 6.9 nm magnetic length (outside weak field). Eqs. 3 and 6 are faulty as printed (C-06), and the IZO energy axis fails charge balance (C-11). The fitted data also differ from Fig. 4 (C-07).

**Literature.** Ref. 20 supports the physics of the two terms [C-001], not this inversion.

**Alternatives.** The fit may have used other expressions or prefactors than those printed; the paper gives none.

**Standard practice.** Validate on R(T), report all parameters, test uniqueness (P-14, P-19).

**Strongest reading.** A fitting procedure was proposed and its curves follow the plotted points; its outputs are not established as DOS or localization radius.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: eqs. 3 and 6, Fig. 5, eq. S6
- **Would settle it:** Publish the expressions actually fitted, report a, DOS, V0 with uncertainties, and check against R(T).
- **Summary:** The method is not shown to work: the plotted parameters are inconsistent with the printed model, and nothing independent validates the output.

### C-09: It rests on an unestablished extraction, and even the plotted values give 46x in total and 3x to 300x by energy

**Claim (verbatim).** "crystalline In2O3 exhibits a subgap DOS more than two orders of magnitude lower than that of amorphous IZO" (Abstract)

**Internal evidence.** Peak values give 7.5e13/4.7e11 = 160. The paper's integrated nHopping values give 9.2e12/2.0e11 = 46. At fixed energy the ratio read from Fig. 5c,d is about 3 to 6 near -0.55 to -0.5 eV, about 60 near -0.2 to -0.15 eV and about 300 at -0.33 eV. The values come from the unvalidated fits of C-08, and the IZO total exceeds what the gate can induce over the sweep (C-11).

**Literature.** Not applicable.

**Alternatives.** Different thickness (3 vs 8 nm) and composition also change the areal DOS.

**Standard practice.** An independent DOS measurement (P-9). The device SS values (Fig. 2c,d) are similar for both, with IZO slightly lower.

**Strongest reading.** IZO shows a much larger positive MR than In2O3 at low gate voltage; neither a DOS ratio nor its size is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: Fig. 5c,d, Fig. 2c,d
- **Would settle it:** DOS from an independent method (for example multi-frequency C-V) on the same stacks.
- **Summary:** It rests on an unestablished extraction, and even the plotted values give 46x in total and 3x to 300x by energy.

### C-10: The paper's own integrated values differ by a factor of 46

**Claim (verbatim).** "The total DOS in the IZO device is more than two orders of magnitude larger than that in the In2O3 device" (p. 11)

**Internal evidence.** Fig. 5c,d are annotated nHopping = 2.0e11 and 9.2e12 cm-2: ratio 46, not above 100.

**Literature.** Not applicable.

**Alternatives.** 'Total' may mean peak value (ratio 160); the text does not say so.

**Standard practice.** Define the compared quantity.

**Strongest reading.** Integrated values differ about 46-fold as extracted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c,d
- **Would settle it:** Replace with the integrated ratio or define 'total'.
- **Summary:** The paper's own integrated values differ by a factor of 46.

### C-11: For IZO the energy axis is inconsistent with eq. S6 and the plotted DOS

**Claim (verbatim).** "the DOS and the localization radius 𝑎𝑎 are obtained as functions of the energy 𝐸𝐸 − 𝐸𝐸𝐶𝐶" (p. 11, Fig. 5c-e, S6)

**Internal evidence.** Eq. S6 gives dVGS = d(psi_s) + (q/Cox) dN. For IZO, Fig. S5b spans VGS -2.0 to -1.2 V (0.8 V) and Fig. 5d spans -0.57 to -0.09 eV (0.48 eV). The plotted states, 9.2e12 cm-2, with q/Cox = 1 V per 0.85-1.0e13 cm-2 (slope of Fig. 3, same 8 nm HfO2), need 0.9-1.1 V, so 1.4-1.6 V in total against 0.8 V; the trapped charge alone exceeds the whole sweep. At the peak dVGS/dpsi_s should be 8-10, but the peak widths (0.23 V in Fig. S5b, 0.10 eV in Fig. 5d) give about 2.3. For In2O3 the trapped charge is negligible and the axes agree.

**Literature.** Not needed.

**Alternatives.** A different Cox or n0; n0 cancels in the differential and Cox would have to be about 3 times larger than the Hall slope implies.

**Standard practice.** Check charge balance (P-22).

**Strongest reading.** The DOS is known versus VGS at best.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: eq. S6, Fig. S5b, Fig. 5d, Fig. 3
- **Would settle it:** Recompute psi_s(VGS) from the extracted DOS and publish Cox and n0.
- **Summary:** For IZO the energy axis is inconsistent with eq. S6 and the plotted DOS.

### C-12: Curves follow the points but no parameters are given and the IZO shape is not evidently Gaussian

**Claim (verbatim).** "The extracted subgap DOS can be decomposed into two distinct components: an exponential tail component and a Gaussian tail component" (p. 11, Fig. 5c,d)

**Internal evidence.** Overlaid curves in Fig. 5c,d; no widths or amplitudes reported. The IZO curve above the peak has a long concave tail that a Gaussian plus constant (eq. S3) would not be expected to give.

**Literature.** Not needed.

**Alternatives.** Other functional forms.

**Standard practice.** Report parameters (P-17).

**Strongest reading.** The extracted points can be described piecewise by smooth functions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,d
- **Would settle it:** Tabulate the fit parameters and residuals.
- **Summary:** Curves follow the points but no parameters are given and the IZO shape is not evidently Gaussian.

### C-13: No calculation connects the extracted tail to the measured SS

**Claim (verbatim).** "The exponential tail is primarily responsible for the saturation of the SS at low temperature" (p. 11)

**Internal evidence.** No SS is computed from the extracted DOS. The extracted tail lies 0.3-0.8 eV below EC while SS saturation is usually set by the states near the band edge.

**Literature.** Ref. 11 relates low-temperature SS to band tails [C-006].

**Alternatives.** Shallow tail states near EC not probed here.

**Standard practice.** Compute SS from the DOS and compare.

**Strongest reading.** None beyond consistency with band tails in general.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,d, Fig. 2; C-006
- **Would settle it:** Simulate SS(T) from the extracted DOS.
- **Summary:** No calculation connects the extracted tail to the measured SS.

### C-14: The radii come from a fit that the paper's equations do not support

**Claim (verbatim).** "crystalline In2O3 exhibits a subgap DOS more than two orders of magnitude lower than that of amorphous IZO, together with a smaller localization radius of hopping sites" (Abstract (radius part))

**Internal evidence.** This block judges the localization-radius part; the DOS part is C-09. Fig. 5e gives 2-10 nm (In2O3) and 18-120 nm (IZO). See C-07 and C-08: with these values eq. 6 predicts MR far above the measured one (about 400 to 500 times at the DOS peaks). No uncertainties.

**Literature.** A hopping analysis of IGZO discusses a localization length of about 4.8 nm as already larger than expected for band-tail states [C-013].

**Alternatives.** Parameter compensation among a, DOS and V0.

**Standard practice.** Independent estimate of a from R(T) (P-19).

**Strongest reading.** No localization radius is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: Fig. 5e, eq. 6; C-013
- **Would settle it:** R(T) at fixed VGS combined with a corrected MR fit.
- **Summary:** The radii come from a fit that the paper's equations do not support.

### C-15: The radius is not established, and the cited work does not report extended hopping states in amorphous relative to crystalline oxide

**Claim (verbatim).** "the larger localization radius 𝑎𝑎 of the IZO device (Fig. 5(e)) indicates that the wave functions of the hopping states are more extended in the amorphous material" (p. 11)

**Internal evidence.** Rests on Fig. 5e. Radii up to 120 nm exceed the 8 nm channel 15-fold, and stronger disorder ordinarily gives shorter localization lengths; the paper does not address either.

**Literature.** Ref. 23 studies a-InGaZnO4 only and reports a strong-to-weak localization crossover and phase-coherence lengths up to 130 nm, not hopping localization radii [C-007].

**Alternatives.** Fit artefact; different carrier density relative to the mobility edge.

**Standard practice.** Independent determination of a.

**Strongest reading.** None beyond the fit output.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5e; C-007
- **Would settle it:** An independent localization length for both films.
- **Summary:** The radius is not established, and the cited work does not report extended hopping states in amorphous relative to crystalline oxide.

### C-16: Fewer mobility assumptions do not show accuracy

**Claim (verbatim).** "the subgap DOS obtained from the MR analysis is therefore expected to be more accurate than that inferred from the two-carrier fit of nHall" (p. 10-11)

**Internal evidence.** The two DOS results for IZO differ in shape (peak 4.9e13 near -0.38 eV in Fig. S3; 7.5e13 near -0.33 eV in Fig. 5d) and neither is checked against a third method.

**Literature.** Not applicable.

**Alternatives.** Either or both may be wrong.

**Standard practice.** Compare with a known reference.

**Strongest reading.** The MR route uses no mobility ratio.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3, Fig. 5d
- **Would settle it:** Validation against an independent DOS method.
- **Summary:** Fewer mobility assumptions do not show accuracy; no independent reference is compared.

## Group C summary

- Verdicts: 0 Supported, 7 Partially Supported, 6 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-08, C-09
- Registry changes made in this phase: none
