# Group F: Hole occupancy

### F-01: rotation between three and five holes

**Check.** From Table S9 the large-g axes of the 3- and 5-hole tensors are 68.0, 75.1, 70.2 and 82.6° apart in D1-D4; Table S6 gives 75.6° for D4 in a separate series.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S9, Table S6
- **Summary:** A large relative rotation appears in all four dots and in a repeat series.

### F-02: px and py attribution

**Claim (verbatim).** "We attribute this rotation to the distinct orbital characters of the two ground states, which are predominantly px - and py -type, respectively" (Sec. IV)

**Internal evidence.** Orbital character comes from a fitted single-particle model (SI 9), not a measurement. The model reproduces the rotation from that change.

**Literature.** [52] treats the out-of-plane g-factor and finds dependence on orbital state and hole number [C-006]; [53] reports occupancy-dependent drive efficiency with little change in g* [C-007]. Neither measures an in-plane axis rotation from orbital character.

**Alternatives.** Strain sampled by differently shaped wavefunctions, which SI 9 itself names as possible.

**Strongest reading.** An orbital change is a plausible explanation that a model can realize.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI 9; C-006; C-007
- **Would settle it:** excited-state spectroscopy with magnetic-field dependence identifying the orbital at 3 and 5 holes.
- **Summary:** The orbital assignment is model-inferred.

### F-03: model reproduces the sequence

**Claim (verbatim).** "A theoretical model of D4 with squeezed lateral confinement and a progressively larger dot as the hole number increases reproduces this behaviour: as holes are added, the ground state changes from s- to px - to py -type" (Sec. IV)

**Internal evidence.** The states are the lowest, first and second excited single-hole states, each in its own fitted potential (lengths 16×11, 24×22, 38×27 nm), so "ground state" means the state assigned to the unpaired hole. Eight fitted parameters (two shared, three pairs of lengths) against nine g-factors; eight within 5%. The five-hole gz needs near-degeneracy tuning (a change of 10^-4 in η changes gz by about 3%), which SI 9 states.

**Strongest reading.** A tuned single-particle model can accommodate the three tensors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 9, Fig. S20
- **Would settle it:** an interacting (configuration-interaction) calculation with fixed confinement.
- **Summary:** The model is nearly as flexible as the data and uses excited states of adjusted potentials.

### F-04: neighbours unchanged

**Check.** Loading D4 changes D4L's gz by 1.4% and azimuth by 0.6° (Table S7). Loading D3 changes D4's azimuth from 89.5(3) to 87.5(3)° and gy from 0.2847(8) to 0.2967(7) (Table S8): small but resolved. SI 6.2 reports all principal values within 5%. One vertical and one lateral pair.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables S7, S8
- **Would settle it:** stating the bound ("within a few percent and a few degrees").
- **Summary:** Neighbour changes are small but not zero, and two pairs were tested.

### F-05: misalignment approaching 45°

**Claim (verbatim).** "For an in-plane magnetic field, loading D4 from three to five holes increases β by up to 30◦, to values approaching 45◦" (Sec. IV)

**Internal evidence.** SI 6.3: in-plane β is 6.8-13.5° at three holes and 6.8-39.5° at five; 42.4° is the maximum over the full plotted range, not in plane. β is computed from the symmetric square roots of G, which SI 6.3 states "amounts to assuming" no relative rotation of the two spin bases. The main text omits this. Spectroscopy cannot fix that rotation, and no hopping measurement tests it. The D4 axis at fixed occupancy also changes between voltage settings (five holes: 96.3° in Table S6, 53.7° in Table S9), so β belongs to one setting.

**Literature.** Two shuttles give a π/2 rotation at 45° [7] [C-004].

**Alternatives.** A spin-orbit rotation during tunnelling through the barrier would change the effective hopping angle.

**Strongest reading.** Under the stated assumption, the measured G matrices give β up to about 40° in plane at five holes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI 6.3, Tables S6, S9; C-004
- **Would settle it:** diabatic vertical hopping oscillations between D4 and D4L at 3 and 5 holes, which give the angle directly.
- **Summary:** The angle rests on an unmeasured spin-basis assumption stated only in the SI.

### F-06: occupancy as a control method

**Claim (verbatim).** "tuning the hole occupancy of individual dots provides a hardware-efficient and independent means of controlling local g-tensor anisotropies. Applicable to both bilayer and planar devices" (Sec. IV)

**Internal evidence.** g-tensors change with occupancy and neighbours change little (F-01, F-04). Only upper-layer dots were loaded. No T2* or gate fidelity is given at three or five holes. Drive is shown: EDSR tracking at three and five holes gives the tensors, and Fig. S11e has a three-hole Rabi trace (0.581 MHz); the five-hole panel drives D4L. PSB contrast falls from 0.850 to 0.536 and 0.39. The D4 axis at a given occupancy varies with voltage setting by tens of degrees (Tables S6, S9; Fig. 3e), comparable to the occupancy effect, so the absolute axis is not set by occupancy alone (the 3-to-5-hole rotation itself recurs: 75.6° and 82.6°). It is a discrete setting. "Applicable to planar" is not tested.

**Literature.** Occupancy effects on driving are reported in planar germanium [53] [C-007].

**Alternatives.** Voltage retuning at fixed occupancy also rotates the axes; no comparison of the two knobs is made.

**Standard practice.** A control method is normally shown with the qubit's coherence or gate quality at the new setting (P-9).

**Strongest reading.** In this device, changing upper-dot occupancy between three and five holes strongly rotates the in-plane axes with little effect on neighbours.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Fig. S11, Tables S6-S9; C-007
- **Would settle it:** coherence, gate-fidelity and hopping data at three and five holes, and repeatability of the axis at fixed occupancy.
- **Summary:** A large local occupancy effect is shown; coherence at the new settings, an axis fixed by occupancy alone and planar use are not.

### F-07: thinner barrier would already allow gates

**Claim (verbatim).** "A thinner inter-layer SiGe barrier alone, which can be further engineered in strain and composition, would already allow single-qubit operations by baseband vertical hopping" (Sec. V)

**Internal evidence.** No thinner barrier is made or modelled. A thinner barrier also changes strain, wavefunction overlap and the g-tensors on which β depends; vertical hopping rotations are not measured here (Fig. S5 aims at adiabatic transfer).

**Literature.** [29] reports hopping-induced rotations between wells [C-002], which supports feasibility of the mechanism.

**Strongest reading.** A forecast that a thinner barrier would make vertical hopping easier.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V
- **Would settle it:** vertical hopping gates in a thinner-barrier stack, or a tunnel-coupling and g-tensor model of it.
- **Summary:** A forecast with no calculation or data for a thinner barrier.

## Group F summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-04, F-05
- Registry changes made in this phase: none
