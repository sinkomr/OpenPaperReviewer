# Reference [16]: Prigozhin, Sokolovsky, Barrett, Zirka, "On the energy-based variational model for vector magnetic hysteresis", IEEE Trans. Magn. 52(12), 2016

**Why it is on the reading list.** High priority in Phase 1: the paper attributes the direct update (8) to it, and the verdicts on B-02, B-04 and B-05 (all first rated Major; see the Phase 7 re-rating in group_B.md) rest in part on it.

## 1. Record

Record check: matches (arXiv:1605.08748; first author, year and title agree; the IEEE journal record is DOI 10.1109/TMAG.2016.2599143 as found in OpenAlex; the paper's volume, issue and article numbers were not confirmed against the journal record).
Notices on the source: none found.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/1605.08748 (arXiv v1, 6 pages in the arXiv layout, downloaded 2026-12-19). The journal version was not opened, so the review relies on the arXiv text.

## 3. What the source reports

- System, material or population: the energy-based dry-friction vector hysteresis model of a non-oriented electrical steel; two-dimensional examples; one finite element simulation with eddy currents.
- Method: a variational formulation of the energy-based model with a closed convex set K of admissible irreversible fields; time discretization as a minimization of S(u) − m̌·u over K(t); an efficient solution by Newton iteration on an angle; comparison with the "usually employed" explicit approximation that turns the model into a play model.
- Conditions or regime: isotropic case in the main text, with an extension "to the anisotropic case" through K = {u : |k⁻¹u| ≤ 1} for a symmetric positive definite matrix k (Sec. II); an anisotropic numerical example with k = diag(71, 35.5) A/m and a rotating field (Fig. 3, bottom).
- Main results: for the anisotropic case, the flow rule is that "k ṁ has the direction of k⁻¹h_i" (Sec. II); the explicit radial approximation (their Eq. 13, written for a scalar k) "is less accurate" when the field amplitudes differ or the material is anisotropic; of the explicit approximation it says "in the general vectorial case it leads to an error that does not disappear as the time steps (external field increments) tend to zero" (Introduction); the first iterate of the scheme for the optimal direction is the direction of k⁻¹(ȟr − h).
- Limitations its authors state: 2D examples only; a simplified single-cell model is used as a building block for a composite model.

Supporting quotation: "We showed that this approximation is not a possible version of the dry friction law, as is typically assumed, but a replacement by an alternative assumption" (Conclusion).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "By just replacing κ by κ in (3), as done in [16], results in" (Sec. III-A, p. 2) | The direct replacement (8) is used in [16] | B-03 |
| Not mentioned in the paper | The anisotropic variational model with ellipsoidal K, and its first iterate (equal to Eq. 13) | B-02, B-04, B-05 |
| "...the VPM [15]" (Sec. III-A, p. 2) | Requirement (ii) belongs to the VPM | B-04 |

## 5. Alignment

- Same system, material or population? No: non-oriented steel, not a permanent magnet. The use here is for the update rule, which does not depend on the material.
- Same regime? The update rule and the geometry are the same; the examples are rotating fields, not unidirectional ones.
- Same quantity? Yes: the reversible field update for an ellipsoidal pinning region.
- Experiment or theory, and does the paper treat it as the right one? Theory and simulation; the paper treats it as the source of the direct update only.
- Does the source report the opposite, or a null result? It does not contradict the paper's equations or its statement that (ii) is required by the VPM. It shows that for an anisotropic energy-based model the radial rule is not the dry-friction law but an alternative assumption which determines a different direction of evolution in the vector case, and it contains (13) as the first iterate of its own scheme.

## 6. Citation verdict

Supports in part. The source reports that the explicit radial rule is less accurate for anisotropic pinning, which is consistent with the paper's finding about (8) (the source does not say whether its anisotropic example used (8), the paper's (13) or another matrix form of the radial rule); it does not print (8), and it also contains the paper's own (13) as a starting value and a variational method the paper does not use or compare with.

## 7. Consequence

B-03 judged Partially Supported (Minor). B-02, B-04 and B-05 judged against this source's anisotropic flow rule and its statement that the radial rule is an alternative assumption. No verdict in the Phase 3 files needed to change after reading it, because it was read before those verdicts were given. The Phase 7 defence pass lowered B-02 to Supported and B-04 and B-05 to Minor: what this source shows is a caveat on the status of (13) as an approximation of the energy-based model, not a contradiction of what the paper claims.

Citation id in the citations table: C-001
