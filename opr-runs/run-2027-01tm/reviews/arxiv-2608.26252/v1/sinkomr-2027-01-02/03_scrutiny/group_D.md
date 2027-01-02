# Phase 3: Group D, Calculations

### D-01: Field-driven valley-selective transition

**Claim (verbatim).** "We explain this behavior using both Hofstadter and orbital Zeeman calculations, which show that a moderate magnetic field drives a valley-selective topological transition." (Abstract)

**Internal evidence.** The orbital Zeeman phase diagram (Figs. 4A, S26) shows a transition in one valley at field Bc that depends on θ; the Hofstadter Wannier diagrams contain a C = −6 gap with equal valley Chern numbers. The closing itself is shown by the Zeeman model; the Hofstadter results show the resulting gap. Bc vanishes near θ = 1.793°; at the device angle 1.79 ± 0.02° it can be from about 0 to about 6 T (read from Fig. 4A), and Fig. 4B uses 1.77°. The paper states the angle sensitivity. Theory code is on request and no parameter study of (wAA, wAB, λMDT) is shown.

**Literature.** The strong-coupling Chern numbers ±(1, −2) match Refs. [1], [3] [C-003, C-004].

**Alternatives.** Interaction-driven order is not included; the paper says so.

**Standard practice.** Independent check of gap Chern numbers (P-26): Sec. S7 assigns them by tracing Středa lines, not from eigenstates.

**Strongest reading.** As written, as a statement about single-particle models near 1.8°.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4A, S26, 3D
- **Summary:** Both calculations contain the C = −6 state; the transition is explicit in the Zeeman model.

### D-02: Matched Chern numbers per flavor

**Claim (verbatim).** "Above the transition, the total Chern number of the occupied states in each spin-valley flavor becomes identical across neighboring domains, and the domain-wall modes can become gapped." (Abstract)

**Internal evidence.** With remote contributions ±1/2 and central values −2 (K) and −1 (K′) in h-HTG, each valley has −3/2 per spin; C2z swaps valleys between domains, so both domains match and C = 4 × (−3/2) = −6. Matching removes the topological requirement for wall modes; the wording "can" does not claim they are gapped.

**Literature.** Consistent with the half-integer bookkeeping of Refs. [3], [9].

**Alternatives.** Not applicable.

**Standard practice.** A domain-wall spectrum would show whether they do gap (not needed for "can").

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1; Fig. 4B
- **Summary:** Chern bookkeeping checks out.

### D-03: Angle range of the gap

**Check.** The C = −6 line is present at 1.75°, 1.79° and 1.90° (Figs. S19–S21); at 1.69° it appears only between about 12 and 17 T (Fig. S18), consistent with a lower edge near 1.7°. Only discrete angles were computed. The energy axes of Figs. S16–S21 read eV where meV is evidently meant (Fig. 3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S18–S21
- **Summary:** The computed angles bracket the stated range.

### D-04: Calculated against measured gaps

**Claim (verbatim).** "The calculated Cs = −3 gap sizes are 0.8 and 1.4 meV at 3 T and 5.5 T, respectively. These values are consistently smaller and grow more slowly with field than what we observe experimentally (Fig. S6)." (pp. 4–5)

**Internal evidence.** The calculated values are shown as stated. The experimental side is the fits of B-06 at densities off the C = −6 line, so the comparison is not established.

**Literature.** Not needed.

**Alternatives.** See B-06.

**Standard practice.** Compare like with like.

**Strongest reading.** The model gives gaps of order 1 meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-06
- **Basis:** paper: Fig. S6; p. 3
- **Would settle it:** Gaps refitted on the C = −6 line.
- **Summary:** The measured values compared against are not shown to belong to this gap.

## Group D summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
