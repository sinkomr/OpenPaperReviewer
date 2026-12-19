# Group A: Samples and structure

Re-read before this group: Sec. I (p. 1), Sec. II (p. 2), Table I, Fig. 1(b), Sec. IV (p. 7), S8.

### A-01: In-plane misfit of 1.6%

**Check.** With the values in S8, (2.978 − 3.027)/3.027 = −1.62%, which rounds to the stated 1.6%. The 45° rotation of bcc V on MgO(001) is the standard epitaxial relation; the statement is consistent across Sec. I, Fig. 1(a) and S8. Ref. [1] (C-009) could not be opened, but the number follows from the values the paper gives.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Elastic prediction c = 3.078 Å

**Check.** Recomputed from Eq. (S4): c = 3.027 + (2 × 120.2/231.0) × (3.027 − 2.978) = 3.027 + 1.0407 × 0.049 = 3.078 Å. The abstract of Ref. [51] (C-004) gives 4.2 K values C11 = 237.0 GPa and C12 = 122.0 GPa; with those, c = 3.0774 Å, the same to within 0.001 Å, so the choice of room-temperature constants does not matter.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Out-of-plane expansion of the 90 Å film beyond the elastic prediction

**Claim (verbatim).** "The 122 Å film has this value within 0.002 Å [Table I and Fig. 1(b)], whereas the measured c of the 90 Å film exceeds it by 0.021 Å, and that of the thinner films by up to 0.124 Å." (Sec. IV, p. 7)

**Internal evidence.** Table I gives c = 3.080 (122 Å), 3.099 (90 Å), 3.202 (75 Å). Differences from 3.078 Å: 0.002, 0.021, 0.124 Å, as stated. Δc/aV column recomputed: 1.75%, 2.38%, 5.78%, 2.05%, 3.63% for 122, 90, 75, 58, 49 Å; all agree. Fig. 1(b) shows the same points. No uncertainty is given for c, and the diffraction scans are not shown here (they are in Ref. [1], which could not be opened). The size of the excess can be put in instrumental terms: for the V(002) reflection with Cu Kα (θ ≈ 30°), a 0.68% change in d corresponds to a 2θ shift of about 2 tanθ × 0.0068 ≈ 0.0078 rad ≈ 0.45°. That is large compared with ordinary specimen-displacement errors, so the excess is unlikely to be an alignment artefact, though this is the reviewer's estimate and assumes Cu Kα, which the paper does not state.

**Literature.** Ref. [1] (C-009) is the only source of the series data and was not reachable. The paper itself notes that films of similar thickness differ in c by up to 0.055 Å [1], so the 90 Å excess (0.021 Å) is within the series' sample-to-sample scatter.

**Alternatives.** (1) Measurement error in c: not quantified, but see the 2θ estimate above. (2) Partial relaxation: would lower c, not raise it, so it cannot produce an excess. (3) Interstitial impurities such as hydrogen or oxygen: argued against only by NRA on a different film (A-07). (4) Sample-to-sample scatter rather than a thickness effect: acknowledged by the paper. The abstract's wording ("together with an out-of-plane expansion") states a co-occurrence, not a cause, and that is what is shown.

**Standard practice.** P-36 (2θ calibration, displacement) and P-21 (uncertainty) are not addressed; P-34 (in-plane parameter) is not measured, as the paper says. For the claim as written, the missing calibration matters less because the excess is large in angle.

**Strongest reading.** The single 90 Å film has c about 0.02 Å above the coherent-elastic value, and the 122 Å film matches that value. The measurement uncertainty is not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 1(b), Sec. IV p. 7

### A-04: Laue oscillations as evidence of coherent growth

**Claim (verbatim).** "the Laue oscillations of the V(002) reflection, clear up to 122 Å and absent at 197 Å and above, are evidence of coherent growth below a critical thickness of 122–197 Å [1]." (Sec. IV, p. 7)

**Internal evidence.** No diffraction data are shown in this paper; the statement rests on Ref. [1], which could not be opened (C-009). S8 states "The in-plane lattice parameter was not measured".

**Literature.** Not checked: the only source is unreachable.

**Alternatives.** Laue (thickness) fringes show that the diffracting crystal is coherent through the film thickness with smooth interfaces. They do not by themselves show that the film is pseudomorphic with the substrate in the plane; a relaxed film can also show fringes. In-plane lock to the substrate needs an off-specular measurement (reciprocal-space map or in-plane scan).

**Standard practice.** P-34 and P-37 ask for in-plane and out-of-plane parameters, or more than a symmetric scan, for a strain-state claim. Neither is offered.

**Strongest reading.** Fringes up to 122 Å (as reported from [1]) indicate structurally coherent films through their thickness; coherence with the substrate lattice is inferred, not measured. For the main argument this matters little: if the films were partly relaxed, the elastic prediction would be lower than 3.078 Å and the excess of the 90 Å film larger, so A-03 does not depend on it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV p. 7, S8; C-009
- **Would settle it:** a reciprocal-space map around an asymmetric reflection (e.g. V(103) or (112)) of the 90 and 122 Å films, giving the in-plane parameter.

### A-05: RRR decreases monotonically with the excess expansion

**Check.** From Table I, excess c − 3.078 Å and RRR: 122 Å (0.002, 5.8), 58 Å (0.011, 4.6), 90 Å (0.021, 3.2), 49 Å (0.059, 2.3), 75 Å (0.124, 2.0). Ordered by excess, RRR falls monotonically, as stated. With five films this is a rank correlation of −1; it describes these five films, one per thickness.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: Excess expansion accompanied by stronger electron scattering

**Claim (verbatim).** "The excess expansion is accompanied by stronger electron scattering." (Sec. IV, p. 7)

**Internal evidence.** A-05 shows the correlation. The RRR is that of the V/Pd bilayer (Table I caption, S2), so part of the residual resistance comes from the Pd cap. S2 argues that with Matthiessen's rule and the bulk-Pd phonon term the V layers alone have a higher RRR and the order between 122 and 90 Å is kept. The 58 Å film breaks the thickness ordering (smaller excess than 75 and 90 Å, higher RRR), which separates the correlation from thickness alone in one case.

**Alternatives.** Thickness-dependent boundary scattering (Fuchs-Sondheimer) lowers RRR in thinner films, and thickness and excess expansion are correlated in four of five films. The 58 Å film is the one counterexample, so the separation rests on a single film.

**Standard practice.** P-49 (relate variation to measured properties) is addressed; P-48 (independent replicates) is not, which is a limit stated by the paper itself ("sample-to-sample scatter").

**Strongest reading.** In these five films, larger excess expansion goes with lower bilayer RRR, including one film that does not follow the thickness trend. The word "accompanied" claims no more than that.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, S2

### A-07: No hydrogen found by NRA in a 73 Å film

**Claim (verbatim).** "no hydrogen was found by nuclear reaction analysis in a 73 Å film of this series [1]." (Sec. IV, p. 7)

**Internal evidence.** No data, detection limit or depth profile are given in this paper. The film analysed (73 Å) is not one of the five transport films in Table I.

**Literature.** Ref. [1] (C-009) is a Master's thesis that could not be reached in this run.

**Alternatives.** Not applicable to a citation claim; but its use in the argument (to set aside hydrogen as the cause of the excess expansion of the 90 Å film) relies on transferring the result from a different film, without a stated detection limit.

**Standard practice.** P-33 asks for composition measured on the films whose properties are reported. Here it was measured on a sibling film.

**Strongest reading.** The paper reports that its own thesis source found no hydrogen in one film of the series; the content could not be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV p. 7; C-009
- **Would settle it:** the NRA spectrum and detection limit, preferably measured on the 90 and 122 Å films themselves.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
