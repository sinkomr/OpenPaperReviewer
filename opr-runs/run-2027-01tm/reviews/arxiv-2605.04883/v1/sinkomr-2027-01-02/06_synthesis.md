# Review of "Magnetic Brightening and Nanoscale Imaging of Spin-Polarized Helical Edge Modes"

| | |
|---|---|
| Paper | arXiv:2605.04883, v1 |
| Notices on the paper | none found on arXiv or on the later published article's page (checked 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

This review is of arXiv v1. A revised version was later published (Nature Nanotechnology 21, 1090, 2026) [C-011]; findings here may not apply to it.

## 1. Summary

The paper reports mid-infrared near-field (s-SNOM) images of ZrTe5 in magnetic fields up to 4 T. Contrast appears at two step edges and with opposite sign on the two flanks of a topographic ridge, and is weak or absent at zero field. That observation holds for the regions shown. The interpretation does not: nothing measured resolves a spin splitting, a spin polarisation or a current direction (D-02), so the identification of spin-split quantum spin Hall edge modes is not established. The most important reason is that the only link to spin splitting is a shared rise with field with a published STM measurement that is not plotted and whose field dependence has a different shape (C-05).

**In plain language.** A very sharp tip was used to shine infrared light on tiny steps on a crystal, and the steps look brighter when a magnet is on. The brightening is visible. Whether it comes from the special one-way electron channels the paper describes, and not from something else such as the step shape or the magnet's effect on the vibrating tip, has not been shown.

## 2. What the paper establishes

- At the two step edges shown, S3 contrast that is near the noise at 0 T is clearly visible at 3 and 4 T at both wavelengths (B-03, B-05, B-07). Overall the response rises with field, although at the steps 3 and 4 T are equal within noise (B-04). The taller step is brighter than the shorter one by about a factor of two (B-06). Step heights are about 9 and 5 nm (B-01).
- Across a topographic ridge at 60 K, a bipolar contrast grows from 0 to 4 T, well above the scatter (C-02).
- The zero-field DFT reproduces the predicted edge states of one layer and shows additional edge branches for two layers (E-01, E-03).
- A gold-coated sample was used as a control, and the raw images are shown, not only line cuts. Both are useful practice, although the control is only qualitative (A-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The spin-split, spin-polarised mode identification is not measured (D-02)

The evidence for "quantum spin Hall spin-splitting modes" is field-dependent near-field amplitude at topography. No energy splitting, spin polarisation or dispersion is resolved; the two photon energies are 116.4 and 110.1 meV. STM work shows edge states at ZrTe5 steps and a splitting up to about 16 meV at 4 T [C-004], small beside the probe energy.

Ordinary contributions are not excluded by measurement. The authors' own instrument paper reports that a magnetic field damps the tip oscillation and changes the approach curves, strongly for its THz set-up [C-008]; s-SNOM can show edge-related signals from indirect illumination despite harmonic demodulation [C-009]; and ZrTe5 has a bulk gap of about 10 meV with a field-dependent optical response [C-003]. The gold images and Si-based cantilevers weaken, but do not close, these routes.

What is supported: field-enhanced mid-IR contrast at ZrTe5 steps, consistent with, but not identifying, an edge-state origin. Resolution: see section 8.

### 3.2 Major

#### I-2: Layer-number scaling and preserved layer identity (B-08, E-06, E-04)

Fig. 4d uses two steps and one line cut each, normalised so that each trace runs from about 0 to 1. The ratio of the small to the large peak is 0.49, compared with 6/11 = 0.545. Two points cannot test linearity, and the ratio is close to the step-height ratio (0.56 to 0.58), so any height-proportional contrast predicts it too. The conclusion that field-induced gaps leave each layer's edge state intact rests on this scaling; the DFT has no magnetic field. What survives: edge contrast is not suppressed up to 4 T at about 116 meV. Conductance growth with thickness (E-04) is extrapolated from two computed layers.

![Fig. 4d line cuts: two normalised peaks at 3 and 4 T over the AFM profile](figures/fig4d.png)

*What to look at: two peaks only; per-trace normalisation fixes the taller one at 1; both are about 0.2 to 0.3 µm wide. From Fig. 4d of Haeuser et al., arXiv:2605.04883v1; cropped and rescaled, reproduced for comment.*

#### I-3: Narrowing of the profiles rests on one pair of line cuts (B-09)

The claim rests on one 3 T against 4 T comparison in Fig. 4d. The 4 T peaks are narrower by 0.05 to 0.07 µm, one to two point spacings of the plotted traces, with each trace normalised separately on a different baseline. No other line cut, field or uncertainty is given. What survives: in this pair the 4 T peaks are narrower. Resolution: fitted widths from averaged, un-normalised line cuts at three or more fields.

#### I-4: STM agreement and spin-polarised photocurrent (C-05, C-06)

Relative to their 4 T values, the mean STM splitting [C-004] is about 0.1, 0.3 and 1 at 2, 3 and 4 T, while Fig. 4a gives 0.55, 0.65, 1 (one side) and 0.4, 0.9, 1 (other side). Only a rise with field is shared. The STM data were taken near 4 K, the Fig. 4a data come from the 60 K ridge, where 3.5 kT = 18 meV exceeds the splitting. The STM values are not shown. No photocurrent or spin-sensitive quantity is measured.

#### I-5: Current-direction reading and the ridge as a domain wall (A-03, C-01, C-04)

No relation between the S3 signal and the direction of an AC current is given. The ridge is identified as a domain boundary from AFM topography alone. A sign change of a scattering amplitude across a 21 nm ridge is not by itself evidence of current direction, since indirect illumination can produce spurious contrast near edges [C-009].

#### I-6: Zero-field cancellation argument (D-01)

The paper explains weak zero-field contrast by two counter-propagating modes with a π phase difference that cancel. In linear response the two branches' currents add: a uniform field E shifts the two Fermi points so that both changes carry current the same way, I = 2(e²/h)vEt. A helical edge conducts e²/h at zero field [C-010]. Equilibrium currents cancel; the AC conductivity does not. The brightening therefore lacks its stated mechanism.

#### I-7: Controls and comparison with transport (A-05, F-01)

The gold control is shown only by eye, at 0 and 3 T, without line cuts. The claim that the results "sharply contrast with microwave and DC transport" compares a different material: monolayer WTe2, where edge resistivity rises at 9 T, consistent with DC transport, but edge conduction is still clearly resolved [C-001]. The second cited source is an instrument paper on quantum anomalous Hall films [C-002].

## 4. Minor and cosmetic points

- 11.262 µm is 110.1 meV, not 106 meV (A-02).
- The step-edge response does not rise further between 3 and 4 T; the text's description of increasing brightening should say so (B-04).
- "First" magnetic near-field imaging below liquid-helium temperature to probe edge modes: ref. [13] already shows an image under field at 1.9 K and 5 T, so only the edge-mode use may be new [C-008] (A-04).
- Layer counts: with 7.25 Å spacing [C-006], 9 and 5 nm give about 12 and 7 layers; the text says 11 and 6, the Fig. 4 caption 11 and 5 (B-02).
- Edge width "∼100nm": the plotted peaks are 0.2 to 0.3 µm wide (B-10); the magnetic-gap length 2ħvF/Δ is not a lateral localisation length (D-06).
- The 6 nm STM width is attributed to ref. [7], whose preprint gives 1.5 nm; ref. [6] gives 6.5 to 7.7 nm (D-05).
- e²/h is the conductance of a helical pair, not of each mover [C-010] (E-02).
- A Zeeman field gaps a helical edge only through components off the spin axis (D-03); the branch confinement in Fig. 1 is a theoretical suggestion in ref. [6] (D-04).
- Fig. 5 does not show the (010) surface spectrum it is cited for (E-05). The cited cause of field suppression is only partly sourced (F-02). The application outlook has no loss measurement (F-03).
- Fig. 4a legend says red = left side; the caption and text say right.
- Line-cut percentages differ between text, Fig. 3 and Fig. 4a by several points (C-03).
- "Chiral" in the abstract refers to helical modes. There is no Methods section, although "(Methods)" is cited, and no data statement.
- Reference list: the DOIs printed for [4], [5] and [15] resolve to unrelated articles; [5] also has the wrong year, volume and pages; [23] and [25] are duplicates.

## 6. References

- [3] (monolayer WTe2, MIM) supports partial field suppression, not interlayer hybridisation.
- [4] does not support the sentence it is cited for.
- [5] is magneto-infrared spectroscopy, not STM; it does not support its sentence.
- [6] supports edge states and a field-induced splitting; its account of branch confinement is theoretical.
- [7] (read as preprint) supports robust edge states on thick slabs; its width is 1.5 nm.
- [8] supports the theory it is cited for. [9] only mentions edge states. [13] supports the instrument description and undercuts the "first" claim.

## 7. Methods

Tip dynamics under field are not reported (Topic 1). The Au control and AFM checks are good ideas but qualitative, and the AFM analysis is in a supplement not obtained (Topic 2). Normalisations and averaging are undefined (Topic 3). Each result comes from one region and single line cuts, without uncertainties or field reversal (Topic 4). Steps and ridge are measured at different temperatures (Topic 5). The DFT has no magnetic field and no stated settings (Topic 6).

## 8. What would settle the open questions

The smallest set that would resolve the Critical finding is 1 to 3.

1. Tapping amplitude and approach curves at each field, and the same line-cut analysis on non-topological steps of matched height (or the Au film) at 0, 3 and 4 T.
2. Step-edge contrast under B reversal and with the sample rotated by 180°.
3. A signature specific to split helical modes: photon-energy or gate dependence compared with an edge-conductivity model.
4. Amplitude against step height for five or more steps including single layers, with uncertainties.
5. A field series with several points on the same steps, at 1.8 K and at 60 K.
6. Structural imaging of the ridge; DFT or model with B; a Methods section and raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: field amplifies step-edge contrast | established |
| B-04: response intensifies with field | established |
| B-08: linear scaling with layer number | established in part |
| B-09: slightly narrowed profiles | established in part |
| D-02: spin-splitting QSH modes identified | not established |
| E-06: gaps do not disrupt layer edge states | established in part |
| F-01: contrast with microwave and DC transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | our cm-IR-sSNOM setup is based on a tapping-mode atomic force microscope (AFM) … | 1 | Supported | — | High |
| A-02 | 11.262 µm (∼106 meV) | 1 | Contradicted | Minor | High |
| A-03 | projecting all phase-sensitive signals at n = 3 or 4 modulation, thereby … | 3 | Unsupported | Major | High |
| A-04 | we demonstrate, for the first time, magnetic near-field imaging at sub–liquid-helium temperatures … | 2 | Partially Supported | Minor | Medium |
| A-05 | the magnetic brightening of edge modes observed in ZrTe5 is absent in … | 2 | Partially Supported | Major | Medium |
| A-06 | These results confirm fully consistent AFM operation across all magnetic fields and … | 2 | Cannot Evaluate | Minor | High |
| B-01 | The AFM images reveal step heights of approximately 9 nm and 5 … | 1 | Supported | — | High |
| B-02 | corresponding to stacking of 11 and 6 atomic layers, respectively. | 1 | Partially Supported | Minor | High |
| B-03 | increasing magnetic fields markedly amplify the edge signals | 2 | Supported | — | Medium |
| B-04 | The infrared near-field edge responses intensify with increasing magnetic field | 2 | Supported | — | Medium |
| B-05 | at a different excitation wavelength of 11.262 µm, exhibiting the same magnetic-field … | 1 | Supported | — | Medium |
| B-06 | two distinct edge enhancements are observed, with the higher step edge (left) … | 1 | Supported | — | High |
| B-07 | At 0 T [Fig. 2i], the line cut shows only slight contrast … | 1 | Supported | — | High |
| B-08 | the infrared edge electrodynamic response scales nearly linearly with atomic layer number | 2 | Partially Supported | Major | High |
| B-09 | enhanced infrared polarizability and slightly narrowed near-field profiles. | 2 | Partially Supported | Major | Medium |
| B-10 | accounts for the observed edge-mode width of ∼100nm in our cm-IR-sSNOM images. | 1 | Contradicted | Minor | Medium |
| C-01 | we identify two distinct layers of ZrTe5 separated by a domain boundary | 2 | Unsupported | Major | Medium |
| C-02 | the near-field signals are strongly amplified, with opposite polarity on the left … | 2 | Supported | — | High |
| C-03 | The primary peak (strongest response) increases by 6 %, 25 %, 35 … | 1 | Partially Supported | Minor | Medium |
| C-04 | This asymmetric near-field scattering is fully consistent with counter-propagating IR edge currents … | 3 | Unsupported | Major | High |
| C-05 | The sSNOM results show a good agreement with the STM data: at … | 2 | Partially Supported | Major | High |
| C-06 | This correspondence provides compelling evidence for tip-induced spin-polarized infrared photocurrent transport localized … | 3 | Unsupported | Major | High |
| D-01 | in zero magnetic field, spatially overlapping edge modes with opposite momenta (k … | 3 | Contradicted | Major | High |
| D-02 | uncovering quantum spin Hall spin-splitting modes | 3 | Unsupported | Critical | Medium |
| D-03 | When a finite magnetic field is applied, the spin degeneracy of the … | 2 | Partially Supported | Minor | Medium |
| D-04 | the spin-up helical edge state (orange solid line) becomes increasingly confined to … | 2 | Partially Supported | Minor | High |
| D-05 | gapless local density of states which have been experimentally shown to be … | 1 | Partially Supported | Minor | Medium |
| D-06 | This optical confinement is naturally linked to the Dirac mass gap ∆ … | 2 | Unsupported | Minor | Medium |
| E-01 | our band-structure calculations in Fig. 5b reveal the emergence of the characteristic … | 1 | Supported | — | Medium |
| E-02 | Each of these contributes one quantum of conductance, e2/h | 1 | Contradicted | Minor | High |
| E-03 | at this two-layer edge, the conical band of the first layer remains … | 2 | Supported | — | Medium |
| E-04 | We anticipate that this effect extends to higher-layer terminations, where stacking further … | 2 | Unsupported | Major | Medium |
| E-05 | Our first-principles calculations in Fig. 5, based on relaxed lattice parameters, show … | 1 | Partially Supported | Minor | High |
| E-06 | providing compelling evidence that magnetic-field-induced gaps do not disrupt individual-layer edge states … | 3 | Partially Supported | Major | High |
| F-01 | These results sharply contrast with microwave and DC transport, where even small … | 2 | Partially Supported | Major | High |
| F-02 | external magnetic fields introduce significant suppression that is attributed to magnetic field … | 1 | Partially Supported | Minor | High |
| F-03 | Magnetically tunable, topologically robust high-frequency edge modes open a pathway toward ultralow-loss … | 3 | Unsupported | Minor | High |
| F-04 | neither the magnetic brightening of spin-polarized edge-mode transport nor their real-space visualization … | 2 | Cannot Evaluate | Minor | Low |
| F-05 | topologically protected chiral edge modes remain little explored in their nanoscale spin-polarized … | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shi, Kahn, Niu et al., Imaging quantum spin Hall edges in monolayer WTe2, Science Advances 5, eaat8799 (2019) (doi:10.1126/sciadv.aat8799) | full_text | confirmed |
| C-002 | Jiang, Chong, Zhang et al., Implementing microwave impedance microscopy in a dilution refrigerator, Review of Scientific Instruments 94, 053701 (2023) (doi:10.1063/5.0138831) | full_text | confirmed |
| C-003 | Chen, Chen, Zhong et al., Spectroscopic evidence for bulk-band inversion and three-dimensional massive Dirac fermions in ZrTe5, PNAS 114, 816 (2017) (doi:10.1073/pnas.1613110114) | full_text | corrected |
| C-004 | Li, Huang, Lv et al., Experimental observation of topological edge states at the surface step edge of the topological insulator ZrTe5, Physical Review Letters 116, 176803 (2016) (doi:10.1103/PhysRevLett.116.176803) | full_text | confirmed |
| C-005 | Wu, Ma, Nie et al., Evidence for topological edge states in a large energy gap near the step edges on the surface of ZrTe5, Physical Review X 6, 021017 (2016) (doi:10.1103/PhysRevX.6.021017) | full_text | confirmed |
| C-006 | Weng, Dai, Fang, Transition-metal pentatelluride ZrTe5 and HfTe5: a paradigm for large-gap quantum spin Hall insulators, Physical Review X 4, 011002 (2014) (doi:10.1103/PhysRevX.4.011002) | full_text | confirmed |
| C-007 | Konstantinova, Wu, Yin et al., Photoinduced Dirac semimetal in ZrTe5, npj Quantum Materials 5, 80 (2020) (doi:10.1038/s41535-020-00280-8) | full_text | confirmed |
| C-008 | Kim, Park, Haeuser, Luo, Wang, A sub-2 kelvin cryogenic magneto-terahertz scattering-type scanning near-field optical microscope, Review of Scientific Instruments 94, 043702 (2023) (doi:10.1063/5.0130680) | full_text | confirmed |
| C-009 | Mester, Govyadinov, Hillenbrand, High-fidelity nano-FTIR spectroscopy by on-pixel normalization of signal harmonics, Nanophotonics 11, 377 (2022) (doi:10.1515/nanoph-2021-0565) | full_text | confirmed |
| C-010 | Hasan, Kane, Colloquium: Topological insulators, Reviews of Modern Physics 82, 3045 (2010) (doi:10.1103/RevModPhys.82.3045) | full_text | confirmed |
| C-011 | Haeuser, Kim, Wang et al., Magnetic brightening and nanoscale imaging of spin-polarized helical edge modes in ZrTe5, Nature Nanotechnology 21, 1090 (2026) (doi:10.1038/s41565-026-02193-2) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary information of the later published article was not obtained (host blocked); arXiv has no ancillary files.
- Refs. [1], [3]-[9] and [13] were read as arXiv versions; the published PRX text of [7] returned HTTP 403, so the 1.5 nm value is the preprint's.
- Plot values were read from rendered figures (no raw data); uncertainties are reading estimates.
- The size of field-induced tip damping in this mid-IR, Si-cantilever set-up is unknown; [C-008] reports it for a THz set-up.
- Checklist items P-17 to P-19 rest on unverified judgement. References [16] and [26]-[29] were not checked.
