# Review of "Ultrafast Hole Transport and Electron Localization in Superatomic Re6Se8Cl2"

| | |
|---|---|
| Paper | arXiv:2611.13363, v1 (9 Nov 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper excites a layered superatomic semiconductor at 400 nm and follows it with one extreme-ultraviolet pulse that covers a rhenium and a selenium absorption edge. It claims hot hole transfer from Re to Se, flat conduction bands inferred from absent electron cooling, and a cluster-twisting phonon driven by holes. The transient spectra are shown clearly, and they do contain a relaxation of about 0.8 ps at both edges. Most interpretations go further than these data allow. The most important reason is that key statements disagree with the paper's own figures. The sine curve in Fig. 4a has a period of 0.56 ps (1.8 THz), not the stated 270 fs (3.6 THz). The electron signal said not to thermalize halves in 0.8 ps. The summed Se hole signal does not grow, as transfer would require. The title's "electron localization" and the abstract's "hole-mediated displacive" and "dominated by charge transfer" have no measurement behind them.

**In plain language.** The authors hit a crystal with a short light pulse and watched how its electrons, and the gaps they leave behind (holes), settle down in the next two trillionths of a second. They see clear changes on that timescale. They also describe where the charges go, how the electrons behave and what makes the crystal vibrate, and here the evidence is thin or does not match the figures. For instance, the vibration in their graph is half as fast as the number they quote.

## 2. What the paper establishes

- Pump-induced signals near the Re and Se edges are recorded with the same pulse, so they share a time axis. Re-related and Se-related dynamics can be compared directly (narrower form of B-01).
- Signals decay or grow with time constants of 0.7 to 0.9 ps at both edges (B-03, C-03, D-01), and the Se spectrum changes shape between early and late delays (C-01).
- At the Re edge, low-energy absorption decays faster than absorption near the band edge. Absorption near the band edge stays nearly constant over the same time, so hole cooling is the most likely cause (narrower form of B-06).
- Positive and negative features separate by energy as expected for holes and electrons (narrower form of B-09).
- The calculated indirect gap of 1.2 eV and the band-edge positions agree with published calculations at the same level (A-01), and the calculated bands are narrow (narrower form of D-03).
- The signal at 45.9–46.3 eV is modulated for about three cycles near 1.8 THz (narrower form of E-02).
- The stated carrier density follows from the stated fluence for a reasonable absorption depth (A-04).
- The main limitation of the spectral model is stated in the text (F-03), and the background statement on earlier work is correct (F-04). Crystal growth is described in enough detail to repeat.

## 3. Main problems

### 3.1 Critical

#### I-1: The driving mechanism of the oscillation is not established (E-04, E-05, E-06)

The abstract says the phonon is "driven by hole-mediated displacive excitations". "Hole-mediated" rests on the oscillation being present only in the positive Re signal. Only one spectral window is plotted, and the negative band in Fig. 2a is modulated near the same frequency, although part of that may be noise. Even if the statement were right, the window in which a vibration is seen shows where the spectrum is sensitive to it, not which carrier drives it. "Displacive" rests on a cosine phase that is not quantified. The drawn curve has a lag of about 29° and a refit about 51°, with delay steps worth 45°. The cited tellurium study couples its phonon to "photo-excited holes and electrons" [C-008], and the cited theory treats displacive excitation as a limit of a Raman process [C-010]. An energy-resolved Fourier map with fitted phases, and calculated forces from each carrier, would resolve it.

#### I-2: Electron localization is claimed in the title but not measured (D-05)

No localization length, mobility, trapping or polaron signature is reported, and the body does not argue for localization beyond calling valence states "more delocalized". An energy shift that is not resolved says nothing about how far an electron state extends. A probe of mobility or of polaron formation would be needed; otherwise the title should change.

#### I-3: "Dominated by charge transfer between metallic sites which drives phonon coupling" has no supporting result (F-01)

No contribution is weighed against the others. The transfer in the body is from Re to Se, and Se is not a metal. The drawn oscillation has its first maximum at 0.045 ps, well before a 0.8 ps transfer could launch it.

### 3.2 Major

#### I-4: The stated phonon frequency disagrees with the plotted fit and data (E-01, E-02, E-03)

The maxima of the fit curve in Fig. 4a are at 0.045, about 0.6, 1.163 and 1.722 ps, so the period is 0.559 ± 0.01 ps and the frequency 1.79 THz. The digitized points fit best at 1.80 THz (residual 9.4, against 22.3 at 3.6 THz and 23.4 with no oscillation), and the same window in Fig. 2a gives 1.85 THz. The stated 270 fs is close to half a period. The FFT in Fig. 4b has three other peaks at about 0.6 to 0.85 of the marked one. The assignment to a twisting mode was made for 3.6 THz and against a range of 1.69–5.25 THz that would admit many modes. Published theory puts the twisting modes lowest among the optical branches [C-002], so the assignment might survive at 1.8 THz. The oscillation is comparable in size to fluctuations at 41.3–42 eV in the same map, and no repeat is shown. The fit parameters and a longer scan would resolve it.

#### I-5: Hole transfer from Re to Se is inferred, not shown (C-05)

Transfer should increase the hole signal on Se. The 56.5 eV signal falls from 2.1 to 1.0 and the 57.5 eV signal rises from 0.3 to 1.0 (1e-4), so their sum goes from about 2.4 to 2.0. The paper's own model reproduces the shape of the late spectrum by lowering the hole cutoff, with no transfer term. That model does predict a larger fall of the sum than is measured, so some supply of holes to Se states remains possible, but it does not conserve holes and cannot test this. What stands is relaxation that, by the calculated bands, moves hole weight toward Se-rich states at Γ. A population balance between the edges would settle it.

#### I-6: The extent of hole cooling is not established, and the Re spectrum is not fully assigned (B-01, B-05, B-06)

In the model, lowering the hole cutoff from 3.1 to 1.5 eV removes holes instead of cooling a fixed number, so the cutoffs do not measure how far holes cool. Loss alone would not explain the data, because the signal at 45.9–46.3 eV stays near 8 (1e-4) for 1.9 ps while the 44–45 eV signal falls to a third. Loss may still contribute: the density is about 1.4 to 1.6 pairs per cluster, and Auger loss that grows with density is known in this material, with lifetimes near 20 ps at densities its abstract does not give [C-004]. The calculated lower peak is 0.9 eV below the measured one. The Re 4f levels, at about 40.7 and 43.1 eV in this compound [C-003], also absorb in the 40–46 eV window and are never mentioned; in WS2 such transitions are assigned separately [C-007]. A fluence series and a calculation that includes 4f would resolve both points.

#### I-7: Flat conduction bands do not follow from the missing electron shift (D-02, D-03, D-04)

No shift of the electron features is resolved, but the 59.3 eV bleach drops by about 46% with τ = 0.8 ps, which the fixed-electron model does not predict. Different electron cutoffs are needed at Re (2.0 eV) and Se (3.1 eV) for bands that both atoms share. Narrow bands in a dense stack from 0.46 to 2.5 eV would not stop electrons from cooling band to band. The contrast with "much more dispersive" valence bands is weak in Fig. 1c (widths about 0.38 and 0.29 eV). Published masses do favour lighter holes (0.61 against 1.26 m0) [C-002], but photoemission finds a valence bandwidth of only about 10 ± 20 meV at 300 K [C-001]. That paper is in the reference list and never cited in the text. The calculation does show narrow conduction bands; the experiment does not confirm them.

#### I-8: The singular value decomposition does not separate physical channels (B-07, B-08, B-09)

Component 1 is assigned to hole thermalization, but it keeps the same shape at every delay (peak ratio 1.16 at 0.07 and at 1.5 ps) and contains the electron bleach. The feature at 46.5 eV is assigned both to holes and to gap renormalization. Component 3 is never shown alone, and no spectrum with a reduced gap was calculated. The conclusions say all four kinds of dynamics were separated at both Re and Se, while gap and phonon signals are reported only at Re. A global fit with calculated basis spectra would resolve it.

## 4. Minor and cosmetic points

- A-02: the calculated gap is 24% below the 1.58 eV measured in the cited work [C-005]. This changes the excess energy available to carriers.
- A-05: at the Se edge the calculated and measured static spectra diverge above 57 eV.
- A-06: a = b = c = 6.67 Å does not describe a cell measured as about 6.6 × 6.6 × 8.8 Å [C-003]. Give the relaxed cell.
- B-02, B-04: the 45 eV peak mostly loses amplitude; the "~0.4 eV" shift is not shown in Fig. 2d.
- C-02: the two Se hole lines, assigned as partners, evolve in opposite directions; their overlap should be fitted with a fixed ratio.
- C-04: page 9 calls the valence band top both Re-rich and Se-rich; Fig. 1c shows the highest band Re-rich along most of the path and Se-rich at Γ.
- C-06: nothing in the experiment is sensitive to hole diffusion.
- C-07: the 0.6 eV cutoff difference is one step of a four-point grid.
- F-02: no result bears on thermal transport.
- A-03: rhenium's valence d shell is 5d, not 6d.
- Fig. S2c is displaced by about 0.7 eV from Fig. 2a. The SI defines Ee twice and Eh never. References 40 and 41 are not cited in the text.

## 5. Concerns raised at intake

None were given (standard review).

## 6. References

Records of most references were checked and match. Ref. 24 supports its use. Refs 5, 17, 18 and 38 support narrower statements than those they are cited for. Ref. 39 does not support "hole-mediated". Ref. 6 is used correctly but its Auger result is not considered where it matters, and ref. 9 likewise contains the Re 4f energies and the unit cell. Ref. 40 is not cited in the text and bears against the picture of strongly dispersive valence bands. Refs 5, 6, 18, 38 and 40 were read at abstract level only.

## 7. Methods

Sound: crystal growth described in detail, both edges measured with one pulse, first-principles modelling of transient spectra, and an open statement of the model's main limit. Gaps: the frequency analysis (Topic 1), core levels and energy calibration at Re (Topic 2), carrier number in the model (Topic 3), a single very high fluence with no damage check (Topic 4), physical labels on SVD vectors (Topic 5), and no statement of replication or data availability (Topic 6).

## 8. What would settle the open questions

Items marked * are the smallest set that would resolve the Critical findings.

1. * The numerical trace, fit parameters and phase behind Fig. 4, with an energy-resolved Fourier map at both edges (E-01 to E-06).
2. * Calculated forces on the mode from electrons and from holes, or an experiment that changes one population (E-06).
3. * A probe of electron mobility or polaron formation, or a changed title (D-05).
4. * A rate model with transfer, cooling and loss, fitted at both edges with integrated signals (C-05, F-01).
5. A fluence series with static spectra before and after (B-06, D-02).
6. BSE calculations that include Re 4f and keep the carrier number fixed (B-01, B-06).
7. A direct measurement of conduction-band dispersion (D-03), and the sample temperature (D-04).
8. A global fit in place of labelled SVD vectors (B-07 to B-09).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: two edges measured together | established in part |
| B-06: holes thermalize | established in part |
| B-09: decomposition into four channels | established in part |
| C-05: hot hole transfer from Re to Se | established in part |
| D-02: little or no electron thermalization | established in part |
| D-03: flat conduction bands inferred | established in part |
| D-05: electron localization | not established |
| E-02: oscillations observed | established in part |
| E-06: hole-mediated displacive excitation | not established |
| F-01: charge transfer dominates and drives phonons | not established |

## Appendix A: Verdict for every claim

37 claims: 8 Supported, 15 Partially Supported, 11 Unsupported, 3 Contradicted. Severities: 3 Critical, 15 Major, 10 Minor, 1 Cosmetic.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | calculated gap | 1 | Supported | — | High |
| A-02 | gap against measurement | 1 | Partially Supported | Minor | Medium |
| A-03 | orbital character of the bands | 1 | Partially Supported | Cosmetic | High |
| A-04 | carrier density | 2 | Supported | — | Medium |
| A-05 | calculated static spectra | 2 | Partially Supported | Minor | High |
| A-06 | lattice parameters | 1 | Contradicted | Minor | High |
| B-01 | two edges measured together | 2 | Partially Supported | Major | Medium |
| B-02 | spectral change at 45 eV | 1 | Partially Supported | Minor | High |
| B-03 | 0.8 ps time constant | 1 | Supported | — | Medium |
| B-04 | 0.4 eV shift | 2 | Unsupported | Minor | High |
| B-05 | fit of theory to data at Re | 2 | Partially Supported | Major | High |
| B-06 | holes thermalize | 2 | Partially Supported | Major | Medium |
| B-07 | SVD component 1 as hole thermalization | 2 | Contradicted | Major | High |
| B-08 | band gap renormalization seen | 2 | Unsupported | Major | Medium |
| B-09 | decomposition into four channels | 2 | Partially Supported | Major | High |
| C-01 | Se spectra change with delay | 1 | Supported | — | High |
| C-02 | assignment of the Se features | 2 | Partially Supported | Minor | Medium |
| C-03 | time constants at Se | 1 | Supported | — | Medium |
| C-04 | Re character at the valence band top | 1 | Partially Supported | Minor | High |
| C-05 | hot hole transfer from Re to Se | 2 | Partially Supported | Major | Medium |
| C-06 | transfer slows hole diffusion | 2 | Unsupported | Minor | High |
| C-07 | 0.6 eV difference in hole cutoff | 2 | Unsupported | Minor | High |
| D-01 | electron signal decays | 1 | Supported | — | Medium |
| D-02 | little or no electron thermalization | 2 | Partially Supported | Major | Medium |
| D-03 | flat conduction bands inferred | 2 | Partially Supported | Major | Medium |
| D-04 | valence bands much more dispersive | 2 | Partially Supported | Major | Medium |
| D-05 | electron localization | 2 | Unsupported | Critical | Medium |
| E-01 | 270 fs, 3.6 THz | 2 | Contradicted | Major | High |
| E-02 | oscillations observed | 2 | Partially Supported | Major | Medium |
| E-03 | mode assignment | 2 | Unsupported | Major | Medium |
| E-04 | cosine phase implies DECP | 2 | Unsupported | Major | Medium |
| E-05 | oscillation only in the positive signal | 2 | Unsupported | Major | Medium |
| E-06 | hole-mediated displacive excitation | 2 | Unsupported | Critical | Medium |
| F-01 | charge transfer dominates and drives phonons | 2 | Unsupported | Critical | Medium |
| F-02 | insight into thermal transport and applications | 1 | Unsupported | Minor | Medium |
| F-03 | limits of the state-filling model | 1 | Supported | — | High |
| F-04 | ultrafast responses from hierarchical structure | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Q. Li, F. Liu, J. C. Russell, X. Roy, X. Zhu, Strong polaronic effect in a superatomic two-dimensional semiconductor, J. Chem. Phys. 152, 171101 (2020) | abstract | confirmed |
| C-002 | P. Shih, T. C. Berkelbach, Theory of acoustic polarons in the two-dimensional SSH model applied to the layered superatomic semiconductor Re6Se8Cl2, arXiv:2401.14312 (2024); J. Chem. Phys. 160, 204705 (2024) | full_text | confirmed |
| C-003 | E. J. Telford et al., Doping-induced superconductivity in the van der Waals superatomic crystal Re6Se8Cl2, arXiv:1906.10785 (2019); Nano Lett. 20, 1718 (2020) | full_text | confirmed |
| C-004 | H. Kim et al., Charge carrier scattering and ultrafast Auger dynamics in two-dimensional superatomic semiconductors, Appl. Phys. Lett. 116, 201109 (2020) | abstract | confirmed |
| C-005 | X. Zhong et al., Superatomic Two-Dimensional Semiconductor, Nano Lett. 18, 1483 (2018) | abstract | confirmed |
| C-006 | K. Lee et al., Hierarchical Coherent Phonons in a Superatomic Semiconductor, Adv. Mater. 31, 1903209 (2019) | abstract | confirmed |
| C-007 | H.-T. Chang et al., Coupled Valence Carrier and Core-Exciton Dynamics in WS2 Probed by Few-Femtosecond Extreme Ultraviolet Transient Absorption Spectroscopy, arXiv:2103.09965 (2021); Phys. Rev. B 104, 064309 (2021) | full_text | confirmed |
| C-008 | J. R. Adelman et al., Coherently Coupled Carrier and Phonon Dynamics in Elemental Tellurium Probed by XUV Transient Absorption, arXiv:2411.09035 (2024); Phys. Rev. B 111, 184315 (2025) | full_text | confirmed |
| C-009 | J. A. Tulyagankhodjaev et al., Room temperature wavelike exciton transport in a van der Waals superatomic semiconductor, arXiv:2306.07808 (2023); Science 382, 438 (2023) | full_text | confirmed |
| C-010 | T. E. Stevens, J. Kuhl, R. Merlin, Coherent phonon generation and the two stimulated Raman tensors, Phys. Rev. B 65, 144304 (2002) | abstract | confirmed |

## Appendix C: Limits of this review

- C-001, C-004 and C-006 were read only as abstracts in their Crossref records, and C-005 and C-010 as abstracts in their OpenAlex records. Some publisher and repository sites were blocked from this environment. The frequencies in ref. 18, on which the paper's mode assignment rests, could not be checked.
- Values from plots were read or digitized from the figures. The colour-map readings of Fig. 2a are the least certain.
- No data or code were available. The number of samples, the sample temperature and the fit functions are not stated, so they could not be assessed.
- The estimate of heating and the reading of the Re 4f contribution show what is possible, not how large the effect is.
- Refs 3, 14, 16, 22, 26 and 41 were not checked against a record. None carries a claim.
