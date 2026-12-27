# Reference [46]: Boissonneault, Gambetta, Blais, Phys. Rev. A 79, 013819 (2009)

**Why it is on the reading list.** High priority in Phase 1: theoretical basis of the mechanism (Eqs. (8)-(9)); behind F-01.

## 1. Record

Record check: matches (Crossref, DOI 10.1103/PhysRevA.79.013819).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv:0810.1336v2). Read at: https://arxiv.org/abs/0810.1336.

## 3. What the source reports

- System, material or population: a two-level qubit coupled to a resonator (circuit QED), with a driven measurement tone.
- Method: expansion of the Jaynes-Cummings Hamiltonian to third order in λ = g/Δ; master-equation treatment of photon-dependent dephasing and relaxation.
- Conditions or regime: λ ≪ 1, photon number n̄ below n_crit; a two-level qubit, not a transmon.
- Main results: Eq. (3.11), H ≈ ħ(ω_r + ζ)a†a + ħ(ω_a + 2χ a†a + ½)σ_z/2 + ħζ(a†a)²σ_z, with χ = g²(1 − λ²)/Δ and ζ = −g⁴/Δ³; measurement photons act as a heat bath, giving photon-dependent dephasing and mixing.
- Limitations its authors state: the dispersive approximation fails at photon numbers well below n_crit, which motivates the higher-order treatment.

Supporting quotation: "the third order expansion yields a squeezing term (a† a)2 of amplitude ζ = −g 4 /∆3 ." (after Eq. 3.11)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 15, Eq. (8) | the transformed Hamiltonian with the third-order term, Eq. (3.11) | F-01 |
| p. 15, Eq. (9) | resonator frequency ω_r,σz(n) = ω_r + ζ + σz[χ + ζ(2n+1)], so the detuning is proportional to n | F-01 |

## 5. Alignment

- Same system? No: a two-level qubit; the paper's qubit is a transmon with E_C/Δ = 4%, whose state-dependent shift is g² E_C/(Δ(Δ − E_C)) ≈ 0.08 MHz, not g²/Δ = 1.8 MHz [C-006].
- Same regime? The term is the leading correction at fixed qubit state; its size here is ζ = −1.09 kHz.
- Same quantity? The equation is quoted correctly; the extension to "the measured detuning" at thermal n is the paper's.
- Does the source report the opposite? No.

## 6. Citation verdict

Supports in part. The equations are reproduced correctly; they hold for a two-level qubit and give ≈ 1 kHz per photon here.

## 7. Consequence

F-01 is Contradicted by the size of the term, by the paper's own variant (2) and by my solution of the model (F-01 block).

Citation id in the citations table: C-002
