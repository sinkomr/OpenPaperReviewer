# Phase 3: Group D, KK interlayer-intralayer hybridization

### D-01: KK branch selection and hybridization

**Claim (verbatim).** "Polarization reversal also selects the momentum-direct KK interlayer-exciton branch that hybridizes with an intralayer exciton, producing history-dependent photoluminescence." (Abstract; Fig. 4)

**Internal evidence.** XL shows resonance-like shifts near -0.027 V/nm in BA and +0.027 V/nm in AB, and which one appears depends on sweep history (Fig. 4d). The reviewer's evaluation of Eq. (1) with g = 3.4 meV, |μ|/e = 0.64 nm and δ0 = -17.4 meV gives XL shifts of -0.25 meV at -0.10 V/nm, -1.7 meV at -0.035, +1.8 meV at -0.02 and +0.6 meV at 0, close to Fig. 4c. The slope corresponds to a full interlayer separation.

**Literature.** Comparable KK hybridization with 0.62-0.63 e·nm slopes is reported in MoSe2 [C-003] and trilayer MoS2 [C-006]; ref. 39 sees the anticrossing in R-stacked WSe2 for both field signs in a two-domain spot [C-007].

**Alternatives.** A doping or charge-transfer effect would not naturally give a field-odd dispersive shift that mirrors with polarization at a slope of one interlayer spacing.

**Standard practice.** No interlayer emission is seen directly (D-02). (P-7, P-10, P-18)

**Strongest reading.** Established: the branch is inferred from XL, and it switches with polarization.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** XL shifts are hysteretic, mirror-related and fit the model.

### D-02: Avoided crossing observed

**Claim (verbatim).** "We resolve this species when its Stark shift tunes it into resonance with the intralayer XL exciton, leading to hybridization" (p. 7, Fig. 4a,b)

**Internal evidence.** Only one energy is tracked. In the shaded window of Fig. 4c it passes continuously from about 1.685 to 1.688 eV. A resolved two-level crossing with g = 3.4 meV would instead show two branches at about 1.6838 and 1.6906 eV at resonance, 6.8 meV apart. Dashed lines in Fig. 4a,b are guides where no separate emission is visible.

**Literature.** Refs. 31 and 39 show the crossing in reflectance, where the interlayer branch is visible [C-003, C-007].

**Alternatives.** Linewidths comparable with 2g would merge the doublet into one broad peak, which a single-peak fit would report as a continuous centroid.

**Standard practice.** Two-peak fits or reflectance contrast through the resonance (P-18). (P-18)

**Strongest reading.** The interlayer state is detected through its effect on XL; the splitting is model-derived.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-c
- **Would settle it:** Reflectance contrast or two-peak fits across |E*|.
- **Summary:** A shift of XL is seen; no second branch or splitting is resolved.

### D-03: Model describes the XL energy

**Check.** Fig. 4c shows the curves for the BA segments, following the data within about 0.3 meV; the shaded window near resonance is excluded, as the caption states. Fig. 4d has no curves, so the AB fit is visible only through Section S4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** BA curves follow the data outside the excluded window.

### D-04: BA fit parameters

**Check.** The reviewer's evaluation of Eq. (1) with these values matches Fig. 4c (see D-01). Data only on one side of each resonance make δ0 and μ strongly correlated, consistent with their 33% uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values reproduce the plotted shifts.

### D-05: AB fit parameters

**Claim (verbatim).** "For AB, the corresponding values are g = 3.3 ± 0.5 meV" (p. 8, S4)

**Internal evidence.** No AB fit curve appears in Fig. 4. The values are close to the BA ones, as mirror symmetry would require.

**Literature.** None.

**Alternatives.** Not assessable.

**Standard practice.** Show the AB curves. (P-2)

**Strongest reading.** Plausible by symmetry.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Section S4.
- **Summary:** The AB fit is not shown.

### D-06: Dipole equals layer separation

**Check.** Consistent, though the interval 0.43-0.85 nm is wide. Similar values (0.62, 0.63 e·nm) are reported in refs. 37 and 31 [C-006, C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 0.64 ± 0.21 nm includes 0.65 nm.

### D-07: Characteristic field

**Check.** 17.4 meV / 0.64 e·nm = 0.027 V/nm, inside the excluded window of Fig. 4c. It is a consistency check of the fit against the same data, not an independent test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 17.4/0.64 = 27 mV/nm.

### D-08: Origin of weak coupling

**Claim (verbatim).** "The finite but weak coupling observed here likely arises from symmetry-breaking or higher-order processes, such as phonon-assisted coupling." (p. 8)

**Internal evidence.** Only the symmetry argument against direct coupling is given.

**Literature.** The K-valley selection rule in 3R bilayers supports the absence of direct conduction-conduction hopping [C-004]; phonon-assisted coupling is suggested, not established, in ref. 37 [C-006].

**Alternatives.** Local strain, disorder or residual twist.

**Standard practice.** A temperature or device dependence. (P-7)

**Strongest reading.** Coupling is weak; its origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Temperature dependence of g, or g across devices.
- **Summary:** No test of the proposed mechanisms.

### D-09: Switchable hybridization

**Check.** Refs. 31 and 37 report the hybridization [C-003, C-006]; ref. 37 also saw it change with a stacking switch in a trilayer. Ref. 39 reports it in R-stacked bilayer WSe2 itself [C-007], which this passage does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Cited reports exist; Fig. 4 shows the control.

### D-10: Level order at band alignment

**Claim (verbatim).** "with the interlayer-exciton energy lying between ϵXL and ϵXH" (p. 8, Fig. 4g)

**Internal evidence.** The sentence concerns the field at which IXμ+ = IXμ− (third panel of Fig. 4g). With the AB fit, IXμ− − XL = δ0 + |μ|E, and XH − XL is about 16 meV, so IXμ− lies between them only for E from 0.027 to about 0.052 V/nm. The two interlayer excitons become equal near valence-band alignment (E(iii-iv), dashed line at 0.090 V/nm), within about half the intralayer splitting, so roughly 0.08-0.10 V/nm (reviewer's estimate). There the fit gives IXμ− − XL of +33 to +48 meV, above XH.

**Literature.** A smaller binding energy of interlayer excitons [C-006] would put them above intralayer ones at aligned bands.

**Alternatives.** The linear fit may not extrapolate from the resonance to these fields.

**Standard practice.** Recompute the level diagram. (P-13)

**Strongest reading.** Interlayer excitons at their crossing lie above both intralayer excitons by the paper's fit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 4c,e,g
- **Would settle it:** A level-versus-field diagram from the fitted parameters.
- **Summary:** The paper's own fit, extrapolated, puts it above both XL and XH.

### D-11: High-field hybridization of XH

**Claim (verbatim).** "the enhanced XH intensity at high fields and anomalies in its energy and linewidth near" (p. 8, Fig. 4e,f)

**Internal evidence.** The XH linewidth peaks near +0.07 V/nm and the energy is lowest at 0.06-0.08 V/nm, not at 0.090. The paper offers hybridization only as a possibility, notes that the field differs from E(iii-iv), suggesting different binding energies, and notes the unexplained asymmetry. From its own AB fit, IXμ− reaches XH at E = E* + (XH − XL)/|μ| ≈ 0.027 + 0.016/0.64 = 0.052 V/nm (0.046-0.064 for |μ|/e = 0.85-0.43 nm).

**Literature.** None.

**Alternatives.** A crossing of IXμ− with XH displaced from the two-level estimate; doping or screening changes; the growth of XH intensity alone.

**Standard practice.** Fit XH with a two-level model (P-18). (P-7, P-18)

**Strongest reading.** XH has field-dependent energy and width anomalies at positive field; hybridization is a possibility, and the relevant crossing need not be the band-alignment field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 4e,f
- **Would settle it:** A two-level fit of XH at positive and negative fields.
- **Summary:** Anomalies are real; their link to E(iii-iv) is not shown.

### D-12: Why high-field hybridization is weak

**Claim (verbatim).** "electrons preferentially occupy the lower-energy Q valley, stabilizing QK excitons and suppressing the K-K hybridization channel." (p. 8)

**Internal evidence.** No calculation or measurement is given.

**Literature.** None cited.

**Alternatives.** Coupling strength between two exciton states is set by their matrix element and detuning. Valley relaxation changes populations, hence emission intensity, not the splitting (reviewer's reasoning). Alternatively the matrix element (valence-valence for XH with IXμ−) differs, or the resonance is at another field (D-11).

**Standard practice.** A model with rates or matrix elements. (P-7)

**Strongest reading.** The paper itself calls it a simplified picture that does not explain the asymmetry.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Matrix-element estimate or reflectance, which does not depend on relaxation.
- **Summary:** Level coupling does not depend on which valley photocarriers fill.

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
