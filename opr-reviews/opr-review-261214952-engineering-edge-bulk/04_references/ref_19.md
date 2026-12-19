# Reference [19]: Benlemqwanssa et al., Phys. Rev. Applied 22, 064059 (2024)

**Why it is on the reading list.** High priority in Phase 1: basis of the multiprobe method that produces every λ value, the bulk/edge separation (A-04, A-05) and the Hall-bar entries of Table S1 (F-01).

## 1. Record

Record check: matches (doi:10.1103/physrevapplied.22.064059)
Notices on the source: none found

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/2410.21995 (arXiv version linked from the OpenAlex record of the DOI).

## 3. What the source reports

- System, material or population: six-probe Hall bars on inverted three-layer InAs/Ga₀.₆₈In₀.₃₂Sb quantum wells (9/3.1/9 nm), W = 20 µm, lp = 10–70 µm.
- Method: 2D finite-difference model with bulk conductivity σb and edge conductance per unit length Ge (Ω⁻¹·m), contacts of infinite conductivity and finite size; nonlinear least-squares fit of all 45 four-probe configurations at each gate voltage. Appendix A: valid in the strong edge–bulk coupling limit.
- Conditions or regime: 1.5–90 K; negative gate sweeps unless stated.
- Main results: λ ≈ 5 µm from Ge ≈ 200 µS·µm via Gedge = (e²/h)λ/l; bulk σb activated above 20 K, fitted with exp(−Δ/2kBT), Δ = 26 ± 1 meV in agreement with the calculated gap; at 1.7 K, Ge varied from 50 to 250 µS·µm between six Hall bars.
- Limitations its authors state: Ge and σb "very sensitive to the device preparation, and the gate voltage sweeps performed"; above 50 K two devices differ in ways not captured by the model.

Supporting quotation (within the rubric's limit): "At the lowest temperature of T = 1.7 K, Ge varied from 50 µS · µm to 250 µS · µm from device to device … It turned out that Ge and σb are very sensitive to the device preparation, and the gate voltage sweeps performed." (Sec. III)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "we apply the multiprobe analysis of Ref. [19]" (p.4; S3) | Method for separating σb and Ge, λ = Ge·h/e² | A-04, A-05, B-03 to B-06 |
| "Residual bulk conduction can shunt the helical edge channels [19–21]" (p.2) | Background | none |
| "localized magnetic moments [19,32–35]" (p.2) | Backscattering mechanism | none |

## 5. Alignment

- Same system, material or population? Yes: same material family, same Hall-bar width, 30 µm probe spacing within the source's 10–70 µm range.
- Same regime (temperature, scale, geometry, dose, population)? Yes at 4.2 K. The present paper fits 4 configurations (SiO₂/Si₃N₄) or 8 (HfO₂), not the 45 (or reduced 12) of the source.
- Same quantity? Yes: λ = (h/e²)·Ge is the source's definition.
- Experiment or theory, and does the paper treat it as the right one? Method paper with experiment; used correctly as a method.
- Does the source report the opposite, or a null result? No. It does report a device-to-device spread in Ge of a factor of five on one wafer, which bears on single-device comparisons (B-06).

## 6. Citation verdict

Supports. The method and the relation λ = (h/e²)Ge are as the paper describes; the paper applies it with a smaller set of configurations.

## 7. Consequence

The device-to-device spread reported in the source (λ ≈ 1.3–6.5 µm across six Hall bars on one wafer) is larger than the HfO₂ vs SiO₂/Si₃N₄ difference reported here; this is part of the basis for B-06 (Partially Supported) in `03_scrutiny/group_B.md`. The source's use of exp(−Δ/2kBT) informs D-04. No verdict changed after Phase 3, as this reference was read before the verdicts were given.

Citation id in the citations table: C-001
