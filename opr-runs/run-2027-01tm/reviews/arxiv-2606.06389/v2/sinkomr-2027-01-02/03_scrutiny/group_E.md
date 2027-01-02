# Scrutiny, group E: Berry-curvature-dipole mechanism

### E-01: BCD matches hole side

**Claim (verbatim).** "the band-filling dependence of the CPGE is qualitatively consistent with Berry curvature dipole (BCD) calculations in the presence of strain for negative fillings" (Sec. II, p. 2)

**Internal evidence.** Data on the hole side: positive for -1.5 < nu < 0, zero to -2.5, negative below, down to about -2 to -3 nA near -3.8. Calculation: positive peak at -0.4 for all angles; for gamma up to 105 deg it turns negative at -1.0 to -1.3, where the data are still positive; gamma = 120 deg turns negative near -2.7 and comes closest; all angles turn positive below -3.7, where the data are most negative. The y axis has no units and gamma is free.

**Literature.** The Hartree BCD method follows Pantaleón et al. (C-003).

**Alternatives.** Interband injection from remote bands at 0.8 eV would also give a filling-dependent response; it was not calculated.

**Standard practice.** Agreement should be judged at one stated angle fixed independently, with sign and magnitude (P-17).

**Strongest reading.** For an angle near 120 deg the sign pattern between about -3.7 and 0 resembles the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a,b
- **Would settle it:** Fix gamma from strain direction and device orientation, then compare including sign below -3.7.
- **Summary:** Resemblance is limited to part of the hole side and one choice of angle.

### E-02: Remarkable agreement

**Claim (verbatim).** "there is a remarkable qualitative agreement between such calculations and the observed CPGE, except in the range −2.5 ≤ ν ≤ −1.5, where the CPGE vanishes to a very high degree." (Sec. IV, p. 6)

**Internal evidence.** Fig. 1: for 0.3 < nu < 1 the data are positive and every calculated curve is negative; below -3.7 the signs are opposite; for gamma up to 105 deg they are also opposite between -1.5 and the curve's zero crossing (-1.0 to -1.3). These regions lie outside the excluded interval.

**Literature.** Not applicable.

**Alternatives.** Sec. II (p. 2) says a stronger background takes the positive-filling data all positive. That could answer the electron side, but no such background is modelled or subtracted, Sec. IV does not repeat the caveat, and it does not cover the mismatch below -3.7.

**Standard practice.** A quantitative comparison with one angle (P-17).

**Strongest reading.** Similar structure near nu = 0 (peak at negative filling, drop through zero).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1a,b
- **Would settle it:** Overlay data and one calculated curve on the same axis.
- **Summary:** The paper's own figure shows opposite signs outside the excluded range.

### E-03: Sign change at -2

**Claim (verbatim).** "The calculation also shows a sign change and a strong inflection centered near ν ≃ −2 for a broad range of effective dipole orientations." (Sec. II, p. 2)

**Internal evidence.** Read from the enlarged panel, the five curves at nu = -2 are flat plateaus of about -44, -28, -11, +7 and +25. None crosses zero between -2.5 and -1.5; zero crossings lie near -1.0 to -1.3, -2.7, -3.0 and -3.7. There is no strong inflection at -2.

**Literature.** Not applicable.

**Alternatives.** The authors may mean that over the angles gamma the hole-side sign change falls between about -1 and -3, around -2, with a wide flat region (Sec. IV, p. 6, says this). That describes a spread over angles, not a sign change and inflection of the calculation at -2.

**Standard practice.** Text and figure should agree (P-10).

**Strongest reading.** At -2 the calculated value is flat in filling and changes sign as gamma is varied.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Would settle it:** Correct the text or show the curves that have the feature.
- **Summary:** No plotted curve has a sign change or inflection near -2.

### E-04: Calculated response small at -2

**Check.** At nu = -2 the value is small only for gamma near 105 to 120 deg (-11, +7, against peaks of about 140); for 75 deg it is -44.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Would settle it:** State the angle used.
- **Summary:** Small only for some of the plotted angles.

### E-05: Interband cannot account

**Claim (verbatim).** "While this effect may dominate the positive fillings, it cannot account for the close correspondence between the calculation and the experiment for negative fillings." (Sec. IV, p. 5)

**Internal evidence.** No interband, injection or shift contribution is calculated, so there is nothing to compare with the BCD curves. The correspondence it relies on is partial (E-01).

**Literature.** At photon energies far above the Drude range, interband injection is the ordinary circular response; no source here excludes it.

**Alternatives.** Interband injection at 0.8 eV involving remote bands, which Sec. IV (p. 6) itself later calls likely substantial, there in discussing the zero plateau. Size check (assuming the 40 uW of Fig. 2b and about 4.6 % absorption): 1.4e13 absorbed photons per second, e times that is 2.3 uA, so 3 nA needs only a net 1.3e-3 effective charge transfer per absorbed photon, which an interband process could plausibly give.

**Standard practice.** Would need a full-band CPGE calculation (P-16).

**Strongest reading.** None beyond a hypothesis that a Fermi-surface term contributes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV, p. 5
- **Would settle it:** Calculation of the 0.8 eV injection current against filling.
- **Summary:** Interband mechanisms are not computed, so they are not excluded.

### E-06: Pumped population gives dc current

**Claim (verbatim).** "The product of the helicity-odd δfF and the Berry-curvature anomalous velocity yields a DC current proportional to ΩzF , or its dipole ∂k ΩzF" (Sec. IV, p. 5)

**Internal evidence.** S.22-S.23 define delta f(A) from Im[r r] and the intensity tensor: second order in the optical field and static over a cycle. Eq. (5) and S.28 multiply it by the anomalous velocity from E(t), oscillating at omega. A static distribution times an oscillating field averages to zero and is third order in the field. S3.d labels delta f(A) as the first-order term f(1) (before S.28), which would oscillate and could rectify, but a first-order term cannot be the second-order expression S.23.

**Literature.** Sodemann and Fu (C-009) get the dc dipole current from a distribution oscillating at omega, with factor tau/(1 + i omega tau).

**Alternatives.** That standard term does not need pumping. Its circular part goes as omega tau^2/(1 + (omega tau)^2), tending to 1/omega, independent of tau (C-009, which states this below the interband threshold). So the paper's S.20 factor 1/(1 + omega^2 tau^2) and its 'strong reduction' do not apply to the circular current. This is a route the paper does not use; see E-09.

**Standard practice.** A derivation with a dc observable and a magnitude in amperes (P-16).

**Strongest reading.** A helicity-dependent nonequilibrium population could exist, but not give a dc current this way. The equilibrium dipole can give one through the standard intraband term.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (5), (6), (S.23), (S.28); C-009
- **Would settle it:** Replace the pumped step by the second-order response (intraband plus interband) at 0.8 eV, with its size.
- **Summary:** A static population times an oscillating field has no dc part; the standard intraband term is a different route.

### E-07: Pumped BCD equals equilibrium BCD

**Claim (verbatim).** "in thermal equilibrium, only the chemical-potential shift piece survives, giving exactly the equilibrium BCD weighting" (SM S3.d, p. 16)

**Internal evidence.** S.21 defines the equilibrium dipole D = sum of integrals of f times the k-derivative of Omega. With delta f = (-df/de) delta mu, S.29 gives delta mu times the integral of (-df/de) d_k Omega, which equals delta mu dD/d mu, not delta mu D. A chemical-potential shift therefore follows the derivative of the equilibrium dipole with filling, so S.33 (pumped dipole proportional to D) does not follow. In addition, a thermalized distribution keeps no memory of helicity: delta mu could be helicity-odd only if total absorption differed between the two circular states, and the delta T term is dropped without argument.

**Literature.** None cited for this step.

**Alternatives.** A k-independent pumping kernel, which the SM mentions and itself judges unlikely at 0.8 eV.

**Standard practice.** The step should be derived (P-16).

**Strongest reading.** None for the proportionality to D from pumping. The standard intraband term (E-06) is proportional to D without it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (S.21), (S.29), (S.31), (S.32)
- **Would settle it:** Compare the data with dD/dnu, and supply a mechanism that keeps helicity through thermalization.
- **Summary:** The stated weighting gives dD/d mu, not D.

### E-08: C1 permits a dipole

**Check.** C1 has no symmetry operation that could force either in-plane component of the dipole to vanish.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Summary:** Direct consequence of group theory.

### E-09: Reveals a flat-band BCD

**Claim (verbatim).** "reveals a Berry curvature dipole intrinsic to the MATBG flat bands, activated by the symmetry lowering from heterostrain and the asymmetric hBN/WSe2 environment." (Abstract)

**Internal evidence.** A finite signal at most shows symmetry low enough to allow a dipole, which also allows interband circular currents. The paper's link from the 0.8 eV response to the dipole fails (E-06, E-07). The remaining support is a shape comparison with an uncalibrated calculation at a chosen angle that matches only part of the range (E-01 to E-04). Activation by strain and hBN/WSe2 is not tested: the model has no WSe2, strain is assumed at 0.3 %, and there is no comparison device.

**Literature.** The Hartree calculation (C-003) concerns low-frequency nonlinear Hall response; the authors of the experiment it models attribute their signal to skew scattering (C-004).

**Alternatives.** Defence: the standard intraband dipole current survives at 0.8 eV (E-06). Reviewer's estimate, R minus L: e^3 D E0^2/(2 hbar^2 omega), with 40 uW (Fig. 2b) on a 4.5 um spot (E0^2 = 1.9e9 V^2/m^2) and a 4.5 um width, gives about 1.3 nA per nm of D. Calculated D for strained TBG/hBN is of order 1 nm (C-003, a few angstrom per spin and valley). So a dipole term could plausibly be of the observed size; field factors in the stack and collection are ignored. Interband injection and shift currents, residual linear light and displacement field remain.

**Standard practice.** Isolating it needs a calculation with interband terms in absolute units, or a photon-energy dependence (P-8, P-16).

**Strongest reading.** A flat-band dipole is symmetry-allowed, plausibly large enough to contribute, and its calculated filling dependence resembles part of the hole-side data. This is a suggestion, as Sec. II (p. 2) words it, not a demonstration.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 3h; Eqs. (S.20)-(S.21), (S.32); C-009; C-003
- **Would settle it:** A full second-order calculation at 0.8 eV (intraband and interband) in nA with parameters fixed independently; photon-energy dependence.
- **Summary:** A flat-band dipole is a possible, partly consistent contribution; the data and the paper's mechanism do not isolate or reveal it.

### E-10: Hartree scale exceeds kBT

**Check.** Hartree shifts of tens of meV at these fillings are the scale of the cited calculations (C-003); kB x 10 K is 0.86 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-003
- **Summary:** Order of magnitude consistent with the cited work.

### E-11: Shift current cancels

**Claim (verbatim).** "the shift current, being helicity-even, cancels exactly in this difference, regardless of symmetry." (SM S3.a, p. 14)

**Internal evidence.** Reversing helicity reverses Im(E E*), so a circular shift current, where present, survives the R - L difference. The main text itself invokes a 'hybrid of interband BCD and shift-current mechanism' and lists a shift term in Eq. (4).

**Literature.** Ahn, Guo and Nagaosa (C-007) show that with time-reversal symmetry broken, circularly polarized light generates shift currents as well as injection currents; such currents vanish in PT-symmetric settings.

**Alternatives.** Not applicable.

**Standard practice.** The statement needs the time-reversal condition.

**Strongest reading.** For a time-reversal-symmetric state the shift current does not contribute to the helicity-odd part.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, p. 5; C-007
- **Would settle it:** State the assumption of time-reversal symmetry.
- **Summary:** Not true 'regardless of symmetry'.

### E-12: Long thermalization time

**Check.** Sec. II invokes a long thermalization time; S3.d requires the thermalization time to be much shorter than relaxation and recombination. No thermalization time is measured or estimated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 2; SM S3.d, p. 16
- **Would settle it:** State which time is long and estimate it.
- **Summary:** Main text and supplement state opposite requirements.

### E-13: Theory explained Duan experiment

**Check.** Pantaleón et al. state their Hartree model explains the large nonlinear Hall currents (C-003). The experiment's preprint attributes them to skew scattering and neglects the intrinsic dipole term (C-004), which the sentence does not say.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** Mention the competing interpretation.
- **Summary:** The theory paper says so; the experiment's authors reached a different mechanism.

### E-14: Hartree fails for photovoltage

**Check.** Fig. S2 is calculated at 10 K only, and S4.b says the measured photovoltage is captured well around neutrality and that the Hartree level can account for the overall behaviour. The main text says it fails at any temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, p. 6; SM S4.b, Fig. S2
- **Would settle it:** Show the calculation at 0.3 and 4.2 K on the data axes.
- **Summary:** Main text and supplement disagree, and only one temperature is calculated.

### E-15: Tensor component identities

**Check.** Eq. (2) makes eta antisymmetric in its last two indices, so eta_xyy = 0 and the second identity as printed sets eta_yyx to zero; eta_yyx = -eta_yxy is presumably meant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. (2); SM S4.b
- **Would settle it:** Correct the indices.
- **Summary:** An index is misprinted.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 7 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-06, E-07, E-09
- Registry changes made in this phase: none
