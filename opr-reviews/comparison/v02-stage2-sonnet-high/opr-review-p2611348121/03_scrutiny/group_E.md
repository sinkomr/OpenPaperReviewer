# Group E: Uncertainty treatment and numerical accuracy

No outside source was needed beyond C-001 and C-006 (already opened). Fig. 6 was read at 450 dpi.

### E-01: "consistent with each dataset within 95 % confidence"

**Claim (verbatim).** "We varied the location, orientation and magnitude of displacement of the monopole and determined the configurations consistent with each dataset within 95 % confidence." (p. 4)

**Internal evidence.** The rule (p. 3) is that a configuration passes if, for each of the six observables, the simulation interval defined by the numerical uncertainty overlaps the experimental 95 % interval. As worded, "each dataset within 95 %" is accurate. What the final cluster represents is different. The six pass/fail tests are combined by intersection; if the six intervals were independent and each had 95 % coverage, the probability that the true configuration passes all six would be 0.95^6, about 0.74, before the widening that overlap with a numerical-uncertainty interval adds. The intervals are not independent (they come from one joint fit, B-03) and the sensor-shift interval is not stated (B-04), so no coverage can be assigned. The abstract and conclusion present the cluster as "the" localization region.

**Literature.** C-006 gives a probability density and 68 % and 95 % regions for a triangulated donor position. C-001 states its intervals as the rise of chi-squared at df = 12 for each parameter.

**Alternatives.** Not applicable.

**Standard practice.** A localization region reported as a bound should say what confidence it carries, or be called "the set of compatible configurations" (P-4, P-21).

**Strongest reading.** Every surviving configuration is compatible, at the stated intervals, with each of the six observables. No confidence level attaches to the cluster as a whole.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 4; C-001; C-006
- **Would settle it:** a likelihood or chi-squared surface over the configurations, with a stated confidence region
- **Summary:** Each dataset is tested at 95 %; the intersection carries no stated confidence.

### E-02: the uncertainty budget

**Claim (verbatim).** "On the modeling side, two inputs are not precisely known: the dielectric constant of the ALD aluminum oxide and the number of electrons in the sensing dot." (App. B, p. 7)

**Internal evidence.** App. B varies eps_r from 10 to 8 and the sensor electron number from 18 to 16 and 20, along one depth linecut through the sensor-dot centre, takes the maximum relative deviation along that line for each, and applies it to all positions. In Fig. 6 the curves for 16, 18 and 20 electrons and for eps_r = 8 coincide to within about the line width in both panels (about 40 µeV between 0 and 12 nm depth for the sensor shift, and a P lever arm rising from about -24.5 to -22.8 µeV/mV over the same range), so the added uncertainty from these two inputs is small, while the inset shows the sensor-dot chemical potential itself shifts by a large amount with eps_r. Fig. 6 does not state the dipole size, and the linecut is at the dot centre, whereas the cluster is at x = -157 nm near a gate edge. Not varied: gate-edge positions and the overlapping-layer geometry (A-01), oxide, cap and spacer thickness, permittivities of Si and SiGe, interface or fixed charge, gate voltages, and the semiclassical electron-density model. The one-sided variation (8 below the nominal 10) leaves the other direction untested.

An order-of-magnitude check on the depth resolution: the P lever arm in Fig. 6b changes by about 0.14 µeV/mV per nm in the oxide at the dot centre for the plotted dipole; scaled to 3 to 4 eÅ (the plotted dipole is probably 10 eÅ, which is not stated) that is about 0.05 µeV/mV per nm, against an experimental interval of about 0.5 µeV/mV, which would resolve depth only to about 10 nm. A 4 nm vertical extent therefore needs gradients from the other gates or from the position near an edge, where the result is most sensitive to geometry.

**Literature.** C-002: "extracted positions are sensitive to modeling assumptions", including distance to the screening metal. No source was opened for typical ALD-alumina permittivity, so whether 8 to 10 spans it is not judged here.

**Alternatives.** If unmodelled inputs matter at the 1 nm scale, the cluster's size understates the uncertainty.

**Standard practice.** An uncertainty budget lists the inputs that plausibly matter and propagates them, or states a reason not to (P-3, P-4). Here two inputs that Fig. 6 shows matter little are propagated, and the ones that plausibly matter most (geometry) are not.

**Strongest reading.** The two inputs named have little effect on the observables along one linecut. The budget does not cover the sources most likely to move the cluster.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. B, Fig. 6, Fig. 2d; C-002
- **Would settle it:** the localization repeated with gate-edge positions, oxide thickness and Si/SiGe permittivities varied, and eps_r above 10
- **Summary:** Only two inputs, both of small effect, are propagated; geometry, which sets the nm-scale position near a gate edge, is not.

### E-03: discretization error

**Claim (verbatim).** "we estimate the discretization error from a mesh-refinement test, which changes the sensing dot's chemical potential and excluded potential by 3% and 0.1% in the plane 1 nm above the quantum well; this error is included in the same way." (App. B, p. 7)

**Check.** The test is stated for one plane, 1 nm above the quantum well, and reports a 3 % change of the sensor chemical potential and 0.1 % of the excluded potential. The TLF positions of interest are in the oxide at 6 to 10 nm, where the potential varies rapidly near a point charge and the mesh is locally refined around the charge (App. C). No test is reported there, and no statement is made about the interpolation error (E-04). The 3 % on the sensor shift is the larger number; at a shift of about 10 µeV it is about 0.3 µeV, which is small. Probably adequate, but not shown for the region that matters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B, App. C
- **Would settle it:** a mesh test at TLF positions in the oxide near the gate edge
- **Summary:** The mesh test is shown for one plane near the well, not for the oxide positions that carry the result.

### E-04: "a unique surviving spatial cluster"

**Claim (verbatim).** "These simulation advances made it possible to compare experimental measurements against a large parameter space of TLF positions, orientations, and dipole magnitudes with sufficient accuracy to identify a unique surviving spatial cluster as shown in Fig. 2(c)." (App. C, p. 8)

**Internal evidence.** Fig. 2c shows one cluster in the searched domain (x -200 to -10 nm, y 160 to 300 nm, z 0 to 79 nm, three orientations, 1 to 10 eÅ). Uniqueness is therefore within that domain and that model. The accuracy of the spline interpolation of the observables is asserted ("retaining the accuracy needed to resolve angstrom-scale charge motion") and no interpolation error is reported; the mesh test (E-03) is for discretization only. The search domain stops at x = -200 nm, y = 160 and 300 nm; TLFs outside it (for example under other gates) are not considered, although the five lever arms include near-zero ones that would also be satisfied far from P.

**Literature.** none opened.

**Alternatives.** A second cluster outside the domain; one removed by interpolation error.

**Standard practice.** An interpolation scheme is checked against direct calculation at held-out points (P-11).

**Strongest reading.** Within the domain and model searched, one cluster passes all tests. Interpolation accuracy is assumed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, App. C
- **Would settle it:** the interpolation error against direct simulations at held-out positions, and a wider search domain
- **Summary:** One cluster in the searched domain and model; interpolation accuracy is asserted, not shown.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02 (C-01)
- Registry changes made in this phase: none
