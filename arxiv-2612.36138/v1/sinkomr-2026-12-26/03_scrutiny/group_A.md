# Phase 3: Group A, Waveform design and theory

### A-01: MEOWs match steady planar extension in time

**Claim (verbatim).** "This new class of strain history (Eq. (2)), termed Modified-Exponential “Optimal Waveforms” (MEOWs), is designed to match the stress evolution of viscoelastic materials in time to steady planar extension, eliminating the need for “effective rates” of the material response" (Abstract)

**Internal evidence.** The inversion is correct for single-mode UCM (rederived from A4-A7). Fig. 2 shows it fails for FENE-CR at large strain. For the PIB fluid, the paper's own effective-rate definition (Fig. 1(b)), applied to σxy,p and N1 read from Fig. 4(c) with γ̇ from Eq. (A34), gives αeff/α ≈ 3.7, 3.8, 2.8, 1.9, 1.7 at ε = 6, 8, 10, 12, 16 (Wi = 2/3) and ≈ 2.8, 2.9, 2.2, 1.9, 1.7 at ε = 5-9 (Wi = 1). The reading is from a log axis (a second reading gave 1.6–3.6); errors of 0.1 decade do not bring the ratio to 1.

**Literature.** The effective rate γ̇σxy/∆σ is the projection of the deformation rate on the principal stress axis [C-002]; it is a kinematic identity and needs no closure.

**Alternatives.** A reading error in the digitized stresses: the ∆σ so read reproduces Fig. 4(d) to within about 15 %. Smoothing windows: much shorter than the 10-30 s runs. Solvent subtraction: αeff = α at ε = 6–16 would need ηs ≈ 0.68–0.73 Pa s instead of 0.58.

**Standard practice.** P-13 departs: the check the paper applies to theory in Fig. 1(b) is not applied to data. A rate-controlled extensional measurement would verify the rate or report its departure.

**Strongest reading.** For a fluid that obeys the chosen closure, the waveform keeps the principal-stress-axis rate at α. Without that, ∆σ/α is not the planar-extensional stress growth coefficient.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(b), Fig. 2, Fig. 4(c); C-002
- **Would settle it:** Report γ̇σxy,p/∆σ against ε for every MEOW run and show it equals α within a stated tolerance.
- **Summary:** Exact only for a material obeying the design closure; on the test fluid the computed effective rate is about 1.6-3.8 times the target.

### A-02: ∆σ/α is the extensional viscosity for all materials

**Claim (verbatim).** "Using our new closure approach, the transient extensional viscosity in response to this waveform collapses simply to the total principal stress divided by the (prescribed) constant Hencky strain rate for all viscoelastic materials: η+ = ∆σp/ε̇." (Abstract)

**Internal evidence.** Fig. 2(e) at ε = 10: MEOW ≈ 1.1×10⁴, FENE-CR planar ≈ 1×10³ Pa s; Fig. 2(f): ≈ 4×10⁵ against ≈ 2×10³. Re-simulated here: 1.10×10⁴ and 1.00×10³; 4.0×10⁵ and 1.8×10³ (in units of ηp). Sec. II A itself says the responses 'do deviate at large Hencky strains'.

**Literature.** No outside source needed.

**Alternatives.** Error of the approximate waveform: at Wi = 1 it is below 0.3 % in rate (recomputed), so the deviation is closure error.

**Standard practice.** P-8 departs: the abstract's 'all viscoelastic materials' is wider than Sec. II A.

**Strongest reading.** The relation holds for single-mode UCM, and approximately for other fluids while they stay close to it (Fig. 2, small strain or Wi ≤ 1/2).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(d-f), Sec. II A
- **Would settle it:** Restate for materials that obey the design closure, or show αeff = α for each material.
- **Summary:** The paper's own FENE-CR simulation gives ∆σ/α far above the planar result (about 11-fold at Wi=1, ε=10).

### A-03: MEOWs are less aggressive than exponential shear

**Claim (verbatim).** "MEOWs achieve a much less aggressive waveform than exponential shear" (Abstract; Fig. 1(c,d))

**Internal evidence.** At fixed ε the MEOW exponent is (2Wi−1)/(2Wi) < 1 for Wi > 1/2 and zero for Wi < 1/2, so the rate is lower than cosh ε. The difference is small at Wi = 5 (Fig. 3(b)).

**Literature.** Not needed.

**Alternatives.** None: this is a property of the prescribed function.

**Standard practice.** Complies.

**Strongest reading.** As written, for UCM-designed waveforms; large at Wi ≲ 1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. (4); the two waveforms merge at high Wi, as the paper states.

### A-04: UCM MEOW follows planar extension exactly

**Check.** Rederived; a forward UCM integration gives αeff/α = 1 to better than 0.01 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Rederived; a forward UCM integration gives αeff/α = 1 to better than 0.01 %.

### A-05: Exponential shear gives an unsteady extensional history

**Check.** Forward UCM integration gives effective Wi rising from 0.67 to 1.17, as plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Forward UCM integration gives effective Wi rising from 0.67 to 1.17, as plotted.

### A-06: Waveforms merge at high Wi

**Check.** Follows from Eq. (6): the stress-ratio exponent tends to 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. (6): the stress-ratio exponent tends to 2.

### A-07: Stress control implies backbone stretch-rate control

**Claim (verbatim).** "our approach of matching the stress evolution also directly implies that we are controlling the stretching rate along the polymer backbone axis (say, in viscoelastic polymer solutions)." (Sec. I)

**Internal evidence.** Coaxiality of stress and conformation holds for UCM, FENE-P and FENE-CR. It does not make the rate equal α when the measured stresses differ from those assumed (A-01).

**Literature.** [C-002] gives the rate along the stress axis from measured stresses.

**Alternatives.** Multimode spectrum (modes from 3.5 ms to 8.3 s, Table I): each mode has its own orientation and Wi, so no single backbone rate is controlled.

**Standard practice.** No conformation or orientation measurement is reported.

**Strongest reading.** For a single-mode closure-obeying fluid, the rate along the principal conformation axis is α.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-01
- **Basis:** paper: Fig. 4(c); C-002
- **Would settle it:** Measure the principal-axis rate (from stresses or from birefringence extinction angle) during MEOWs.
- **Summary:** Holds only if the closure describes the fluid; on the test fluid the principal-axis rate is not α.

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
