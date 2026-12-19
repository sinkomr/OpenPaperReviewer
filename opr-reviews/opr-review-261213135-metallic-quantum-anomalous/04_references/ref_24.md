# Reference [24]: H. Zhou, H. Li, D.-H. Xu, C.-Z. Chen, Q.-F. Sun and X. C. Xie, Transport theory of half-quantized Hall conductance in a semimagnetic topological insulator, Phys. Rev. Lett. 129, 096601 (2022)

**Why it is on the reading list.** High priority in Phase 1: basis of the six-terminal dephasing method, the Weff geometric factor and the tensor inversion of Eq. (13); comparison case (half-quantized response).

## 1. Record

Record check: matches (doi:10.1103/PhysRevLett.129.096601)
Notices on the source: none found

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/2201.12600 (v1).

## 3. What the source reports

- System: semimagnetic 3D TI (top surface magnetized and gapped, bottom and sides gapless), lattice model.
- Method: six-terminal Landauer–Büttiker transport with Büttiker virtual leads on the bottom and side surfaces (Σ = −iΓv/2); ρxy = Rxy, ρxx = Rxx/(L/W) with W = Ny + 2(Nz − 1) − 1, the total width of the gapless surfaces; σ from tensor inversion.
- Conditions: dephasing strengths Γv from 0.5 to 4.0.
- Main results: σxy reaches a half-quantized plateau above a critical dephasing while σxx varies with EF and Γv; an analytic expression shows σxy → td (the half-quantized chiral transmission) with corrections that vanish as the number of virtual-lead rows across the width grows.
- Limitations its authors state: correction terms of order 1/(ñy − 1) at finite width.

Supporting quotation: "W = (Ny + 2(Nz − 1) − 1) is the total width of the gapless surfaces. The longitudinal and Hall conductance are obtained from the tensor relation" (p. 2)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. IV p. 5–6, Eq. (13) "the conductivities follow from inversion of the resistivity tensor [22, 24]" | the conversion method | D-04, D-07 |
| Sec. IV p. 6 "This is the integer counterpart of the dephasing-stabilized half-quantized response in a semimagnetic TI [24]" | comparison | D-07, B-06 |
| App. B p. 8 "Such probes have been used on gapless bottom and side surfaces in semimagnetic TIs [24]" | probe placement | D-09 |
| Sec. I, III, V | half-quantized response of semimagnetic TI | B-06, E-03 |

## 5. Alignment

- Same system? Analogous geometry (one magnetized surface, gapless/metallic other surfaces); different model (TI Dirac surfaces versus TCI QBTs, gapped versus gapless sides).
- Same regime? The source uses Γv up to 4.0; the paper uses Γφ ≤ 1 (≤ 1.2 in Fig. 5(d)).
- Same quantity? Yes: σxy, σxx from the same Weff definition and tensor inversion.
- One difference the paper does not discuss: in the source the side surfaces are gapless, so Weff counts conducting surfaces; in the paper the side facets are gapped for |E| ≲ 0.1, yet Weff still includes them (virtual probes are placed there too). The source's convergence result σxy → td applies to its geometry; the paper does not show that it holds unchanged when part of the unfolded width is gapped.
- Opposite or null result: no.

## 6. Citation verdict

Supports: the source introduced the exact procedure (virtual probes on bottom and sides, Weff, tensor inversion) and the half-quantized comparison case the paper cites it for.

## 7. Consequence

None to verdicts. Raises the methods point (05_methods.md, topic 3) that sensitivity of σxy to Weff and to probe placement on gapped facets is not shown; optional for D-04.

Citation id in the citations table: C-003
