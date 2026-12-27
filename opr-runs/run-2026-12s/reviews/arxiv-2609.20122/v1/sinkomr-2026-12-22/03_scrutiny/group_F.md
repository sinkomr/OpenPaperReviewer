# Group F: First-principles spin model

### F-01: Nearest-neighbour exchange constants

**Claim (verbatim).** "yielding first-nearest-neighbor couplings of J1+ = −0.971 meV and J1− = −0.647 meV" (p. 5)

**Internal evidence.** The text assigns 0.971 meV (11.3 K) to in-sheet, parallel pairs and 0.647 meV (7.5 K) to inter-sheet, antiparallel pairs. The paper's own mode energy, 3.58 meV, is reproduced only with 0.971 meV on the antiparallel pairs (see F-05).

**Literature.** Pask et al. give antiparallel (adjacent-plane) neighbours the larger value: 12.3 vs 7.4 K (LDA), 21.3 vs 16.4 K (GGA), 10.0 vs 7.9 and 9.9 vs 7.5 K (semi-empirical) [C-004].

**Alternatives.** A genuine reversed ordering from a different calculation is possible but does not fit the quoted 3.58 meV.

**Standard practice.** P-2, P-16: bond lengths for each J1 would remove the ambiguity.

**Strongest reading.** The two magnitudes are reasonable; their labels appear exchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; paper: p. 5
- **Would settle it:** The bond length belonging to each J1.
- **Summary:** As labelled, the ordering contradicts earlier work and the paper's own mode energy.

### F-02: J2 value

**Check.** 0.892 meV = 10.4 K, within the 9.6–11 K semi-empirical values [C-004] [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-006
- **Summary:** Agrees with earlier determinations.

### F-03: Easy plane and SOC anisotropy

**Check.** The (111) easy plane is established [C-001]. The 19.6 µeV value cannot be checked: functional, U, code and cell are not given and Ref. 37 concerns another material [C-013].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-013
- **Would settle it:** Computational details and convergence tests.
- **Summary:** Method not documented.

### F-04: Dipolar energy

**Check.** The dominance of dipolar anisotropy in MnO is established [C-001] [C-007]; a lattice sum is routine.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-007
- **Summary:** Consistent with established work.

### F-05: Calculated mode frequencies

**Check.** Two-sublattice estimate: ħω = sqrt(2 E_E E_A), E_E = 6(J_anti + J2)S, E_A = 2K/S, K = 0.267 + 0.0196 meV, S = 5/2. With J_anti = 0.971 meV (the value the text calls in-sheet) this gives 3.580 meV, the quoted 3.58 meV; with J_anti = 0.647 meV, as labelled, 3.25 meV. So the quoted mode follows from the quoted numbers once the F-01 labels are exchanged, and (3.58 − 3.45)/3.45 = 3.8 %. The code, functional and U are not given, and the origin of the finite 0.122 THz lower mode is not explained (a note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Summary:** The upper mode is reproduced from the quoted parameters with the J1 labels exchanged.

### F-06: Gap set by dipolar interaction

**Check.** Dipolar origin of the MnO anisotropy is long established [C-001], and the paper's 0.267 versus 0.0196 meV supports it within its model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Matches established understanding.

### F-07: Transverse moment couples to THz field

**Check.** A finite AFMR net moment is what allows magnetic-dipole absorption in an antiferromagnet; absorption at this mode is observed [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Standard AFMR physics.

## Group F summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-01, F-05
- Registry changes made in this phase: none
