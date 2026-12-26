# Phase 3, group D: Interpretation

### D-01: The second line is an out-of-phase AFM exchange mode

**Claim (verbatim).** "Frequency-dependent analysis within a coupled-layer resonance model associates this branch with an out-of-phase collective response characterized by an effective antiferromagnetic interlayer exchange field." (Abstract)

**Internal evidence.** Evidence is a linear second branch offset from the main one. A one-parameter offset always fits such a branch, so the fit does not test the model. The out-of-phase mode has no coupling to a uniform drive (C-03).

**Literature.** The interlayer coupling measured by neutron scattering is ferromagnetic [C-001, C-002]. Orientation-dependent resonance shifts are standard for easy-axis ferromagnets [C-012].

**Alternatives.** Candidate, a hypothesis of this review: a piece of the same material with c ⊥ H (flake, fold or edge). For a thin plate with in-plane field, ω² = γ²H(H − HA), so H = HA/2 + √(HA²/4 + (ω/γ)²). Using only HA = 100/28.69 − Hr1 from the main line at 100 GHz this predicts 3.64, 3.68, 3.77, 3.89, 3.96, 4.07, 4.08, 4.15 T at 50, 45, 39, 33, 28, 22, 19, 6 K against measured Hr2 of 3.65, 3.66, 3.83, 3.88, 3.93, 3.97, 4.00, 4.08 T (mean absolute difference 0.05 T). Against frequency at 19 K with HA = 0.95 to 1.11 T and γ from either branch, the rms difference is 0.09 to 0.20 T, and the high-field offset at zero frequency is +HA/2 ≈ 0.47 to 0.55 T against +0.60 T fitted. It would also explain why the line separates from Hr1 only when HA grows. See figures/hr2_vs_tilted_piece.png. Assumptions: isotropic g, a plate-like piece with the same demagnetizing field, and exact c ⊥ H; other angles give fields between Hr1 and this value. The match needs an angle near 90°: with HA = 1.11 T at 100 GHz the field is 0.09 T lower at 80°, 0.19 T lower at 75° and 0.65 T lower at 60°. Independently of the main line, hard-axis magnetization saturates near 1.5 T at 2 K [C-001, C-009], which would put such a line near 4.3 T, 0.2 T above Hr2 at 6 K. The agreement does not show that such a piece was present.

**Authors' likely reply.** The line recurs in samples of other thickness (p. 3; not shown, B-03), and a weak line could come from a weakly allowed mode at surfaces or stacking faults. Neither is demonstrated.

**Standard practice.** Angular dependence, orientation check and a second crystal (P-13); intensity of the mode (P-12). (checklist P-5, P-8, P-12, P-13, P-15)

**Strongest reading.** A second branch with the same γ lies about 1.6 T above the main resonance at 19 K. Its origin is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-06, C-03
- **Basis:** paper: Eqs. 1–5, Figs. 2–4; C-001; C-003; C-009
- **Would settle it:** Rotate a single X-ray-verified crystal: an interlayer mode stays tied to the crystal axis of one lattice, while a misoriented piece gives a line that exchanges position with the main one as the angle goes to 90°.
- **Summary:** The mode is symmetry-silent in the model used, and an orientation effect that puts a line near the same fields is not excluded.

### D-02: Value of the exchange field

**Claim (verbatim).** "From the fit, the exchange field is estimated to be HE = −0.76 T, corresponding to an exchange energy of −0.09 meV." (Sec. III, p. 5; Conclusion)

**Internal evidence.** −0.76 T is half the difference of the extrapolated intercepts; half the measured separation is 0.81 T, the Fig. 4 value at 19 K. No uncertainty is given. 0.09 meV is gµB|HE| for g ≈ 2, an energy per spin-1/2 moment, not a bond exchange constant J.

**Literature.** Neutron scattering gives a nearest interlayer coupling of −0.730(96) meV, ferromagnetic in that paper's sign convention [C-001]; a second study fits Jc1 = 0.07 and Jc2 = 0.06 meV, ferromagnetic, with one and nine neighbours [C-002]. Both give nearly the same total per spin (1 × 0.730 meV; 1 × 0.07 + 9 × 0.06 = 0.61 meV). With 2S = 3 that is 2.2 and 1.8 meV between in-phase and alternating layers, or about 19 and 16 T at g = 2, against 2|HE| = 1.52 T and with the opposite sign. The measured c-axis dispersion in [C-001] reaches about 2.3 meV.

**Alternatives.** The alternative of D-01 gives the same number with no interlayer coupling: the separation would be about 1.5 HA.

**Standard practice.** An uncertainty and a comparison with the neutron values (P-2, P-15). (checklist P-2, P-9, P-15)

**Strongest reading.** The number describes a line separation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Figs. 3, 4; C-001; C-002
- **Would settle it:** Establish the mode (D-01), then reconcile with the neutron dispersion along [00L].
- **Summary:** It is half a line separation whose meaning as exchange is not established, and it has the opposite sign to neutron-scattering couplings.

### D-03: Positive intercept as a threshold field

**Claim (verbatim).** "Extrapolation of the fitted branch intercepts the magnetic-field axis at a finite positive value of ∼ 0.5 T, indicating that the system remains in an off-resonance state below this threshold field." (Sec. III, p. 5)

**Internal evidence.** The fit gives +0.60 T. In Eq. 5 the intercept is 2|HE| − HA; a positive value means ω² < 0 for the out-of-phase mode at smaller H, so the aligned state would not be the ground state there and the layers would cant. The extrapolation also runs from data at 4 T and above.

**Literature.** Magnetization at 2 K shows ferromagnetic behaviour with almost zero coercivity and saturation near 0.4 T [C-006].

**Alternatives.** An in-plane-field branch of the kind in D-01 has a high-field asymptote with a positive intercept, HA/2, and needs no threshold.

**Standard practice.** Low-field data or M–H showing a transition (P-14). (checklist P-14)

**Strongest reading.** A linear extrapolation of the high-field branch crosses zero frequency near 0.6 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 4, 5; C-006
- **Would settle it:** M–H along c with fine field steps below 1 T, and resonance below 90 GHz.
- **Summary:** Read in the paper's model, it means the aligned state is unstable below about 0.6 T, which magnetometry of this ferromagnet does not show.

### D-04: Opposite shift shows competition with anisotropy

**Claim (verbatim).** "the opposite shift of Hr2 relative to Hr1 indicates that the interlayer exchange field competes with the magnetic anisotropy field." (Sec. III, p. 3)

**Internal evidence.** Fig. 2 shows Hr1 falling and Hr2 rising.

**Literature.** Orientation-dependent shifts of opposite sign are reported for easy-axis layered ferromagnets [C-012].

**Alternatives.** With H ∥ c the line moves down as HA grows; with H ⊥ c it moves up. No exchange is needed.

**Standard practice.** Excluding orientation (P-13). (checklist P-5)

**Strongest reading.** The two lines move in opposite directions on cooling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 2
- **Would settle it:** As for D-01.
- **Summary:** Opposite shifts with cooling are also what anisotropy alone gives for the two field orientations.

### D-05: Linearity and constant separation support weak AFM coupling

**Claim (verbatim).** "the out-of-phase mode remains linear, and the mode separation stays nearly constant at 2HE (∼ 1.52T). This behavior further supports that CrSiTe3 resides in a predominantly ferromagnetic state with a finite but subdominant interlayer antiferromagnetic exchange component." (Sec. III, p. 5)

**Internal evidence.** A two-sublattice q = 0 mode depends on the sum of the interlayer couplings. A net AFM sum would make the zero-field ground state AFM unless anisotropy overcame it; with 2|HE| > HA (1.52 against 0.94 T) it does not.

**Literature.** Neutron scattering finds ferromagnetic interlayer coupling [C-001, C-002] and magnetometry a soft ferromagnet [C-006]. The statement that no field-dependent canting is measurable is cited to [15], which reports 2 K magnetization and structure but no canting measurement [C-009].

**Alternatives.** A misoriented piece also gives nearly parallel linear branches at high field.

**Standard practice.** A ground-state energy consistent with the fitted HE and HA (P-14). (checklist P-14, P-15)

**Strongest reading.** The branches are linear.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3; C-001; C-006; C-009
- **Would settle it:** Show a spin Hamiltonian that gives both a FM ground state and the observed branch.
- **Summary:** Linear, parallel branches do not discriminate between explanations, and a uniform mode senses only the net coupling.

### D-06: Both fields grow on cooling

**Claim (verbatim).** "Likewise, the antiferromagnetic interlayer exchange field also increases upon cooling." (Sec. III, p. 5; Fig. 4; Conclusion)

**Internal evidence.** HE in Fig. 4 equals −(Hr2 − Hr1)/2 at every temperature (for example 0.465/2 = 0.23 T at 50 K and 1.81/2 = 0.90 T at 6 K), and HA equals 100/28.69 − Hr1. The separation does grow. At 6 K the Hr1 error bar of ±0.12 T implies at least ±0.06 T on half the separation, larger than the plotted one.

**Literature.** No outside source is needed.

**Alternatives.** A line from a misoriented piece would separate by about 1.5 HA, so the growth follows HA.

**Standard practice.** An independent determination (P-8). (checklist P-2, P-8)

**Strongest reading.** The separation of the two lines grows on cooling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Figs. 2, 4
- **Would settle it:** As for D-01.
- **Summary:** Fig. 4's HE is half the line separation of Fig. 2, not an independent quantity.

### D-07: Anisotropy above TC

**Check.** HA = 0.30 T at 50 K from the Hr1 shift. Neutron scattering finds in-plane correlations far above TC [C-001]. The shift includes a demagnetizing contribution from the induced magnetization.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4; C-001
- **Summary:** The main line is shifted from its paramagnetic position well above TC, as short-range order predicts.

### D-08: An AFM component is revealed and quantified

**Claim (verbatim).** "The present study, however, directly reveals and quantifies that a non-negligible interlayer AFM component remains active" (Sec. III, p. 5; Abstract; title)

**Internal evidence.** The only experimental evidence is the second line.

**Literature.** Neutron studies give ferromagnetic interlayer terms [C-001, C-002]; an optics study associates the lattice change near 60 K with ferromagnetic interlayer correlations [C-008].

**Alternatives.** See D-01.

**Standard practice.** A second, independent line of evidence (P-8). (checklist P-8, P-12, P-15)

**Strongest reading.** No AFM interlayer component is established by these data. This does not show that none exists among the individual exchange paths.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01, D-02
- **Basis:** paper: Figs. 2, 3; C-001; C-002; C-003
- **Would settle it:** As for D-01, plus neutron dispersion along [00L] fitted with several interlayer terms.
- **Summary:** It rests wholly on the unestablished mode assignment, and prior measurements give ferromagnetic interlayer coupling.

### D-09: AFM component responsible for the dimensional crossover

**Claim (verbatim).** "and is likely responsible for the recently established crossover from two-dimensional short-range correlations to three-dimensional long-range magnetic order." (Sec. III, p. 5)

**Internal evidence.** The statement is not supported by any calculation or measurement in the paper.

**Literature.** The optics study that identified the crossover attributes it to the onset of ferromagnetic interlayer correlations [C-008].

**Alternatives.** The net ferromagnetic interlayer coupling is the ordinary driver.

**Standard practice.** A calculation of TC or of correlations with and without the term (P-7). (checklist P-7)

**Strongest reading.** Interlayer coupling of some kind is needed for 3D order.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: p. 5; C-008
- **Would settle it:** A spin-model calculation relating the individual couplings to the crossover.
- **Summary:** No evidence links a subdominant AFM term to ferromagnetic 3D order; the cited crossover work ties it to FM interlayer correlations.

### D-10: Proximity to an A-type antiferromagnet

**Claim (verbatim).** "CrSiTe3 can be viewed as a forced-ferromagnetic system in close proximity to an A-type antiferromagnetic or synthetic antiferromagnetic state" (Sec. III, p. 5)

**Internal evidence.** No energy difference between FM and AFM stacking is measured.

**Literature.** Zero coercivity and saturation near 0.4 T along c [C-006] and ferromagnetic interlayer coupling [C-001, C-002]. A DFT study does find AF stacking lower in energy and calls this a contradiction with experiment [C-005].

**Alternatives.** A ferromagnet with weak FM interlayer coupling.

**Standard practice.** Ground-state energetics or a tuning experiment (P-14). (checklist P-14, P-15)

**Strongest reading.** The sign of the interlayer coupling is sensitive to calculation details.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: p. 5; C-001; C-006
- **Would settle it:** A measurement that drives the system toward AFM order, or neutron refinement of competing interlayer terms.
- **Summary:** Magnetometry shows a soft ferromagnet and neutrons a ferromagnetic interlayer coupling; no evidence of nearness to AFM order is given.

### D-11: The second line marks interlayer correlations

**Claim (verbatim).** "The appearance of Hr2 near 50 K therefore precedes TC and is more appropriately associated with the development of interlayer correlations in the dimensional-crossover regime" (Sec. III, p. 3)

**Internal evidence.** At 50 K the separation is 0.47 T and the second line is barely visible next to the broad main line.

**Literature.** Interlayer correlations near 60 K are reported [C-008], which makes the timing suggestive but not diagnostic.

**Alternatives.** Detection limit: a weak line under the tail of a broad one appears when the two separate.

**Standard practice.** Line-shape decomposition above 50 K (P-6). (checklist P-5)

**Strongest reading.** The line is resolved from about 50 K downward.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Figs. 1, 2
- **Would settle it:** Fits with a second component above 50 K with its intensity bounded.
- **Summary:** The line may only become resolvable there, as its separation from the much broader main line grows with HA.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 10 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-08
- Registry changes made in this phase: none
