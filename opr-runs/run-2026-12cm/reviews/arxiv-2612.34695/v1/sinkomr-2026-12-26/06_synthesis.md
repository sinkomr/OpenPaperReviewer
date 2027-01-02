# Review of "Robust production of cubic boron arsenide (c-BAs)"

| | |
|---|---|
| Paper | arXiv:2612.34695v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial: some sources reached only as metadata or an uninformative abstract |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a chemical-vapor-transport recipe (NH4I transport, 900/800 °C, B:As 1:2.3, 5 weeks) that gave roughly millimetre-sized cubic BAs in six of six tubes, with product masses above 15% of the boron-limited maximum. Those results follow from its tables. What does not follow is "high-quality" and "single-crystal": no diffraction on a whole crystal, transport property or impurity measurement is given, and the XRD pattern, from a sample of unstated form, shows several orientations. No advance over published growth is demonstrated. The main reason for caution is that crystal quality is asserted from phase identification alone.

**In plain language.** The authors grew small crystals of boron arsenide, a material of interest for carrying away heat, and got about the same result six times. The tests show the material is boron arsenide. They do not show how good the crystals are, whether each one is a single crystal, or that the method beats earlier ones.

## 2. What the paper establishes

- A fully specified charge and furnace programme (B-01, B-02); the masses, ratio and iodine density are consistent.
- Cubic BAs by XRD line positions, electron diffraction, lattice spacing, Raman and band-edge PL (C-05, C-06, C-07, C-09, C-10, C-11). The indexing recomputes correctly.
- Faceted bodies about 1 mm across (C-01), and six listed 5-week tubes with 23.1–30.1 mg each, 15.5–20.2% mass yield (E-01, E-02).
- Adjusting reactant ratio, temperature and duration led to conditions giving about 1 mm crystals; this is a one-factor screen with no located optimum (E-05).
- Within single tubes, more product with more As up to 1:2.3, larger crystals at 900/800 than at 950/850, and growth with duration (D-01, D-04, D-07).
- Literature values quoted in the introduction are mostly right (A-01 to A-06, A-08, A-09).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "High-quality" and "single-crystal" are not shown (C-02, E-04)

The evidence identifies the phase. It does not measure quality: there is no thermal conductivity, mobility, carrier density, impurity analysis or rocking curve, and the characterized batch is not named. Fig. 2a has seven reflections with (222)/(111) ≈ 0.45 and weak (200), (220), (311). A single crystal in θ–2θ geometry would give one family; a random powder would give about 0.10 for (222)/(111) and 0.40 for the others (estimate, Methods topic 2). Fig. 1c shows a multiply faceted body. A [111]-only pattern with single-crystal diffraction is how a published CVT crystal was shown [C-001]. The narrower statement that stands: repeatable millimetre-scale faceted c-BAs. Resolved by single-crystal XRD or Laue on whole crystals, and TDTR and impurity data across batches.

#### I-2: The "yield approaching 100%" is a six-tube success fraction (E-03)

The abstract calls it a yield; the body defines a success rate (p. 7). Any crystal of 1 μm or more would have counted a tube as a success. Six successes in six bounds the success probability only above about 0.54 (exact two-sided 95%); a process failing one time in ten would still pass 6/6 about half the time. The number of tubes counted is not stated beyond the six listed. Resolved by a count of all tubes at these conditions with failures and a size threshold that matches the millimetre claim.

#### I-3: Robustness and breakthrough exceed the data (E-06, E-07)

Six tubes at one condition show repeatability in one set-up (product mass 26.5 ± 2.5 mg). No instability baseline, perturbation test or second furnace or reagent lot is reported, so "overcomes the instability" and "robust" are not shown beyond that. No advance is shown either: several-mm CVT crystals after 2 weeks were already published, and 7 mm with a nucleation site [C-003], a reference the paper itself cites; another study grew crystals above 2100 W/m·K in 10–14 days [C-001]. Those recipes differ from this one, and the paper compares none of size, time, success rate or quality. What stands: a working recipe that repeated in one set-up. Resolved by such a comparison and repeats under changed conditions.

## 4. Minor and cosmetic points

- **B map (C-04).** It is as bright off the particle (vacuum or support film) as on it, so it does not show boron in the sample. Boron's presence rests on B 1s and Raman. Remove the panel or show spectra.

![Fig. 1d: STEM images and B and As maps](figures/fig1d_eds.png)

*What to look at: the lower-left of the B map is filled although the As map and images show no particle there. From Fig. 1d of Chen et al., arXiv:2612.34695v1; cropped and resized.*

- **"B KLL" (C-16).** The peaks at about 262 and 226 eV cannot be boron Auger lines (boron's K edge is about 188 eV; with Al Kα a B KLL line would be at about 1299 eV or higher). They fit As LMM lines (energies recalled, not source-checked).
- **Missing citation (A-06).** The "highest value" statement holds among the sources opened ([19] shows spots up to 2400 W/m·K [C-002]), but a 2025 study reporting above 2100 W/m·K [C-001] should be cited beside it.
- **One-factor screen (E-05).** Ratio and temperature were varied one at a time with one tube each, and yield was still rising at 5 weeks, so no optimum is located.
- **XPS assignments (C-14, C-15).** B 1s does not separate B–As from elemental B [C-010]; elemental As is not tested; the cited As 3d reference concerns GaAs. The text's splittings (0.8, 0.9 eV) differ from the fitted figure (about 0.72–0.74 eV).
- **Gaps (C-12).** 4.24 and 1.835 eV are given without saying which are calculated; read values span 1.82–2.02 eV indirect and 4.12 eV direct [C-006] [C-007].
- **Growth interpretations (B-03, D-02, D-03, D-05, D-06, D-08).** The diborane channel is unsupported; the burst at 1:2.5 is one tube with an estimated pressure rise of only about 2% over 1:2.3; trends rest on single tubes.
- **Expansion coefficient (A-11)** could not be checked: not in the abstract of its source; a later study gives 3.85 × 10^-6 K^-1 [C-006]. **Factor of eight (A-10)** could not be checked.
- **XRD width (C-08)** has no instrumental reference. **Temperatures:** tables give 900/800 while the middle zone ran at 825 °C.
- **Cosmetic.** [21] is printed after the 2018 conductivity results (A-07). "Bao et al." is ref [19], first author Zhong. A 1958 paper [27] is cited for work "traced back to the 1960s". Table column "Tsoak (°C)" holds durations. Fig. 2c's axis unit reads "c.u.". Batch #1 yield is 15.49%, printed 15.4.
- **Uncited.** Shin et al., Science 377, 437 (2022) reports the 1600 cm^2/V·s the abstract quotes [C-020].

## 6. References

Records of the 43 listed references were looked up and matched; no retraction notice was reported. Supporting as used: [19] for its value, [32], [41], and at abstract level [13], [15], [28]–[30] for conductivity. In part: [21], [23]. Could not access: [23] for expansion, [25], [40] (numbers), [42], [43] (binding energies). [31], [38] and [39] were read as abstracts; [34] was not opened beyond its record.

## 7. Methods

Sound: charge preparation and cleaning are described in detail; phase identification uses several independent techniques and the electron diffraction and XRD positions are correct; six repeats are reported individually. Gaps: single tubes for every optimization point; no single-crystal or property measurement; EDS boron map without contrast; XPS source, referencing and fit constraints not stated; no data statement.

## 8. What would settle the open questions

1. Laue or single-crystal XRD and a rocking curve on several whole crystals from several batches (with item 2, resolves I-1).
2. Thermal conductivity (TDTR) and impurity analysis on the same crystals.
3. A log of every tube at the chosen conditions with a stated success criterion (I-2).
4. A comparison table with published recipes, and repeats with another furnace or reagent lot (I-3). Replicated ratio, temperature, iodine-loading and duration series would locate an optimum.
5. Relabel Fig. 2d; show EDS or EELS spectra; state XPS source and reference.

There are no Critical findings; items 1–4 cover the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: crystals larger than 1 mm | established |
| E-01: six of six batches, mm crystals | established |
| E-02: product yield > 15% | established |
| E-03: yield approaching 100% | established in part |
| E-04: reproducible high-quality crystals | established in part |
| E-05: parameters optimized | established |
| E-06: instability overcome, robust | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Band gap of about 1.835 eV | 1 | Supported | none | Medium |
| A-02 | Thermal conductivity and mobility of c-BAs | 1 | Supported | none | Medium |
| A-03 | First-principles prediction | 1 | Supported | none | Medium |
| A-04 | Four-phonon correction | 1 | Supported | none | Medium |
| A-05 | Measurement above 2000 W/m·K | 1 | Supported | none | High |
| A-06 | Highest value reported | 2 | Supported | none | Medium |
| A-07 | Thermal conductivity of the 2018 crystals | 1 | Partially Supported | Cosmetic | Medium |
| A-08 | 7 mm crystals by nucleation sites | 1 | Supported | none | High |
| A-09 | Hardness and modulus values | 1 | Supported | none | Medium |
| A-10 | Interface conductance factor of eight | 2 | Cannot Evaluate | Minor | Low |
| A-11 | Thermal expansion coefficient | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Charge composition | 1 | Supported | none | High |
| B-02 | Furnace temperatures | 1 | Supported | none | Medium |
| B-03 | Diborane as a boron carrier | 2 | Unsupported | Minor | Low |
| C-01 | Crystals larger than 1 mm | 1 | Supported | none | High |
| C-02 | Product is single-crystal | 2 | Unsupported | Major | Medium |
| C-03 | Arsenic uniformly distributed | 1 | Supported | none | Medium |
| C-04 | Boron mapped uniformly | 1 | Unsupported | Minor | High |
| C-05 | Electron diffraction matches zinc blende | 1 | Supported | none | High |
| C-06 | Lattice spacing 0.277 nm | 1 | Supported | none | High |
| C-07 | XRD lines all cubic BAs | 1 | Supported | none | High |
| C-08 | (111) width shows good order | 1 | Partially Supported | Minor | Medium |
| C-09 | Raman lines at 700 and 720 cm-1 | 1 | Supported | none | Medium |
| C-10 | Second-order peak near 1401 cm-1 | 1 | Supported | none | Low |
| C-11 | Band-edge photoluminescence | 1 | Supported | none | High |
| C-12 | Indirect and direct gaps | 1 | Partially Supported | Minor | Medium |
| C-13 | Survey shows B 1s, As 3p, As 3d | 1 | Supported | none | Medium |
| C-14 | B 1s assigned to B–As | 1 | Partially Supported | Minor | Medium |
| C-15 | As 3d: B–As plus slight oxide | 1 | Partially Supported | Minor | Medium |
| C-16 | Survey peaks labelled B KLL | 1 | Contradicted | Minor | High |
| D-01 | Size and yield rise with As ratio | 1 | Supported | none | High |
| D-02 | As excess promotes growth | 2 | Partially Supported | Minor | Medium |
| D-03 | Burst at 1:2.5 from excess pressure | 2 | Unsupported | Minor | Medium |
| D-04 | Cooler runs gave larger crystals in the table | 1 | Supported | none | High |
| D-05 | Lower temperature favours larger crystals | 2 | Partially Supported | Minor | Medium |
| D-06 | Saturation explanation | 2 | Unsupported | Minor | Medium |
| D-07 | Size and yield grow with duration | 1 | Supported | none | High |
| D-08 | Continuous deposition on existing nuclei | 2 | Unsupported | Minor | Low |
| E-01 | Six of six 5-week batches gave mm crystals | 1 | Supported | none | High |
| E-02 | Product yield above 15% | 1 | Supported | none | Medium |
| E-03 | Yield approaching 100% | 2 | Partially Supported | Major | Medium |
| E-04 | Reproducible synthesis of high-quality crystals | 2 | Partially Supported | Major | Medium |
| E-05 | Parameters optimized | 2 | Supported | none | Medium |
| E-06 | Instability overcome; robust preparation | 2 | Partially Supported | Major | Medium |
| E-07 | Breakthrough | 3 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Niyikiza et al., doi:10.1016/j.mattod.2025.09.021 | full_text | confirmed |
| C-002 | Zhong et al., doi:10.34133/research.0971 | full_text | confirmed |
| C-003 | Gamage et al., doi:10.1016/j.mtphys.2019.100160 | full_text | confirmed |
| C-004 | Yue et al., doi:10.1126/science.abn4727 | abstract | confirmed |
| C-005 | Tian et al., doi:10.1063/1.5093289 | abstract | confirmed |
| C-006 | Kang et al., doi:10.1063/1.5116025 | full_text | confirmed |
| C-007 | Song et al., doi:10.1063/5.0004666 | full_text | confirmed |
| C-008 | Yue et al., doi:10.1016/j.mtphys.2020.100194 | full_text | confirmed |
| C-009 | Hadjiev et al., doi:10.1103/physrevb.89.024308 | abstract | confirmed |
| C-010 | Delmont et al., arXiv:2610.27460 | full_text | confirmed |
| C-011 | Demarina et al., doi:10.1016/j.apsusc.2025.165114 | abstract | confirmed |
| C-012 | Wu et al., doi:10.1038/s41467-025-60038-3 | abstract | unverified |
| C-013 | Lindsay et al., doi:10.1103/physrevlett.111.025901 | abstract | confirmed |
| C-014 | Feng et al., doi:10.1103/physrevb.96.161201 | abstract | confirmed |
| C-015 | Kang et al., doi:10.1126/science.aat5522 | abstract | confirmed |
| C-016 | Li et al., doi:10.1126/science.aat8982 | abstract | confirmed |
| C-017 | Tian et al., doi:10.1126/science.aat7932 | abstract | confirmed |
| C-018 | Xing et al., doi:10.1063/1.5038025 | abstract | confirmed |
| C-019 | Lv et al., doi:10.1063/1.4913441 | abstract | confirmed |
| C-020 | Shin et al., doi:10.1126/science.abn4290 | abstract | confirmed |
| C-021 | Kang et al., doi:10.1038/s41928-021-00595-9 | metadata | unverified |
| C-022 | King et al., doi:10.1016/j.mtphys.2025.101962 | abstract | unverified |

## Appendix C: Limits of this review

- No supplementary material or data exist to check.
- Paywalled sources read as abstracts only: [13], [15], [21], [23], [28]–[31], [38], [39], [42], [43]. Preprints read instead of published versions: Niyikiza, Gamage, Kang 2019, Song, Yue 2020 (and Delmont is a preprint).
- [25] and the numbers in [40] were not reached.
- XPS line databases (NIST, vendor pages) were refused by the network policy; As LMM energies and elemental-As binding energy are from recall. The argument that the peaks are not boron lines does not depend on them.
- Structure-factor estimate uses recalled form-factor coefficients and peak heights read from a figure.
- Image readings come from the figures embedded in the PDF.
