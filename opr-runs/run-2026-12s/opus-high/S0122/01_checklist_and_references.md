# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (STS curves, STM images, XPS spectra, SAED/HR-TEM images, EDS spectra) available, with a location? | C-AVAILABILITY 1 | all figures; no availability statement |
| P-2 | Is the analysis (XPS fitting, roughness, gap extraction, d-spacing measurement) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 4, 7–9; p. 8 |
| P-3 | Does each reported quantity (gap, roughness, d-spacings, lattice parameters, binding energies) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | pp. 4–8 |
| P-4 | Are uncertainties propagated into derived values (lattice parameters from 2θ, gap from I–V)? | C-UNCERTAINTY 2 | pp. 4, 8 |
| P-5 | Are calibrations described (XPS energy scale and charge reference, SAED camera length, HR-TEM magnification, STM piezo)? | C-UNCERTAINTY 3 | Figs. 3, 4, 7, 8, 9 |
| P-6 | Is there a control in which the claimed effect should be absent (conventionally grown TiTe2; TEM specimen without ethanol; unexposed XPS surface)? | C-CONTROLS 1 | Secs. IV.i–v |
| P-7 | Were steps taken against expectation bias (choice of representative curves/images)? | C-CONTROLS 2 | Figs. 3, 4, 9 |
| P-8 | Is each ordinary alternative tested by a measurement (beam damage/contamination vs ethanol; tunnel-barrier/Coulomb-blockade vs band gap; tilt/bending vs monoclinic; mosaic vs superlattice)? | C-CONTROLS 3 | pp. 5–9 |
| P-9 | Are processing steps (XPS background and fit, STS smoothing/averaging, roughness levelling, image FFT) described? | C-PROCESSING 1 | Figs. 7–9 |
| P-10 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | Figs. 7–9 |
| P-11 | Do the features (gap, XPS components) survive reasonable processing changes? | C-PROCESSING 3 | Figs. 7–9 |
| P-12 | Is the evidence for tier-3 claims (8.22 meV gap at 298 K) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | p. 8 |
| P-13 | Does more than one independent technique support each headline claim? | C-EVIDENCE 2 | abstract claims |
| P-14 | Does every abstract and Summary statement match a result in the body, with the same scope? | C-EVIDENCE 3 | abstract; Sec. V |
| P-15 | Does any value lie beyond an established limit (spectral resolution at 298 K; RMS roughness of a cleaved vdW surface)? | C-EVIDENCE 4 | pp. 4, 8 |
| P-16 | Are samples and values the same everywhere (sample type for STM; c lattice parameter vs cited; ampule material)? | C-CONSISTENCY 1 | pp. 3–9 |
| P-17 | Can derived numbers be recomputed from the reported inputs (c from 2θ; Ti:Te ratio; ampule pressure)? | C-CONSISTENCY 2 | pp. 3–4 |
| P-18 | Does each figure show what the text says, with scale bars and labels that allow checking? | C-CONSISTENCY 3 | Figs. 3–9 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3, 4, 6, 8, 9 |
| P-20 | For each result, how many independent samples/locations, and what is the unit of replication? | C-STATISTICS 1 | all |
| P-21 | Are effects reported with sizes and uncertainties rather than qualitative statements? | C-STATISTICS 2 | XPS, EDS, roughness |
| P-22 | Is it disclosed how "representative" curves and images were chosen, and how many were taken? | C-STATISTICS 3 | Figs. 3, 4, 9 |
| P-23 | Is the scatter in the data what the measurement should give (noise in STS curves)? | C-STATISTICS 4 | Fig. 9 |

Dropped: none; C-STATISTICS 2 has no significance tests to examine and is kept only as a question about effect sizes.

### Techniques and ad hoc items

Techniques used: crystal growth in sealed ampule; XRD; SAED; HR-TEM; TEM-EDS; XPS; STM topography; STS. Ad hoc items written for growth, STS, SAED/HR-TEM/EDS under the beam, and XPS. None written for XRD beyond the core cards (the XRD claims are routine) or for STM topography (no images are shown to apply them to).

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | Is the product's composition measured (quantitative EDS/WDS or XPS) and is the transport/growth condition (transport agent, pressure) stated as in standard CVT growth of TiX2? | ad hoc | Tang et al., Chin. Phys. B 31, 037103 (2022), CVT with iodine plus "compositional and structural analyses" [C-005] | Sec. II, IV.i |
| P-25 | Is STS energy resolution at the measurement temperature (≈ 3.5 kBT plus modulation) stated and smaller than the feature claimed? | ad hoc | Derivation from the Fermi function (no outside source needed); low-temperature STS practice as in Chen et al., Nat. Commun. 8, 516 (2017), measured at 4.2 K [C-001] | p. 8, Fig. 9 |
| P-26 | Are STS set point, averaging and number of locations stated, and is dI/dV (or normalised conductance (dI/dV)/(I/V)) shown rather than a single I–V? | ad hoc | Feenstra, Stroscio & Fein, Surf. Sci. 181, 295 (1987) [C-009] (record only: unverified judgement) | Fig. 9 |
| P-27 | Is the electron dose (or current density and time) reported, and is the expected damage mechanism (knock-on threshold vs beam energy, radiolysis, contamination) considered? | ad hoc | Komsa et al., arXiv:1206.4407 / PRL 109, 035503 (2012) [C-004]; Egerton, Li & Malac, Micron 35, 399 (2004) [C-010] (record only) | Sec. IV.ii–iii |
| P-28 | Is a phase assignment from SAED supported by indexing (measured spacings and angles vs a structural model), with a calibrated camera length? | ad hoc | unverified judgement (standard TEM practice); compare Rajaji et al. (indexing by Rietveld refinement of XRD for the monoclinic C2/m phase) [C-003] | Fig. 3 |
| P-29 | Is the XPS binding-energy scale referenced (Fermi edge or C 1s), and are fit constraints (FWHM, spin–orbit ratio, background) stated? | ad hoc | unverified judgement (standard XPS practice) | Figs. 7, 8 |

## Part B: Reference triage

Record check: `verify_citations.py` was run on the 47 references for which a DOI was found (Crossref bibliographic search for DOIs; reference [41], a handbook, has none). Result: 45 matches, 1 mismatch, 1 lookup failed (HTTP 429). The mismatch, [42], is a first-name parsing difference ("Sky Zhou" in the record, "Zhou, J. S." in the paper; same title, journal and year): a match on inspection. [47] (Barsan et al.) failed by rate limit; the Crossref search had returned a record matching title, first author and year. Several "title not found" notes were caused by markup in the record titles; compared by hand, they match. No correction, retraction or expression of concern was reported for any record. [26] is dated 2020 in the record (online) and 2021 in the paper (issue): not a mismatch.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [5] Chen et al., Nat. Commun. 8, 516 (2017) | source of a number (negative gap −0.8 eV), lattice parameters, CDW | pp. 4, 8 | matches (doi:10.1038/s41467-017-00641-1) | none found | high |
| [34] Zhou et al., PRB 99, 125104 (2019) | one of two supports: hexagonal→monoclinic at 5.4 GPa | p. 5 | matches | none found | medium |
| [35] Rajaji et al., PRB 97, 085107 (2018) | one of two supports: hexagonal→monoclinic at 8 GPa | p. 5 | matches | none found | medium |
| [43] Rossnagel et al., PRB 63, 125104 (2001) | sole support: normal-pressure TiTe2 shows no phase transitions | p. 8 | matches | none found | medium |
| [23] Claessen et al., PRB 54, 2453 (1996) | support for CDW/low-T semiconducting phase (with [42]); also in [22-24] range on air stability | pp. 2, 8 | matches | none found | medium |
| [42] Zhou et al., 2D Mater. 7, 045032 (2020) | support for single-layer 2×2 CDW | p. 8 | matches (on inspection) | none found | medium |
| [36] Teweldebrhan & Balandin, APL 94, 013101 (2009) | comparison: beam damage in graphene | p. 5 | matches | none found | medium |
| [38] Joyner et al., Proc. R. Soc. A 358, 223 (1978) | comparison: LEED multiple spots from oxide | p. 6 | matches | none found | medium |
| [44] Dette et al., Nano Lett. 14, 6533 (2014) | source of a number: TiO2 gap 3.2 eV | p. 9 | matches | none found | medium |
| [45] Al-Kuhaili et al., J. Phys. D 35, 910 (2002) | source of a number: tellurium-oxide gap 3.5–3.75 eV | p. 9 | matches | none found | medium |
| [41] Chastain & King, Handbook of XPS (1992) | basis of XPS assignment (TiO2) | p. 7 | not checked (no identifier) | — | medium |
| [24] Park et al., ACS AMI 9, 29255 (2017) | one of several supports: air instability of SnSe2/MoS2 | p. 2 | matches | none found | low |
| [27] McTaggart & Wadsley, Aust. J. Chem. 11, 445 (1958) | background: Ti–Te phases | p. 2 | matches | none found | low (relevant to alternatives) |
| [31] Feng et al. (2023); [32] Tang et al. (2022) | comparison: lattice parameters / conventional growth | p. 4 | match | none found | low |
| [25], [26], [33] | background: TiTe3 | pp. 2, 5 | match | none found | low |

Background, low priority: [1]–[4], [6]–[22], [28]–[30], [37], [39], [40], [46]–[48]. All records match (with [47] matched by search only); none carries a notice.

### Incomplete or placeholder citations

- None of the form "[ref]". Several statements central to the paper carry no citation: that bulk TiTe2 grown conventionally is "inert to ambient air" (p. 2), "very stable in air" (p. 4) and stable "without any detectable degradation or contamination for several days" (p. 6); that conventional TiTe2 is "grayish-black" (p. 3); the ASF values (p. 7); the 92 K CDW value is attributed to [23,42] although it is reported in [5].
- The range "[22-24]" (p. 2) for air instability of MBE SnSe2 and single-layer MoS2 includes [23], a band-structure study of TiTe2.

### Relevant work not cited

- The paper's own [5] (Chen et al. 2017), which reports the 92 ± 3 K single-layer CDW and states that no CDW occurs in bilayer and multilayer TiTe2, is the direct source for the CDW statements on p. 8 but is not cited there.
- Displacement thresholds in TMDs including TiTe2 (Komsa et al. 2012, [C-004]) would bear on whether 190 keV electrons displace Te, a question the e-beam section does not raise.

## Reading list (proposed, fixed in Phase 2)

[5], [35], [36], [42], [43], [34], [23], [38], [44], [45], [41]; plus Komsa et al. (2012) as a source the review brings in.
