# Review of "Electronic Structure and Superconductivity in La1.55Sr0.45CuO4/La2CuO4 Artificial High-Tc Superlattices Probed by Hard and Soft X-ray Spectroscopy"

| | |
|---|---|
| Paper | arXiv:2609.02668, version v1 (submitted 2 Sep 2026) |
| Notices on the paper | none found; the arXiv landing page of v1 was opened on 2026-12-17 and shows no correction, withdrawal or retraction |
| Review | standard; 2026-12-17 (Phases 0 to 6 by one agent; Phase 7 by a separate agent) |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 (commit 539be44), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures four LSCO/LCO artificial superlattices (L/d = 0.44, 0.67, 0.78, 0.89, Tc up to about 43 K) with hard x-ray photoemission and Cu L and O K absorption, and reads the trends as spectroscopic evidence for a Bianconi-Perali-Valletta picture in which the chemical potential crosses into a second subband near the top of the dome, producing a density-of-states peak, stronger screening and a larger in-plane orbital polarization. What holds: the series behaves as designed in the monotonic observables (Sr 3d intensity, O K pre-edge, La 3d position, valence-band edge), and a few single-sample features peak at L/d = 0.67. What does not: the key quantitative test, that the chemical potential has crossed into the second subband (C-06), compares two curves both set to zero at L/d = 0.89, so it rests on an unmeasured offset and on differences of 1 to 2.5 standard errors; the other headline claims (a chemical-potential shift, enhanced density of states, strongest screening, increased orbital polarization) are each narrowed to what the data show, which is smaller than what is claimed. The single most important reason is that the La 3d shift and the other absolute-energy comparisons in a stack of two layer types are not shown to measure the chemical potential, and no observable has a stated prediction that could have failed.

**In plain language.** The authors grew thin stacks of two copper-oxide layers in four different thickness ratios and looked at how the electrons' energies, the screening of a core hole and the orientation of the electron orbitals change with the ratio. Some measured quantities change smoothly with the ratio, as one expects when the amount of doped material changes; a few are largest in the 0.67 sample, close to the sample with the highest superconducting temperature. The paper argues these changes show that a specific theory of resonant superconductivity is at work, but the evidence, from one sample at each ratio and without reference films, does not separate that from ordinary dependence on doping.

## 2. What the paper establishes

- Out-of-plane coherent periodicity over ten periods in all four films, with the zeroth-order superlattice peak and eight thickness fringes visible (A-04, A-05); the Tc ordering 0.78 > 0.67 > 0.44 > 0.89 with a maximum near 43 K (A-07).
- The compositional series is reproduced in the spectra: the Sr 3d intensity falls with L/d (B-01), the O K-edge hole pre-edge grows and the upper-Hubbard-band weight changes monotonically as L/d falls (B-05, B-07), and the hole character is predominantly in-plane (B-04, with the apical share not quantified).
- The La 3d core level and the valence-band edge move monotonically toward lower binding energy by about 0.15 to 0.2 eV as L/d falls (C-01, D-02), and several features change monotonically with L/d (G-01).
- At 29.5 K the leading edge of the near-EF feature of the 0.67 sample is 0.03 to 0.05 eV closer to EF than those of 0.44 and 0.78 (D-03); a ZRS-like lobe is seen in the Cu 2p difference spectrum of 0.67 (E-03); the L3 dichroism amplitude is larger in 0.67 and 0.78 than in 0.44 and 0.89 (F-03).
- The paper's methods are well matched in some respects: a bulk-sensitive probe with an Au Fermi-edge reference, two temperatures for the valence band, and both polarizations measured for the absorption spectra. The 2 to 3 nm interface thickness is supported by the cited work (A-09, C-009).

## 3. Main problems

### 3.1 Critical

#### I-1: The second-subband crossing rests on a zero-aligned comparison (C-06)

Fig. 3b plots the La 3d shift Delta-mu and the calculated second-subband bottom E_L, each relative to its own value at L/d = 0.89 where both are zero by construction (the Fig. 3 caption states this referencing; the paper nowhere states or justifies mu = E_L at 0.89). Read from the plot, Delta-mu minus E_L is -0.045 (0.44), +0.075 (0.67), +0.045 (0.78) and 0 eV, against error bars of +-0.03 to 0.035 eV: 1.5 sigma below, 2.5 sigma above and 1.3 sigma above (A-04 gives an XRD period of 2.5 to 2.7 nm against the 2.97 nm used for E_L). Whether mu is above the true E_L depends on mu minus E_L at 0.89, which is not measured: an offset of -0.075 eV puts the 0.67 sample exactly at threshold, and the Lifshitz parameter of the theory uses omega_0 = 60 meV [C-001], the scale of the bars. The E_L curve comes from [16], read as an abstract only [C-002]. The claim that mu "has crossed into the second subband" for 0.67 and 0.78 is therefore not established; the underlying La 3d shift is itself in question (I-2). Resolving it needs an independent measurement of mu minus E_L at one L/d (for example resolving the second-subband bottom by ARPES), or both quantities calculated on one energy scale for the actual period with uncertainties.

### 3.2 Major

#### I-2: A La 3d shift is not shown to measure the chemical potential in a two-layer stack (C-02, C-03)

La sits in LCO and LSCO layers whose core levels differ by an electrostatic and chemical-potential offset of the order of 0.5 eV [C-009, C-001]; the HAXPES signal averages over a stack whose LCO fraction changes from 0.44 to 0.89, so the average La 3d position can move with the layer weights by up to about 0.2 eV (taking the full 0.5 eV as the offset; neither source gives the offset in the equilibrated stack, which may be smaller), the size of the measured shift. The two assumptions stated (La valence, Madelung) are not tested; the cited homogeneous-LSCO work [C-003, C-004] was read as abstracts only and does not address layered structures; no homogeneous reference film is measured; the error bars and the fit are not described; the 0.44 and 0.67 values are not separated in the zoomed inset. Delta-mu per unit of x (about 1.5, 1.9 and 0.4 eV per hole) is not compared with bulk LSCO. Needed: the same measurement on homogeneous LSCO and LCO films and a model of the La 3d signal for the stack.

#### I-3: "Enhanced spectral weight near the Fermi level" is an edge position in one sample (D-04, D-05)

The evidence is Delta-S, the fitted centre of a 0-to-1 normalized step 0.075 to 0.3 eV below EF; it is not an intensity at EF. At 29.5 K it is smallest for 0.67 (0.075 eV against 0.10 to 0.12 eV for 0.78 and 0.44); at room temperature it equals the 0.44 value; the highest-Tc sample (0.78) does not show the minimum; no uncertainty is given and the 29.5 K and RT values for the same sample differ by up to 0.1 eV. The valence-band edge, La 3d and Delta-S shifts are absolute-energy comparisons of the same size and cannot be separated from one sample-dependent offset. No calculated DOS or expected leading-edge shift is shown, so "consistent with a VHS-like condition" has no stated expectation. Needed: weight at EF on a common unnormalized scale with a metallic reference, repeats, or an ARPES map.

#### I-4: The Cu 2p screening signatures are one weak lobe and a composition-following feature (E-03, E-04, E-05)

Relative to the 0.89 reference (so its own ZRS and Feature H are zero by construction), a ZRS-like lobe of about 0.035 a.u. appears for 0.67 only; for 0.78, the highest-Tc sample, it is about 0.01 a.u. and for 0.44 zero, against a point scatter of 0.02 to 0.03 a.u., and its lobe-and-dip shape matches the derivative of the main line that a small alignment or width difference would produce. Feature H falls monotonically with L/d, roughly in proportion to the LSCO fraction. The link between screening and the proximity of the chemical potential to a VHS is not found in [15] (full text, no discussion of core-level screening) or [35] (abstract) [C-001, C-007], and doping-induced well-screened Cu 2p features are known in homogeneous LSCO [C-006]. Needed: Cu 2p of homogeneous LSCO at the same x, stated processing and the noise level.

#### I-5: The orbital-polarization percentages are not derived, and the dichroism tracks a white-line height (F-02, F-03, F-06)

"87%" and "77%" in-plane weight match the depth of the plotted L3 XLD (-0.87, -0.77 in arbitrary units); the same measure for 0.44 and 0.89 would be 57 and 55%, against a very weak out-of-plane hole character in LSCO crystals [C-005]. A standard dipole-weight conversion of the plotted peak heights (recalled, not checked against a source) gives in-plane fractions of 89 to 92% for all four samples. The dichroism differences come from a 30 to 60% non-monotonic difference of the E perp c white-line height while the E parallel c line is nearly constant, which luminescence-yield saturation or normalization could give [C-012]; no incidence angle, correction or uncertainty is stated. The extension to "geometry-driven electronic confinement" and the resonance cites a theory without an orbital-polarization prediction [C-001, C-002]. Needed: the conversion formula and geometry, electron-yield or transmission XLD at two angles, and strain-matched homogeneous controls.

#### I-6: "Tracking the dome" and "these same samples" (G-02, G-03)

The monotonic observables (Sr 3d, O K, La 3d, valence-band edge, Feature H) follow composition by design and cannot follow a dome. The peaked observables (Delta-S at 29.5 K, the ZRS lobe, the L3 dichroism) each peak at 0.67, where Tc is 40.5 K, not at 0.78 (43.5 K); each rests on one sample per ratio without uncertainties. For 0.78 the near-EF edge and the ZRS lobe are not the strongest of the series; only the dichroism is. Needed: a denser series with uncertainties and a second sample set.

#### I-7: Mechanism conclusions without a prediction that could fail (G-04, G-05, G-06, C-07)

The conclusions that the dome is "governed by" geometry-driven tuning, that the data are "consistent with" BPV predictions of a VHS-ETT transition, and that they give "insight into" a Fano-Feshbach resonance rest on trends that are monotonic or single-sample and on predictions the paper does not state for these observables: the cited theory [C-001] gives a DOS peak and a Tc dome but nothing for Cu 2p screening or orbital polarization (C-07). No VHS, second subband, second gap or Fermi surface is observed, and no homogeneous control at equal x is measured, so ordinary doping dependence (the series spans x = 0.05 to 0.25) is not excluded. The narrower statement that stands is that Tc and many spectral features vary with L/d, and that the spectra are compatible with but not diagnostic of the BPV picture. Needed: the model's expected changes in each observable for the actual period, a homogeneous-film control, and a measurement that distinguishes the resonance (two gaps, a second Fermi surface).

## 4. Minor and cosmetic points

- The XRD-implied period (about 2.5 to 2.7 nm, from the SL-1 and fringe spacings) differs from the nominal 2.97 nm and is not discussed; SL-1 is barely above the noise in three of four curves (A-04). Eight fringes are visible (A-05).
- Tc has no criterion, width or uncertainty; text (43 K), figure 1b (44 to 46 K drop, zero resistance near 43 K) and the Fig. 3b inset (43.5 K) differ by 1 to 3 K by criterion (A-07).
- The BPV dome comparison is four points on a curve whose height comes from tuned couplings [C-001] (A-08). The attribution of the doping to interfacial charge transfer is asserted (A-03), and the O K-edge change equals what simple mixing of LCO and LSCO would give (B-06).
- The L3 white-line height is non-monotonic against a monotonic hole content; saturation, self-absorption and normalization are not discussed (F-01). The inset of Fig. 5c has no y scale and shows no polarization (F-04).
- Fig. 3b is credited to "Bianconi et al. [16]" but [16] is by Logvenov et al.; reference [1] is a quantum-dot article for a statement on engineered interfaces; "3d9L" is used for a final-state configuration where 3d10L is meant; the Cu 2p "Feature H" is described as a satellite although it is a shoulder of the main line. The comparison of E_L is made for a period of 2.97 nm while [15] computes for d = 3 nm.
- No data or code availability statement; no supplementary information.

## 5. Concerns raised at intake

Not applicable: standard review; the run was automated and no concerns were given.

## 6. References

Opened in full: [15] Valletta et al. (arXiv v1 of the paper; the published version was not opened) and [7] Gozar et al. [C-001, C-009]. [15] supports the Lifshitz transition, the DOS peak and the Tc dome; it contains no prediction for core-level screening or orbital polarization (C-07). [7] supports the 2 to 3 nm interface thickness and supplies a 0.5 eV LSCO/LCO chemical-potential difference. Read as abstracts only: [16], [28], [29], [26], [33], [35], [34], [36], [30], [27], [31] and [1] [C-002 to C-008, C-010 to C-013, C-015, C-017]. Of these, [33], [26], [28], [29], [35], [36] and [1] are confirmed for what the review attaches to them (in part for [28], [26], [35] and [36]); [16], [34], [30], [27] and [31] could not be judged from the abstract and stay unverified. [16] would hold the E_L curve of Fig. 3b and could not be opened (the host was not reachable); [37] and [32] were checked at record level only [C-014, C-016]. All 36 DOI records checked match on first author and year. Statements that rest on a source left unverified: the origin and zero of the E_L curve (C-06, via [16], C-002); the screening-VHS link (E-04, via [34], C-008, where the Unsupported verdict also rests on the opened [15]); the antibonding-state citation in D-02 (via [30], C-011); the UHB label in B-05 (via [27], C-013); the final-state assignment in E-01 (via [31], [32], C-015, C-016); the dx2-y2 citation in F-05 (via [37], C-014).

## 7. Methods

The structural and transport characterization is sound in outline: coherent specular XRD for all four samples (with a period of 2.5 to 2.7 nm against 2.97 nm nominal) and full transitions to zero resistance. The HAXPES study uses a bulk-sensitive probe with an Au reference, two temperatures and both core levels and the valence band; the weakness is that shifts of 0.05 to 0.2 eV, a fraction of the 0.3 eV resolution, are compared between single samples without a stated fit, uncertainty or homogeneous reference, and a layer-weighting term that could be as large is not addressed. The Fermi-edge fits are normalized trace by trace, which removes spectral-weight information. The soft XAS lacks geometry, saturation and normalization detail and gives an orbital-weight conversion that cannot be repeated. The comparison with BPV theory is zero-aligned, not quantitative, at a period that differs from the one measured. No data or code availability is stated.

## 8. What would settle the open questions

The smallest set that would resolve the Critical finding (I-1) and the main Major ones is marked with an asterisk.

1. *Measurements on homogeneous LSCO and LCO films, in the same sessions and analysis, at x = 0.05 to 0.25 for La 3d, valence-band edge, Cu 2p, and Cu L and O K dichroism (I-2 to I-5, I-7).
2. *An independent determination of mu minus E_L for one L/d (for example ARPES resolving the second subband), or both quantities calculated on one energy scale for the measured period with uncertainties (I-1).
3. Uncertainties on every quantity (fit models and error bars for Delta-mu and Delta-S, the amplitude of the ZRS lobe against the noise, the XLD conversion) and repeat measurements on a second set of samples (I-2 to I-6).
4. Electron-yield or transmission XLD at two angles with the geometry, saturation correction and formula for the orbital weights (I-5).
5. The model's expected values for each measured observable, set beside the data (I-3, I-7), and a measurement that distinguishes a resonance (two gaps, a second Fermi surface).
6. A fitted XRD or reflectivity period, the Tc criterion and widths, deposited data (Section 4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: "We observe systematic chemical-potential evolution across the series" | established in part |
| C-06: Delta-mu above E_L, "µ has crossed into the second subband" | not established |
| D-04: "enhanced DOS near EF = 0" for L/d = 0.67 | established in part |
| E-05: "screening is strongest near the top of the superconducting dome" | established in part |
| F-03: "enhanced in-plane orbital polarization near the top of the superconducting dome" | established in part |
| G-02: features "closely tracking the evolution of the superconducting dome" | established in part |
| G-04: the dome "is governed by geometry-driven tuning of the electronic structure" | established in part |
| G-05: "consistent with the predictions of the BPV framework", VHS and topological transition | established in part |
| G-06: "insight into the emergence of Fano-Feshbach resonant superconductivity" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The structures were designed with a nominal superlattice period d = L + W ... | 1 | Supported | none | Medium |
| A-02 | The average effective hole doping ... is estimated as x = 0.45(1 − L/d), ... | 1 | Supported | none | High |
| A-03 | The effective doping originates from interfacial space charge transfer from the LSCO layers into ... | 2 | Partially Supported | Minor | Medium |
| A-04 | all four LSCO/LCO superlattices exhibit well-defined out-of-plane 00L diffraction features, including the zeroth-order superlattice ... | 1 | Partially Supported | Minor | Medium |
| A-05 | The spectra show the expected number (N − 2 = 8) of thickness fringes ... | 1 | Supported | none | Medium |
| A-06 | The visibility of these fringes and superlattice reflections demonstrates long-range out-of-plane structural coherence and ... | 1 | Partially Supported | Minor | Medium |
| A-07 | The extracted Tc values trace the superconducting dome as a function of L/d, reaching ... | 1 | Supported | none | Medium |
| A-08 | consistent with the asymmetric Fano-shaped superconducting dome predicted by BPV theory, which is centered ... | 2 | Partially Supported | Minor | Medium |
| A-09 | Previous work has demonstrated that this superconducting region is confined to only ~2-3 nm ... | 1 | Supported | none | High |
| B-01 | The spectra show a systematic decrease in Sr 3d intensity with increasing 𝐿⁄𝑑 ratio, ... | 1 | Supported | none | High |
| B-02 | The low-energy pre-edge feature, labeled *, is attributed to transitions from the O 1s ... | 1 | Supported | none | Medium |
| B-03 | The systematic variation in the intensity of feature * indicates that, within the AHTS ... | 2 | Partially Supported | Minor | Medium |
| B-04 | The spectra further indicate that these holes reside predominantly in the in-plane O 2p ... | 1 | Partially Supported | Minor | Medium |
| B-05 | Across the superlattice series, the O K-edge spectra show a systematic transfer of spectral ... | 1 | Supported | none | High |
| B-06 | the emergence of doped, metallic CuO2-plane states via this interfacial charge transfer. | 2 | Partially Supported | Minor | Medium |
| B-07 | Together, the XRD, HAXPES, and soft XAS measurements establish the structural and compositional integrity ... | 1 | Supported | none | Medium |
| C-01 | The arrow marks the systematic La 3d binding-energy shift across the series, resolved in ... | 1 | Supported | none | Medium |
| C-02 | Under the reasonable assumptions that the La valence remains ... unchanged and that Madelung-potential ... | 2 | Partially Supported | Major | Medium |
| C-03 | We observe systematic chemical-potential evolution across the series | 2 | Partially Supported | Major | Medium |
| C-04 | The extracted Δμ values [Fig. 3(b)] evolve smoothly with increasing hole concentration, showing no ... | 2 | Partially Supported | Minor | Medium |
| C-05 | This behavior is consistent with recent work by Nagamoto et al. [28], which suggests ... | 1 | Supported | none | Medium |
| C-06 | We find that the Δμ values for the AHTS with 𝐿⁄𝑑 = 0.67 and ... | 3 | Unsupported | Critical | Medium |
| C-07 | Within the BPV framework, occupation of the second subband is expected to enhance the ... | 2 | Partially Supported | Major | Medium |
| D-01 | all samples exhibit a near-EF spectral-weight feature associated with Cu 3d-derived states [Figs. 4(c) ... | 2 | Partially Supported | Minor | Medium |
| D-02 | With decreasing 𝐿⁄𝑑 ratio, the VBM shifts toward EF , accompanied by an increase ... | 1 | Supported | none | Medium |
| D-03 | This analysis reveals that the AHTS with 𝐿⁄𝑑 = 0.67 exhibits the smallest ΔS, ... | 2 | Partially Supported | Minor | Medium |
| D-04 | The resulting nonmonotonic evolution indicates that the superlattice geometry tunes the chemical potential, µ, ... | 3 | Partially Supported | Major | Medium |
| D-05 | This behavior is consistent with the enhanced DOS expected as the µ approaches a ... | 3 | Unsupported | Major | Medium |
| E-01 | The lower-binding-energy screened features near ~932 eV and ~953 eV have been assigned to ... | 1 | Supported | none | Medium |
| E-02 | This analysis reveals two distinct ... signatures of doping-dependent screening: a high-binding-energy satellite, Feature ... | 2 | Partially Supported | Minor | Medium |
| E-03 | Consistent with the superconducting TC dome, the ZRS shoulder is significantly enhanced at intermediate ... | 2 | Partially Supported | Major | Medium |
| E-04 | Within the BPV framework, the observed nonmonotonic evolution is consistent with screening efficiency being ... | 3 | Unsupported | Major | Medium |
| E-05 | Together with the µ evolution and DOS enhancement discussed above, these results indicate that ... | 2 | Partially Supported | Major | Medium |
| F-01 | The intensity of the main Cu L3 white line is strongest for the 𝐿⁄𝑑 ... | 2 | Partially Supported | Minor | Medium |
| F-02 | Polarization-dependent XAS and the corresponding XLD analysis reveal that the in-plane ... orbital weight ... | 2 | Unsupported | Major | Medium |
| F-03 | These values are substantially higher than those observed for 𝐿⁄𝑑 = 0.44 and 0.89, ... | 2 | Partially Supported | Major | Medium |
| F-04 | The enhanced in-plane orbital polarization is not limited to states immediately above EF but ... | 2 | Unsupported | Minor | Medium |
| F-05 | Dominant Cu ... orbital character is widely recognized as a key requirement for high-Tc ... | 1 | Supported | none | Medium |
| F-06 | provides further evidence for geometry-driven electronic confinement in these AHTS. These results are consistent ... | 3 | Unsupported | Major | Medium |
| G-01 | Our key result is that multiple spectral features evolve systematically as a function of ... | 1 | Supported | none | Medium |
| G-02 | closely tracking the evolution of the ... superconducting dome | 2 | Partially Supported | Major | Medium |
| G-03 | Importantly, for these same samples, the near-EF density-of-states enhancement, screening response, and orbital polarization ... | 2 | Partially Supported | Major | High |
| G-04 | Taken together, these independent spectroscopic observables support a unified picture in which the superconducting ... | 3 | Partially Supported | Major | Medium |
| G-05 | The observed evolution of the chemical potential, density of states, screening response, and orbital ... | 3 | Partially Supported | Major | Medium |
| G-06 | Together, these spectroscopic signatures provide insight into the emergence of Fano-Feshbach resonant superconductivity in ... | 3 | Partially Supported | Major | Medium |
| G-07 | we established a comprehensive spectroscopic picture of the electronic-structure evolution across this series of ... | 2 | Partially Supported | Minor | Medium |
| G-08 | direct spectroscopic evidence for the associated electronic-structure evolution has remained limited. | 1 | Cannot Evaluate | Minor | Low |

Totals: 15 Supported, 25 Partially Supported, 6 Unsupported, 0 Contradicted, 1 Cannot Evaluate; severities 1 Critical, 16 Major, 15 Minor, 0 Cosmetic.

## Appendix B: Sources

Statuses were set in Phase 7 (details and quotations in `citations.json`).

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Valletta et al., Phys. Rev. B 110, 184510 (2024), arXiv:2407.19069v1 | full_text | confirmed |
| C-002 | G. Logvenov et al., Condens. Matter 8, 78 (2023), doi:10.3390/condmat8030078 | abstract | unverified |
| C-003 | M. Nagamoto et al., Phys. Rev. B 110, 115150 (2024) | abstract | confirmed |
| C-004 | A. Ino et al., Phys. Rev. Lett. 79, 2101 (1997) | abstract | confirmed |
| C-005 | C. T. Chen et al., Phys. Rev. Lett. 68, 2543 (1992) | abstract | confirmed |
| C-006 | M. Taguchi et al., Phys. Rev. Lett. 95, 177002 (2005) | abstract | confirmed |
| C-007 | M. A. van Veenendaal et al., Phys. Rev. B 47, 11462 (1993) | abstract | confirmed |
| C-008 | R. P. Vasquez et al., Phys. Rev. B 55, 14623 (1997) | abstract | unverified |
| C-009 | A. Gozar et al., Nature 455, 782 (2008), arXiv:0810.1890 | full_text | confirmed |
| C-010 | H. Sakakibara et al., Phys. Rev. Lett. 105, 057003 (2010) | abstract | confirmed |
| C-011 | T. Tadano et al., Phys. Rev. B 99, 155148 (2019) | abstract | unverified |
| C-012 | S. Eisebitt et al., Phys. Rev. B 47, 14103 (1993) | abstract | confirmed |
| C-013 | W. M. Li et al., Proc. Natl. Acad. Sci. U.S.A. 116, 12156 (2019) | abstract | unverified |
| C-014 | M. Pompa et al., Physica C 184, 51 (1991) | metadata | unverified |
| C-015 | K. Okada and A. Kotani, J. Phys. Soc. Jpn. 58, 2578 (1989) | abstract | unverified |
| C-016 | A. Bianconi et al., Physica C 153-155, 1760 (1988) | metadata | unverified |
| C-017 | L. Manna, Nano Lett. 23, 9673 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists or is referred to; the paper's data were not available, so every value was read from the plotted figures (crops at 300 to 450 dpi) with reading uncertainties given in `00_extraction.md`; the XRD period and the XLD conversion are my own calculations from those readings.
- The full text of [16] (the source of the E_L curve) could not be opened; the sources [28], [29], [26], [33], [35], [34], [36], [30], [27], [31] and [1] were read as abstracts only, and [37] and [32] at record level. The published PRB version of [15] was not opened; the arXiv v1 was read.
- The dipole-weight formula used for the check in F-02 was recalled; in Phase 7 a search summary of a later paper quoting an equivalent linear-polarization sum rule (arXiv:2009.02917, not opened) was consistent with it, but no source was read, so the 89 to 92% figures stay a recalled-formula check.
- No literature search was made for earlier spectroscopic studies of these superlattices (G-08).
- Phase 7 was done by a separate agent; see `07_verification.md`. Sources left unverified are listed in section 6.
