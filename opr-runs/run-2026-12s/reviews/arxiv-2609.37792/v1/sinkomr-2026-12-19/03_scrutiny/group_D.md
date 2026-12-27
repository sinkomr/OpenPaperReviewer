# Group D: Neutron powder diffraction

### D-01: Single-phase cubic spinel at RT and 3 K

**Check.** Fig. 7a shows an acceptable fit at 3 K (Rwp 7.46, χ² 5.34, residual small except near the strongest peaks) with a = 8.3950(1) Å. The RT refinement is mentioned but not shown or tabulated; Fig. 7b displays the 300 K data without a fit. χ² of 5.3 is high enough that the esd on a is likely underestimated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A single cubic spinel phase fits the 3 K data; the RT result is stated, not shown.

### D-02: Oxygen full occupancy, no vacancies

**Claim (verbatim).** "Refinement of the oxygen sublattice indicates full occupancy, confirming a stoichiometric oxide without detectable oxygen vacancies." (p.8)

**Internal evidence.** Table II lists oxygen occupancy "1, Fully occupied" with no uncertainty, which suggests a fixed value, whereas the position and Biso carry esds. A fixed occupancy cannot "indicate" anything. If refined, an occupancy is strongly correlated with Biso and with the cation occupancies in a model with many fixed parameters, and the detection limit is not given. The Rietveld sum of cation occupancies is 0.98 (A) and 2.02 (B), so there is no sign of deficiency within the unstated errors.

**Strongest reading.** The data are fit by a fully occupied oxygen sublattice; vacancy-free stoichiometry is assumed, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II, p.9
- **Would settle it:** the refined oxygen occupancy with its esd and the other occupancies refined simultaneously.
- **Summary:** Occupancy 1 appears fixed in Table II; vacancy absence is not demonstrated.

### D-03: Neutron scattering lengths quoted

**Claim (verbatim).** "The large contrast in neutron scattering lengths among the constituent elements (e.g., Ni: 1.03 fm, Fe: 0.945 fm, Mn: -0.373 fm, Co: 0.249 fm, O: -0.5803 fm)" (p.8)

**Internal evidence.** The numbers are asserted, cited to [9]. Not shown whether the refinement used them.

**Literature.** Tabulated coherent scattering lengths (Sears 1992), as printed in Henry et al. Table 1 (C-005): O 5.803(4), Fe 9.45(2), Co 2.49(2) fm; Ni 10.3 fm (C-006). The paper's Ni, Fe, Co are one tenth of these, and oxygen is one tenth and of the opposite sign. For Mn, Johnstone et al. (C-003, full text) give −3.73 (unit printed as "barns", evidently fm), so the paper's −0.373 fm is also a tenth of the reported value. The contrast among the elements is larger with the correct values, so the qualitative statement that the contrast is large survives; the verdict is on the quoted values, which are given in the claim as the examples of that contrast.

**Strongest reading.** The contrast is large (Ni, Fe, Mn, Co, O differ by up to a factor of 4 in magnitude and in sign), but all five quoted values are wrong by a factor of 10 and the oxygen sign is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005; C-006; C-003; paper: p.8
- **Would settle it:** the scattering lengths actually used in the refinement.
- **Summary:** The quoted Ni, Fe, Co, Mn and O values are a tenth of the reported ones, and O has the wrong sign.

### D-04: Refined cation distribution agrees with XAS and XMCD

**Claim (verbatim).** "The refined cation distribution is consistent with the XAS and XMCD studies." (p.8–9)

**Internal evidence.** The paper says the refinement was constrained using the XAS and XMCD results (p.8), so agreement is partly built in. Table II: Cu, Zn, Fe(B), Cr, Ni, Ti, Ga carry no uncertainty and appear fixed; only Mg, Co, Mn and Fe(A) are refined, with six or seven species on each site and one pattern. Comparisons: Ni octahedral (NPD, XAS agree); Cr octahedral (agree); Fe both sites (agree); Co 60% tetrahedral (XAS "mainly" tetrahedral, roughly consistent); Mn: XAS says 55% tetrahedral Mn2+ and 45% octahedral Mn3+, NPD gives 0.17/0.40 = 43% tetrahedral and 0.23/0.40 = 57% octahedral, close to the reverse. With the quoted esd of 0.02 on each Mn occupancy (about 5 percentage points on the fraction), the difference of about 12 points is 2–3σ before any XAS uncertainty. Cu, which strongly prefers octahedral sites in spinels such as CuFe2O4 (my background knowledge, unverified), is placed entirely on the tetrahedral site.

**Alternatives.** Many sets of occupancies fit one pattern equally well when species have similar scattering lengths (Mg 5.4, Zn 5.7, Cu 7.7, Ga 7.3 fm, my recollection, unverified).

**Strongest reading.** Ni, Cr and Fe agree with XAS and XMCD; Mn disagrees by about 12 percentage points; many occupancies are constrained, so agreement is not independent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II, p.9; p.7
- **Would settle it:** a table stating refined and fixed parameters, with and without the XAS constraint.
- **Summary:** Agreement holds for Ni, Cr, Fe and loosely Co; Mn is nearly reversed, and many occupancies are fixed.

### D-05: Long-range magnetic order from NPD

**Claim (verbatim).** "the 3 K NPD data reveal clear long-range magnetic ordering (Fig. 7 (b))." (p.8)

**Internal evidence.** Fig. 7b: the (111) peak near 17.5° is about two to three times more intense at 3 K than at 300 K (above TC of about 135 K) while (220) at 29° rises slightly; the added intensity sits on allowed nuclear positions, as expected for a k = (0,0,0) ferrimagnet. Fig. 7a marks the magnetic reflections and gives Rmag 3.80, with sublattice moments 0.78(4) and 1.91(5) µB. The magnetic peak width relative to the nuclear width, and a correlation length, are not given; no temperature series is shown between 3 and 300 K. The increase of (111) at low T is large compared with the noise, so long-range order in this sample is shown. Results of the same group on MnCrFe with NPD [16] agree (C-001).

**Alternatives.** Short-range order would give broad diffuse peaks, not the sharp added intensity seen on (111).

**Strongest reading.** The MnCrFeGaTi sample has k = 0 magnetic order, long-ranged to the resolution of the instrument, at 3 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a,b; Table II
- **Summary:** The added (111) intensity at 3 K on nuclear positions shows k = 0 long-range order in the Ti sample.

### D-06: Collinear, with (200) absent and (400) present

**Claim (verbatim).** "The absence of the (200) magnetic Bragg reflection at 2θ = 20.35° rules out non-collinear spin arrangements such as Yafet–Kittel-type canting, while the pronounced (400) reflection at 2θ = 41.21° supports a collinear ferrimagnetic configuration" (p.8–9)

**Internal evidence.** Fig. 7b covers 10–33° and shows a flat 3 K trace at 20.35°, so the absence is visible. For k = 0, a ferrimagnet with a transverse (canted) component ordered on the two sublattices gives intensity at (200), which is the standard test used in [16] too; it excludes long-range canted components of that type. It does not exclude local, disordered canting (which gives diffuse scattering and a reduced ordered moment). Table II's A-site moment 0.78 µB compares with a spin-only sum of 1.76 µB for the refined A-site occupancies (0.20 Cu 1 µB + 0.12 Co 3 µB + 0.17 Mn 5 µB + 0.07 Fe 5 µB; my calculation, ionic values assumed), about 44%; the B site 1.91 µB per site vs about 2.16 spin-only (4.31 per formula unit over two sites), about 89%. The A-site reduction is not discussed here; [16] attributes the same kind of reduction to local canting (C-001). The (400) region is outside the plotted window of Fig. 7b.

**Strongest reading.** On average the order is collinear (no long-range transverse component); local canting or incomplete ordering on the A site is not excluded and is hinted at by the reduced moment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** D-05
- **Basis:** paper: Fig. 7b, Table II; C-001
- **Would settle it:** refinement of a canted model, diffuse-scattering analysis, and M(H) saturation compared with the NPD net moment.
- **Summary:** No (200) intensity excludes long-range YK canting; "rules out non-collinear" overgeneralizes given the reduced A-site moment.

### D-07: Refined moments close to the XMCD moments

**Claim (verbatim).** "The refined magnetic moments at the tetrahedral (MTd) and octahedral (MOct) sites (Table 1) are close to the value obtained from the XMCD data." (p.9)

**Internal evidence.** Table II: M(Td) = 0.78(4), M(Oct) = 1.91(5) µB. Table I per-element XMCD moments (µB/atom): Fe 0.618, Ni 0.802, Mn −0.019, Co −0.333, Cr 0.520, none above 0.80. Weighting by the Table II occupancies gives, per formula unit, about 0.56 µB for the octahedral species without Co (0.20·0.802 + 0.40·0.520 + 0.31·0.618 + 0.23·(−0.019); 0.53 µB with the octahedral Co 0.08·(−0.333)) and about 0 µB for the tetrahedral site (0.12·(−0.333) + 0.17·(−0.019) + 0.07·0.618), against 1.91 and 0.78 µB from NPD: factors of about 3–4 (octahedral) and not comparable (tetrahedral). The paper does not state the normalization or which XMCD value it means; a single element can be matched (Ni 0.802 µB/atom against M(Td) 0.78 µB), so a reading under which "close" holds cannot be excluded, and the claim is therefore untested rather than contradicted. XMCD at 100 K and 2 T is 35 K below TC, probably unsaturated, and surface-sensitive, so a lower value is expected, which would make the statement "close" inaccurate in any case.

**Strongest reading.** The XMCD and NPD moments have the same sign pattern (octahedral and tetrahedral opposite); they are not close in magnitude on any normalization I could construct, and the sentence names none.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** C-05, D-05
- **Basis:** paper: Table I and Table II, p.7 and p.9
- **Would settle it:** the normalization used, and bulk M(H) at 3 K for the NPD net moment (about 3.0 µB per formula unit from 2 × 1.91 − 0.78).
- **Summary:** No stated comparison; XMCD site averages are a third or less of the NPD site moments on the normalizations I could construct.

### D-08: "Direct microscopic validation" of an effective exchange

**Claim (verbatim).** "these results provide direct microscopic validation of an effective exchange interaction governing the system." (p.9)

**Internal evidence.** The NPD yields ordered moments on two sublattices at 3 K and the propagation vector. No exchange constant is extracted, no spin-wave or temperature dependence of the order parameter is shown, and nothing in the data is specific to a statistically averaged Jex as opposed to any other source of the same ordered structure. The statement that the ordered state is "globally coherent" restates the existence of order.

**Alternatives.** Any k = 0 ferrimagnet gives this diffraction pattern.

**Strongest reading.** NPD shows the ordered structure and moments in one sample; it does not measure or validate an effective exchange.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-05, E-01
- **Basis:** paper: p.9; Fig. 7, Table II (no exchange parameter reported)
- **Would settle it:** the order parameter M(T) at several temperatures with a fit, or inelastic scattering giving the exchange scale.
- **Summary:** A diffraction pattern of the ordered state does not validate an exchange model; none is extracted.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-04
- Registry changes made in this phase: none
