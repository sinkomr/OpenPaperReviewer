# Group A: Sample, structure and the kagome framing

Passages re-read: p. 1 (introduction), p. 2 (methods), p. 3 (structure paragraph), Fig. 1 at 110 dpi.

### A-01: Tb atoms form a distorted kagome lattice

**Claim (verbatim).** "in which Tb atoms form a distorted kagome lattice embedded within a complex Ti–Al framework" (Abstract; p. 3, Fig. 1(a), (b))

**Internal evidence.** The paper does not determine atomic positions. It shows two θ–2θ scans and a Laue pattern, takes the structure type from [22, 26], and draws one Tb layer in Fig. 1(b). The claim therefore rests on the structure type (A-02).

**Literature.** [26] was read in full [C-007]. Its Table 4 lists the rare earth of the isotypic Ho and Dy compounds on a single 12k site, (0, 0.47, 0.1) for Ho, and gives "Ho–Ho—3.49 Å". Reviewer's calculation from that site with the paper's a = 11.03 Å, c = 17.7 Å: each layer holds three Tb per cell at (x, 0), (0, x), (−x, −x) with x = 0.47, which is a kagome net (ideal x = 0.5) with four in-plane neighbours at 0.503a = 5.54 Å and rotated triangles. So a twisted kagome net of Tb within each layer follows from the structure type. The same site also gives one Tb neighbour in the adjacent layer at √[(0.06a)² + (0.2c)²] = 3.60 Å, close to the 3.49 Å of [C-007]. The nearest Tb neighbour is thus out of the layer, and the layers come in pairs. The paper does not mention this.

**Alternatives.** None for the in-layer geometry. The description is incomplete rather than wrong.

**Standard practice.** A single-crystal refinement or a table of positions and Tb–Tb distances is usual when a lattice geometry is a paper's framing. It is not needed for the statement as written (P-12, P-17).

**Strongest reading.** Tb occupies layers that are distorted kagome nets, as the claim says. The lattice of Tb as a whole is a stack of paired kagome layers whose shortest Tb–Tb contact is between the layers.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), p. 3; C-007
- **Summary:** The structure type gives twisted kagome Tb layers (reviewer's calculation from the 12k site); the shortest Tb–Tb distance, about 3.5 Å, is between paired layers and is not mentioned.

### A-02: Ho6Mo4Al43 structure type, P6₃/mcm

**Check.** [26] states that Dy6Ti4Al43 and Ho6Ti4Al43 "belong to isotype compounds of the Ho6Mo4Al43 (P63/mcm, hexagonal) type" [C-007]; it does not treat the Tb compound. [22] could not be opened [C-008]. In the paper's own data, the (00l) scan shows only even l and the (h00) scan all h from 2 to 8, as P6₃/mcm requires, and all peaks fall at the angles computed from the stated cell (A-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The isotypic Dy and Ho compounds are documented in a source read in full, and the paper's reflections obey the space group's conditions; [22] was not reached.

### A-03: Lattice parameters

**Check.** Recomputed for Cu Kα with d(h00) = (√3/2)a/h and d(00l) = c/l: (200) 18.6°, (400) 37.6°, (600) 57.9°, (800) 80.4°; (002) 10.0°, (004) 20.1°, (006) 30.3°, (008) 40.8°, (0010) 51.6°, (0012) 63.0°. The peaks in Fig. 1(c), (d) sit at these angles within the ±0.5° reading uncertainty. The cell gives a density of 4.11 g cm⁻³ for Z = 2, in line with 4.08–4.12 g cm⁻³ listed for the Dy and Ho compounds in [C-007]. No uncertainties are given, and the comparison with Yb6Ta4Al43 in [22] could not be checked [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted reflections agree with the stated cell; uncertainties are missing.

### A-04: Single crystal without twinning

**Check.** Fig. 1(e) shows sharp, unsplit Laue spots with the sixfold pattern that the simulation in Fig. 1(f) reproduces, and the θ–2θ scans show a single family of reflections each. One pattern from one face does not exclude a twin elsewhere in the crystal, but the claim is worded as "suggest".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Sharp single Laue spots and single-family θ–2θ scans support the hedged statement.

### A-05: EDS composition close to 6:4:43

**Claim (verbatim).** "was found close to the stoichiometric ratio of 6:4:43 within the experimental uncertainty" (p. 2)

**Internal evidence.** Asserted. No measured composition, spectrum, number of points or uncertainty is given in the paper or the supplement.

**Literature.** Not applicable.

**Alternatives.** Not applicable: there is no observation to explain.

**Standard practice.** A table of atomic percentages with their spread over several points (P-3, P-9). The later conclusions do not turn on the exact composition, and the diffraction is consistent with the phase.

**Strongest reading.** The crystals are of the intended phase, which the diffraction supports. The composition statement itself has no data behind it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, Experimental details
- **Would settle it:** the measured EDS atomic percentages with their point-to-point spread.
- **Summary:** The composition is asserted without any numbers.

### A-06: A geometrically frustrated lattice

**Claim (verbatim).** "The Tb ions form a distorted kagome network within these layers (Fig. 1 (b)), providing a geometrically frustrated lattice for the magnetic interactions." (p. 3)

**Internal evidence.** No measure of frustration is offered. The paper's own numbers point the other way: θ ≈ +29 K (for H ∥ c) and T_N ≈ 19 K give |θ|/T_N ≈ 1.5, where strongly frustrated magnets have ratios well above that, and the sign of θ is ferromagnetic, for which a kagome net is not frustrated. The entropy at T_N is a large fraction of what the paper says is available (C-04), with only a modest tail above T_N. The ordered state saturates in about 1 T with 9 μB per Tb.

**Literature.** From the structure type, the shortest Tb–Tb contact is between layers, not within the kagome net (A-01, [C-007]), so the in-plane triangle geometry need not control the leading exchange.

**Alternatives.** An unfrustrated layered antiferromagnet: ferromagnetic coupling within layers or pairs, weak antiferromagnetic coupling between them, strong easy-axis anisotropy. This accounts for θ > 0, the low metamagnetic field and the full saturation, and nothing in the paper excludes it.

**Standard practice.** A frustration ratio from a direction-averaged Weiss temperature, or diffuse scattering, or a determined magnetic structure (P-7, P-13).

**Strongest reading.** The Tb layers have kagome connectivity. That the magnetism is geometrically frustrated is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 (θ ∼ 29 K, T_N ∼ 19 K), Fig. 4(a); C-007
- **Would settle it:** Curie–Weiss fits for both field directions giving the averaged θ, and the magnetic structure from neutron diffraction.
- **Summary:** No frustration measure is given, and the paper's θ ≈ +29 K against T_N ≈ 19 K indicates little frustration.

### A-07: HoAgGe as a distorted-kagome precedent

**Check.** [21] was read in full on PubMed Central [C-006]. It reports that in HoAgGe "Ho atoms are arranged in a distorted Kagome lattice", attributes the anomalous Hall conductivity below T_N to "nonvanishing Berry curvature generated by the formation of Weyl points under the influence of the external magnetic field", and attributes it above T_N to skew scattering. The paper's sentence matches this. HoAgGe has a different structure type (ZrNiAl), so the precedent is for the idea, not for Tb6Ti4Al43.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited paper says what it is cited for.

### A-08: Earlier polycrystalline work reported metamagnetism

**Claim (verbatim).** "previously investigated by Wolff et al. in polycrystalline samples, where metamagnetic transitions were reported in several compounds [22, 23]" (p. 1)

**Internal evidence.** None; this is a statement about [22, 23].

**Literature.** The records of [22] and [23] exist as cited. Neither could be opened: the publisher's pages were not reachable from this run [C-008]. [C-007] cites [22] for "data on the magnetic properties" of the Dy and Ho members, which confirms only that [22] reports magnetic data on the family.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable. A reader would also want to know what [22] reported for Tb6Ti4Al43 itself (ordering temperature, Weiss temperature, critical field), since the present paper does not compare its values with the earlier ones.

**Strongest reading.** [22] reports magnetic measurements on the R6T4Al43 family.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008
- **Would settle it:** reading [22], in particular its entries for Tb6Ti4Al43.
- **Summary:** The cited sources could not be opened in this run.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
