# Review of "Direction-Selective Anomalous Quantum Transport from Saddle-like Topological Surface States Coupled to an Electronic Instability in YbSb2"

| | |
|---|---|
| Paper | arXiv:2611.14360, v1 |
| Notices on the paper | none found on the arXiv listing (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetotransport, quantum oscillations, surface-state calculations and pump-probe and Raman spectroscopy on YbSb2 films, and proposes that a saddle-like topological surface state coupled to a density wave gives direction-selective anomalous transport. The measurements show real structure: a low-frequency oscillation (η, about 100 T) that is strong in the [100] Hall bar, has a non-monotonic temperature dependence and follows a quasi-two-dimensional angle law, and optical features that appear on cooling. The interpretation built on them is not established. The Landau index is assigned by a rule whose condition is not shown, the Dirac-dispersion argument has no uncertainty or mass check, no computed orbit is matched to η, and nothing links the optical features to η. Separately, Fig. 1b and Fig. 1c disagree several-fold, and the authors' earlier film paper reports the Fig. 1c [100] magnetoresistance values for a [001] bar.

**In plain language.** The films behave differently when current flows in different directions, and one electrical oscillation behaves unusually with temperature. The paper's explanation, involving a special surface state and a new electronic order, has not been demonstrated. Some plotted numbers need to be reconciled first.

## 2. What the paper establishes

- Film orientation matches the structural data in the earlier preprint (A-01). Zero-field resistivities near 0.4 µΩcm (A-02), a 9 T upturn in ρaa only (A-05) and matching Hall curves (A-10) are shown in Fig. 1.
- The α and δ frequencies are resolved (B-01).
- The η amplitude is non-monotonic in temperature in two films, with maxima at 18–33 K (B-07, B-08). This is the most notable observation in the paper.
- The η frequency follows A/cosθ to 60° (B-11).
- The slab calculation shows surface bands that differ along kx and kz (C-01); the mode counting and selection rules are correct (D-01); three high-temperature Ag lines are seen (D-02).
- The low-frequency pump-probe weights have clear twofold angle dependence, comparable with that of the top Ag band (D-07, D-08), and the plotted parent-mode changes with field are as described (D-12).

## 3. Main problems

### 3.1 Critical

#### I-1: Berry phase and Dirac dispersion are not determined (B-10, B-12)

Fig. 2f puts integer indices at Δρaa minima and obtains an intercept of 0.48 (my refit: 0.47 ± 0.03, slope 109 T). Integers belong to conductivity minima, and σaa = ρcc/(ρaaρcc + ρxy²). At 9 T and 25 K, Fig. 1b gives ρaaρcc about seven times ρxy² or more (Fig. 1d). If that holds over 13–31 T, conductivity minima lie at resistivity maxima [C-001], the intercept on the same slope becomes about 0.97 (≈0 modulo 1), and the orbit would look trivial. It may not hold: the smaller Fig. 1c values make the two terms comparable, and the fitted film's resistivities over the fit range are not shown. The slope matters too: fixed at the ≈101 T of Fig. 3b, the intercept would be ≈0.92 even under the paper's rule. The phase is undetermined; the confidence of this finding is Medium.

The second argument is a frequency drop of 1.6 T (1.6 %) between 2 and 20 K with no error bars. A T² term alone is not conclusive of linear dispersion; its coefficient must agree with the cyclotron mass [C-002], and no η mass is given.

Resolution: σaa from measured ρaa, ρcc, ρxy on the same film; uncertainties; the η mass.

#### I-2: No orbit is matched to η (C-02, C-03)

100 T corresponds to an area of 9.5e-3 Å⁻² (kF ≈ 0.055 Å⁻¹ for a circle). The calculated contours (Fig. 3h–k) are not analysed for a closed orbit of this size at EF, and no mass or anisotropy is computed. Quasi-two-dimensionality does not separate a surface state from bulk sheets, subbands, breakdown orbits or an interface state. The transport explanation of why η is missing along [001] rests on no calculation.

Resolution: a table of DFT extremal areas and masses, and thickness scaling of the η sheet amplitude.

#### I-3: The coupling mechanism has no link in the data and the cited theory's conditions are not shown (E-01, E-02)

The optical features set in near 120 K; the η maxima lie at 18–33 K; no optical quantity is compared with any transport quantity. The cited theory does allow non-LK amplitudes from a fluctuating boson: for new orbits reconstructed by hot-spot scattering before the boson condenses [C-016, read as preprint], and for composite (difference and sum) frequencies but not fundamental ones [C-003, read as preprint]. The paper assigns η to a surface state, identifies no hot spots or parent orbits, and places the density-wave onset far above the temperatures of the anomaly. The third cited model uses a static field-induced CDW in a Weyl semimetal [C-004]. Interband lifetime oscillations, which persist to tens of kelvin in another material [C-008], are not considered. E-01 (Major) is the narrower citation point; E-02 is Critical.

Resolution: a control parameter that switches both the optical features and the η anomaly, or a model that fits η(T, B) and says which orbit η is.

### 3.2 Major

#### I-4: Transport panels, axis labels and angular symmetry (A-07, A-08, E-03)

- Fig. 1b: ρaa(9 T, ≈6 K) ≈ 6.5 µΩcm against about 0.45 at zero field, an MR of 1300 % or more. Fig. 1c: 350 % at 8.8 T and 2 K, which would give 2.0 µΩcm. The [001] bar also differs (about 210 % against 123 %).
- The earlier preprint states all its transport used current along [001] and reports 350 % (2 K) and 7 % (80 K) at 8.8 T [C-006]. Here these are the [100] values. Its epitaxial relation is also written with [001] where this paper writes [100].
- Fig. 1e is not mirror-symmetric about θ = 0, although point group mmm requires that symmetry for J∥a with B in ac. A rotation-plane tilt of 2° puts 0.3 T out of plane, which may suffice to cause this; contact misalignment or lower symmetry are other options.

![Resistivity and magnetoresistance panels](figures/fig1bc.png)

*Compare the 9 T solid red curve at low temperature (left) with the 2 K red magnetoresistance at 9 T (right). From Fig. 1b and 1c of Dhara et al., arXiv:2611.14360v1; cropped and placed side by side.*

Two differently oriented bars do behave differently. Whether this is an intrinsic a/c anisotropy needs a sample table, verified axes and replicate devices.

#### I-5: η "absent" along [001] (B-05)

The [001] spectrum in Fig. 2a has a peak near 105 T about as high as the labelled 2α harmonic; relative to δ it is about 0.6, against 0.8 for η along [100]. A peak of similar height near 45 T suggests a background floor, so neither presence nor absence is shown. Supported form: η is prominent in the [100] device and not resolved above background in the [001] device. A bulk study with current along c also lists no orbit near 100 T [C-015].

#### I-6: Evidence for a density wave (A-04, D-03, D-05)

Low-temperature features appear in both optical probes. No ordering vector, distortion or gap is measured, no reference sample excludes substrate, cap or interface signals, and the resistivity hump may reflect parallel conduction: the earlier preprint says the GaSb substrate dominates above 100 K and reports no direct evidence of density-wave order [C-006]. Ref. [14], cited for the hump, concerns LaTe3 [C-005]. The features are compatible with a density wave; translational symmetry breaking is a hypothesis.

Resolution: low-temperature diffraction; bare-substrate ρ(T) and optical spectra.

#### I-7: Raman enhancement and susceptibility (D-09, D-13)

Weak lines grow several-fold in Fig. 4g, without error bars, fits, polarisation configuration, ±B data or an optics calibration. Field-induced polarisation rotation can move Raman intensity between channels [C-007]. Anisotropy is measured at zero field in one probe and field dependence in another; no susceptibility is measured.

## 4. Minor and cosmetic points

- A-03: the T*DW arrow in Fig. 1b is near 147 K; text and caption say 120 K.
- A-06: the field shift and saturation of the upturn are not shown.
- A-09: a common 25 K scale does not show a common origin.
- B-02, B-06: masses and the novelty of η rest partly on material not seen; the other bulk study read lists no orbit near 100 T [C-015].
- B-03: bulk work supports the type of assignment, at frequencies that differ from the film's [C-015].
- B-04: a falling α/η ratio on independent axes does not show α suppression.
- B-09: the field trend of the maxima splices 23 nm and 10 nm films.
- D-04, D-06: onset and damping need fitted values.
- D-10: "exceeding" MoS2 is not shown: no common metric is given, and there a mode forbidden at zero field appears with field [C-007].
- D-14: the Sb square-net attribution could not be checked.
- E-01: see I-3 (Major).
- E-04, E-05, E-06: novelty and outlook statements are untested here.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Ref. [17] bears directly on the findings: it supports the growth but conflicts with the transport axis labels. [10] and [11] (preprints) support non-LK behaviour only for composite or reconstructed orbits under conditions the paper does not show. [9], [25] and [29] support in part. [14] concerns another compound. [32] gives no basis for "exceeding". [33] supports the GdTe3 resemblance. [24] was read as an abstract only.

## 7. Methods

Sound: reciprocity check, angle dependence, selection rules, two independent optical probes. Gaps: no device table or replication; no substrate control; no rotation alignment; processing parameters and uncertainties missing; no orbit matching; no field-optics calibration; Supplement and data not posted.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 to 3.

1. ρaa, ρcc and ρxy to 31 T on one film, converted to conductivity, with an index fit at fixed FFT frequency, and the η mass.
2. DFT areas and masses for all candidate orbits.
3. One control parameter (thickness or strain) varied, tracking the η anomaly and the optical features together.
4. A device table, XRD-verified axes, replicate bars, and reconciliation of Fig. 1b, 1c and Ref. [17].
5. Bare-substrate transport and optical reference.
6. Aligned two-axis AMR.
7. Low-temperature diffraction.
8. Polarisation-resolved Raman at ±B with a reference crystal.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-03: direction-selective anomalous transport | established in part |
| B-05: η along a, absent along c | established in part |
| B-07: non-monotonic, non-LK amplitude | established |
| B-10: π Berry phase | not established |
| B-11: quasi-two-dimensional orbit | established |
| B-12: Dirac-like dispersion | not established |
| C-02: saddle-like surface state | not established |
| D-03: additional low-temperature modes | established in part |
| D-05: density-wave instability | established in part |
| D-07: polarisation anisotropy | established |
| D-09: colossal Raman enhancement | established in part |
| D-13: field-enhanced anisotropic susceptibility | established in part |
| E-02: coupling as the route | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film orientation | 1 | Supported | none | High |
| A-02 | Zero-field resistivities | 1 | Supported | none | Medium |
| A-03 | Hump near 120 K | 1 | Partially Supported | Minor | High |
| A-04 | Hump read as density wave | 3 | Unsupported | Major | Medium |
| A-05 | Field-induced upturn | 1 | Supported | none | Medium |
| A-06 | Upturn shift and saturation | 1 | Cannot Evaluate | Minor | High |
| A-07 | Anisotropic magnetoresistance | 2 | Partially Supported | Major | High |
| A-08 | Butterfly angular MR | 2 | Partially Supported | Major | High |
| A-09 | Common 25 K scale | 2 | Partially Supported | Minor | Medium |
| A-10 | Nearly identical Hall response | 1 | Supported | none | High |
| B-01 | α and δ frequencies | 1 | Supported | none | High |
| B-02 | LK masses of α and δ | 1 | Cannot Evaluate | Minor | High |
| B-03 | Origin of α and δ | 1 | Partially Supported | Minor | Medium |
| B-04 | α suppression and η growth | 2 | Partially Supported | Minor | Medium |
| B-05 | η seen only along a | 2 | Partially Supported | Major | Medium |
| B-06 | η new relative to bulk | 1 | Cannot Evaluate | Minor | Low |
| B-07 | Non-monotonic amplitude | 2 | Supported | none | Medium |
| B-08 | Maximum and transport scale | 1 | Supported | none | High |
| B-09 | Field dependence of the maxima | 2 | Partially Supported | Minor | High |
| B-10 | π Berry phase | 2 | Unsupported | Critical | Medium |
| B-11 | Quasi-2D angle dependence | 2 | Supported | none | High |
| B-12 | Dirac-like dispersion from T² shift | 2 | Unsupported | Critical | Medium |
| C-01 | Computed surface states | 2 | Supported | none | Medium |
| C-02 | η assigned to surface state | 3 | Unsupported | Critical | High |
| C-03 | Transport weight explains direction selectivity | 3 | Unsupported | Major | High |
| D-01 | Selection rules | 1 | Supported | none | High |
| D-02 | Three Ag modes | 1 | Supported | none | Medium |
| D-03 | Additional low-temperature modes | 3 | Partially Supported | Major | Medium |
| D-04 | Order-parameter-like weight | 2 | Partially Supported | Minor | Medium |
| D-05 | Density wave breaking translation | 3 | Partially Supported | Major | Medium |
| D-06 | Amplitude-mode assignment | 2 | Partially Supported | Minor | Medium |
| D-07 | Polarisation anisotropy | 2 | Supported | none | High |
| D-08 | P3 anisotropy | 1 | Supported | none | Medium |
| D-09 | Colossal field enhancement | 2 | Partially Supported | Major | Medium |
| D-10 | Exceeds MoS2 | 2 | Unsupported | Minor | Medium |
| D-11 | Resembles GdTe3 | 2 | Supported | none | Medium |
| D-12 | Parent modes redistribute | 1 | Supported | none | Medium |
| D-13 | Field-enhanced anisotropic susceptibility | 3 | Partially Supported | Major | Medium |
| D-14 | Sb square net role | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | Theory cited for non-LK | 2 | Partially Supported | Major | Medium |
| E-02 | Coupling route | 3 | Unsupported | Critical | High |
| E-03 | Direction-selective anomalous transport | 2 | Partially Supported | Major | Medium |
| E-04 | Not seen in bulk | 1 | Cannot Evaluate | Minor | Low |
| E-05 | Surface pairing outlook | 3 | Cannot Evaluate | Minor | Low |
| E-06 | Epitaxial tuning outlook | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang, Lu, Shen, Anomalous Phase Shift of Quantum Oscillations in 3D Topological Semimetals, Physical Review Letters 117, 077201 (2016) (doi:10.1103/PhysRevLett.117.077201) | full_text | confirmed |
| C-002 | Guo et al., Temperature dependence of quantum oscillations from non-parabolic dispersions, Nature Communications 12, 6213 (2021) (doi:10.1038/s41467-021-26450-1) | full_text | confirmed |
| C-003 | Mangeolle, Knolle, Anomalous Quantum Oscillations from Boson-Mediated Interband Scattering, Physical Review Letters 134, 146502 (2025) (doi:10.1103/PhysRevLett.134.146502) | full_text | confirmed |
| C-004 | Trescher, Bergholtz, Knolle, Quantum oscillations and magnetoresistance in type-II Weyl semimetals: Effect of a field-induced charge density wave, Physical Review B 98, 125304 (2018) (doi:10.1103/PhysRevB.98.125304) | full_text | confirmed |
| C-005 | Pariari et al., Interplay between charge density wave order and magnetic field in the nonmagnetic rare-earth tritelluride LaTe3, Physical Review B 104, 155147 (2021) (doi:10.1103/PhysRevB.104.155147) | full_text | confirmed |
| C-006 | Dhara et al., Linear nonsaturating magnetoresistance and superconductivity in epitaxial thin films of YbSb2, Physical Review Materials 9, 034801 (2025) (doi:10.1103/PhysRevMaterials.9.034801) | full_text | confirmed |
| C-007 | Ji et al., Giant magneto-optical Raman effect in a layered transition metal compound, PNAS 113, 2349 (2016) (doi:10.1073/pnas.1601010113) | full_text | confirmed |
| C-008 | Huber et al., Quantum oscillations of the quasiparticle lifetime in a metal, Nature 621, 276 (2023) (doi:10.1038/s41586-023-06330-y) | full_text | confirmed |
| C-009 | Wu et al., Coexistence of Dirac fermion and charge density wave in the square-net-based semimetal LaAuSb2, Physical Review B 108, 245156 (2023) (doi:10.1103/PhysRevB.108.245156) | abstract | confirmed |
| C-010 | Zhao et al., Type-I superconductivity in YbSb2 single crystals, Physical Review B 85, 214526 (2012) (doi:10.1103/PhysRevB.85.214526) | full_text | confirmed |
| C-011 | Singh et al., Saddle-like topological surface states on the TT'X family of compounds, Physical Review B 97, 075125 (2018) (doi:10.1103/PhysRevB.97.075125) | abstract | confirmed |
| C-012 | Ghosh et al., Saddle-point Van Hove singularity and dual topological state in Pt2HgSe3, Physical Review B 100, 235101 (2019) (doi:10.1103/PhysRevB.100.235101) | abstract | confirmed |
| C-013 | Wulferding et al., Magnetic field control over the axial character of Higgs modes in charge-density wave compounds, Nature Communications 16, 114 (2025) (doi:10.1038/s41467-024-55355-y) | full_text | corrected |
| C-014 | Sato, Kinokiri, Komatsubara, Harima, Effect of quasi-two-dimensional Fermi surfaces on electronic properties in YbSb2, Physical Review B 59, 4714 (1999) (doi:10.1103/PhysRevB.59.4714) | abstract | confirmed |
| C-015 | Gao et al., Quantum oscillations and anisotropic magnetoresistance in the quasi-two-dimensional Dirac nodal line superconductor YbSb2, Physical Review B 113, 075115 (2026) (doi:10.1103/8jjw-4r71) | full_text | corrected |
| C-016 | Mangeolle, Knolle, Dynamical magnetic breakdown and quantum oscillations from hot-spot scattering, Physical Review B 113, 245132 (2026) (doi:10.1103/ytcj-6zkg) | full_text | corrected |

## Appendix C: Limits of this review

- The Supplement (Ref. [19]) is not posted: masses, Berry-phase details, field series, sample details, DFT settings and eigenvectors were not seen.
- Ref. [24] was read as an abstract only; [18] and other background references were not opened for content.
- Refs. [9], [10], [11], [14], [17], [25], [29], [33] and several others were read as preprints; only passages relevant to the claim were read in most of them.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- The pump-probe artefact estimates assume sound velocities and are not sourced.
- No human has checked this review.
