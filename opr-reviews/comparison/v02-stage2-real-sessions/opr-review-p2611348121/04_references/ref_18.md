# Reference [18]: Hung et al., Phys. Rev. Applied 17, 034025 (2022)

**Why it is on the reading list.** Main outside support for claim A-07 (the "range consistent with what has been measured experimentally" for the dipole magnitude); the paper's search range for the dipole, which sets the magnitude range the localization is run over (B-02), leans on it.

## 1. Record

Record check: matches. "Probing Hundreds of Individual Quantum Defects in Polycrystalline and Amorphous Alumina", Phys. Rev. Applied 17, 034025, published 9 March 2022, doi:10.1103/physrevapplied.17.034025 (Crossref record opened in this run). The six authors and the year agree with the reference text. The arXiv version is arXiv:2107.04131v3 (1 March 2022), and its journal reference field gives the same citation.
Notices on the source: none found. The Crossref record has no update or correction field, and the APS abstract page opened in this run showed no erratum or retraction text (searched the page text only).

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/2107.04131 (PDF https://arxiv.org/pdf/2107.04131v3, 14 pages including appendices A to G). The APS abstract page https://journals.aps.org/prapplied/abstract/10.1103/PhysRevApplied.17.034025 was also opened for the record check only. The arXiv v3 text was converted with pdftotext and read in full for the dipole extraction, the results and the discussion; the figures were not inspected as images.

## 3. What the source reports

- System, material or population: individual two-level systems (TLSs) in alumina dielectric of parallel-plate capacitors in a superconducting lumped-element microwave resonator (about 4.4 and 5.0 GHz, Al/alumina/Al trilayers on a 3-inch Si substrate, in situ growth). Two film types: polycrystalline gamma-Al2O3, 20 nm thick, electron-beam evaporated from Al2O3 pellets (394 TLSs), and amorphous a-AlOx, 14.7 nm thick with x = 1.3 +/- 0.1, made by eight cycles of 1 nm Al plus static oxidation (189 TLSs). Neither film is atomic-layer deposited, and neither is in a semiconductor heterostructure.
- Method: a dc electric field E_ex up to 90 kV/m is applied across the capacitors, and resonator transmission |S21| is recorded against frequency and field. Each TLS shows a hyperbolic energy curve, E = sqrt((D + 2 pz E_ex)^2 + D0^2), from which the dipole component pz along the field (the film growth direction) is fitted. The field is taken as the bias voltage divided by the dielectric thickness (D = D|V=0 + 2 pz V_bias / l0, with l0 the dielectric thickness). Only well-defined hyperbolas are analysed. The raw histogram is converted to a "material" distribution by correcting for the higher chance of seeing large dipoles.
- Conditions or regime: at or below 60 mK, fewer than one probe photon, TLSs with tunneling energies in the 4 to 5 GHz band, bias range roughly -30 to +30 kV/m for the amorphous film.
- Main results: polycrystalline film, material mean pz = 2.6 +/- 0.3 D (0.54 +/- 0.06 eÅ), sigma = 1.6 +/- 0.2 D (0.33 eÅ), a single Gaussian-like peak, measured-histogram mean 3.5 D, maximum about 8.6 D. Amorphous film, measured values from 0.5 to 16 D with an average of 6.0 D, material mean 4.6 +/- 0.5 D (0.96 +/- 0.1 eÅ), sigma = 2.5 +/- 0.3 D (0.52 eÅ), two peaks, and 10 % of TLSs above 8.6 D (1.8 eÅ). Using 1 D = 0.208 eÅ (the source's own conversions agree), the largest measured value of 16 D is about 3.3 eÅ, and the smallest, 0.5 D, about 0.1 eÅ. The source compares these with earlier amorphous-alumina measurements it cites (2.3 to 7.4 D, 1.0 to 2.9 D, up to 6.0 D and up to 4.8 D) and with density-functional and molecular-dynamics models (hydrogen-based defects up to about 3 D, oxygen-based defects 4.2 to 6.5 D). In eÅ the cited measurements and models all lie at or below about 1.6 eÅ. It concludes the large moments agree "only with oxygen-based TLS models".
- What it says about the dielectric constant and where the defects sit: the permittivity enters only through the zero-point field E_rms and the loss-tangent expression, with no value for alumina given in the text I read, and I found no local-field or screening correction applied to the dipole extraction. It does not locate the TLSs within the film (no statement about interface versus bulk). It says only that the extraction accuracy "is limited by the uniformity of thickness of alumina" (thickness can vary from 10 to 20 nm in rare cases).
- Limitations its authors state: only pz (the projection on the field) is measured; the amorphous film's distribution does not fit a Gaussian by maximum likelihood and the extraction misses many TLSs (large-dipole TLSs shift and are lost, small-dipole ones are slow to resolve), so no anisotropy claim is made for it; the grown-film TLSs switch more in the amorphous film.

Supporting quotation (within the rubric's limit): "The extracted pz shows a broad range in value from 0.5 to 16 D with an average of 6.0 D" (Sec. III, amorphous film; 1 D is about 0.21 eÅ, so 16 D is about 3.3 eÅ)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2, search-space description: "the magnitude of the monopole displacements varied from 1 Å to 10 Å. This is a proxy for the electric dipole moment of the defect and is a range consistent with what has been measured experimentally [18]." This is the only place [18] is cited. | That electric dipole moments in the range 1 to 10 eÅ (a unit charge displaced by 1 to 10 Å) are consistent with measured defect dipole moments. | A-07 |

Places that depend on that range without citing [18]: the magnitude range scanned in the search (B-02); the resulting dipole magnitudes reported, 3 to 4 eÅ for the experimental fluctuator (D-03, and the abstract) and up to 6 eÅ and 1 to 10 eÅ for the synthetic ones (E-01, E-06). The paper does not compare its own result to [18] anywhere else.

## 5. Alignment

- Same system, material or population? No. [18] measures TLSs in alumina in superconducting resonator capacitors, with Al electrodes on both sides, in e-beam-evaporated polycrystalline or thermally oxidised amorphous films, at about 5 GHz and below 60 mK. The paper under review concerns a charge fluctuator in an ALD aluminum oxide layer of a Si/SiGe gated device, and the paper does not state what this defect is. A tunneling TLS of the standard model is one candidate, but [18] gives no information on defects in ALD films.
- Same regime (temperature, scale, geometry, dose, population)? Partly. The film thicknesses (15 nm in the paper under review, 14.7 and 20 nm in [18]) are similar, but the field geometry, the electrode materials, the deposition method and the measurement frequency are different.
- Same quantity? Not quite. [18] reports pz, the projection of the dipole along the applied-field direction, extracted from the field-induced curvature of the TLS energy and assuming the field is the applied voltage over the film thickness, with no stated local-field correction. The paper under review uses a bare point charge moved over a distance (charge times displacement, in eÅ) inside a dielectric simulation that includes screening, and calls it "a proxy" for the dipole. A projection is at most the full dipole, so [18]'s values can be read as lower bounds on the full moment. Beyond that, whether the two definitions correspond is not addressed by [18].
- Experiment or theory, and does the paper treat it as the right one? Experiment, as the paper says ("measured experimentally"). But the numbers fit only part of the range: of the 1 to 10 eÅ scanned, values from 1 up to about 3.3 eÅ lie within the measured range of [18]; values from about 3.3 to 10 eÅ (16 to 48 D) are above the largest dipole [18] reports and above all the measured and calculated values quoted in [18]. The means in [18] are 0.5 to 1 eÅ, below the lower end of the scanned range, and the paper's result of 3 to 4 eÅ sits at or just above the largest value seen in [18]'s amorphous film (about 10 % of that film lies above 1.8 eÅ).
- Does the source report the opposite, or a null result? No. It does not report values above about 3.3 eÅ, and it does not say they are excluded: the amorphous-film extraction is acknowledged to miss many TLSs.

## 6. Citation verdict

Supports in part

The source supports a narrower statement: measured TLS dipole components in alumina in resonator circuits span about 0.1 to 3.3 eÅ (0.5 to 16 D), mostly below 2 eÅ. The lower part of the paper's 1 to 10 eÅ range is consistent with that, and the upper part (about 3.3 to 10 eÅ) is not covered by [18], nor by the other measurements and models quoted in it. The system also differs from the one the paper studies.

## 7. Consequence

A-07: the verdict should take "Partially Supported" at most. What is established is the narrower statement that dipoles of about 0.1 to 3.3 eÅ have been measured for TLSs in resonator-circuit alumina; the claim as written (the whole 1 to 10 eÅ range consistent with measurement) is not established by [18], and the range is not tied to ALD alumina in Si/SiGe. Severity for A-07 is Minor if the localization does not depend on the upper part of the range, because the paper presents the range as a search space. It rises if the 3 to 4 eÅ result is used to argue that the fluctuator is an ordinary alumina TLS.
D-03 (the 3 to 4 eÅ result), E-01 and E-06 (synthetic dipoles up to 10 eÅ): the reviewer should not take support for the physical plausibility of these dipole magnitudes from [18]. The 3 to 4 eÅ found is at or just above the largest measured dipole in [18], and so it is a point to raise as a caveat for D-03 (is the defect a standard-model TLS, or something else?), not as a contradiction: [18] measures a projection and a different quantity, in different films, and neither excludes it. B-02: the search range of 1 to 10 eÅ is wider than [18]'s data, which does no harm to the search itself.
Other claims, including F-05 and the localization (D-01), do not depend on [18]. No Phase 3 file was edited by this deep-dive; the changes above are for the Phase 3 verdicts to take.

Citation id in the citations table: C-005
