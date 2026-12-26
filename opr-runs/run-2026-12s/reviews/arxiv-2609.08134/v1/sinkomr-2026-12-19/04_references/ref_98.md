# Reference [98]: Menon et al., Phys. Rev. B 107, 054422 (2023)

**Why it is on the reading list.** High priority in Phase 1: theory the paper uses for the divergence of the QFI at the antiferromagnetic wave vector (claims B-04, D-05); it also gives the thermodynamic-limit value that a 35 K measurement should be compared with (claims D-01, D-02).

## 1. Record

Record check: matches (doi:10.1103/PhysRevB.107.054422; first author and year agree; the Crossref title contains MathML).
Notices on the source: none found.

## 2. Access

Level reached: full text of arXiv:2212.05372v2. Read at: https://arxiv.org/abs/2212.05372.

## 3. What the source reports

- System, material or population: the spin-1/2 Heisenberg antiferromagnetic chain, MPS/DMRG at finite temperature, field theory; a re-analysis of the neutron data of ref. [40] for KCuF3.
- Method: f_Q at q = pi from S(pi, omega) through the sum rule; scaling f_Q ~ (log(1/T))^(3/2).
- Conditions or regime: temperatures in units of J, down to T = 0.01 J.
- Main results: "we find that f_Q(T = 0.01) ≈ 5.9, which suggests 6-partite entanglement at T = 0.01"; the CFT estimate gives "at-least 6-partite entanglement at this temperature"; for Sr3CuO3 (J ~ 190 meV) at 6 K ~ 0.0027 J the fit "predicts f_Q ≈ 7.7 – an entanglement depth of at least 8".
- Limitations its authors state: finite resolution and interchain coupling cut the divergence in real materials.

Supporting quotation: "Recent experiments by Scheie et al. have demonstrated up to 4-partite entanglement in KCuF3" (introduction)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 5 | "the QFI at the antiferromagnetic wavevector diverges logarithmically upon cooling [98]" | B-04 |
| p. 5 | the QFI is large because the chain is close to its critical ground state at 35 K (kBT/J = 0.013) | D-05 |

## 5. Alignment

- Same system and quantity? Yes (isotropic S = 1/2 chain, f_Q at q = pi).
- Same regime? Yes, down to T = 0.01 J.
- The source shows the divergence as (log(1/T))^(3/2), "diverges logarithmically" is a loose wording but not wrong.
- The source's own extrapolation gives a number to compare with the measurement at 35 K (calculation by this review, assumptions stated): with f_Q^(2/3) linear in ln(1/T), through f_Q(0.01 J) = 5.9 and f_Q(0.0027 J) = 7.7, the slope is (7.7^(2/3) - 5.9^(2/3)) / ln(0.01/0.0027) = (3.900 - 3.265) / 1.309 = 0.485. At kBT/J = 0.01206 (35 K, J = 250 meV; 3.016 meV / 250 meV), T is higher than 0.01 J, so f_Q^(2/3) = 3.265 - 0.484 * ln(0.01206/0.01) = 3.265 - 0.484 * 0.188 = 3.174, so f_Q = 3.174^1.5 = 5.66. With kBT/J = 0.013 as the paper writes (J = 232 meV) the same formula gives 5.56. The extrapolation uncertainty is about +/-0.3 (this review's estimate; the source quotes no error, and a two-point extrapolation of a scaling form is uncertain). That is the ideal-chain, zero-resolution, thermodynamic-limit value; it is below 6.

## 6. Citation verdict

Supports.

## 7. Consequence

B-04 stays Supported. D-01, D-02: the expectation for an ideal Heisenberg chain at 35 K is about 5.6 to 5.7 (+/-0.3), which is under the threshold of 6; the paper's measurement (6.07 +/- 0.39 on one point) lies about 1 sigma above that, so the headline depends on a statistical fluctuation or a systematic scale error being absent. Noted in the group D blocks.

Citation id in the citations table: C-005
