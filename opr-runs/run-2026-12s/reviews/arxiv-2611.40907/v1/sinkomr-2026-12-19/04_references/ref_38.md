# Reference [38]: Connolly et al., Phys. Rev. Lett. 132, 217001 (2024)

**Why it is on the reading list.** High priority in Phase 1: basis of the "quasiparticle fit" of T1; behind D-03.

## 1. Record

Record check: matches (Crossref, DOI 10.1103/PhysRevLett.132.217001).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv:2302.12330v4), read through the model section including Eqs. (1)-(2). Read at: https://arxiv.org/abs/2302.12330.

## 3. What the source reports

- System, material or population: a 3D aluminium transmon whose two junction electrodes have different gaps (δΔ).
- Method: charge-parity switching rates in the ground and excited qubit state against temperature, with a model.
- Conditions or regime: 20-100 mK-scale temperatures, gap difference δΔ ≪ Δ.
- Main results: Eq. (1): x_qp = x_qp^res + √(2πk_BT/Δ) exp(−Δ/k_BT); Eq. (2): the parity-switching rate Γ0 = η f_q x_qp exp(−δΔ/k_BT) with a prefactor η. These describe the quasiparticle density and the parity-switching rate.
- Limitations its authors state: the model assumes δΔ ≪ Δ and k_BT ≪ δΔ.

Supporting quotation: "measuring the thermal activation of charge-parity switching in a transmon qubit with a difference in superconducting gap on the two sides of the Josephson junction." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 11: "governed by Eqs. (1) – (2) of Ref. [38]" | the quasiparticle population that dominates T1(T) | D-03 |

## 5. Alignment

- Same system? No: an Al transmon, parity switching not T1.
- Same regime? No: the paper's 50-450 mK range with an assumed gap of ≈ 1.2 meV; at that gap Eq. (1) gives x_qp ≈ 2 × 10^-14 at 450 mK (my evaluation).
- Same quantity? No: Eq. (1) is a density, Eq. (2) a parity-switching rate; neither is a relaxation rate.
- Does the source report the opposite? No; it does not address T1(T).

## 6. Citation verdict

Supports in part. Eq. (1) is a quasiparticle density that could enter a T1 model; Eq. (2) is not a T1 model.

## 7. Consequence

D-03 is Unsupported (Minor after the Phase 7 defence pass).

Citation id in the citations table: C-003
