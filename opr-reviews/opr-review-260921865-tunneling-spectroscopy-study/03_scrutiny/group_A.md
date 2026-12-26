# Group A: Samples, methods and RF tests

Re-read for this group: Section II (pp. 2–3), Section III.A and Table I (pp. 3–4), Fig. 1 (rendered page 3), Introduction (pp. 1–2).

### A-01: Coupons processed identically to the cavities

**Claim (verbatim).** "We characterized the surface superconducting properties of cavity grade bulk niobium coupons processed under conditions identical to those of the corresponding cavities by means of PCT as described in [15]." (Section II, p. 2)

**Internal evidence.** No processing record is given for coupons or cavities: no EP parameters, no removal for the EP cavity, no bake pressure or temperature log for the coupons, no time or storage between treatment and measurement. Section II says "two 1.3 GHz bulk niobium cavities" were tested, while Fig. 1 and Table I show three treatments (EP, EP + 120 °C, EP + two-step); which cavity provided the EP curve is not said. The coupons received 100 µm or 200 µm EP, and the Discussion has to assume ("Assuming that the EP 100 μm sample provides a representative model of the EP cavity surface", p. 12) which coupon matches the EP cavity, so the correspondence is not given. The cooldown also differs by design: coupons were held at 85 K for 2–3 h (p. 7), while the cavities' cooldown rate is not stated.

**Literature.** The PCT method of [15] was checked only at record level. Hydride formation depends on time spent at 75–150 K [C-006], so for the hydride argument the cooldown is part of the "conditions".

**Alternatives.** Coupon and cavity surfaces may differ in EP removal, hydrogen uptake and cooldown history, and each of these changes minigap fractions (the paper's own EP 100 µm vs EP 200 µm contrast, p. 9).

**Standard practice.** A table of treatment parameters for every coupon and cavity (P-34, P-36, P-42, P-46). It is needed here because the PCT–RF comparisons in Group E rely on it.

**Strongest reading.** Coupons received the same nominal treatment types as the cavities. That the conditions were identical, including cooldown, is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Section II p. 2; p. 7; p. 12; Fig. 1
- **Would settle it:** A table giving EP removal, bake parameters and pressure, storage time and cooldown rate through 75–150 K for each cavity and each coupon.

### A-02: RF gap and residual resistance from Eq. (5)

**Claim (verbatim).** "The superconducting energy gap Δ and residual resistance Rres were obtained from fits to the data in Fig. 1b using Eq. (5)." (p. 4; Table I)

**Internal evidence.** Fig. 1b shows Rs vs 1/T from about 1.4 to 4.3 K with dashed fits; Table I gives Δ = 1.33(5), 1.37(3), 1.49(3) meV and Rres = 5.4(2), 7.2(2), 5.2(3) nΩ. The Rres values match the low-temperature plateaus in Fig. 1b (about 5–8 nΩ). How the uncertainties were obtained is not stated (P-33).

**Literature.** Eq. (5) is Rs = A exp(−Δ/kBT) + Rres with a temperature-independent A. The standard low-temperature BCS result has a prefactor ∝ ω²λ³Δ/(ρ kBT) · ln(C1kBT/ħω) in front of the exponential [C-001, Eq. (85)]. Fitting ln Rs against 1/T without the 1/T factor shifts the Arrhenius slope: d ln Rs/d(1/T) = −Δ/kB + T(1 − 1/ln(C1kBT/ħω)). The fitted Δ is therefore lower than the true gap by about 0.8 kBT, roughly 0.15–0.25 meV at 2–4 K. The same shift applies to all three cavities, so the differences between them (1.33 vs 1.49 meV) are less affected than the absolute values.

**Alternatives.** None for Rres. For Δ, the fit form above.

**Standard practice.** Rs(T) gaps are usually extracted with the full BCS expression or a code such as SRIMP, with Tc, mean free path and the gap as parameters (P-40, P-43).

**Strongest reading.** Rres is well determined. Δ is the Arrhenius slope of a simplified fit and is biased low, by up to about 0.2 meV, as an estimate of the gap; the ranking of the three cavities is meaningful.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (5), Fig. 1b, Table I; C-001
- **Would settle it:** Refit Fig. 1b with the full BCS surface resistance (1/T and logarithmic prefactor, or SRIMP) and report Δ with its covariance with A and Rres.

### A-03: RF parameters consistent with the literature

**Check.** Table I itself puts each value inside or next to its literature range: Eonset 25 vs 20–25 MV/m, EMAX 31 vs 25–30, 40 vs 35–42, 50 vs 48–52; Rres 5.4 vs 4–7, 7.2 vs 6–9, 5.2 vs 4–6 nΩ. The two-step value agrees with the 49 MV/m of [C-007]. The other literature ranges ([4], [5], [21]–[25]) were not opened, so this rests on the table and on C-007.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: Two-step bake gives gradients near 50 MV/m

**Check.** [6] reports "unprecedented accelerating fields of 49 MV/m in TESLA-shaped cavities" with peak fields about 210 mT from adding a 75 °C step [C-007, full text]. The abstract of [7] says the two-step bake "was successfully applied at CEA Saclay on 1300MHz single-cell resonators with gradients above 50MV/m" [C-008, abstract]; that paper's own subject is 704 MHz VEP, so it supports the statement only in passing. The paper's 215 mT agrees with ~210 mT.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: PCT probes the DOS through the native oxide

**Check.** That point-contact tunnelling on air-exposed, electropolished cavity-grade Nb gives the Nb DOS through the native oxide was shown earlier with the same type of apparatus [C-005, full text: "Air exposed, electropolished Nb exhibited a surface superconducting gap Δ=1.55 meV"]. "Potentially … more representative" is hedged and needs no further support. The same source warns that the oxide layers (including metallic NbO) can themselves modify the spectra, which matters for Group C, not for this claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (Group E comparisons), A-02 (E-01, E-02, E-05)
- Registry changes made in this phase: none
