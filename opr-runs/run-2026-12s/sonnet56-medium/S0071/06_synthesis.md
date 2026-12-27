# Review of "Ultrafast Hole Transport and Electron Localization in Superatomic Re6Se8Cl2"

| | |
|---|---|
| Paper | arXiv:2611.13363, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transient XUV reflection spectroscopy at the Re O2 and Se M4,5 edges of Re6Se8Cl2 after 400 nm excitation, and concludes that conduction bands are flat, that hot holes move from Re to Se atoms, and that hole-driven displacive excitation launches a cluster-twisting phonon. The dataset, covering two elements at once, is real and interesting, and both edges show clear pump-induced signals. The three mechanistic conclusions are not established. The single most concrete problem is that the trace and fit plotted in Fig. 4a repeat about every 0.55 ps (1.8 THz), not every 270 fs (3.6 THz), so the phonon assignment does not follow. The hole-transfer argument uses Se features whose summed signal falls rather than rises.

**In plain language.** The researchers hit a crystal with a short laser flash and watched how two kinds of atoms in it responded. Something clearly changes within about a picosecond. But the data do not yet show that charge moves from one kind of atom to the other. The rhythm of atomic vibration quoted in the text is also twice as fast as the one visible in the paper's own graph.

## 2. What the paper establishes

- A broadband XUV probe records the Re and Se edges together, with clear transient signals at both (A-05).
- At the Se edge there is a prompt positive signal near 56.5 eV and a prompt negative one near 59.3 eV, with a weaker feature near 58.1 eV (C-01).
- At the Re edge the spectral weight near 45 eV decays relative to that near 46.3 eV on a sub-picosecond to picosecond scale (narrow form of B-01, B-06, B-07).
- One Re-edge trace shows a quasi-periodic modulation with a period of about 0.55 ps (narrow form of E-01).
- Calculations give a mixed Re 5d / Se 4p valence manifold and an indirect gap, and a state-filling model reproduces the overall sign pattern of the Re transient (A-02, B-03 narrow form). The model's limits (no carrier density) are stated in the paper.

## 3. Main problems

### 3.1 Critical

#### I-1: Phonon period, assignment and driving mechanism (E-02, E-03, E-05, E-04, E-01)

The text and Fig. 4 give 270 fs (3.6 THz). The dashed fit in Fig. 4a has crests at about 0.05, 0.60, 1.18 and 1.72 ps, and a fit to the digitized data gives 1.84 THz (R^2 0.56) against R^2 0.04 at 3.6 THz (E-02). The cluster-twist assignment is argued from the 3.6 THz value. A published calculation puts three cluster-twisting modes at about 1.6-2.5 THz [C-004, read from its plot], so 1.8 THz is compatible with twisting, but frequency alone does not identify the mode (narrow form of E-03, Major). The hole-driven, displacive mechanism rests on a phase with no independently fixed time zero (E-04) and on the statement that the oscillation occurs only in a positive-signal window, with no other window shown (E-05). The oscillation itself is seen in one trace, about 3.5 cycles, with pre-pump scatter comparable to its amplitude (E-01). Resolve by releasing the trace and FFT input, repeating with longer delays, and showing all spectral windows.

#### I-2: Hole transfer from Re to Se, and dominance of charge transfer (D-03, D-06, D-04, D-05, C-02)

The two Se features assigned to holes change in opposite directions: 56.5 eV falls by about 1.1e-4 while 57.5 eV rises by about 0.7e-4, so their sum drops (Fig. 3d). No loss at Re is matched to a gain at Se (D-03). The paper's band-character argument (holes cooling to Γ reach states with more Se weight, p.9) makes some shift toward Se plausible but is not quantified and is not observed; hole cooling within mixed Re-Se states can also move weight between energies. The spin-orbit assignment has inconsistent weights and time dependence (C-02). The text describes the top of the valence band as both Re-rich and increasingly Se-rich (D-05). No channel is quantified, so "dominated by charge transfer between metallic sites" is untested, and Se is not a metal (D-06). The diffusion remark has no transport measurement (D-04). Resolve with computed site populations fitted to both edges.

### 3.2 Major

#### I-3: Flat conduction bands and relative dispersion (D-01, D-02, B-02, C-05)

The flat-band inference rests on not resolving an electron energy shift. Narrow bands are already indicated by calculation [C-004, C-005], so the statement is plausible, but the data do not add an independent measure (D-01). The electron features do change in amplitude: the Re bleach shrinks by about 40% in the dominant SVD component (B-02) and the Se bleach falls from about -2.4e-4 to -1.4e-4 (C-05). The contrast with "much more dispersive" valence bands is not measured, and ARPES reports a valence-edge bandwidth of about 10 ± 20 meV at 300 K [C-001], a source the paper lists but does not cite (D-02).

#### I-4: Hole-cooling analysis at the Re edge (B-01, B-03, B-05, B-06, B-07)

A shift of the 45 eV peak is not separated from unequal decay of two fixed peaks (B-01). At 0.07 ps the theory has a minimum where the data have a maximum (B-03). Lowering the hole cutoff removes low-energy intensity rather than moving a peak (B-05). The 0.4 eV shift is not shown in Fig. 2d, which is an intensity trace (B-06). Hole-only cooling is therefore a consistent reading, not a demonstrated one (B-07). Lattice heating is not considered; a rough estimate gives hundreds of kelvin (methods, Topic 2).

#### I-5: Decomposition into electron, hole, gap and phonon parts (F-01, B-08, B-10)

A single SVD component has a fixed spectrum, so component 1 cannot represent thermalization, and it holds both positive and negative features (B-08). Band-gap renormalization is a name given to a small remainder with no model (B-10). The fourfold decomposition is therefore not shown (F-01).

#### I-6: Theory benchmark and Se modelling (A-03, C-03, C-06, E-07)

The calculated Se ground state does not follow the measured reflectivity above 56 eV (A-03). The Se cutoff values are picked by eye from four options (C-03), and the 0.6 eV site difference is the difference of two such picks (C-06). Energy transfer between clusters has no supporting data (E-07).

## 4. Minor and cosmetic points

- DFT gap 1.2 eV is not similar to the measured 1.58 eV (A-01).
- Re valence orbitals are 5d, not 6d (A-02).
- Carrier density cannot be recomputed without optical constants (A-04).
- Fig. S3 shows no resolved 1 eV doublet (A-06).
- Reference 36 is about iridium compounds, not Se 3d levels (A-07).
- Caption and text give different late-time hole cutoffs, 1.5 and 2.0 eV (B-04).
- The SVD reconstruction looks offset from the data at late times (B-09).
- Time constants lack fit details (C-04).
- Reference 19 concerns Au6Te12Se8 (F-02); ref. 17 compares propagation, not mobility, with silicon (F-03).
- No thermal property is measured (F-04). The 1.69-5.25 THz range could not be checked (E-06).
- References 40 and 41 are listed but not cited; the SI defines "Ee" twice where one should be Eh.

## 5. Concerns raised at intake

Not applicable (standard review; the run was automated and the intake question was not asked).

## 6. References

Supports: ref. 24. Supports in part: refs 5, 17, 37/38, 39, 6. Does not support: ref. 36 (Se 3d splitting), ref. 19 (charge density waves in this material). Could not access well enough: refs 18 (frequencies) and 35. Ref. 40, listed but uncited, bears against a dispersive valence band at room temperature. Other references were checked only as records or not at all.

## 7. Methods

Sound: two-element XUV probing with edge-pixel referencing, and a stated limitation of the state-filling model. Gaps: no scan count, time zero, instrument response or error bars (Topic 1); single high fluence with no heating or damage check (Topic 2); unfitted model parameters and a poor Se benchmark (Topic 3); SVD components read as physical species (Topic 4); a period that does not match the trace (Topic 5); no data or code statement (Topic 6).

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1 and 2):

1. Release the Fig. 4a trace and FFT input; repeat with longer delays and all spectral windows, with noise floor and fitted phase.
2. Compute Re and Se hole populations against energy and fit both edges with spin-orbit constraints to show Re loss and Se gain.
3. Fluence and pump-photon-energy series with a thermal component in a global fit.
4. Fix the Se ground-state calculation and fit cutoffs with residuals.
5. Temperature- and time-resolved ARPES for band widths.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: element-resolved four-way decomposition | established in part |
| B-07: holes thermalize, electrons barely do | established in part |
| D-01: flat conduction bands inferred | established in part |
| D-03: hot hole transfer Re to Se | not established |
| D-06: charge transfer dominates and drives phonons | not established |
| E-01: phonon oscillations observed | established in part |
| E-03: cluster-twisting assignment | established in part |
| E-05: hole-mediated displacive excitation | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | DFT gap | 1 | Partially Supported | Minor | High |
| A-02 | Orbital character | 1 | Partially Supported | Cosmetic | High |
| A-03 | Ground-state benchmark | 2 | Contradicted | Major | High |
| A-04 | Carrier density | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Simultaneous edges | 1 | Supported | none | High |
| A-06 | Spin-orbit spacing vs S3 | 1 | Unsupported | Minor | Medium |
| A-07 | Citation for Se 3d splitting | 1 | Partially Supported | Cosmetic | High |
| B-01 | 45 eV blueshift | 2 | Partially Supported | Major | Medium |
| B-02 | CB bleach constant | 2 | Unsupported | Major | Medium |
| B-03 | 0.07 ps theory agreement | 2 | Contradicted | Major | High |
| B-04 | 1.7 ps lineout model | 2 | Partially Supported | Minor | High |
| B-05 | Theory describes blueshift | 2 | Partially Supported | Major | Medium |
| B-06 | 0.8 ps, 0.4 eV shift | 2 | Unsupported | Major | High |
| B-07 | Hole but not electron cooling at Re | 2 | Partially Supported | Major | Medium |
| B-08 | SVD component assignment | 2 | Contradicted | Major | High |
| B-09 | Reconstruction agrees | 1 | Partially Supported | Minor | Medium |
| B-10 | Band gap renormalization | 2 | Unsupported | Major | Medium |
| C-01 | Se transient features | 2 | Supported | none | Medium |
| C-02 | Se assignments | 2 | Unsupported | Major | Medium |
| C-03 | Se cutoffs fit | 2 | Partially Supported | Major | Medium |
| C-04 | Se time constants | 2 | Partially Supported | Minor | Medium |
| C-05 | Electrons do not thermalize | 2 | Partially Supported | Major | Medium |
| C-06 | 0.6 eV higher hole cutoff | 2 | Unsupported | Major | High |
| D-01 | Flat conduction bands inferred | 2 | Partially Supported | Major | Medium |
| D-02 | VBs much more dispersive | 2 | Unsupported | Major | High |
| D-03 | Re to Se hole transfer | 2 | Unsupported | Critical | Medium |
| D-04 | Transfer slows diffusion | 2 | Unsupported | Minor | High |
| D-05 | Holes Re-rich at band top | 2 | Contradicted | Major | Medium |
| D-06 | Charge transfer between metallic sites | 2 | Unsupported | Critical | High |
| E-01 | Oscillation observed | 2 | Partially Supported | Major | Medium |
| E-02 | 270 fs period | 2 | Contradicted | Major | High |
| E-03 | Cluster-twist assignment | 2 | Partially Supported | Major | Medium |
| E-04 | Cosine phase implies DECP | 2 | Unsupported | Major | Medium |
| E-05 | Hole-mediated displacive excitation | 2 | Unsupported | Critical | High |
| E-06 | Mode range from literature | 1 | Cannot Evaluate | Minor | Low |
| E-07 | Energy transfer between clusters | 2 | Unsupported | Major | High |
| F-01 | Element-resolved decomposition | 2 | Partially Supported | Major | High |
| F-02 | CDW citation | 1 | Partially Supported | Minor | Medium |
| F-03 | Exciton mobility above Si | 1 | Partially Supported | Minor | Medium |
| F-04 | Thermal transport insight | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Q. Li, F. Liu, J. C. Russell, X. Roy, X. Zhu, Strong polaronic effect in a superatomic two-dimensional semiconductor, J. Chem. Phys. 152, 171101 (2020) | full_text | confirmed |
| C-002 | J. P. Clancy et al., Spin-orbit coupling in iridium-based 5d compounds probed by x-ray absorption spectroscopy, Phys. Rev. B 86, 195131 (2012) | full_text | confirmed |
| C-003 | S. Xing et al., Interweaving polar charge orders in a layered metallic superatomic crystal, Phys. Rev. X 12, 041034 (2022) | full_text | confirmed |
| C-004 | P. Shih, T. C. Berkelbach, Theory of acoustic polarons in the two-dimensional SSH model applied to the layered superatomic semiconductor Re6Se8Cl2, J. Chem. Phys. 160, 204705 (2024) | full_text | confirmed |
| C-005 | J. A. Tulyagankhodjaev et al., Room-temperature wavelike exciton transport in a van der Waals superatomic semiconductor, Science 382, 438 (2023) | full_text | confirmed |
| C-006 | X. Zhong et al., Superatomic two-dimensional semiconductor, Nano Lett. 18, 1483 (2018) | abstract | confirmed |
| C-007 | H. J. Zeiger et al., Theory for displacive excitation of coherent phonons, Phys. Rev. B 45, 768 (1992) | abstract | confirmed |
| C-008 | T. E. Stevens, J. Kuhl, R. Merlin, Coherent phonon generation and the two stimulated Raman tensors, Phys. Rev. B 65, 144304 (2002) | abstract | confirmed |
| C-009 | K. Lee et al., Hierarchical coherent phonons in a superatomic semiconductor, Adv. Mater. 31, 1903209 (2019) | abstract | confirmed |
| C-010 | T. C. Rossi et al., Dynamic control of X-ray core-exciton resonances by Coulomb screening in photoexcited semiconductors, Commun. Mater. 6, 191 (2025) | abstract | confirmed |
| C-011 | H. Kim et al., Charge carrier scattering and ultrafast Auger dynamics in two-dimensional superatomic semiconductors, Appl. Phys. Lett. 116, 201109 (2020) | abstract | confirmed |
| C-012 | J. R. Adelman et al., Coherently coupled carrier and phonon dynamics in elemental tellurium probed by extreme ultraviolet transient absorption, Phys. Rev. B 111, 184315 (2025) | abstract | confirmed |
| C-013 | I. H. M. van Stokkum, D. S. Larsen, R. van Grondelle, Global and target analysis of time-resolved spectra, Biochim. Biophys. Acta 1657, 82 (2004) | metadata | unverified |
| C-014 | R. Géneaux, H. J. B. Marroux, A. Guggenmos, D. M. Neumark, S. R. Leone, Transient absorption spectroscopy using high harmonic generation: a review of ultrafast X-ray dynamics in molecules and solids, Philos. Trans. R. Soc. A 377, 20170463 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- The full text of ref. 18 (phonon frequencies) and of ref. 5 was not reached; C-013 was checked only as a record. Citations marked abstract were not read in full.
- Values read from figures carry the stated reading uncertainties; the Fig. 4a re-analysis uses hand-located pixel positions.
- No raw data or code were available. The calculations were not rerun.
- Most background references were checked by record only, and a few not at all.
- Basic facts used without a source: the electron configuration of rhenium, and that spin-orbit partners share final states with 3:2 weighting.
