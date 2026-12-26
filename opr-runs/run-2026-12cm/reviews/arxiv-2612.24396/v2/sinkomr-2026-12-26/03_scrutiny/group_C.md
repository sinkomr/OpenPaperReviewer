# Group C: Phase-reset dynamics

### C-01: V-shaped pattern

**Claim (verbatim).** "The band-mapped quasimomentum distribution develops a characteristic V-shaped branching pattern as the hold time increases." (p.1)

**Internal evidence.** Fig. 4(b) shows the weight moving to larger |p| at 4, 8, 12, 16 and 20 µs. The panel is five images drawn as columns, so the pattern is stepped, not continuous.

**Literature.** Not needed.

**Alternatives.** The two arms follow from band mapping, which places band n at both ±p; they are one excitation ladder, not two counter-moving wave packets. Heating would not give a narrow moving zone.

**Strongest reading.** The claim as an observation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Five images show the population moving to higher zones.

### C-02: band fractions oscillate

**Claim (verbatim).** "the population fractions of the lowest five bands oscillate as the hold time varies." (Abstract)

**Internal evidence.** Five hold times over 4–20 µs. s falls and stays near zero, g mostly rises, p, d and f each rise and fall once. No band turns more than once. The level differences at s = 80 give beat periods from about 19 µs (s–g) to 94 µs (f–g), so a band can turn more than once in this window; in the stated model d does (a dip near 7 µs, a peak near 18 µs), but the measured points do not resolve it. In the model s first returns appreciably (38%) only near 50 µs.

**Literature.** Not needed.

**Alternatives.** A single transfer up the band ladder, as from the acceleration of atoms in a displaced well, gives this data.

**Standard practice.** An oscillation claim needs at least one return over the measured range (P-7).

**Reply for the authors.** The rise and fall of p, d and f is the interference the model predicts, and p.4 says only that different bands dominate at different times. That supports non-monotonic coherent evolution; it does not show oscillation of five bands, since s falls and g mostly rises.

**Strongest reading.** The band fractions change non-monotonically, with population passing successively through p, d and f.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** hold times out to about 100 µs showing bands turning repeatedly.
- **Summary:** Each band turns at most once; non-monotonic transfer is shown, oscillation is not.

### C-03: consistent with the model

**Claim (verbatim).** "These oscillations are consistent with the mixed-state model" (Abstract)

**Internal evidence.** Under the stated model at the plotted times the sequence p, then d, then f appears, but later than measured: at 16 µs the model has d largest (46%) while the data have f (48%) and d 30%; at 20 µs the model has d 47%, f 32%, g 12% against 24%, 37%, 34%. The plotted curves agree with the data only because they are not the stated model at those times (C-04).

**Literature.** Not needed.

**Alternatives.** A deeper lattice (about 115 ER) or a longer true hold time (about 1.4×) would bring model and data together (rms about 5 points); the paper states neither.

**Strongest reading.** The model reproduces the order in which the bands fill, not their timing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Eqs. (2), B1, C1–C7, Fig. 4(c); recalculation in 05_methods.md
- **Would settle it:** the simulation code and a calibrated lattice depth and hold time.
- **Summary:** Qualitative agreement only, under the parameters stated.

### C-04: quantitative agreement, overlap above 94%

**Claim (verbatim).** "Fpop remains above 94% throughout the measured evolution, indicating good quantitative agreement between the experiment and the mixed-state model." (p.4)

**Internal evidence.** The recalculation (same code that reproduces the Fig. 3(c) curves) gives the Fig. 4(c) values at τhold = 0 (s 67, p 6, d 17, f 4, g 6%) but then runs slower than the plotted curves. All five plotted curves are reproduced, to about 1 point rms, by the model evaluated at 1.33 × τhold (figures/fig4c_overlay.png); at the stated times the rms difference is 12 points. Against the data, the stated model gives Fpop ≈ 0.99, 0.95, 0.90, 0.72, 0.90 at 4–20 µs, not above 0.94. The paper says the phase-reset simulation uses the original time without rescaling.

**Literature.** Not applicable.

**Alternatives.** A time factor of 1/0.9 = 1.11 gives Fpop 0.83 at 16 µs; a fixed switching delay of 1–3 µs gives 0.78–0.89 there. A depth near 115 ER would fit the data but contradicts s = 80 and fits the plotted curves less well than the time factor.

**Reply for the authors.** The plotted overlap (99.2 to 95.7%) does follow from the plotted points and curves, so the panel is internally consistent, and the curves might follow from a convention the text does not spell out. None was found: reversing the sign of φ, doubling or halving it, doubling the depth, changing τoff to 0 or 18 µs, using Eq. B3 or a pure s-band start, and dropping the five-band normalization do not reproduce them at the plotted times.

**Standard practice.** Depth calibration and model curves generated from the stated parameters (P-8, P-11).

**Strongest reading.** The data agree with a curve that is the model with an unstated time or parameter change.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (2), B1, C1–C7, Fig. 4(c), p.4; recalculation in 05_methods.md
- **Would settle it:** the Fig. 4 simulation code with its parameters and time grid.
- **Summary:** The plotted curves are not the stated model at the plotted times.

### C-05: smaller switching effect in phase reset

**Check.** No measurement or estimate. With holds of 4–20 µs a fixed 0.8 µs edge is not obviously negligible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4
- **Would settle it:** measured switching waveforms.
- **Summary:** Expectation stated without a test.

### C-06: model mechanism

**Check.** Eqs. C1–C7 are the standard expansion in the shifted-lattice eigenbasis and follow correctly; a recalculation implements them without change.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct description of the model.

### C-07: dynamics arise from interband coherences

**Claim (verbatim).** "These oscillations arise from the coherent evolution of interband components under the phase-shifted lattice Hamiltonian, with the accumulated relative phases revealed by resetting the lattice phase before band mapping." (Conclusion)

**Internal evidence.** With a static Hamiltonian during the hold, a mixture diagonal in its eigenbasis cannot change. The observed passage of population up to f and down again in p and d therefore needs off-diagonal terms, within single-particle physics.

**Literature.** Not needed: the argument is from the model in App. C.

**Alternatives.** Relaxation or heating would not move a narrow population successively through p, d and f in 20 µs. Classical phase-space motion in the displaced wells is the same coherence seen semiclassically. No echo or dephasing test is shown (P-5); it is not needed for this statement.

**Strongest reading.** The claim as written; the word "oscillations" is judged in C-02 and the timing in C-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Time dependence under a static Hamiltonian requires interband coherence.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
