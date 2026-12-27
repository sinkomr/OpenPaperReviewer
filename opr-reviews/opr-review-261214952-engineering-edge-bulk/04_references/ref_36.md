# Reference [36]: Huang, He, Skinner and Shklovskii, Phys. Rev. B 105, 054206 (2022)

**Why it is on the reading list.** High priority in Phase 1: theoretical basis for the puddle-hopping picture (E-04), the decay-length comparison and the role of the dielectric constant in Coulomb disorder (C-02).

## 1. Record

Record check: matches (doi:10.1103/physrevb.105.054206)
Notices on the source: none found

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/2111.09466v4

## 3. What the source reports

- System, material or population: theory of a 2D narrow-gap semiconductor (band gap 2Δ) on a substrate with Coulomb impurities, disorder amplitude Γ ≫ Δ.
- Method: analytical theory of puddle geometry, tunnelling action between puddles, and conductivity regimes.
- Conditions or regime: zero chemical potential (charge neutrality).
- Main results: three regimes: activation with energy Δ at high T (T > T1 = Δ/S); activated hopping with puddle charging energy EC ≪ Δ; ES variable-range hopping between puddles at the lowest T, with localization length ξ = a/S that can be much larger than single-state scales. EC depends on α = e²/(κħv), and the paper lists κ = 4 for SiO₂ and 20 for HfO₂.
- Limitations its authors state: α treated as a small parameter; strong-disorder limit.

Supporting quotation (within the rubric's limit): "At lower temperatures, the conduction proceeds through activated hopping or Efros-Shklovskii variable-range hopping between electron and hole puddles created by the disorder." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "a higher oxide permittivity … suppresses more effectively Coulomb-potential fluctuations [36,54]" (p.5–6) | Dielectric constant controls disorder potential | C-02 |
| "ħv/Δ ≈ 20–25 nm [36,62]" and "hopping between extended electron and hole puddles separated by narrow tunnel barriers, as described in Ref. [36]" (p.9) | Puddle-hopping picture; decay length scale | E-04 |
| "electrostatic disorder can compromise bulk insulation [36,57]" (p.8) | Disorder limits bulk insulation | D-05, F-05 |

## 5. Alignment

- Same system, material or population? Generic 2D narrow-gap insulator; applicable in kind to an inverted TQW.
- Same regime (temperature, scale, geometry, dose, population)? The source considers an ungated system on a thick impurity-containing substrate; the present devices have a metallic gate 120 nm away, which the paper invokes to favour Mott rather than ES hopping. The source's prediction for the lowest-T regime is ES hopping between puddles, not Mott.
- Same quantity? The source's ideal activation energy is Δ, half the gap; the paper's Egap of ≈38 meV compared with a 39 meV gap is consistent with this only if the fit used exp(Egap/2kBT), which the paper does not state.
- Experiment or theory, and does the paper treat it as the right one? Theory; the paper treats it as theory ("may favor a picture … as described in Ref. [36]").
- Does the source report the opposite, or a null result? No.

## 6. Citation verdict

Supports in part. The source supports the puddle picture, the role of κ in disorder and large inter-puddle localization lengths; it treats an ungated geometry in which the low-T law is ES, and it does not itself state the numerical value ħv/Δ ≈ 20–25 nm for this material.

## 7. Consequence

None. E-04 and C-02 are hedged in the paper and remain Supported with Medium confidence; the ES-vs-Mott point is recorded under E-01 and Topic 5 of `05_methods.md`.

Citation id in the citations table: C-002
