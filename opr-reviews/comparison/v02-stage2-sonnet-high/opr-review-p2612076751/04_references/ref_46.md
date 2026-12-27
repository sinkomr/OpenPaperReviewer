# Reference [46]: Hutt et al., Phys. Rev. Lett. 121, 176601 (2018)

**Why it is on the reading list.** High priority in Phase 1; main outside support for D-04 and D-05, and a Partially Supported verdict on D-02 and D-03 rests on its numbers.

## 1. Record

Record check: matches (title, authors, journal, volume, article number and year agree with the Crossref record; checked with verify_citations.py in Phase 1)
Notices on the source: none found

## 2. Access

Level reached: full text (arXiv:1803.00840v2, the preprint of the PRL paper; the published version was not read). Read at: https://arxiv.org/abs/1803.00840

## 3. What the source reports

- System, material or population: GdPtBi single crystals (half-Heusler antiferromagnet, low-carrier, triple-point band structure).
- Method: infrared reflectivity at 10, 25 and 50 K and above, Kramers-Kronig analysis, Drude-Lorentz description of the low-energy part, and a band-structure calculation (LMTO) with a computed interband optical conductivity.
- Conditions or regime: temperatures up to 300 K, frequencies 50 to 800 cm^-1 and above; the calculation puts the triple points 18 meV below the Fermi level.
- Main results: the real conductivity is almost perfectly linear in frequency between 50 and 800 cm^-1 for T <= 50 K and the calculation attributes this to transitions near the triple points; the background dielectric constant is high (about 70-100), the unscreened plasma frequency is about 300 cm^-1 at 10 K, and the free-carrier (Drude) contribution is very small, in agreement with the low Hall carrier density; linear sigma_1 is expected for tilted cones if the chemical potential sits at the node, and in practice 2 mu must lie below the measured window.
- Limitations its authors state: the linearity is tied to a particular position of the chemical potential; the Drude analysis is for a very small free-carrier weight.

Supporting quotation: "We find the real part of the conductivity, σ1 (ω), to be almost perfectly linear in frequency over a broad range from 50 to 800 cm−1 (∼ 6 – 100 meV) for T ≤ 50 K." (Abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. III D, p. 6 ("distinct from that observed in GdPtBi [46]") | the plasma-frequency trend with temperature differs from GdPtBi | D-03 |
| Sec. III D, p. 6 ("previous studies have reported a nearly linear frequency dependence of sigma_1 ... [46]") | linear sigma_1 in GdPtBi from 50 to 800 cm^-1, attributed to triple points | D-04 |
| Sec. III D, p. 6-7 ("absence of such power-law behavior suggests that DyPtSb lacks the three-fold band crossings") | the comparison implies DyPtSb lacks triple points | D-05 |
| Sec. III D, p. 7 (plasma frequencies "slightly larger, but of the same order") | magnitudes of plasma frequencies are comparable | D-03 |

## 5. Alignment

- Same system, material or population? A related compound (GdPtBi, Bi-based, similar crystal structure), not the same.
- Same regime (temperature, scale, geometry, dose, population)? Frequency window and temperatures overlap (50-800 cm^-1, 5-50 K); the Drude weight does not: at 5-10 K DyPtSb has an unscreened plasma frequency about 4.8 times larger (1452 cm^-1 against about 300 cm^-1) and a Drude weight about 23 times larger, at Hall densities of similar order (about 10^18 against about 6 x 10^17 cm^-3). The comparison also depends on temperature, because the plasma edge of GdPtBi moves strongly with T.
- Same quantity? Yes, sigma_1 and plasma frequencies; the source's plasma frequency is the unscreened value from the same analysis.
- Experiment or theory, and does the paper treat it as the right one? Experiment with supporting calculation; the paper uses the experimental result correctly as a comparison, but not the condition for linearity that the source states.
- Does the source report the opposite, or a null result? No. It states the condition under which a linear sigma_1 appears (the chemical potential at the node and, in practice, 2 mu below the measurement window) and reports a very small Drude weight for its own sample. The DyPtSb data are not shown to meet that condition (no estimate of mu; a Drude weight about 23 times larger at 5-10 K), which makes the absence of linearity in DyPtSb weak evidence against triple points.

## 6. Citation verdict

Supports in part. The comparison in D-03 and D-04 is fair and correctly cited; the inference in D-05 does not follow from the source, which ties the linearity to a chemical potential at the node, with 2 mu below the measurement window.

## 7. Consequence

D-03 (magnitude "slightly larger, same order" understates a factor of about 5 and 8-9 for the screened value at the lowest temperatures, and is not right at 300 K either, where the screened values are similar) and D-05 verdicts were set from this reading in Phase 3; Phase 7 corrected the wording of the condition for linearity and added the temperature dependence of the comparison; no verdict changed.

Citation id in the citations table: C-001
