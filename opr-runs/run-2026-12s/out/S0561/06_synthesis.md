# Review of "Second-order Raman and anharmonic lattice dynamics in lead-halide perovskites"

| | |
|---|---|
| Paper | arXiv:2610.03274, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two-pulse THz Kerr data on MAPbBr3 at 80 K and argues that the 1.15 THz Raman mode is driven through anharmonic coupling to a 0.68 THz IR phonon, that a 1.36 THz feature is a two-phonon response of that phonon, and that this points to unusual electron-phonon dressing. The discrete 2D peaks near (0.45, 1.15) and (0.68, 1.15) THz are real in the data shown and are not produced by instantaneous two-photon excitation with the incident pulse. The two further steps are only partly or not established. The 1.15 THz response does involve the 0.68 THz mode, but not necessarily through lattice anharmonicity. The 1.36 THz feature is not shown to be two-phonon: a known first-order Raman mode sits near that frequency, and with it the competing photo-phononic model also gives all three peaks. The outlook's frequency estimate is also wrong by a large factor.

**In plain language.** The authors hit a crystal with two bursts of terahertz light and watched how its atoms rang. They see an interesting pattern of frequencies. But one ringing tone they explain as a "double" of another is probably a tone the crystal is already known to have on its own. A later estimate of how much electrons could stiffen the lattice comes out about eight times too high.

## 2. What the paper establishes

- Two oscillation frequencies near 1.15 and 1.36 THz in the single-pulse response (A-02), and attribution of the first to an octahedral twist (A-03).
- A strong two-pulse signal at (0.68, 0) THz and discrete peaks A1 and A2 (B-01, B-03), with a frequency match to an IR phonon (B-05).
- That the 1.15 THz two-pulse response involves the 0.68 THz mode, by one of two routes (C-06, narrower form).
- The analytic peak positions of the oscillator model and the damping trend of its IRS branch (C-10, C-12, C-13); its symmetry-allowed terms (C-01).
- The instantaneous spike and the pump spectrum (A-01, A-07).

The two-pulse nonlinear subtraction, the side-by-side simulation of three mechanisms and the written-out analytic solution are useful and checkable features of the work as presented.

## 3. Main problems

### 3.1 Critical

#### I-1: Peak B is not shown to be a two-phonon response (C-07, C-08, A-04, C-05, B-04)

The paper assigns the 1.36 THz feature to a two-phonon Raman response because 1.36 = 2 x 0.68 and an ionic-Raman (IRS) simulation puts a peak there. A first-order octahedral-twist Raman mode of MAPbBr3 is listed at 47 cm^-1 (1.41 THz, 100 K) in the paper's own ref. [14] [C-001]; strong low-frequency lines are seen at 80 K [C-003]; an earlier THz Kerr study lists 1.39 THz [C-002]. The paper does not consider this, and calls the feature undiscussed. If such a mode is added to the competing IRRS model, its difference-delay peak falls at (0.68, 1.36) THz, exactly where B is; a reviewer's re-simulation then gives all three peaks with B weakest. In the paper's IRS panel B is instead the strongest peak, unlike the data, although a larger IR damping (about 0.04) would bring the simulated IRS height down to the measured one, so heights alone do not rule IRS out. The 2D patch at B is weak; it stands above background, but no noise floor or repeat is given. The "observation of strong quadratic coupling" rests on this assignment, and no coupling strength is extracted. Resolution: temperature and polarization dependence of the 1.36 THz line against twice the 0.68 THz frequency, a pump with 0.68 THz removed, and a joint model fit with both Raman modes.

#### I-3: The electron-phonon outlook does not follow and its estimate is numerically wrong (D-02, D-05, D-06)

The data concern lattice modes in an unexcited orthorhombic crystal; the outlook is a theory for carriers in the cubic phase with unknown coupling. With lambda = Delta/a and the bromine mass, sqrt(2 lambda^2/(M Delta)) is about 4e12 rad/s, or 0.64 THz, for an assumed Delta = 2.3 eV and a = 5.9 Å, not 5 THz. With a 3 THz mode the predicted frequency near an excitation becomes 3.13 THz, not about 8 THz. The claimed large, easily detectable shift and the account of lattice softness and dipole coherence do not follow. Resolution: state inputs and units, recompute, and drop or qualify the abstract's sentence.

### 3.2 Major

#### I-2: The 1.15 THz mode is not shown to be driven by anharmonic coupling alone (C-06)

The 1.15 THz peaks A1 and A2 are reproduced equally by IRS and by the photo-phononic IRRS route, as Sec. IV says. In IRRS the THz field acts directly, together with the IR phonon, and no lattice anharmonicity is needed. The choice of IRS rests only on peak B, a different frequency with another reading (I-1). What the data support is narrower: the two-pulse response at 1.15 THz involves the 0.68 THz mode, by either route, and is not instantaneous two-photon excitation by the incident pulse. The abstract's statement that the mode is not excited directly by the field should be dropped or demonstrated. Work on another material found IRRS much larger than ionic Raman scattering [C-004]. Resolution: an observable for which the two routes differ, for example a tuned narrow-band pump.

#### I-4: Rejection of the purely photonic pathway ignores the field inside the crystal (C-04, D-01)

The two-photon simulation uses the waveform measured in ZnTe. Inside an absorbing, dispersive, birefringent crystal with IR resonances the field differs, and a preprint sharing authors with this paper shows propagation can mimic anharmonic coupling in 2D THz Kerr data [C-006]. Sample thickness and axes are not given. What stands: instantaneous two-photon excitation by the incident pulse does not explain the discrete A1 and A2. Resolution: propagation modelling or a thin-sample measurement.

## 4. Minor and cosmetic points

- A-04: peak B is called undiscussed (and, in Sec. I, unreported), but the paper's ref. [14] tabulates and assigns a Raman line at 47 cm^-1 [C-001].
- B-04: the 2D patch at B needs a noise floor, integrated amplitudes and a repeat scan.
- C-03: all three peaks persist for gamma_IR 0.001 to 0.01, but B's height changes, and the eps2 peak replotted in Fig. 2c (about 0.052 THz wide) suggests gamma_IR near 0.04. Fit the damping at 80 K and rerun.
- A-05: how the field-dependence amplitudes, especially weak peak B, were extracted is not stated.
- A-06: differentiating the trace does not remove the electronic contribution.
- B-02: the generate-and-quench account of the (0.68, 0) peak is not simulated.
- C-02: no single-pulse lifetime is reported to support gamma_R = 0.005; the visible linewidth suggests a larger value.
- C-09: the 0.68 THz mode lies inside the pump band, so "non-resonant" needs justification.
- C-11: the free-oscillation terms of Eq. B7 are twice too large, and A_IR should have a sum, not a difference, of Gaussians.
- D-03: App. C.1 says no linear term is allowed, although Eq. 5 is linear.
- D-04: the non-Froehlich statement applies to the quadratic term only.
- Refs. [6] and [15] are the same paper. Sec. III's "tens of picoseconds" is not visible in a trace ending at 15 ps.

## 6. References

Refs. [16] and [17] support their use; [14] supports the twist assignment in part and also lists the Raman line that undercuts the two-phonon reading; [25] supports the existence of the IRRS route. Ref. [18] could be read only as an abstract, so the 0.68 THz damping and eps2 values are unchecked against it. Ref. [35] carries a publisher correction whose content was not read; no verdict rests on it.

## 7. Methods

The two-pulse measurement and the transparent oscillator model are sound starting points. Missing: sample thickness and crystal axes (needed for selection rules), the internal field, peak-height comparison, a second Raman mode, processing details, uncertainties and repeats, data and code deposit.

## 8. What would settle the open questions

1. Temperature and polarization dependence of the 1.36 THz line compared with twice the IR-mode frequency (smallest set for I-1, with item 2).
2. Joint fit of IRS and IRRS couplings with both Raman modes to measured peak volumes, with internal-field modelling.
3. A pump tuned or filtered so that IRS and IRRS resonance conditions differ (I-2).
4. Corrected Eq. 8 with stated gap, lattice constant and units (I-3).
5. Thickness, axes, noise floor, repeats, raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: two frequencies, 1.15 and 1.36 THz | established |
| B-03: discrete 2D peaks A1 and A2 | established |
| C-04: phonon-mediated, not purely photonic | established in part |
| C-06: 1.15 THz mode driven by anharmonic coupling | established in part: involves the 0.68 THz mode |
| C-07: 1.36 THz is a two-phonon response | not established |
| C-08: strong quadratic coupling observed | not established |
| D-01: 2D structure distinguishes pathways | established in part |
| D-02: unconventional electron-phonon dressing | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Spike at time zero is electronic | 1 | Supported | none | High |
| A-02 | Two components near 1.15 and 1.36 THz | 1 | Supported | none | High |
| A-03 | Peak A is the octahedral twist Ag mode | 1 | Supported | none | High |
| A-04 | Peak B said to be undiscussed | 2 | Contradicted | Minor | Medium |
| A-05 | Quadratic field scaling | 1 | Partially Supported | Minor | Medium |
| A-06 | Differentiation removes the electronic part | 1 | Unsupported | Minor | High |
| A-07 | THz pump spectrum | 1 | Supported | none | Medium |
| B-01 | Strong peak at (0.68, 0) | 1 | Supported | none | High |
| B-02 | Peak at (0.68, 0) as rectification of a generated and quenched coherence | 2 | Partially Supported | Minor | Medium |
| B-03 | Peaks A1 and A2 observed | 2 | Supported | none | Medium |
| B-04 | Peak B in the 2D spectrum | 2 | Partially Supported | Minor | Medium |
| B-05 | 0.68 THz matches an IR phonon | 2 | Supported | none | Medium |
| C-01 | Symmetry-allowed potential | 1 | Supported | none | Medium |
| C-02 | Raman damping from single-pulse lifetime | 1 | Unsupported | Minor | Medium |
| C-03 | Results insensitive to IR damping | 2 | Partially Supported | Minor | Medium |
| C-04 | Phonon-mediated rather than purely photonic | 2 | Partially Supported | Major | Medium |
| C-05 | IRS captures all three peaks, IRRS misses B | 2 | Partially Supported | Major | Medium |
| C-06 | 1.15 THz mode arises from anharmonic coupling, not from the field | 3 | Partially Supported | Major | Medium |
| C-07 | 1.36 THz feature as a two-phonon response | 3 | Unsupported | Critical | High |
| C-08 | Strong quadratic coupling observed | 3 | Unsupported | Critical | High |
| C-09 | IRS reduces to IRRS off resonance | 1 | Partially Supported | Minor | Medium |
| C-10 | Analytic peak positions | 1 | Supported | none | High |
| C-11 | Appendix B algebra | 1 | Partially Supported | Minor | High |
| C-12 | A1 at the difference frequency | 1 | Supported | none | High |
| C-13 | Lower IR damping enhances peak B | 1 | Supported | none | High |
| D-01 | 2D structure as a fingerprint distinguishing pathways | 2 | Partially Supported | Major | Medium |
| D-02 | Unconventional electron-phonon dressing | 3 | Unsupported | Critical | High |
| D-03 | No linear term allowed under cubic symmetry | 2 | Contradicted | Minor | Medium |
| D-04 | Effective quadratic coupling is non-Froehlich | 2 | Partially Supported | Minor | Medium |
| D-05 | Stiffness renormalization of 5 THz | 2 | Contradicted | Major | High |
| D-06 | Large Omega+/Omega- explains softness and coherence | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Leguy et al. 2016 | full_text | confirmed |
| C-002 | Frenzel et al. 2023 | full_text | confirmed |
| C-003 | Yaffe et al. 2017 | full_text | confirmed |
| C-004 | Khalsa et al. 2021 | full_text | confirmed |
| C-005 | Zelezny et al. 2023 | abstract | corrected |
| C-006 | Shen et al. preprint | abstract | confirmed |
| C-007 | Basini et al. preprint | abstract | confirmed |
| C-008 | Han et al. 2024 | abstract | confirmed |
| C-009 | JCGM 100:2008 (GUM) | metadata | unverified |
| C-010 | Wilkinson et al. 2016 (FAIR) | metadata | unverified |

## Appendix C: Limits of this review

- Citation verification is partial: ref. [18] was read only as an abstract; the two methods standards [C-009, C-010] were record-checked only; refs. [31], [32] and other background works were not opened.
- The publisher correction on ref. [35] was not read.
- Raw data, sample thickness and orientation are not available.
- The re-simulation uses an assumed pump waveform and neglects back-action and propagation; its ratios are indicative.
- Values read from figures carry the reading uncertainty of an arXiv PDF.
- The 2.3 eV gap and 5.9 Å lattice constant in the Eq. 8 check are the reviewer's assumed round values from recollection; the conclusion holds for any realistic choice.
