# Phase 3: Group C, Thermal conductivity

### C-01: Normal state above Hc2

**Claim (verbatim).** "For fields above the corresponding upper critical fields, Hc2∥c ≃ 1 T and Hc2⊥c ≃ 14–16 T, in agreement with the values reported in Ref. [13], the curves become nearly field independent" (Sec. III.B, p. 3)

**Internal evidence.** H∥c: the 1 and 2 T curves coincide. H⊥c: κ/T at 0.3 K is 0.099, 0.102, 0.109 at 10, 12, 16 T, still rising by about 6 % over the last step.

**Literature.** Ribak et al. plot an in-plane Hc2 of about 17.5 T at 30 mK, falling roughly linearly with temperature (about 16 T at 0.3 K), so 14-16 T corresponds to the measured range only at its upper temperatures [C-003].

**Alternatives.** The residual rise may be vortex-state conduction, so that κ_n for H⊥c is slightly underestimated.

**Standard practice.** A normalizing normal state should be demonstrated (P-18).

**Strongest reading.** Out-of-plane the normal state is reached; in-plane it is approached to within several per cent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-003
- **Would settle it:** Resistivity on the transport crystal in both orientations at the fit temperatures.
- **Summary:** Holds for H∥c; in-plane, κ still rises a few per cent from 12 to 16 T and 16 T is at or just below the reported Hc2.

### C-02: Phonon term limited by mean free path

**Check.** With C_ph ∝ T³ and a roughly constant sound velocity, any other power law in κ_ph comes from l(T). Standard.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: III.B
- **Summary:** Follows from a T³ phonon heat capacity and the kinetic formula.

### C-03: Phenomenological decomposition

**Claim (verbatim).** "This model is used to separate the electronic linear term from the phonon background and should be viewed as a phenomenological transport decomposition" (Sec. III.B, p. 3)

**Internal evidence.** No parameter values, fit range or fit curves are given. Reviewer refit of digitized Fig. 2 with Eq. (2): α(H)/α_N reproduces Fig. 3a within about 0.07 for H∥c and 0.05 for H⊥c. b(H) changes strongly with the upper fit limit (it even turns negative for H⊥c below 0.4 K).

**Literature.** Wang et al. use a free power law in zero and low field and a linear form at high field [C-001].

**Alternatives.** Other phonon forms would move α(0).

**Standard practice.** Parameters and fit ranges are needed to repeat the analysis (P-2, P-15).

**Strongest reading.** The model is a usable description; its stated character as phenomenological is right.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), Fig. 3; reviewer refit
- **Would settle it:** Print η, λ, α, b, fit ranges and uncertainties, and show the fits on Fig. 2.
- **Summary:** The finite-field α values are robust to the fit range; b and the zero-field intercept are not, and no parameters are printed.

### C-04: Vanishing zero-field linear term

**Claim (verbatim).** "In zero magnetic field, the data extrapolate to a vanishing residual linear term within the experimental uncertainty." (Sec. III.B, p. 3; Abstract)

**Internal evidence.** No value or uncertainty of α(0) is printed; Fig. 3a puts both at zero. Reviewer free fits of κ/T = α + ηT^(λ-1) to the digitized zero-field curves, upper limits 0.3-1.0 K: H∥c gives -0.0001 to +0.0086 W K⁻² m⁻¹ (0 to 6 % of α_N ≈ 0.153); H⊥c gives +0.0017 to +0.0038 (2.3 to 5.5 % of α_N ≈ 0.069-0.075), positive for every range. Fit errors are a few 10⁻⁴, so the spread between ranges dominates. Fixing α = 0 also gives a fair but somewhat worse fit for H⊥c (rms 0.00044 against 0.00028 to 0.4 K).

**Literature.** Wang et al. obtain κ0/T = 24 ± 4 and 24 ± 3 µW K⁻² cm⁻¹ on two crystals (0.0024 W K⁻² m⁻¹), 2.3 and 2.7 % of normal, fitting below 0.4 K [C-001]. The paper's H⊥c values bracket this.

**Alternatives.** Intercept produced or removed by the choice of phonon law and fit window.

**Standard practice.** A claim of zero needs a printed upper bound from free fits (P-9, P-15).

**Strongest reading.** Any zero-field linear term is small, at most about 6 % of the normal-state value. That rules out a large nodal contribution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; reviewer refit; C-001
- **Would settle it:** Print κ0/T with uncertainty from free fits over several ranges, below 0.1 K if possible.
- **Summary:** The data allow κ0/T of zero to about 6 % of normal; 'vanishing' is narrower than that.

### C-05: Bound well below 2.5 %

**Claim (verbatim).** "placing an upper bound on any residual metallic heat-conduction channel that is well below the 2.5% normal-state value reported in Ref. [25]." (Sec. III.B, pp. 3-4)

**Internal evidence.** No bound is stated anywhere. See C-04: the refit does not exclude 2.5 % and, for H⊥c, gives 2.3-5.5 %.

**Literature.** Ref. 25 quotes 2.3-2.7 % with ±5 µW K⁻² cm⁻¹ experimental uncertainty [C-001].

**Alternatives.** Sample differences (1 % against 0.5 % Se) could give different true values.

**Standard practice.** An upper bound needs a number and its error budget.

**Strongest reading.** The data do not show a residual term smaller than that of Ref. 25.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 2; reviewer refit; C-001
- **Would settle it:** State the bound and its derivation; compare on the same fit law and range as Ref. 25.
- **Summary:** No bound is derived, and free fits of the paper's own zero-field data give values at the 2.5 % level.

### C-06: No itinerant channel from the residual states

**Claim (verbatim).** "Thus, the residual low-energy states do not form a detectable itinerant heat-conduction channel." (Abstract; Sec. III.B; IV)

**Internal evidence.** Depends on C-04. The specific-heat residual is at most about 0.17 γ and the κ intercept at most about 0.06 of normal, on different crystals; these are not incompatible once uncertainties are included.

**Literature.** Wang et al. conclude the opposite from a small finite intercept [C-001].

**Alternatives.** Localized residual states, or a normal fraction not connected across the crystal, would also conduct little.

**Standard practice.** The comparison of thermodynamic and transport residuals needs both bounded numerically.

**Strongest reading.** Residual states carry at most a few per cent of the normal-state heat current.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 2; reviewer refit; C-001
- **Would settle it:** As C-04, on the same crystal used for specific heat.
- **Summary:** Holds only as: no large itinerant channel; a few per cent of normal-state conduction is not excluded.

### C-07: Field dependence of b

**Claim (verbatim).** "In both field orientations, b(H) is negligible in zero field and grows as the superconducting state is suppressed by magnetic field" (Sec. III.B, p. 4)

**Internal evidence.** The text says zero-field data were fitted with b(0) = 0, so 'negligible in zero field' is an assumption. Fig. 3b nevertheless draws an error bar on the zero-field points. The growth with field appears in the reviewer's refit up to 1 K but not for all fit ranges.

**Literature.** Growth of phonon scattering by quasiparticles in the vortex state is noted by Wang et al. [C-001].

**Alternatives.** Parameter correlation between α, b and the fixed η, λ.

**Standard practice.** Fixed parameters should be called fixed.

**Strongest reading.** With b(0) fixed at zero, b increases towards the normal state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: III.B (b(0) = 0); Fig. 3b
- **Would settle it:** Show b from free fits and its dependence on fit range.
- **Summary:** b(0) = 0 is imposed, so only the growth is a result, and its size depends on the fit range.

### C-08: Figure 4 agrees qualitatively with alpha

**Check.** Both figures show the in-plane curve above the H∥c curve at equal H/Hc2, with the same ordering and saturation. How Fig. 4 was measured (field sweep) is not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 4
- **Summary:** Both show a slow rise for H∥c and a faster one in-plane.

### C-09: Rapid rise for H parallel c

**Claim (verbatim).** "For out-of-plane fields, H ∥ c, both quantities show a relatively rapid increase with field" (Sec. III.B, p. 4)

**Internal evidence.** Fig. 3a (H∥c, series α_⊥): α/α_N = 0.34 at H/Hc2 = 0.56, below the linear value 0.56; there is no point between 0 and that. Fig. 4: κ/κn at 300 mK is 0.30 at low field, 0.33 at H/Hc = 0.2 and 0.53 at 0.5, so the change from zero field is about 5 % at 0.2 and 33 % at 0.5.

**Literature.** Wang et al. give 0.25 at H/Hc2 ≈ 0.2 and 0.66 at 0.52, and describe their initial rise as slow [C-001].

**Strongest reply.** At 0.56 Hc2 the value 0.34 lies above the single-gap s-wave references replotted by Wang et al. (Nb near 0, dirty InBi about 0.2) [C-001], so it is 'relatively' rapid at mid-field. The text, however, speaks of fields well below Hc2, where Fig. 4 has moved about 5 % at 0.2 Hc2, against about 25 % for NbSe2.

**Alternatives.** A higher Hc2 on this crystal would not make the rise rapid at low field (the curve is concave upward).

**Standard practice.** Low-field points are what distinguish the cases (P-17).

**Strongest reading.** Electronic conduction for H∥c starts slowly and accelerates; it is not rapid well below Hc2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 4; C-001
- **Would settle it:** Measure κ(T) at several fields below 0.5 T and plot κ0/T against H.
- **Summary:** The H∥c curves rise more slowly than linearly, with no α point below about half of Hc2.

### C-10: Agreement with previous measurements for H parallel c

**Claim (verbatim).** "For out-of-plane fields, this response is broadly consistent with previous thermal-conductivity measurements" (Abstract; Sec. III.B; IV)

**Internal evidence.** Fig. 3a at H/Hc2 = 0.56 (0.5 T over 0.9 T): 0.34. The other points (0.95 at 1.0) agree with saturation at Hc2.

**Literature.** Wang et al. Fig. 4c: about 0.66 at H/Hc2 ≈ 0.52 (0.5 T over 0.96 T), and about 0.40 at 0.31 [C-001]. The difference is about a factor of two, well outside marker size.

**Alternatives.** Different Se content, crystal quality or analysis law could cause the difference; none is discussed.

**Standard practice.** An agreement claim should be shown by overlay.

**Strongest reading.** Both start near zero and reach the normal value near Hc2 ~1 T; the path between differs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-001
- **Would settle it:** Overlay the two data sets on one plot with each Hc2 stated.
- **Summary:** Agrees in ordering and saturation only; at half of Hc2 the recovery is about half that reported in Ref. 25.

### C-11: Resemblance to multigap behaviour

**Claim (verbatim).** "and with the behavior commonly associated with multigap nodeless superconductivity." (Abstract; Sec. III.B; IV)

**Internal evidence.** The H∥c curve is concave upward with no low-field shoulder (C-09).

**Literature.** Multiband superconductors such as NbSe2 show a fast rise at low field, a shoulder near Hc2/9 in κ0/T, while single-gap s-wave rises exponentially slowly [C-005]. The NbSe2 reference curve replotted by Wang et al. is near 0.6 at H/Hc2 = 0.5, above this paper's value; the dirty single-gap InBi curve is near 0.2 there, below it [C-001].

**Alternatives.** A single gap with moderate anisotropy or a dirty single-gap superconductor would give an intermediate curve.

**Standard practice.** A multigap reading needs the low-field region (P-17).

**Strongest reading.** The H∥c data are compatible with a nodeless gap, possibly with some gap variation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 4; C-005; C-001
- **Would settle it:** Low-field κ0/T points compared quantitatively with single-gap and two-gap references.
- **Summary:** The slow onset fits a nodeless gap; it does not by itself indicate multiple gaps.

### C-12: Electronic heat transport grows rapidly in field

**Claim (verbatim).** "In finite magnetic field, the electronic heat transport grows rapidly." (Abstract; IV)

**Internal evidence.** In-plane: κ/κn rises from 0.33 to 0.54 at H/Hc = 0.2 and 0.84 at 0.5 (Fig. 4). H∥c: 0.33 and 0.53 (C-09).

**Literature.** See C-10.

**Alternatives.** Not applicable.

**Standard practice.** The word rapid needs a reference scale; the usual one is linear in H/Hc2.

**Strongest reading.** Conduction recovers faster than linearly in-plane and slower than linearly for H∥c.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-09
- **Basis:** paper: Fig. 3a, Fig. 4
- **Would settle it:** Low-field κ0/T points for both orientations.
- **Summary:** True for in-plane fields on the H/Hc2 scale; not for H∥c.

### C-13: Steeper increase in-plane

**Claim (verbatim).** "The more surprising observation is that the increase is even steeper for in-plane fields." (Sec. III.B, p. 5; Abstract)

**Internal evidence.** At H/Hc2 = 0.5 the in-plane κ/κn is 0.84 against 0.53; the refit of α agrees. A larger in-plane Hc2 (17 T rather than 15.3 T) would make the in-plane curve steeper still.

**Literature.** No earlier in-plane κ data were found among the cited works.

**Alternatives.** The two orientations may be different crystals (A-03); a difference of this size is unlikely to come from that alone.

**Standard practice.** Fine for an observation.

**Strongest reading.** On reduced field, in-plane recovery is much faster than out-of-plane.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 3a
- **Summary:** Visible in both figures and not sensitive to plausible Hc2 values; the word 'even' inherits C-09.

### C-14: Beyond the standard multigap picture

**Claim (verbatim).** "This pronounced field-orientation dependence suggests that the finite-field quasiparticle response of 4Hb-TaS2 is more complicated than the standard multigap picture alone" (Sec. III.B, p. 5; Abstract; IV)

**Internal evidence.** Gap magnitudes alone do not depend on field direction, so the difference between orientations needs something else.

**Literature.** In-plane Hc2 far exceeds the Pauli limit and the material is quasi-two-dimensional [C-003], so the orbital-vortex picture behind the standard reference curves does not carry over to H⊥c.

**Alternatives.** Different crystals (A-03); spin and orbital depairing.

**Standard practice.** Suggestive wording matches the evidence.

**Strongest reading.** The anisotropy is not explained by gap magnitudes alone.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-003
- **Summary:** A hedged statement that the anisotropy needs more than gap magnitudes; candidates are listed, not tested.

## Group C summary

- Verdicts: 4 Supported, 8 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06
- Registry changes made in this phase: none
