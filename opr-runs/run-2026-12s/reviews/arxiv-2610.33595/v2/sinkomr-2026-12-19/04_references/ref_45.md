# Reference [45]: G. Herzer, IEEE Trans. Magn. 26, 1397 (1990)

**Why it is on the reading list.** High priority in Phase 1: theoretical basis of the exchange length L0 ≈ 6 nm and of the paper's grain-size argument (C-02, F-03).

## 1. Record

Record check: matches (doi:10.1109/20.104389, "Grain size dependence of coercivity and permeability in nanocrystalline ferromagnets").
Notices on the source: none found.

## 2. Access

Level reached: abstract (Phase 7). Read at: https://api.openalex.org/works/doi:10.1109/20.104389 (the OpenAlex record carrying the abstract; the IEEE page was not opened). In Phase 1 to 6 only the record was confirmed. The open full-text source in `ref_arxiv1610.03630.md` was read for the model itself.

## 3. What the source reports

From the abstract: amorphous Fe-Cu-Nb-Si-B ribbons annealed to grain sizes of about 10–300 nm; "With increasing grain size D, coercivity steeply increases following a D⁶-power law (up to D approximately=50 nm). Hc then runs through a maximum ... and decreases again for grain sizes above 150 nm according to the well-known 1/D law"; the results are compared with the random anisotropy model. The abstract does not give the exchange-length formula L0 = √(A/K1) or any value for Co.

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. 3.1.2, p. 3: L0 = √(A/K1) ≈ 6 nm for hcp Co; Sec. 3.2.2, p. 7: grain sizes and crystallite sizes "comparable to the exchange correlation length of hcp Co", so anisotropy "is expected to be partly averaged out by intergrain exchange [45]" | The definition of L0 and the averaging of anisotropy when D < L0 | C-02, F-03 |

I recomputed L0 from the paper's own values: √(1.5×10⁻¹¹ J/m ÷ 4.5×10⁵ J/m³) = √(3.3×10⁻¹⁷ m²) = 5.8 nm, which agrees with "≈ 6 nm". The formula is also stated in the source read in `ref_arxiv1610.03630.md`, whose expression L0 = ϕ√(A/K1) has an order-one prefactor.

## 5. Alignment

The abstract concerns Fe-based soft-magnetic alloys, not Co films, so it supports the form of the grain-size dependence (steep rise, maximum, 1/D fall) and not a number for Co/Ir/Co.

## 6. Citation verdict

Supports in part: the abstract supports the D⁶ law, the maximum and the 1/D fall of the random-anisotropy model that the review relies on; the L0 formula was not seen and was recomputed from the paper's own A and K1.

## 7. Consequence

The Major finding on C-02 rests on the opened source (C-003); this abstract (C-011, confirmed in Phase 7) agrees with it. Citation id in the citations table: C-011
