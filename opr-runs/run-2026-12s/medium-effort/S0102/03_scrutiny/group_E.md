# Group E: Muon-site and dipolar-field calculations

### E-01: Multiple components suggest two or more muon sites

**Check.** Two components from two inequivalent sites is an ordinary explanation (standard µSR practice), and the paper's calculation (E-02) finds two sites. The sentence also conflicts with B-02, which uses the same two components as evidence of heterogeneous magnetism; the paper does not separate the two readings. As a statement that multiple components naturally suggest multiple sites, it stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ordinary explanation; it undercuts B-02.

### E-02: Predicted sites and fields for Ba3HoRu2O9

**Claim (verbatim).** "the algorithm identifies two stable muon stopping sites: the first at fractional coordinates (0.269, 0.356, 0.275) corresponding to the Wyckoff 24l position with a calculated dipolar field of 1678.3 G, and the second at (0.368, 0.272, 0.250) on the Wyckoff 12j position with a field of 1447.8 G." (p. 9)

**Internal evidence.** The numbers are identical to those in the MEOWN preprint's Table II (C-001, opened), so the two documents agree; but they come from the same code and the same group. The inputs are K1 moments Ho 4.952 µB, Ru 0.524 µB, which match Table 1 of [18] (C-002) at 8.1 K, not the near-saturated 1.5 K values (5.856, 0.574) that "saturation" suggests. The code is "protected by a copyright agreement" [35] and not available; Fig. 9 shows electrostatic "field stability plots" (p. 9) with no energies in eV, no muon-oxygen distances, no relative energies of the two sites or other local minima, no site fractions, and no Lorentz or contact (hyperfine) term. A site at (0.368, 0.272, 0.250) lies on the z = 1/4 mirror plane, as 12j requires. Without the code or energies I cannot check whether these are the only stable sites.

**Literature.** C-001: the method's benchmark table for the other nine compounds shows deviations from its comparison values of tens of percent to a factor of about 4.6 in some entries, so field values should be taken to a factor of ~2.

**Strongest reading.** The method, as described in its own preprint, returns these two sites and fields for the neutron-derived K1 structure; the numbers cannot be checked here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 9–10, Fig. 9; C-001
- **Would settle it:** the code and input files, with site energies and bond lengths, or a DFT+µ cross-check.
- **Summary:** Numbers agree with the MEOWN preprint but come from unavailable code with no energies reported.

### E-03: Gd fields "aligns perfectly" with the Gaussian relaxation

**Claim (verbatim).** "This larger and more discrete field scale aligns perfectly with the homogenous, quasi-static Gaussian relaxation observed experimentally in the Gd system." (p. 9)

**Internal evidence.** Calculated fields: 3247.9 and 5095.2 G (p. 9). Precession at γµ/2π × B = 44 and 69 MHz (periods 23 and 14 ns). Measured Gaussian width: σ ≈ 0.105–0.26 µs⁻¹ (Fig. 3d), i.e. field widths ≈ 1.2–3.1 G (σ/γµ with γµ = 0.0851 rad µs⁻¹ G⁻¹), 10³ times smaller than the computed fields. The two scales do not align; the computed fields would give a loss of nearly the whole ordered-state signal (the ≈ 70 % lost, D-01), not a Gaussian of 1–3 G. "More discrete": the two Gd sites differ by 5095/3248 = 1.57, a wider spread than the K1 Ho pair (1678/1448 = 1.16); the Ho range 777–1678 G (2.2×) comes from adding the K2 phase. The Gd structure used is not given on p. 10; the MEOWN preprint's Table II (C-001) shows it is the Ho propagation vector k1 = (0.5, 0, 0) with Gd 7.94 µB (the free-ion gJ·J = 7 µB is not 7.94, which is the effective paramagnetic moment) and Ru 1.7 µB; no Gd neutron structure is cited.

**Strongest reading.** The calculated Gd fields are 2–3 times those of Ho, as expected for a 7 µB ion; they do not match any scale visible in the Gd data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, pp. 9–10; C-001
- **Would settle it:** an ordered-state ZF measurement with time resolution below 10 ns, and a stated Gd magnetic structure.
- **Summary:** Computed 3.2–5.1 kG vs fitted Gaussian width 1–3 G differ by about 10³; "aligns perfectly" is not what the numbers show.

### E-04: Calculated fields agree with Redfield Hloc

**Claim (verbatim).** "The calculated dipolar fields across the coexisting K1 and K2 domains span a broad range (from ∼ 776 G to ∼ 1678 G), providing excellent quantitative agreement with the dynamic root-mean-square local field (Hloc ∼ 1412–1488 G) extracted from our Redfield LF decoupling analysis." (p. 9)

**Internal evidence.** (i) Hloc of Table I is inconsistent with the plotted fits (C-03). (ii) A range 777–1678 G overlapping two numbers is a weak test: one number per site is compared to one fit parameter per temperature; the width of any calculated distribution is not computed. (iii) The calculated fields are static dipolar fields in the 8.1 K structures; Hloc is called a "dynamic" rms field and is quoted at 5 and 10 K. (iv) The K1 sites alone give 1678/1448 G (a 16 % spread) and K2 777–1273 G; the neutron moments of K1 at 11.3 K and 30 K are 1.5 and 1.0 µB (Ho; C-002, Table 1), so the dipolar field at 10 K and 30 K would be a fraction of the 8.1 K value (Ho dominates), while Table I's Hloc falls only to 1412 and 1102 G. (v) The MEOWN benchmark deviations (C-001) allow a factor of ~2. (vi) Hloc was fitted in the paper by Redfield from λ2 only. A match to a factor of 2 would be unremarkable.

**Strongest reading.** Order-of-magnitude agreement: computed fields of 0.8–1.7 kG and fitted fields of 1.4–1.5 kG (as printed) are of the same order.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, pp. 9–10; C-001, C-002
- **Would settle it:** the computed field distribution (powder average with site weights) compared with a measured static distribution width.
- **Summary:** A range overlap between static computed fields and a fit parameter (with inconsistent amplitude) is not a quantitative agreement.

### E-05: Calculations confirm the broad field distribution comes from coexisting domains at different sites

**Claim (verbatim).** "… muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites." (Abstract; pp. 9–11)

**Internal evidence.** The claim has three parts: a broad measured distribution; two sites; coexisting K1/K2 domains. No measured distribution is extracted from the data (Hloc is one number per temperature; the ZF spectra show no field distribution because the signal has no oscillation). The calculation gives two numbers per phase and no width. Per the paper's own numbers the K1 pair differs by 16 %, narrower than the Gd pair (57 %), which the paper calls homogeneous (E-03). The paper says (p. 9) that "the purely geometric multi-site scenario does not account for the persistent spin dynamics", so the calculation addresses at most the two-component line shape, which is B-02/E-01, not "multi-scale inhomogeneous" magnetism. The K1/K2 coexistence is from neutron data [18] (C-002), not from the calculation. The MEOWN "benchmark" of these two compounds uses this paper as its experimental reference (C-001, Table II: "~1300–1700 G distribution [58]" with [58] = arXiv:2610.12726), so it is not independent evidence. The calculation does not predict dynamics, time scales or the LF response.

**Literature.** C-001 and C-002 as above.

**Alternatives.** Single-phase muon sites with static disorder or dynamics; moment values from the 8.1 K neutron structures applied at 2–10 K.

**Strongest reading.** For the neutron-derived K1 and K2 structures, the code returns two candidate sites with static dipolar fields of 0.8–1.7 kG, the order of magnitude of the fields implied by the strong depolarization; this is consistent with, and does not confirm, domain-specific sensing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 9–10, Fig. 9, Table I; C-001, C-002
- **Would settle it:** a calculation of the full powder-averaged field distribution for each phase and site, compared with a measured static line shape at high time resolution.
- **Summary:** The calculation gives kG-scale site fields for two sites; it cannot confirm domains, a distribution or dynamics, and its benchmark for these compounds is the paper itself.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-05
- Registry changes made in this phase: none
