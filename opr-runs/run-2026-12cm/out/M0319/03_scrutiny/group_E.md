# Phase 3: Group E: Simulation

### E-01: no crystal field

**Claim (verbatim).** "since the crystal field splitting for the Gd3+ ions is smaller than the dipolar contribution" (§4, p. 7)

**Internal evidence.** The model has no single-ion term. The statement compares it with the dipolar contribution without numbers.

**Literature.** FMR on this compound gives easy-plane anisotropy K1 = −0.13 meV per Gd and argues it is what stabilizes the commensurate SkL [C-002]; a later neutron-based model also finds it important [C-006].

**Alternatives.** Part of the measured anisotropy may be dipolar. Estimate: nearest-neighbour dipole scale (µ0/4π)(7µB)²/r³ with r = 3.7 Å is (10⁻⁷ × (6.49×10⁻²³)²)/(5.07×10⁻²⁹) J = 8×10⁻²⁴ J = 0.05 meV. The lattice sum differs, but the quoted K1 is not obviously smaller.

**Standard practice.** Anisotropy terms should be stated and tested (P-20).

**Strongest reading.** Crystal-field effects are small compared with exchange for Gd³⁺; that they are negligible against dipolar anisotropy for the modelled phases is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §4; C-002
- **Would settle it:** The same simulation with K1 = −0.13 meV.
- **Summary:** A term reported as important for this compound is omitted on an unquantified comparison.

### E-02: RKKY parametrisation

**Check.** Eq. S3 with the quoted parameters gives J = 130 × 9.29/9.25⁴ = 0.165 meV at 3.7 Å, matching J1 = 0.16 meV; Fig. S2 shows the other points with visible offsets (second neighbour −0.04 vs curve about −0.065 meV).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The parameters reproduce the stated first coupling; the fit is rough elsewhere.

### E-03: further neighbours important

**Claim (verbatim).** "The calculations demonstrate the importance of further-neighbour couplings" (Abstract, p. 1)

**Internal evidence.** S2 reports that with one or two neighbour shells no transition occurs before saturation and that adding the third gives the transitions. No figure or table shows any truncated-model run.

**Literature.** A neutron-constrained model also uses inter-layer couplings [C-006].

**Alternatives.** The result could depend on the single set of A, k_xy, k_z and on the elastic model.

**Standard practice.** Convergence with neighbour number and parameter sensitivity are not shown (P-2, P-20).

**Strongest reading.** In this parameterisation the authors report that the third, out-of-plane neighbour is needed to obtain field-induced transitions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §4, S2
- **Would settle it:** Phase diagrams or M(H) for 2, 3 and 6 shells.
- **Summary:** Reported in text only, for one parameter set.

### E-04: dipole and third neighbour suffice

**Claim (verbatim).** "The classical dipole-dipole interaction as the sole anisotropic contribution and the influence of the third nearest neighbour are sufficient to stabilize both helical and SkL structures" (Abstract, p. 1)

**Internal evidence.** Fig. 6d shows a stepped region between about 0.75 and 2 T, which the text calls a commensurate triple-q state. No spin configuration, Fourier amplitudes, topological charge or energies are shown, so a skyrmion lattice is not demonstrated.

**Literature.** Published work on this compound finds several multi-q states, including meron crystals [C-006], and anisotropy-dependent competition with TC [C-002, C-003], so 'triple-q' is not by itself 'SkL'.

**Alternatives.** A triple-q state can have zero net topological charge.

**Standard practice.** P-19, P-20.

**Strongest reading.** The model, as reported, gives a single-q ground state and a triple-q state at intermediate field.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §4, S2, Fig. 6d
- **Would settle it:** The simulated spin texture and its topological charge per magnetic cell.
- **Summary:** Triple-q is reported; skyrmion character is not shown.

### E-05: propagation vector in model

**Claim (verbatim).** "a change in propagation vector, which is reflected also in the model calculation" (Abstract, p. 1)

**Internal evidence.** §4 states that the simulated q components are reduced from 0.27 in HE and F to 0.25 in the triple-q state, and S2 that the third-neighbour model gives each phase 'with the correct propagations'. No figure, table, magnetic supercell, q search or energy comparison is given, and how an incommensurate 0.27 was represented is not said.

**Literature.** The experimental change 0.272 → 0.25 is from REXS [C-002]; agreement with it is what the claim asserts.

**Alternatives.** A fixed simulation cell can impose the q values.

**Standard practice.** A q-optimisation over supercells should be shown (P-20).

**Strongest reading.** The authors report that their mean-field model gives q = 0.27 in HE and F and 0.25 in the triple-q state. That the model selects these values, rather than the chosen cell imposing them, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §4, p. 8 (no figure or table); S2; Abstract
- **Would settle it:** Free energy versus q (or supercell size) in each phase.
- **Summary:** The q values are reported in text only, without the calculation that would show them.

### E-06: general agreement

**Check.** Fig. 6 at 5 T: in-plane expansion and c contraction in both experiment and simulation. Sizes differ by a factor of about 2.5 (c: −14×10⁻⁵ vs −5.5×10⁻⁵ for H∥c), which is agreement in order of magnitude; simulated saturation is near 3.5 T against about 4.5 T measured along c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Signs and order of magnitude match.

### E-07: a-direction for H∥a*

**Check.** The measured a-axis rise below 0.5 T is the irreversible first-sweep step that §3.3 attributes to domain selection; a single-domain or different process in the model at 1–2 T is not shown to be the same effect. The simulation does give a ≠ a* for H∥a*.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.3, Fig. 6a,b
- **Would settle it:** Simulation with three q domains and a field history.
- **Summary:** In-plane anisotropy appears in both, but the features compared are not shown to correspond.

### E-08: fixed elastic constants

**Claim (verbatim).** "This discrepancy can be explained by our use of fixed elastic constants during the simulation." (§4, p. 8)

**Internal evidence.** S9 gives σ1+σ2+σ3 = 0 identically, because S1 assumes the Fermi wavevector scales inversely with length, so an isotropic strain leaves every J unchanged. With the elastic tensor of S8 (c11+c12+c13 = 307.6 GPa; c33+2c13 = 303.6 GPa) the volume response to such stress is near zero whatever the size of the constants. A measured ΔV of 2×10⁻⁵, comparable to the in-plane strains there, would need a change in the anisotropy of the constants, not only in their size.

**Literature.** The ultrasound support cites [5], a SrFeO3 paper without that role [C-010]; the GdRu2Si2 ultrasound paper reports anomalies [C-013], with no magnitude in its abstract. Its authors' effect size is not used here.

**Alternatives.** The zero may instead come from the scaling assumption for k_F, or from omitted terms (single-ion, biquadratic).

**Standard practice.** No trial with altered constants is shown (P-10).

**Strongest reading.** The model as built cannot produce a volume effect; why the experiment shows one is open. S3 itself raises a non-zero S9 and off-diagonal constants as alternatives and calls them beyond the simulation's scope, so rewording 'can be explained' changes no conclusion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. S8, S9; S1; S3
- **Would settle it:** Recompute with a volume-dependent k_F, and with the constants needed to reach 2×10⁻⁵.
- **Summary:** Fixed constants do not explain a zero that is built into the exchange model.

### E-09: shear stresses

**Check.** Volume change to first order is the trace of the strain (Eq. 2). In the hexagonal matrix of Eq. S6, which the model uses, shear stresses couple only to shear strains and cannot change the volume. S3 proposes added off-diagonal constants, which lower-symmetry states could have, but gives no value or volume calculation. A nonzero in-plane shear stress for saturated H∥c would also break hexagonal symmetry.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 2, S6
- **Would settle it:** The off-diagonal constants intended and the volume strain they give.
- **Summary:** No route from shear stress to volume is shown; the model tensor gives none.

### E-10: zero isotropic stress

**Check.** With Σσ = 0, an elastically isotropic (cubic) medium gives no volume strain, and unequal c-axis and basal compliance sums give a nonzero one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from Eqs. S6 and S9.

### E-11: free-energy analysis

**Claim (verbatim).** "A refined analysis of the free energy contribution of the propagations indeed confirms the presence of both intriguing phases, single-q ground state and triple-q phase" (§5, p. 9)

**Internal evidence.** No free-energy decomposition by propagation vector appears anywhere in the text, supplement or appendix.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Energies of competing states are the normal support (P-20).

**Strongest reading.** Nothing beyond E-04 is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §4, S1–S3, Appendix A (absent)
- **Would settle it:** The free energies of the competing q states against field.
- **Summary:** The analysis referred to is not presented.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
