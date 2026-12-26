# Review of "Distinct Surface and Bulk Superconductivity in the Kagome Superconductor SrSn3"

| | |
|---|---|
| Paper | arXiv:2608.25271, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses scanning tunneling spectroscopy on epitaxial SrSn3 films and finds that the spectrum changes from a small gap to a larger one as the junction resistance R_N is lowered. It assigns the small gap to surface superconductivity and the large one to the bulk, and assigns zero-bias vortex-core peaks to the former and core dips to the latter. The observations are substantial and mostly visible in the figures: the two regimes, their different field scales, the thickness trends and the peak-to-dip change. What is not established is that tip height selects depth, so that the two regimes are a surface and a bulk condensate. The temperature dependence of the large gap is not reported, the lowest-resistance junctions are beyond the tunneling limit, the control sample does not cover that range, the lowest-resistance spectra in field do not match the high-resistance ones as the paper states, and no decomposition into two components is shown.

**In plain language.** The authors see two different superconducting signatures in the same thin films, depending on how close the probe is brought to the surface. That the signatures change is well shown. Whether one comes from the surface and the other from the inside of the material is a reasonable idea that still needs a direct test.

## 2. What the paper establishes

- At large R_N the spectra are fitted by an s-wave gap of about 0.68 meV that closes near 4.2 K, with 2Δ/kBTc ≈ 3.8 (B-01, B-02, B-03).
- The films show a kagome-period lattice, a moiré in ultrathin films and no other modulation in the images shown (A-03, A-04, A-05).
- As R_N falls, a broader, larger-gap spectrum appears, spatially uniform at the resistances mapped (C-01).
- The large-R_N gap depends little on thickness; the low-R_N gap is smaller in thinner films (C-07, C-08).
- Vortices are imaged with a density matching the applied flux (D-01). The low-R_N feature is lost at much lower field than the large-R_N one; the 0.30 T series independent of R_N (Fig. S6c) is a useful internal control down to 0.1 MΩ (but see I-2 for 0.01 MΩ).
- At large R_N, vortex cores in films of 30.6 nm and above show a zero-bias peak with no resolved splitting; thinner films do not; at small R_N the cores show a dip (E-01, E-02, E-04).
- A non-split peak alone is not proof of a Majorana mode (F-02).
- Transport work reports surface superconductivity in SrSn3 (A-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The surface and bulk labels are inferred, not tested (B-04, C-03, C-04, D-04, D-06)

The large-R_N gap is called surface because it is smaller than reported bulk values and has a lower Tc (B-04); the low-R_N gap is called bulk because it appears at short distance and is of the order of the bulk value (C-03). Gap size, field scale and thickness trend are consistent with this, but each is also open to other readings. Reported bulk specific heat favours two gaps [C-003, abstract only], so two bulk bands with different tunneling weights are an alternative that is not discussed. The temperature dependence of the low-R_N gap, the most direct test (bulk Tc 5.5 K against 4.2 K), is not reported. The Dynes value 1.4 ± 0.1 meV is above the quoted 1.1-1.2 meV. No spectrum is decomposed into two weighted components (C-04), and different perpendicular-field scales do not say at what depth a condensate lives (D-06). The narrower statement established: R_N selects between two spectral regimes with different gaps, field scales and thickness trends.

#### I-2: Junction effects at low resistance are not excluded (C-05, D-07)

The 30.6 and 5 nm films cross over at about 80 and 10 kΩ (data down to 5 kΩ), and Fig. 3(c) is taken at 10 kΩ. Below h/2e^2 = 12.9 kΩ the junction conductance exceeds the conductance quantum, the scale of atomic contact [C-005]. The Pb control (Fig. S1b) is labelled 0.1-50 MΩ. Spatial uniformity (Fig. S3, five values down to 0.625 MΩ) does not bear on an effect set by R_N. The paper states that above 0.25 T the 10 kΩ spectra evolve "nearly identical" to the 50 MΩ ones. Read from Fig. 3, the zero-bias values are 0.30 against 0.53 at 0.30 T and 0.58 against 0.76 at 0.50 T, and the 10 kΩ curves are broader and lack coherence peaks (D-07). This could be a surviving larger-gap component or a junction effect. A preprint on SrSn3 films reports a normal-state zero-bias valley that deepens as the tip is lowered [C-006]. Two things limit this concern and should be said: the 78 nm crossover happens near 10 MΩ, well in the tunneling regime, and Fig. S6(c) shows no R_N dependence at 0.30 T down to 0.1 MΩ, so what is in doubt is mainly the range below 0.1 MΩ. I(z) and return spectra, a control over the full range and a normal-state R_N series would settle it.

#### I-3: Assigning core dips to the bulk channel (E-03, F-01)

The change from peak to dip with R_N is shown. Tying it to "the underlying superconducting channel" depends on I-1. In films of 15.1 nm and below there is no core peak although the small gap is present. The 78 nm core at small R_N keeps only about 0.18 of the background conductance at zero bias, which is close to gapped; dirty-limit s-wave cores are expected to be flat, not gapped [C-008]. The field of Fig. 4 is not stated. A preprint reads the same kind of peak-to-dip change on SrSn3 as one core state reshaped by dynamical Coulomb blockade, with a weak superconducting component added [C-006]. Core spectra against R_N with a normal-state reference at the same spot would separate these readings.

## 4. Minor and cosmetic points

- Refs. [28,29], which are AV3Sb5 works, are cited for SrSn3 properties (A-01); refs. [33,34] appear intended.
- Ref. [27] is an NMR study of K2Cr3As3 and does not support the vortex-peak statement it is attached to (reference file 27).
- Ref. [34] is article 094508, not 094502 (reference file 34).
- The quoted 31 % decrease of the bulk gap is 24 % from Fig. 2(d) (C-09).
- 78 nm gap values differ between Fig. 2(c) and Figs. 2(b,d) (methods Topic 3).
- Rc is undefined, its curve has no data points, and the data are not monotonic between 78 and 37.6 nm (C-10); the spectral-weight explanation is untested (C-11).
- Large-gap data exist for four of six thicknesses, not "all films" (C-06); no field series by thickness is shown (D-05).
- Bc2,s = 0.82 T depends on the fit range (0.62-0.77 T from readings) (D-02); Bc2,b has no criterion and varies with R_N (D-03).
- The low-R_N Dynes fit is not shown (C-02).
- S8 covers only ±7.5 nm and its 0.3 meV width is narrower than the peak in Fig. 4 (E-05).
- The statement that clean cores should split needs a mean-free-path estimate (E-07); the argument against hybridization does not test it (E-08).
- The moiré model cannot be reconstructed from what is given (A-06).
- The claim of a general framework rests on one material (F-03).
- Wording and labels: "Fig. 1(f)" for Fig. 1(e); "AV3Sb3"; Fig. S3 caption lists (a-f) for five panels; Fig. S4 labels 37.0 and 37.6 nm; Fig. S2 shows about 29° where the caption says about 30°.

## 6. References

Refs. [8] and [24] support the precedent they are cited for, and [41,42] support the dissipation argument. Refs. [28,29] do not concern SrSn3, and [27] does not concern kagome vortex states. Refs. [33,34] were read only as abstracts: they support bulk Tc 5.5 K, strong coupling, two-gap specific heat and a transport surface state, but the gap values and surface Tc could not be checked. A closely related preprint on the same material and control variable, arXiv:2607.25510, is not cited.

## 7. Methods

Sound: a Pb control over 0.1-50 MΩ, grid spectroscopy showing uniformity, field series at several R_N, vortex imaging consistent with flux. Gaps: no control over the lowest resistances and no tunneling-regime proof; fit parameters not reported; gap values that differ between panels; critical fields without plotted fit data or criterion; field and film not stated for core spectra; numbers of films, tips and vortices not given; data only on request.

## 8. What would settle the open questions

Smallest set for the Major findings:

1. Temperature dependence of the low-R_N gap on a thick film.
2. I(z), reversibility and normal-state (above Bc2) spectra against R_N over the full range, with Pb or Ag over the same range.
3. A two-gap fit of the whole R_N series with fixed gaps, reporting weights and residuals.

Further: core spectra against R_N with stated field and normal-state reference; in-plane field dependence of both features; plotted ZBC(B) with fits; mean free path; a sample table.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: the larger gap is the bulk state | established in part |
| C-04: two coexisting channels with R_N-tuned weights | established in part |
| C-07: surface gap independent of thickness | established |
| C-08: bulk gap decreases in thinner films | established |
| D-04: surface and bulk field scales and gap trends | established in part |
| E-03: core peaks to surface, dips to bulk | established in part |
| F-01: core structure depends on the underlying channel | established in part |

For C-07 and C-08, "established" refers to the trends of the large-R_N and low-R_N gaps; the surface and bulk names are judged under C-03.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SrSn3 properties attributed to refs. [28,29] | 1 | Unsupported | Minor | High |
| A-02 | Transport shows surface and bulk channels in SrSn3 | 1 | Supported | none | Medium |
| A-03 | Kagome lattice resolved, a = 6.9 Å | 1 | Supported | none | Medium |
| A-04 | No charge-density modulation to 0.4 K | 1 | Supported | none | Medium |
| A-05 | Moiré indicates a sharp interface | 1 | Supported | none | Medium |
| A-06 | Rotation model reproduces the moiré period | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Isotropic s-wave Dynes fits on Sr and Sn sites | 1 | Supported | none | High |
| B-02 | Δs(T) follows BCS with Δ(0) ≈ 0.68 meV, Tc ≈ 4.2 K | 1 | Supported | none | High |
| B-03 | 2Δ/kBTc ≈ 3.8, near weak coupling | 1 | Supported | none | High |
| B-04 | Δs belongs to the surface channel | 2 | Partially Supported | Major | Medium |
| C-01 | Lineshape evolves with R_N to a larger gap | 2 | Supported | none | High |
| C-02 | Low-R_N Dynes gap 1.4 ± 0.1 meV, comparable to bulk | 2 | Partially Supported | Minor | Medium |
| C-03 | The larger gap is the bulk superconducting state | 3 | Partially Supported | Major | Medium |
| C-04 | Two coexisting channels with R_N-tuned weights | 3 | Partially Supported | Major | Medium |
| C-05 | Homogeneity indicates the evolution is intrinsic | 2 | Partially Supported | Major | Medium |
| C-06 | Two-gap behaviour in all films | 2 | Partially Supported | Minor | High |
| C-07 | Surface gap independent of thickness | 2 | Supported | none | Medium |
| C-08 | Larger gap decreases in thinner films | 2 | Supported | none | Medium |
| C-09 | Decrease of about 31 % | 1 | Contradicted | Minor | High |
| C-10 | Crossover resistance Rc falls with thickness | 2 | Partially Supported | Minor | High |
| C-11 | Rc trend reflects reduced bulk spectral weight | 2 | Unsupported | Minor | Medium |
| D-01 | Vortices imaged; density rises with field | 1 | Supported | none | High |
| D-02 | Surface critical field ≈ 0.82 T | 2 | Partially Supported | Minor | Medium |
| D-03 | Bulk critical field ≈ 0.25 T | 2 | Partially Supported | Minor | Medium |
| D-04 | Surface channel has the higher critical field, bulk much lower | 2 | Partially Supported | Major | Medium |
| D-05 | Field behaviour reproduced across R_N and all thicknesses | 2 | Cannot Evaluate | Minor | High |
| D-06 | Field data independently verify surface and bulk origins | 3 | Partially Supported | Major | High |
| D-07 | Above 0.25 T low-R_N spectra evolve like large-R_N ones | 2 | Partially Supported | Major | Medium |
| E-01 | Zero-bias peak in thick films, lost in thin ones | 2 | Supported | none | High |
| E-02 | Core spectra at small R_N are suppressed at zero bias | 2 | Supported | none | High |
| E-03 | Zero-bias peaks belong to the surface channel, dips to the bulk channel | 3 | Partially Supported | Major | Medium |
| E-04 | Zero-bias peaks do not split away from the core | 2 | Supported | none | Medium |
| E-05 | Peak position and width constant with distance | 2 | Partially Supported | Minor | Medium |
| E-06 | Thickness suppression suggests confinement or interface scattering | 2 | Supported | none | Medium |
| E-07 | Absence of splitting disfavours clean-limit CdGM | 1 | Partially Supported | Minor | Medium |
| E-08 | Unchanged gaps argue against hybridization | 2 | Unsupported | Minor | Medium |
| F-01 | Direct disentanglement and channel-to-property correspondence | 3 | Partially Supported | Major | Medium |
| F-02 | A non-split zero-bias peak is not enough for Majorana | 1 | Supported | none | High |
| F-03 | General framework for channel-selective tunneling | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. D. Wilson and B. R. Ortiz, AV3Sb5 kagome superconductors, Nat. Rev. Mater. 9, 420 (2024) | full_text | confirmed |
| C-002 | Z. Liang et al., Three-dimensional charge density wave and surface-dependent vortex-core states in a kagome superconductor CsV3Sb5, Phys. Rev. X 11, 031026 (2021) | full_text | confirmed |
| C-003 | Y. Yang et al., Anisotropic superconductivity in the topological semimetal SrSn3 with layered Sn kagome network, Phys. Rev. B 111, 184517 (2025) | abstract | confirmed |
| C-004 | J. Song et al., Surface superconductivity and topological band in the strong-coupling superconductor SrSn3, Phys. Rev. B 112, 094508 (2025) | abstract | confirmed |
| C-005 | N. Agraït, A. Levy Yeyati and J. M. van Ruitenbeek, Quantum properties of atomic-sized conductors, Phys. Rep. 377, 81 (2003) | full_text | confirmed |
| C-006 | Z. Zhu et al., Tip-Tuned Renormalization-Group Spectroscopy Unmasks a False-positive Topological Superconducting Vortex, arXiv:2607.25510 (2026) | full_text | confirmed |
| C-007 | H. Zhang et al., Atomic visualization of bulk and surface superconductivity in Weyl semimetal γ-PtBi2, Chin. Phys. Lett. 42, 120708 (2025) | full_text | confirmed |
| C-008 | Ø. Fischer et al., Scanning tunneling spectroscopy of high-temperature superconductors, Rev. Mod. Phys. 79, 353 (2007) | full_text | confirmed |
| C-009 | D. E. Liu, Proposed method for tunneling spectroscopy with Ohmic dissipation using resistive electrodes: A possible Majorana filter, Phys. Rev. Lett. 111, 207003 (2013) | full_text | confirmed |
| C-010 | G. Zhang et al., Theoretical proposal to obtain strong Majorana evidence from scanning tunneling spectroscopy of a vortex with a dissipative environment, Phys. Rev. B 107, 195413 (2023) | full_text | confirmed |
| C-011 | S. Ogawa et al., Multiple phases in K2Cr3As3: A playground for manipulating topological superconductivity, arXiv:2606.24108 (2026) | full_text | confirmed |
| C-012 | J. Y. Guan et al., Experimental evidence of anomalously large superconducting gap on topological surface state of β-Bi2Pd film, Sci. Bull. 64, 1215 (2019) | full_text | confirmed |
| C-013 | Joint Committee for Guides in Metrology, Guide to the expression of uncertainty in measurement, JCGM 100:2008 | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. [33] and [34] were read only as abstracts (no open copy found); bulk gap values, bulk critical field and surface Tc were not checked.
- Preprint versions were read for C-001, C-002, C-005, C-007 to C-010 and C-012.
- References without identifiers and background references were not opened.
- Plot values are read from rendered figures; no raw data were available. The films used for Figs. 3, S5 and S6 are not stated, so D-07 compares only the two series of Fig. 3, which the caption places at the same location.
- The numerical two-component test mentioned under C-04 used Dynes forms with assumed broadening and is indicative only.
