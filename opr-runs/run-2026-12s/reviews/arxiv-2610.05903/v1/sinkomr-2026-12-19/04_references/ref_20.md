# Reference [20]: D. Yu. Vodolazov, Nonlinear kinetic inductance sensor, JETP Lett. 118, 769 (2023) (arXiv:2312.08296)

**Why it is on the reading list.** High priority in Phase 1: theoretical basis of C-01, C-02, C-03; also cited for E-08 and E-09.

## 1. Record

Record check: matches (arXiv:2312.08296, Vodolazov, 2023, same title; the journal version was not opened, the arXiv preprint was)
Notices on the source: none found

## 2. Access

Level reached: full text (arXiv preprint). Read at: https://arxiv.org/abs/2312.08296

## 3. What the source reports

- System, material or population: theory of an S/N bridge (Usadel model), with examples including NbN/NbTiN parameters Tc0 = 10 K, MoN/Cu.
- Method: 1D Usadel equations, I(q) at several temperatures; kinetic inductance Lk = (ħℓ/2e) dq/dI; gapless regime and density of states at I ≈ I*.
- Conditions or regime: a plateau of I(q) at T = T*, I = I* < Idep with Lk → ∞; two-valued Lk below T*; sensor proposal with a SQUID-coupled ring, operation at 15 to 150 mK for Tc0 = 1 K.
- Main results: the plateau exists for a wide range of parameters but needs "large ratio DN/DS ≳ 20", a minimal dS, and T* shifts with dN and interface transparency; in reality the peak in Lk(I) "will be smeared due to temperature/current fluctuations, local variations of thickness/width"; the quality factor of a circuit with a gapless SN bridge "should be small in comparison with ordinary KID which means broadening of the resonance but it could be compensated by extremely large change of Lk"; a Lk(I) peak had already been observed for a MoN/Cu strip.
- Limitations its authors state: peak smearing; low frequency boundary absent only in the gapless regime.

Supporting quotation: "We also find that there is minimal critical thickness dS ... below which 'plateau' does not exist at any temperature." (Sec. IV, "plateau exists in wide range of parameters")

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 1: "This results in a divergence Lk ∼ dq/dI → ∞ as I → I∗ [20]" | plateau and divergence of Lk at I* | C-02 |
| p. 3: "estimates made in [20] show that with an optimal choice ... Tc0 ≲ 0.5 K is required to ensure T∗ ∼ 20 mK" | low-T* design | E-06 |
| p. 4: "it is plausible that the quality factor of resonators ... will be reasonably large", "(see Fig. 2 in [20])" | gapless regime density of states | E-08 |
| p. 4: "The only necessary condition for their existence is the ratio ρS/ρN ≫ 1." | the existence condition | E-09 |
| p. 3: "To the best of our knowledge, such a type of Lk,sq(I) dependence has not been discussed" | (implicit contrast) | B-05 |

## 5. Alignment

- Same system? Theory for generic S/N; NbN/NbTiN-like Tc0 = 10 K used as an example. Yes for the plateau; the paper uses its own NbN/Al parameters.
- Same regime? Yes (T* of order 0.04 Tc0 in the examples quoted, 0.415 Tc0 in this paper's own calculation; the T* depends strongly on parameters).
- Same quantity? Yes.
- Experiment or theory, and does the paper treat it as the right one? Theory, treated as theory. The paper's E-09 narrows it: [20] lists several conditions (DN/DS ≳ 20, dS above a minimum, finite barrier shifts T*), not one.
- Opposite? On quality factor: the source says Q "should be small in comparison with ordinary KID" (the broadening "could be compensated by extremely large change of Lk"), while the paper states it is plausible that Q "will be reasonably large"; on novelty: the source says a Lk(I) peak was observed for MoN/Cu.

## 6. Citation verdict

Supports in part. The plateau and the divergence are as cited. The statements that the ratio alone is the necessary condition (E-09) and that Q will be reasonably large (E-08) are not what [20] says.

## 7. Consequence

E-09 Partially Supported (Minor); E-08 Unsupported (Minor), with the tension with [20] noted; B-05 Partially Supported (Minor); C-02 Supported.

Citation id in the citations table: C-001
