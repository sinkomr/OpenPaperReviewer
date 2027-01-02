# Reference [15]: Li et al., IEEE Trans. Quantum Eng. 4 (2023)

**Why it is on the reading list.** High priority in Phase 1; main outside support for E-02 and C-09.

## 1. Record
Record check: matches. Notices on the source: none found.

## 2. Access
Level reached: full text. Read at: https://arxiv.org/pdf/2305.05502
Version read: arXiv:2305.05502v3, published version not opened.

## 3. What the source reports
- System: 15 Al resonators in a flip-chip processor.
- Method: conformal mapping for the line; 2D FEM capacitances for coupling; empirical end-correction coefficients for a circular coupling structure; kinetic inductance included (λ = 83 nm, Al).
- Main results: f_r within 2% of 3D FEM and measurement; Q_c within 20% of 3D FEM for h_s ≥ 7 µm; measured Q_c deviates -20% to +10%, attributed to impedance mismatch at wire bonds.
- Limitations stated: end correction fitted to 3D simulation; ground-plane effects.

Supporting quotation: "We achieve a discrepancy of less than 2% between designed and measured frequencies" (abstract).

## 4. How the paper uses it
| Passage (location) | What the paper says | Claim ids |
|---|---|---|
| Sec. I | needs 2D FEM and curve fitting; valid for round pads only | E-02 |
| Sec. III-B | its Q_c discrepancy is in the same range | C-09 |

## 5. Alignment
Same geometry class (flip-chip, λ/4, edge-coupled), same quantities. The source's 20% is a 2D-calculation versus 3D-FEM figure for h_s ≥ 7 µm, the same kind of comparison. Unlike this paper, the source adds kinetic inductance before comparing with measurement.

## 6. Citation verdict
Supports: the description of the method and its limits matches; "only valid" is stronger than the source, which fitted only a circular structure.

## 7. Consequence
None. Citation id: C-001.
