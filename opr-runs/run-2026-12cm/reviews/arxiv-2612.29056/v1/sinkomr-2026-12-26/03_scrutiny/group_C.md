# Scrutiny, group C: Displacement field and interlayer hybridization

### C-01: Redshift at positive D

**Check.** Fig. 3b: σ+ falls from 1.7138 to 1.7081 eV and σ- from 1.7160 (D = 0) to 1.7106 eV (0.79 V/nm). Also in Fig. S2 spectra and sample 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: Fig. 4a; paper: Fig. S7a
- **Summary:** About 6 meV redshift by 0.8 V/nm in both helicities.

### C-02: Derivative grows negative, then partly recovers

**Check.** Lower curves of Fig. 3c: minimum -16 to -18 meV/(V/nm) at 0.60 V/nm, recovering to about -6 at 0.79. Derivative and smoothing method are not described (P-12), but the curvature is visible in Fig. 3b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Minimum of about -17 meV per V/nm at 0.6 V/nm.

### C-03: Evidence for enhanced spin-selective VB hybridization

**Claim (verbatim).** "The displacement-field-dependent exciton energies and valley-selective hole-filling signatures provide evidence for enhanced spin-selective valence-band hybridization" (Abstract; Results, p. 4)

**Internal evidence.** An exciton energy measures E_CB - E_VB - E_binding, so a redshift fixes none of the three terms alone; the paper assumes small binding-energy changes. The second leg, hole filling, is qualitative only, as the paper says (E-01, E-03).

**Literature.** Calculations predict gate tuning of the proximity exchange in WSe2/CrI3 [C-003, C-004, C-011], which makes the reading plausible. They do not test this device.

**Alternatives.** (a) Quadratic Stark shift of monolayer WSe2: the field inside a monolayer is below about 0.2 V/nm here, so a sub-meV effect is expected (reviewer's order-of-magnitude judgement, not verified). (b) D-dependent screening or charge in the CrI3, changing binding energy and gap: not tested. (c) CB hybridization changes: would blueshift, so does not explain the redshift.

**Standard practice.** A reference region without CrI3 under the same D sweep is the normal control (P-6); none is shown. (P-6, P-8, P-9, P-25)

**Authors' best reply.** The redshift onset moves with the middle-layer magnetization and ΔE is valley-selective, neither expected of an effect within WSe2; an upward CB shift would blueshift. This ties the response to CrI3, but not to a VB shift rather than a CrI3-state-dependent screening or binding energy; the abstract drops the binding-energy assumption stated on p. 4.

**Strongest reading.** The D dependence of E0 and ΔE is consistent with a growing valence-band hybridization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. 5; paper: Methods; C-003; C-004; C-011
- **Would settle it:** The same D sweep on WSe2 away from CrI3, and Rydberg-state or photocurrent/ARPES-type measurement separating binding energy from band edges.
- **Summary:** The redshift and larger ΔE are consistent with VB hybridization, but an exciton energy does not separate VB, CB and binding-energy shifts.

### C-04: Charge-transfer exciton and growing CB hybridization

**Claim (verbatim).** "while a higher energy resonance attributed to a charge-transfer exciton resonance suggests increasing conduction-band hybridization at larger displacement fields." (Abstract; Results, p. 4; Fig. 3a,d,e)

**Internal evidence.** The feature is a shoulder in Fig. 3a. Its fit is tightly bounded (E between 1.721 and 1.74 eV, width 3-12 meV, amplitude at most 0.15; Table S1) because, the SI says, it overlaps X0. Its fitted amplitude is non-zero at all D, 0.07 to 0.10 (σ+) and 0.05 to 0.085 (σ-). Its fitted energy and width against D are not shown.

**Literature.** The theory the assignment rests on [C-012] could not be opened in this run.

**Alternatives.** An excited or moiré-type state, a strain- or WS2-related second resonance, or lineshape misfit of a broadening X0 under a single shared Fano factor. None is tested.

**Authors' best reply.** The shoulder is visible in the raw spectrum (Fig. 3a), its amplitude rises at positive D and the wording is 'attributed' and 'suggests'. The hedge does not supply a test of the identity, and the paper states no such limitation.

**Standard practice.** An interlayer exciton has an out-of-plane dipole, so its energy should move with D by a large, linear amount. For a separation of order 0.7 nm and an interfacial field of order 0.1 V/nm this is tens of meV if the state were purely charge transfer, less when hybridized (reviewer's estimate). The E_CT(D) that would test this is not reported. (P-8, P-23, P-25)

**Strongest reading.** A weak resonance near 1.725 eV whose fitted amplitude rises at positive D is observed; its identity is a proposal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; paper: Fig. 3e; paper: Sec. S3 and Table S1; paper: Conclusion
- **Would settle it:** Plot E_CT and width against D with uncertainties, show fit residuals with and without the third resonance, and compare the slope with the predicted dipole.
- **Summary:** A weak higher-energy feature is fitted, but no measurement tests that it is a charge-transfer exciton.

### C-05: X0 loses and X_CT gains amplitude

**Check.** X0: σ+ 0.78 to 0.67, σ- 0.92 to 0.71 between D = 0 and 0.79 V/nm; X_CT: σ+ 0.081 to 0.095-0.10, σ- 0.058 to 0.081.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; paper: Fig. 3e
- **Summary:** The fitted amplitudes do what is stated; the X_CT change is small and noisy.

### C-06: Redistribution of spectral weight

**Claim (verbatim).** "These trends are consistent with a D-field-induced increase in CB hybridization that differs between the two valleys, accompanied by a redistribution of optical spectral weight between the two excitonic resonances." (Results, p. 4)

**Internal evidence.** Spectral weight depends on amplitude times width (and the Fano factor). X0 broadens at positive D (Results, p. 2), widths are not reported, and the X0 amplitude falls by 0.1-0.2 while X_CT rises by about 0.02.

**Literature.** No outside source is needed beyond those in the basis.

**Alternatives.** X0 broadening alone lowers its amplitude at constant weight.

**Standard practice.** Checklist P-4, P-23

**Strongest reading.** The two fitted amplitudes move in opposite directions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; paper: Sec. S3
- **Would settle it:** Report integrated oscillator strength of each resonance against D.
- **Summary:** Amplitudes alone are not spectral weight; widths are not shown and X0 loses several times what X_CT gains.

### C-07: Crossover to CB-dominated regime

**Claim (verbatim).** "Together, the evolution of the neutral exciton energy and the emergence of the charge-transfer exciton resonance suggest a crossover from a regime in which VB hybridization predominantly determines the D-field dependence of the exciton energy to one where CB hybridization becomes increasingly relevant." (Results, p. 5; Conclusion)

**Internal evidence.** The paper states that a slowing of the VB shift may also explain the recovery. The other leg is C-04.

**Literature.** No outside source is needed beyond those in the basis.

**Alternatives.** Saturation of the VB shift near a band anticrossing.

**Standard practice.** Checklist P-8, P-9

**Strongest reading.** The redshift slows above about 0.6 V/nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,e
- **Would settle it:** Independent measurement of the CB shift, for example electron-side filling thresholds or E_CT(D).
- **Summary:** The slope recovery has another cause the paper itself names, and the CT assignment is untested.

### C-08: FM alignment brings the redshift in at smaller D

**Claim (verbatim).** "Comparing antiferromagnetic and ferromagnetic interlayer alignment, we find that the pronounced valence band hybridization develops at smaller displacement fields in the ferromagnetic configuration" (Abstract; Results, pp. 5-6; Fig. 3c; Fig. S4)

**Internal evidence.** Fig. 3c and S4 show the offset in both helicities: derivative minima 0.61 V/nm (FM) and 0.75 V/nm (AFM), consistent with Fig. 3f. The observation is the earlier onset of the redshift; calling it valence-band hybridization inherits C-03 and is not judged here. The data are at B = 1.6 and 1.8 T; in Fig. 2a the forward sweep at 0.7 V/nm is not yet fully switched at 1.8 T, so the field history should be stated. The AFM curve at V_G = 1.3 V also has its minimum at 0.6 V/nm, so gate voltage moves it as much as magnetic order does.

**Literature.** No outside source is needed beyond those in the basis.

**Alternatives.** No ordinary alternative that the data leave open was found.

**Standard practice.** State the field history (P-2). (P-8, P-14, P-15)

**Strongest reading.** At V_G = 0 the FM redshift develops at smaller D than the AFM one.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; paper: Fig. S4; paper: Fig. 3f
- **Summary:** The FM redshift sets in earlier and its slope minimum is at about 0.6 against 0.75 V/nm; "valence band" is the reading judged in C-03.

### C-09: Internal order modifies the interlayer hybridization (suggestion)

**Claim (verbatim).** "suggesting that the internal magnetic order modifies the interlayer hybridization between WSe2 and CrI3 ." (Abstract)

**Internal evidence.** Follows from C-08 as a suggestion. The paper says the microscopic origin is not established.

**Literature.** Ref. 20 attributes order-dependent proximity splitting to order-dependent CrI3 band edges [C-001].

**Alternatives.** Order-dependent binding energy or screening; not excluded, hence only a suggestion.

**Standard practice.** Checklist P-8

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; paper: Results p. 5; C-001
- **Summary:** Stated as a suggestion, and a published second-order hopping picture for AFM versus FM CrI3 supports its plausibility.

### C-10: Two control parameters for the hybridization

**Claim (verbatim).** "our results identify two distinct control parameters for the interlayer hybridization in WSe2 /CrI3 heterostructures: (1) the electric displacement field, which continuously tunes the relative band alignment, and (2) the magnetic configuration of the CrI3 layers" (Results, p. 5)

**Internal evidence.** The preceding sentence says the data do not establish the microscopic origin of the shift.

**Literature.** No outside source is needed beyond those in the basis.

**Alternatives.** No ordinary alternative that the data leave open was found.

**Standard practice.** Checklist P-10

**Strongest reading.** D and the CrI3 configuration are two control parameters of the proximity-affected exciton energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 5
- **Would settle it:** As for C-03.
- **Summary:** D and magnetic order control the exciton energy; that they do so through hybridization is inferred, as the paper says just before.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-08, C-09
- Registry changes made in this phase: splits or merges, or none: none
