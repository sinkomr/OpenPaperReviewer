# Review of "Staged emergence of anomalous Hall transport in a correlated uranium Weyl semimetal"

| | |
|---|---|
| Paper | arXiv:2609.24897v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, heat capacity, Hall, ARPES and DFT results on the uranium ferromagnet UPS and argues that anomalous Hall transport emerges in stages as the 5f electronic structure reconstructs inside the ordered state. The bulk data, the large anomalous Hall conductivity, the resonant 5f signature and the calculated crossing mostly stand. The staged-reconstruction reading of the Hall data does not: by the paper's own data the anomalous Hall conductivity divided by the magnetization is constant to about ±4% from 20 to 100 K (to 140 K when the magnetization is extracted the same way as the Hall term), and the usual intrinsic form (resistivity squared times magnetization), fitted only above 150 K, reproduces the low-temperature Hall coefficient. The smooth growth of photoemission weight at the Fermi level therefore has no visible counterpart in transport, and its 90 K scale is not a demonstrated onset.

**In plain language.** The compound is a magnet that deflects electric current sideways unusually strongly. The paper says this deflection changes with temperature because the material's electrons rearrange. Its own measurements suggest a simpler explanation: the deflection follows the magnetism, and the apparent oddity comes from the changing electrical resistance. The electron spectra do change on cooling, but the link to the deflection is not shown.

## 2. What the paper establishes

- Ferromagnetic order near 118 K, with consistent susceptibility, heat capacity and hysteresis data; Curie-Weiss parameters, γ and Debye temperature recompute (A-02 to A-06).
- Hall loops that follow the magnetization loops, and an anomalous Hall conductivity of about 450 Ω^-1 cm^-1 at low temperature (B-01, B-05, B-07, B-08).
- A Fert-Levy-type proportionality to magnetization above 150 K, and its failure below T_C (C-01, C-03).
- Resonantly enhanced 5f weight both sharp at E_F and broad to about 2 eV (D-01), a clear use of photon-energy dependence.
- Low-energy photoemission intensity that grows smoothly on cooling with no anomaly at T_C, in two momentum windows and not a third (E-03, E-05).
- A DFT crossing along Γ-Z about 0.13 eV above E_F and an intrinsic conductivity of about 960 Ω^-1 cm^-1 for that calculation (F-01, F-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The Hall data follow magnetization and resistivity; no electronic reconstruction is needed (B-06, G-02; also C-04, B-04)

The abstract says the anomalous Hall conductivity "does not simply follow the ordered magnetic moment". Reading the Fig. 3a,b markers from the PDF's vector drawing, σ_A/M_s is 427, 448, 455, 452, 443 and 420 Ω^-1 cm^-1 per µB at 20, 35, 50, 70, 80 and 100 K. Fig. 3a plots M at 8 T, while ρ_A is a 6 to 8 T intercept. Applying that same fit to the M(H) curves of Fig. 2b gives M_0 and σ_A/M_0 = 434, 465, 462, 435 and 452 at 20, 70, 100, 120 and 140 K, flat through T_C while M_0 changes fivefold (the 140 K value depends on the fit window). The non-monotonic quantity is the resistivity ρ_A, which is approximately σ_A ρ_xx^2, with ρ_xx rising from 362 to 432 µΩ cm.

The text's other argument is that a skew-scattering (Fert-Levy) form fails below T_C (C-03, which stands). Replacing ρ_mag M by ρ_mag^2 M, the standard intrinsic form [C-001], with constants fitted only at T ≥ 150 K, gives R_H within 5% up to 80 K and within 12% everywhere, including the maximum and downturn. With the total ρ_xx in place of ρ_mag the agreement is within 4% up to 80 K and 11% everywhere. The linear form misses by 11 to 25% at low T. So the deviation does not indicate a changing electronic structure (C-04).

![sigma over M is flat; an intrinsic-type scaling reproduces R_H](figures/hall_scaling.png)

*(a) ρ_A has a maximum; σ_A/M is flat below 100 K with M at 8 T, and through 140 K with the intercept M_0. (b) The scaling forms against R_H. Replotted by this review from Figs. 1c, 2b and 3a-d of Regmi et al., arXiv:2609.24897v1; the M_0 extraction, ρ^2 M fits and normalizations are the review's own.*

The first half of B-04 stands: the Hall response does develop progressively across T_C. Its comparison, "substantially broader" than the order parameter, is not shown (B-04, Major): no spontaneous order parameter is plotted, M at 8 T extends further above T_C than ρ_A, and against M_0 the extra breadth of ρ_A is the ρ_xx^2 factor. The conclusion that the effect "reflects the progressive evolution of the underlying correlated electronic structure" (G-02) rests on a coincidence of temperatures: while W(E_F) rises 60% between 91 and 20 K, σ_A/M does not move beyond ±4%.

Limits: digitized single curves without uncertainties; M_0 from five isotherms only; ρ_mag inferred from the paper's Fig. 3c,d; the ρ^2 M fit is not proof of an intrinsic origin (side jump scales the same way). The residual of the one-term ρ^2 M fit at 110 to 120 K (up to 12%) is not explained; a two-term a ρM + b ρ^2 M form with constant a and b is within 4% except at 225 K.

**Would resolve it:** σ_A/M with uncertainties from zero-field Hall and spontaneous magnetization, and an a(M)ρ + b(M)ρ^2 separation on crystals of different residual resistivity, showing b/M changing where W(E_F) changes.

### 3.2 Major

#### I-2: Skew-scattering dominance above T_C is not identified (C-02)

Above 150 K ρ_mag varies only from about 356 to 417 µΩ cm, so the fit tests proportionality to M. A ρ^2 M form (rms 2.7×10^-10 m^3/C), ρM (1.2×10^-10) and M with no resistivity factor (0.8×10^-10) all fit within symbol size, so this range selects no mechanism.

#### I-3: No demonstrated 90 K scale and no separate transport stage (E-04, G-01)

W(E_F) rises continuously and on average faster below 91 K, as p.8 says; but its slope just above 91 K exceeds that just below, and the steepest rise is below 40 K. No resolution, Fermi-function form, raw spectra, error bars or temperature cycle are given. Dividing resolution-broadened data by a bare Fermi function can by itself raise W at 20 K (a simulation in Topic 3 gives factors of 1.3 to 5.6 for 5 to 20 meV resolution, little above 91 K); whether this was done is unknown. The flat window 3 and the small observed step from 30 to 20 K (0.94 to 1.00) argue that this is not the main source of the rise. Magnetization and W do have different temperature dependences, which is the part of the "staged" statement that stands; anomalous Hall transport is not a separate stage (I-1).

#### I-4: Weyl-semimetal identification and its link to the Hall effect (G-03, F-04)

The only Weyl evidence is a calculated crossing about 0.13 eV above E_F in a metal with many bands at E_F. No measurement probes it and no decomposition shows that it contributes to σ_int(E_F). What stands: DFT predicts the crossing.

## 4. Minor and cosmetic points

- A-01: XRD is asserted, not shown (Cannot Evaluate).
- B-02, B-03: the broad R_H maximum is near 90 K, not 80 K; ρ_A maximum is near 80-90 K, not 90-100 K.
- B-09: 450 is near USbTe (560) but below several UBiTe values (800 to 2700).
- D-02: the match to the 5f pDOS is only in peak position.
- D-03: the resonant enhancement extends to about 2 eV, not 0.5 eV.
- D-04: k_z, surface and matrix-element effects untested; agreement "beyond 1 eV" is not visible in panels ending near 0.9 eV.
- E-01: the positive difference in Fig. 7c is near k = ±0.3 Å^-1, not along the flat feature at Γ.
- E-02, E-06: supplementary spectra and STM unavailable (Cannot Evaluate).
- F-03: factor-2 agreement does not by itself identify an intrinsic origin.
- The supplement address is "***" (Ref. 31); A_M has no units; the T_C line in Fig. 9 is drawn near 120 K; Fig. 9 does not say which window W is (its shape matches window 2); the PDF and listing abstracts differ in wording.

## 6. References

Refs. 1, 29 and 37 support their use. Ref. 30 supports the coherence link; its magnitudes are comparable only loosely. Refs. 35, 6 and 38 were read as abstracts only and support in part (Ref. 38's abstract does not say how strong the evolution within the ordered phase is). Ref. 29 has an author correction (acknowledgements only). No record mismatch was found among 17 references with DOIs.

## 7. Methods

Sound: consistent bulk characterization; a photon-energy series through the U 5d-5f resonance; momentum windows with a flat internal control; symmetry labelling of the DFT crossing. Gaps: no crystal count or uncertainties; anomalous term from a high-field intercept compared with M at 8 T; only a linear-in-ρ scaling tried; ARPES processing under-specified; DFT settings, moment, U sensitivity and AHC decomposition absent; no data statement and no accessible supplement.

## 8. What would settle the open questions

1. (Smallest set for the Critical issue) Plot σ_A/M against T with zero-field data and spontaneous M, and fit ρ_A = a(M)ρ + b(M)ρ^2.
2. (Smallest set) Crystals of different residual resistivity, to separate intrinsic from scattering terms.
3. Raw and resolution-convolved Fermi-divided EDCs, stated resolution, error bars and a temperature cycle.
4. k-resolved Berry-curvature decomposition of σ_int(E_F); DFT+U or DMFT.
5. Spectroscopy of the predicted node or its Fermi arcs.
6. The supplementary material.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: sharp and broad 5f weight | established |
| B-04: Hall response broader than order parameter | established in part (progressive development only) |
| B-05: σ_A ≈ 4.5×10^2 | established |
| B-06: σ_A does not follow the moment | contradicted |
| E-03: little change across T_C | established |
| E-04: redistribution below 90 K | established in part |
| F-01: DFT Weyl crossing | established |
| F-02: DFT σ ≈ 9.6×10^2 | established |
| G-01: distinct overlapping ranges | established in part |
| G-02: AHE reflects electronic evolution | not established |
| G-03: correlated Weyl semimetal | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | structurally characterized by x-ray diffraction, confirming … | 1 | Cannot Evaluate | Minor | High |
| A-02 | A pronounced increase in χ(T ) marks the onset of ferromagne… | 1 | Supported | — | High |
| A-03 | the strongly reduced moment is consistent with substantial 5… | 1 | Supported | — | Medium |
| A-04 | The heat capacity shown in Fig. 1(b) exhibits a well-defined… | 1 | Supported | — | High |
| A-05 | yields an electronic specific-heat coefficient γ = 23 mJ mol… | 1 | Supported | — | High |
| A-06 | exhibits an extended − ln T dependence that persists nearly … | 1 | Supported | — | Medium |
| B-01 | Below TC , the Hall signal develops pronounced nonlinearity … | 1 | Supported | — | High |
| B-02 | reaches a broad maximum near 80 K, and decreases again at lo… | 1 | Partially Supported | Cosmetic | High |
| B-03 | while the ordered moment increases monotonically on cooling,… | 2 | Partially Supported | Cosmetic | High |
| B-04 | The Hall response develops progressively across the ferromag… | 2 | Partially Supported | Major | High |
| B-05 | The anomalous Hall conductivity reaches approximately 4.5 × … | 2 | Supported | — | High |
| B-06 | yet its temperature dependence does not simply follow the or… | 2 | Contradicted | Critical | High |
| B-07 | the corresponding anomalous Hall conductivity tends to satur… | 1 | Supported | — | High |
| B-08 | The large magnitude of the anomalous Hall conductivity sugge… | 2 | Supported | — | Medium |
| B-09 | comparable to the values recently reported for the uranium m… | 1 | Partially Supported | Minor | High |
| C-01 | In the paramagnetic state, the measured Hall coefficient fol… | 1 | Supported | — | High |
| C-02 | indicating that incoherent magnetic skew scattering dominate… | 2 | Unsupported | Major | High |
| C-03 | magnetic skew scattering alone cannot fully account for the … | 2 | Supported | — | Medium |
| C-04 | the evolution of the Hall response is governed not only by m… | 3 | Unsupported | Major | High |
| D-01 | Resonant ARPES reveals the coexistence of narrow U-5f spectr… | 1 | Supported | — | Medium |
| D-02 | The sharp feature at the Fermi level closely follows the cal… | 1 | Partially Supported | Minor | High |
| D-03 | Resonant excitation selectively enhances the spectral weight… | 1 | Contradicted | Minor | High |
| D-04 | These discrepancies originate from electronic correlation ef… | 2 | Partially Supported | Minor | Medium |
| E-01 | the low-temperature spectrum exhibits enhanced spectral weig… | 2 | Partially Supported | Minor | Medium |
| E-02 | a corresponding peak approximately 10 meV below the Fermi le… | 2 | Cannot Evaluate | Minor | High |
| E-03 | The low-energy spectral weight changes only weakly on coolin… | 2 | Supported | — | Medium |
| E-04 | temperature-dependent ARPES results reveal a redistribution … | 2 | Partially Supported | Major | Medium |
| E-05 | the spectra extracted from window 3 evolve only weakly with … | 2 | Supported | — | Medium |
| E-06 | preliminary scanning tunneling microscopy and spectroscopy (… | 2 | Cannot Evaluate | Minor | High |
| F-01 | First-principles calculations identify a symmetry-protected … | 2 | Supported | — | Medium |
| F-02 | yield an intrinsic anomalous Hall conductivity of approximat… | 2 | Supported | — | Medium |
| F-03 | these calculations support a substantial intrinsic contribut… | 2 | Partially Supported | Minor | Medium |
| F-04 | The first-principles calculations provide a microscopic conn… | 3 | Unsupported | Major | High |
| G-01 | magnetic order, anomalous Hall transport, and correlated 5f … | 3 | Partially Supported | Major | High |
| G-02 | the anomalous Hall effect reflects the progressive evolution… | 3 | Unsupported | Critical | High |
| G-03 | to establish UPS as a correlated uranium Weyl semimetal… | 3 | Partially Supported | Major | High |
| G-04 | UPS exhibits a different phenomenology: no pronounced cohere… | 2 | Supported | — | Medium |
| G-05 | Strong temperature-dependent evolution of coherent 5f states… | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Nagaosa et al., Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |
| C-002 | H. Siddiquee et al., Breakdown of the scaling relation of anomalous Hall effect in Kondo lattice ferromagnet USbTe, Nat. Commun. 14, 527 (2023) | full_text | confirmed |
| C-003 | Q. Y. Chen et al., Orbital-selective Kondo entanglement and antiferromagnetic order in USb2, Phys. Rev. Lett. 123, 106402 (2019) | full_text | confirmed |
| C-004 | Q. Xu et al., Tunable giant anomalous Hall effect in the Kondo-lattice ferromagnet UBiTe, Phys. Rev. B 110, 165162 (2024) | full_text | confirmed |
| C-005 | A. Fert and P. M. Levy, Theory of the Hall effect in heavy-fermion compounds, Phys. Rev. B 36, 1907 (1987) | abstract | confirmed |
| C-006 | S. Fujimori et al., Electronic Structures of Uranium Compounds Studied by Soft X-ray Photoelectron Spectroscopy, J. Phys. Soc. Jpn. 85, 062001 (2016) | abstract | confirmed |
| C-007 | X. Ji et al., Direct observation of coexisting Kondo hybridization and antiferromagnetic state in UAs2, Phys. Rev. B 106, 125120 (2022) | abstract | confirmed |
| C-008 | JCGM, Evaluation of measurement data: Guide to the expression of uncertainty in measurement, JCGM 100:2008 (2008) | full_text | confirmed |
| C-009 | X. Wang, J. R. Yates, I. Souza, D. Vanderbilt, Ab initio calculation of the anomalous Hall conductivity by Wannier interpolation, Phys. Rev. B 74, 195118 (2006) | abstract | confirmed |
| C-010 | M. D. Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Scientific Data 3, 160018 (2016) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not available (address "***"; no arXiv ancillary files), so STM, intermediate spectra, full isotherms and calculation settings were not checked.
- No raw data: Hall and magnetization values were digitized from vector figures; ARPES values were read from Figs. 8 and 9.
- Refs. 35, 6, 38 and the Wang et al. and FAIR sources were read as abstracts. The ThPS source (Ref. 34) and older UPS-family papers were not opened; some hosts were blocked by the session's network policy, so prior Hall work on this family was not checked.
- Refs. 1, 30 and 37 were read as preprints.
- The resolution simulation is illustrative: the paper's resolution and Fermi-function form are unknown.
- Citation verification covers the outside sources the review relies on; most references in the paper were checked only as records or not at all.
