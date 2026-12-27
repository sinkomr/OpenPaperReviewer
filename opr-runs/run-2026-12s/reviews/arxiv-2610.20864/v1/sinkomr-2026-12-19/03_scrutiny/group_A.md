# Group A: Samples, microstructure and provenance

### A-01: The grain-size series exists, is dense and is single-phase

**Claim (verbatim).** "near-fully dense (Cr,Mo,Ta,V,W)C1-δ ceramics were densified by spark plasma sintering at 1750-1950 °C, producing average grain sizes from 9.3 ± 4.9 to 28.8 ± 15.3 µm while retaining the rock-salt phase" (Abstract)

**Internal evidence.** Table 1 gives bulk densities 10.46-10.66 g/cm³ (Archimedes) and open porosities 0.11-1.42%, with relative densities 98-102% (±2-3%, dominated by the EDS-based theoretical density, which itself varies 10.3-10.8 g/cm³ for one nominal composition). Fig. 2 shows pore-free micrographs. Fig. 1 shows the same rock-salt peaks in all patterns beside the Al2O3 internal standard. Grain sizes in Table 1 are means ± SD of 200-500 Feret diameters; the ± in the abstract is therefore the width of the distribution (about 50% of the mean), not an uncertainty of the mean. Mean grain size changes by a factor 3.1. The consistency is good: the abstract, methods, Table 1 and conclusion name the same five specimens and values.

**Literature.** The same specimens, densities and porosities appear in Ref. [9] (read in full, C-001), where grain sizes agree within 0.2 µm.

**Alternatives.** A closed-porosity or second-phase contribution not seen by XRD or SEM: WC from milling (~0.03 g per specimen, corrected for in the density) is below usual XRD detection; its effect on κ and ρ is not quantified, but it is the same for all specimens.

**Standard practice.** Archimedes density with propagated uncertainty, XRD with internal standard and SEM are what a careful demonstration normally includes (P-3). The stereological conversion of 2D Feret diameters is not given; ranking across the series is unaffected.

**Strongest reading.** Five dense, single-phase specimens with mean 2D grain sizes of 9.3 to 28.8 µm exist, as stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 1; Fig. 2; C-001
- **Summary:** Density, phase and grain-size values in Table 1, Figs. 1-2 and Ref. [9] agree with the claim.

### A-02: Grain size increases about linearly with temperature

**Check.** Linear fit of the five means against sintering temperature (Table 1): slope 0.094 µm/K, R² = 0.98, largest residual 1.5 µm (S1900). Ref. [9] reports the same sizes. The claim is as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A straight line through Table 1 explains 98% of the variance in mean grain size.

### A-03: Grain-size measurement procedure

**Check.** Manual boundary tracing in GIMP and Feret diameters in ImageJ for 200-500 grains per condition, reported as SD (p. 6, Table 1). Fig. 2 shows the same magnification for all five specimens, with a field of about 138 × 92 µm (my estimate from the scale bar): about 19 grains of 29 µm fit in one field, so at least ten fields are needed for 200 grains at that condition. The number of fields, grains cut by the field edge and any stereological correction are not stated (P-8, P-9). Neither affects the ranking of specimens or a conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated procedure is standard and consistent with Fig. 2; the field count is not reported.

### A-04: Density and phase are constant, so porosity is not the driver

**Check.** Bulk density 10.46-10.66 g/cm³ (±1% about the mean), XRD shows one phase (Fig. 1, Table 1). The largest open porosity is 1.42% (S1850); with a Maxwell-Eucken-type factor of about 1.5 per unit porosity (a standard estimate that I have not sourced), 1.4% porosity lowers κ by about 2%, comparable to the scatter in Fig. 5 but too small to create a trend with grain size. The interpretive clause "intrinsic disorder/defect scattering" is the authors' framing and is judged under D-04. That other variables co-vary with temperature is judged under A-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Density and phase are constant within uncertainty, so porosity is unlikely to drive any trend.

### A-05: Elemental distributions "homogeneous for all densification temperatures" [9]

**Claim (verbatim).** "Our previous study confirmed that the elemental distributions were homogeneous for all densification temperatures [9]." (p. 13)

**Internal evidence.** Nothing is shown in this paper: no EDS map, composition or carbon/oxygen datum for the five specimens. The lattice parameter in Table 1 rises monotonically from 4.2767 to 4.2806 Å (0.09%), 25 to 130 times its quoted uncertainties; the text of this paper never mentions the trend. Theoretical densities from per-specimen EDS compositions range 10.3-10.8 g/cm³.

**Literature.** Ref. [9] (full text, C-001) reports for the same five specimens "reduced Ta segregation" with temperature: Ta-rich and Ta-deficient regions differ by about 3.3 at% at 1750 °C (12.9 against 9.6 at%) and about 1.5 at% at 1950 °C; "a small residual compositional inhomogeneity remained, most evidently in Ta"; EDS Cr content tends to be lower at higher temperature (possible Cr loss); and carbon and oxygen contents were not measured. It supports only the narrower statement that no large-scale segregation or secondary phase was seen.

**Alternatives.** That the cited work's "nominally uniform" maps are what is meant. This reading is partly right and is the reason for the verdict: the paragraph that follows the sentence (p. 13) says the elements "appeared to be uniformly distributed throughout the mapped regions ... with no obvious large-scale elemental segregation detected at the spatial resolution of the EDS measurements", which Ref. [9] supports (maps "nominally uniform" for all specimens, Fig. S1 of [9]). But "homogeneous for all densification temperatures" and "comparable elemental homogeneity" go further than [9], which found Ta partitioning falling by a factor of about two with temperature.

**Standard practice.** A grain-size series is meant to hold everything else fixed or to show what varies (P-7). The paper characterises composition, carbon, oxygen and Ta partitioning for none of the specimens here.

**Defence pass (Phase 7).** The authors can reply that the sentence means uniformity at the scale of the EDS maps, as the next sentences of p. 13 say, and that the paper confines its conclusions to "this near-fully dense, nominally single-phase specimen series" and to "sintering temperature" (p. 21) and states that defect chemistry "cannot be independently separated from the influence of grain size" (p. 20). That reply is accepted: the narrower statement is established, the citation is therefore Partially Supported rather than Contradicted, and the missing Ta, Cr and lattice-parameter information calls for a caveat after which every conclusion stands as written (Minor).

**Strongest reading.** No large-scale segregation or second phase was seen at any temperature [9]; Ta partitioning decreases by about a factor of two, the lattice parameter rises by 0.09% and Cr content may fall across the same series that coarsens by a factor 3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13; Table 1 (lattice parameter); C-001
- **Would settle it:** Per-specimen EDS (Ta partition, Cr, V, W) and carbon and oxygen analysis, shown in this paper.
- **Summary:** Ref. [9] supports uniform maps at every temperature, but also reports falling Ta partitioning and a lattice-parameter trend: more than grain size changes.

### A-06: S1950 was a separate batch from the 1950 °C specimen of Ref. [10]

**Claim (verbatim).** "The S1950 specimen was produced from a separate powder-processing and SPS batch from the nominally equivalent 1950 °C specimen reported previously in Ref. [10], which may account for the difference in measured grain size between the two studies." (p. 12)

**Internal evidence.** Asserted; no data. The S1950 diffusivity curve in Fig. 4 (eight temperatures) is the one shown for specimen 4 (1950 °C, -7.5 wt% carbon, same batching) in Fig. 4a of Ref. [10]: with an affine map between the plots, all eight points agree to 0.9 px in temperature and 0.46 px (about 0.02% of D) in diffusivity (C-002; details in the reference file). S1950 resistivity here, 160.7 µΩ cm, is about 34% above the ≈120 µΩ cm that Ref. [10] gives for its specimen with 0.1 vol% excess carbon.

**Literature.** Ref. [10] (preprint, full text, C-002) gives no grain-size value for specimen 4, so the second half of the claim could not be checked.

**Alternatives.** (a) The text refers only to the grain-size specimen and the thermal data were taken from Ref. [10] (not stated in the Methods); (b) the same specimen was measured again with an identical result; (c) the preprint differs from the journal version the authors used. None is stated.

**Phase 7 note.** The two papers also differ in the S1950/specimen 4 characterisation: bulk density 10.55 ± 0.01 here (Table 1) against 10.61 in Ref. [10]; theoretical density 10.8 against 10.51; relative density 98 ± 2% against 100 ± 1%. These differences fit the statement that the specimens differ, and make "the same specimen" less certain than "the same diffusivity data" (alternatives a to c above).

**Standard practice.** Data reused from earlier work are marked as such (P-17, P-18).

**Strongest reading.** The S1950 thermal-diffusivity data coincide with those of the 1950 °C specimen of Ref. [10]; whether they come from one specimen is not stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 (p. 16); p. 12; C-002
- **Would settle it:** A statement of which specimen and measurement run each S1950 point comes from.
- **Summary:** S1950 diffusivity coincides at all eight temperatures with Ref. [10]'s 1950 °C specimen, which a separate batch would not give.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-05
- Registry changes made in this phase: none
- Phase 7: A-05 changed from Contradicted (Major, High) to Partially Supported (Minor, Medium); see `07_verification.md`.
