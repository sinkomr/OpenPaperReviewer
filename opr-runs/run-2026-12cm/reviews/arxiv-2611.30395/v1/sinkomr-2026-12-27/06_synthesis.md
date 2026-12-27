# Review of "Neutron Spin Resonance as Probe of Triplet Pair Density Waves in CeCoIn5"

| | |
|---|---|
| Paper | arXiv:2611.30395, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports inelastic neutron scattering on CeCoIn5 under an in-plane field and interprets the spin resonance branches as superconducting collective modes, with a new high-field mode near 0.7 meV assigned to a transition from a condensed spin-triplet pair density wave (PDW) to an s-wave singlet state. The observation of an excitation near 0.7 meV at 10-11.1 T that is absent at 12 T holds, on two instruments. The assignment does not: the required condensate exists only above 9.8 T, while the paper reports its mode at 8 T with similar intensity, and the offered explanation (thermal broadening at 0.04 K) does not reach that far. No measurement tests spin character, so the "first direct evidence" of a singlet-triplet resonance is not established. The model is illustrative: its parameters are not fitted, and the two zero-field modes they give (drawn in Fig. 4c) are not compared with the single observed peak.

**In plain language.** The experiment finds a magnetic vibration in a superconductor that survives at very high magnetic fields, and that finding looks sound. The explanation proposed for it relies on a special electron-pair pattern that should not yet exist at some of the fields where the vibration is already seen. The claim that this proves a new kind of pairing excitation goes further than the data.

## 2. What the paper establishes

- C-01, C-02, C-03: an excitation near 0.64-0.72 meV is present between 8 and 11.1 T (clearest at 10-11.1 T) and is absent at 12 T. Using both a time-of-flight and a triple-axis spectrometer, each with a 12 T reference, is a sound design.
- B-02: intensity at all four satellite positions at 4 T disfavours a splitting caused purely by different wavevectors.
- A-02, D-01, D-02, D-03: the Q-phase background, the spin selection rule, the mirror parity of a PDW coupled to the observed order, and the preferred wavevector are consistent with established work.

## 3. Main problems

### 3.1 Critical

#### I-1: The central-mode assignment conflicts with the field at which the mode is seen (E-02, D-06, E-05)

The assigned process starts from a condensed triplet PDW (Fig. 1d), which accompanies the Q-phase order that begins at 9.8 T and grows with field (Gerber et al.). The paper's central branch appears at 8 T (Figs. 1c, 3h), 1.8 T below that onset, and its intensity is described as similar at all fields. A channel fed by the condensate should scale with its squared amplitude: zero below onset and changing strongly just above it. The paper attributes the 8 T signal to fluctuations broadened thermally. At 0.04 K, k_B T is 0.0034 meV, and the cited NMR work places strong fluctuations at about 9.2-10.2 T (different field direction) and sees an ordinary vortex lattice below that. The 8 T two-peak fit assumes both peaks (Fig. 3h caption) and rests on scattered points, so a weaker reading is possible (no resolved central mode at 8 T); the paper would then need to say so and show the intensity turning on. Resolution: fitted central-mode intensity on a field grid from below 8 T to Hc2.

#### I-2: Spin-triplet character is inferred, not measured (E-03, E-04)

All data are unpolarized, and the singlet-triplet reading comes from the model. Stock et al. argued from the same doublet that the resonance is not a singlet-to-triplet excitation; Raymond and Lapertot find c-axis-polarized (Ising) fluctuations at zero field, which the model's lowest mode can also give, so it does not discriminate. The idea of a neutron resonance as a finite-momentum triplet pairing mode was proposed by Demler and Zhang for cuprates (theory). What the paper supports is a proposal. Resolution: polarization analysis of each branch with a model prediction that differs from the exciton and magnon-like alternatives.

### 3.2 Major

#### I-3: The model accommodates the modes but is not constrained by them (E-01; also D-05, Minor)

Eq. 1 has six chosen parameters. Diagonalising it with the Fig. 4c values gives 0.919 and 1.081 (units of μ0) at H = 0, about 0.55 and 0.65 meV for μ0 = 0.6 meV, with an intensity ratio near 9.5 (Fig. 4d). Fig. 4c and its caption show this split pair, but the text does not compare it with the single observed zero-field peak, and Fig. 1c draws one energy. The weak second mode might escape detection. The central mode's energy is not calculated. The paper says the parameters are representative and that a microscopic theory is needed (pp. 6, 8). A global fit to all energies and intensities is needed.

#### I-4: Softening to zero at 9.8 T is not measured (B-04)

This work shows no lower-branch data near 9.8 T, and the literature points in Fig. 1c end at 6 T. Published linear extrapolations give 11.2 ± 0.5 T (Stock et al., who call this near the Q-phase field) and 14.1 T (Raymond et al.). The statement should be an extrapolation with its uncertainty.

#### I-5: The case that magnetic pictures fail is incomplete (A-03)

An anisotropic spin-exciton model (Akbari and Thalmeier, not cited) reproduces the in-plane doublet, and Stock et al. give a crystal-field doublet reading. Song et al. argue that easy-plane anisotropy conflicts with the zero-field Ising character, which counts against the first of these but does not exclude magnetic accounts. None addresses the new high-field mode, which is where the paper's case is strongest.

## 4. Minor and cosmetic points

- A-01 (Contradicted, Minor): δ ≈ 0.06 is attributed to Ref. 19, which reports 0.042(2); circles and matrix elements use q = 0.44.
- C-08 (Contradicted, Minor): the text puts the extra feature at 1.5-1.6 meV; Fig. 3f,g show it at about 1.74 meV, and the model gives 1.88 meV at 11.1 T.
- B-01: the four satellites at 4 T are not resolved by cuts. B-03: the low-field upper branch comes from cited work; none from this work is shown.
- C-05: the upward dispersion at 11.1 T is not distinguishable from noise: the dashed curve on Fig. 3a is drawn by hand on a noisy log-scale map, and the normal-state map (Fig. 3b) has features at least as strong. The resonance identification does not depend on it. Subtracted constant-energy cuts are needed.
- C-04, C-07, C-09: momentum structure, the 1.1 meV feature (about 1.7σ by reading the plot) and the constant intensity need quantitative cuts and fits. C-06: cite the field range of the earlier dispersion data.
- D-04, D-07: the origin of the splitting and the flat central energy are model statements or assertions.
- Stock et al.'s report of no resonance at 11 T should be discussed (bears on C-01).
- Methods (p. 8) repeat a sentence and leave another unfinished; the Fig. 4c caption repeats a clause. Ref. 13 is cited for the SDW Q phase, which it does not report. Refs. 12, 14, 22, 31, 40 omit year or journal.

## 6. References

Supports its use: Gerber et al. In part: Stock et al. (not the 9.8 T softening), Song et al. (dispersion lost by 6 T), Bianchi et al., Shimahara, Raymond et al. 2011. Does not support the use: Koutroulakis et al. for the 8 T signal. Contradicts the value quoted: Raymond and Lapertot (δ). Relevant and uncited: Akbari and Thalmeier; Demler and Zhang. All were read as arXiv preprints.

## 7. Methods

Sound: two instrument types and a normal-state reference. Gaps: no stated resolution, counting times, temperatures per instrument or fit parameters; smoothing of the 12 T and difference data; no polarization; no continuous field tracking between 4 and 8 T; model not fitted; supplement and data not yet available.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Central-mode intensity (fitted, with errors) from 4 T to Hc2 on one instrument, compared with |β(H)|² from the Q-phase order parameter.
2. Polarization analysis of the central and split branches.

Then: a global fit of Eq. 1 including H = 0; a zero-field search for the second mode near 0.65 meV; lower-branch energies at 7-10 T; dispersion cuts at 11.1 T; release of data and supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: magnetic picture does not explain field evolution | established in part |
| C-01: third mode near Hc2 | established |
| E-01: unified interpretation | established in part |
| E-02: central mode is singlet excitation from triplet PDW | not established |
| E-03: first direct evidence of singlet-triplet resonance | not established |
| E-04: resonances probe hidden triplet correlations | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Zero-field satellite positions | 1 | Contradicted | Minor | High |
| A-02 | Q phase as SDW coexisting with superconductivity | 1 | Supported | — | High |
| A-03 | Magnetic picture does not explain field evolution | 2 | Partially Supported | Major | Medium |
| B-01 | Four satellites in the lower branch at 4 T | 2 | Partially Supported | Minor | Medium |
| B-02 | Splitting is not a lifting of wavevector degeneracy | 2 | Supported | — | Medium |
| B-03 | Upper branch identified at low and high field | 1 | Partially Supported | Minor | Medium |
| B-04 | Lower branch reaches zero at 9.8 T | 2 | Unsupported | Major | High |
| C-01 | A third mode near Hc2 | 2 | Supported | — | Medium |
| C-02 | Field-independent energy close to zero-field value | 2 | Supported | — | Medium |
| C-03 | Disappearance above Hc2 | 2 | Supported | — | Medium |
| C-04 | Momentum structure centred near Q | 2 | Partially Supported | Minor | Medium |
| C-05 | Upward-dispersive motif | 2 | Unsupported | Minor | Medium |
| C-06 | Similarity to lower-field dispersion | 2 | Partially Supported | Minor | High |
| C-07 | Weak feature near 1.1 meV | 1 | Unsupported | Minor | Medium |
| C-08 | Extra feature at 1.5-1.6 meV as the predicted third mode | 3 | Contradicted | Minor | High |
| C-09 | Constant intensity of the central branch | 2 | Partially Supported | Minor | Medium |
| D-01 | Selection rule | 1 | Supported | — | High |
| D-02 | PDW mirror parity | 2 | Supported | — | High |
| D-03 | Wavevector selection | 1 | Supported | — | Medium |
| D-04 | Splitting from in-plane/out-of-plane coupling | 2 | Partially Supported | Minor | High |
| D-05 | Model reproduces energies and intensity ratio | 2 | Partially Supported | Minor | High |
| D-06 | Constant calculated intensity | 3 | Unsupported | Major | Medium |
| D-07 | Explanation of field-independent energy | 2 | Unsupported | Minor | Medium |
| E-01 | Unified interpretation | 3 | Partially Supported | Major | High |
| E-02 | Central mode as an s-wave singlet excitation from a triplet PDW | 3 | Unsupported | Critical | Medium |
| E-03 | First direct evidence of a singlet-triplet resonance | 3 | Unsupported | Critical | High |
| E-04 | SRMs as probes of hidden triplet correlations | 3 | Unsupported | Critical | High |
| E-05 | Central branch below HQ from thermal broadening | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Stock et al., PRL 109, 167207 (2012) | full_text (arXiv) | confirmed |
| C-002 | Song et al., Commun. Phys. 3, 98 (2020) | full_text (arXiv) | confirmed |
| C-003 | Raymond and Lapertot, PRL 115, 037001 (2015) | full_text (arXiv) | confirmed |
| C-004 | Raymond et al., JPSJ 80, SB023 (2011) | full_text (arXiv) | confirmed |
| C-005 | Gerber et al., Nat. Phys. 10, 126 (2014) | full_text (arXiv) | confirmed |
| C-006 | Koutroulakis et al., PRL 104, 087001 (2010) | full_text (arXiv) | confirmed |
| C-007 | Bianchi et al., PRL 89, 137002 (2002) | full_text (arXiv) | confirmed |
| C-008 | Shimahara, JPSJ 69, 1966 (2000) | full_text (arXiv) | confirmed |
| C-009 | Akbari and Thalmeier, PRB 86, 134516 (2012) | full_text (arXiv) | confirmed |
| C-010 | Demler and Zhang, PRL 75, 4126 (1995) | full_text (arXiv) | confirmed |
| C-011 | Stock et al., PRL 100, 087001 (2008) | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review

- The supplementary information was not available (placeholder link, no ancillary files): matrix elements, weights, the intensity calculation and Fig. 2 details could not be checked.
- Raw data were not available; peak significances are estimates from points read off Fig. 3g.
- All outside sources were read as arXiv preprints, not published versions; each was read in the parts relevant to the claims.
- The model check used only Eq. 1 and the parameters in the Fig. 4c caption; μ0 = 0.6 meV is this review's choice of scale.
