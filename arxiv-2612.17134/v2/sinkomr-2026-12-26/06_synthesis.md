# Review of "Correlated disorder as the microscopic mechanism of subgap absorption in superconductors"

| | |
|---|---|
| Paper | arXiv:2612.17134v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues that spatial correlation of disorder, not inhomogeneity as such, produces the optical absorption that s-wave superconductors show below the Mattis-Bardeen threshold. It supports this with lattice Bogoliubov-de Gennes (BdG) calculations and a fit to terahertz data on NbN films. The data do show a subgap tail, and the model does show that a correlated potential lowers the spectral gap below the mean pairing amplitude. The wider conclusion is shown only as a possibility. The fit misses most of the tail at its low end, no parameter sensitivity or competing explanation is tested, and the simulated disorder in the illustrative runs is weak by the usual measure. No claim is rated Critical: each headline claim survives in a narrower form.

**In plain language.** A superconductor should not absorb light below a certain frequency, yet real films often do. The authors propose that patchy, clumped disorder causes this. Their simulation shows it can contribute, but the comparison with their measurement does not show that it is the cause.

## 2. What the paper establishes

- The NbN films show finite absorption below the fitted gap, a few hundred S/cm between about 20 and 35 cm^-1 (C-05), in line with earlier NbN reports (A-01), and a homogeneous-gap curve (Zimmermann) does not describe it (C-06).
- The two-sided film is a sensible way to raise sensitivity (C-01). The superfluid response is self-consistent: λ_L matches ν_pl, and a sum-rule estimate agrees within 15 percent (C-07). Thermal quasiparticles are negligible at 2.5 K (C-04).
- In the model, correlating the potential leaves the histogram of local pairing amplitude nearly unchanged but reorganizes it in space (B-03), lowers the spectral gap E_G by about 6 percent while the mean amplitude changes by 1 percent (B-04), and moves optical weight below twice the mean amplitude (B-05). This is the clearest result of the paper.
- The imaged film has two twin orientations (D-01), and its ~10 nm scale exceeds a coherence length of about 5 nm (D-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Collective modes are set aside without support (A-04)

The introduction says collective-mode absorption is weak and confined to ω ≪ 2Δ, so it cannot explain absorption just below threshold. The sentence carries no citation, and no calculation includes these modes. Refs. [21], [4] and [20], which the paper cites nearby, report weight at or near the gap edge in strongly disordered systems (C-002, C-003, C-001). At weak disorder ref. [21] sees none, which may cover the runs of Figs. 1-2; it is not shown for the fitted potential. **Resolution:** compute the vertex corrections for the fitted parameters, or restrict the statement to the regime where it has been shown.

#### I-2: The statement about uncorrelated disorder rests on one weak-disorder case (B-01, B-06)

Fig. 2(c) shows a hard onset for uncorrelated disorder at V = 0.25 only. Fig. 2 states no amplitude, so that of Fig. 1 is assumed. A golden-rule estimate from the paper's parameters gives a mean free path of about 30 lattice sites (k_F l ≈ 55) on a lattice of about 32 sites, against k_F l ≈ 5.7 reported for sputtered NbN of similar thickness (C-007; an order-of-magnitude comparison). The optical-response method, broadening and lattice size are not stated. What holds is that, in this mean-field response at weak disorder, a broad distribution of local amplitudes alone does not move the onset appreciably. **Resolution:** a sweep of V up to the fitted values, with lattice-size and vertex-correction checks.

#### I-3: The mechanism inside the model is argued, not shown (B-07)

Extended low-amplitude patches and a lower E_G both appear, but no local density of states or wavefunction places the low-energy states in the patches. **Resolution:** overlay the lowest eigenstates on the Δ map.

#### I-4: The model does not reproduce the whole measured tail (E-01, E-02)

The text says the calculation "quantitatively reproduces the measured spectral shape over the entire frequency range considered". In Fig. 4 itself the model falls toward zero near ω/Δ0 = 1.3 while the data stay at 200-300 S/cm. Digitized data/model values are 290/50 S/cm at 1.4 and 230/90 at 1.5 (±30). Below about 1.55 the data also lie above the band of realizations. Agreement is good from about 1.75 to 3.7.

![Fig. 4 of the paper: measured and calculated conductivity](figures/fig4_neverov.png)

*Look left of about 1.7: the circles (data) stay above zero while the red line (model) goes to zero. From Fig. 4 of Neverov et al., arXiv:2612.17134v2; cropped and enlarged, nothing redrawn.*

**Resolution:** show residuals and state the fitted range, or extend the model so that it keeps weight at low frequency.

#### I-5: The fit does not select this mechanism or determine its parameters (E-05, E-06)

Four quantities are fitted to one edge-shaped spectrum, on a frequency scale taken from a homogeneous-gap fit. No curve at a second value of any parameter is shown, although the text says V_c/V_u sets the size of the tail and ξ_V/ξ0 its slope. No competing description is fitted; NbN below-gap absorption has been described with a single Dynes rate (C-006). The fitted correlated potential (V_c = 1t, Gaussian rms 1.25t, Fermi energy 2.5t above the band bottom) is far from the regime illustrated in Figs. 1-2. **Resolution:** a χ² map, alternative fits, and films with different domain sizes.

#### I-6: The link to the microstructure is not demonstrated (D-02, D-04, E-07)

One marked 10 nm length in one image stands for the characteristic size. Twins A and B are the same crystal in two orientations, so twinning by itself gives no reason for a different potential in each. Ref. [32], cited for this point, reports a spatially homogeneous gap in sputtered NbN films thicker than 8 nm, apart from small patches at structural defects (C-007; other films than these). The fitted ξ_V = 2ξ0 has no uncertainty, and ξ0 is a literature value, so the agreement with TEM is one of order of magnitude. **Resolution:** a domain-size histogram and an STS gap map on the measured films.

#### I-7: The general conclusions outrun the evidence (F-01, F-02, F-03)

"The microscopic mechanism", "key microscopic parameter" and a "quantitative probe" rest on the items above and on one film type. Supported instead: spatially correlated disorder is one possible source of subgap weight in a mean-field model, and THz sensitivity to it is worth testing. **Resolution:** as under I-5 and I-6.

## 4. Minor and cosmetic points

- The introduction says strong-disorder BCS theory [20] sets the threshold by the mean pairing amplitude. Ref. [20] does keep a hard threshold in an inhomogeneous state, but at twice the spectral gap E_G (C-001). State 2E_G; no result depends on the wording (A-03).
- The Fig. 1(f) abscissa is labelled r/ξ0 but is evidently r in lattice units, with ξ0 ≈ 3.8a; as labelled, the curves contradict the legend (B-08).
- RRR = 1.05 does not follow from Fig. S1: the plotted resistivities give ρ(300 K)/ρ(low T) ≈ 0.92, inverse 1.09 (C-03).
- No uncertainties on σ1; Fig. 4 data reach about 65 cm^-1 against a stated 5-60 cm^-1; the number of samples and the use of two spectrometers are unclear (C-02, C-01).
- "Three adjustable parameters": the caption fits a fourth, the normalization (E-03). "Vu alone" sets the high-frequency part: not shown (E-04).
- The Dynes-phenomenology remark has no comparison behind it, and a bounded gap distribution gives no states near zero energy (B-09).
- The resonator implication is not calculated; the model has no loss far below the gap (F-04).
- Prior theory of subgap states from pairing inhomogeneity with a finite correlation length is not cited (F-05; C-010, C-011).
- Fig. 3 caption calls the spot patterns "XRR diffraction patterns"; they appear to be Fourier transforms of the image (D-01).
- Refs. [15] and [16] are iron-pnictide examples in a sentence about s-wave superconductors (A-01).

## 6. References

Records of all main references and of supplement refs. [2] and [7] matched an identifier lookup; ref. [16] carries a correction notice (background citation). Ref. [20] supports a surviving hard threshold but contradicts its placement at the mean pairing amplitude. Refs. [4], [21] and [23] support the existence of collective-mode absorption, for which they are cited; the next sentence, on its weakness, is unreferenced. Ref. [32] does not show a 10 nm-scale gap modulation at this thickness. Refs. [24], [5] and [31] support their use; [18] and [19] in part. Refs. [2] and [29] could not be read.

## 7. Methods

The THz design and inversion are sound, but carry no uncertainties (Topic 1). The fit lacks an objective function, uncertainties and sensitivity (Topic 2). The conductivity calculation is not described (Topic 3). Lattice size is not given and the disorder regime is not matched to the film (Topic 4). TEM lacks size statistics (Topic 5). Superfluid quantities are consistent; RRR and one axis label are not (Topic 6). There is no data or code statement (Topic 7).

## 8. What would settle the open questions

No finding is Critical. The smallest set that would resolve most Major findings is items 1-3.

1. Describe the conductivity calculation, state the lattice size, and add vertex corrections and finite-size checks.
2. A χ² map over V_c, V_u, ξ_V, with residuals down to the lowest reliable frequency and competing Dynes and collective-mode fits.
3. A disorder sweep at ξ_V = 0 up to the fitted strength.
4. Plan-view TEM statistics and an STS gap map on the measured films.
5. Films with deliberately different domain sizes at similar resistivity: the tail should follow the size if the mechanism is right. A tail that does not change would count against it.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: correlated disorder is the mechanism | established in part |
| B-06: inhomogeneity alone is insufficient | established in part |
| B-01: uncorrelated disorder keeps the threshold | established in part |
| B-07: extended weak regions host the low-energy states | established in part |
| E-01: model reproduces the measured spectrum | established in part |
| E-07: correlation length agrees with TEM | established in part |
| F-02: correlation length is the key parameter | established in part |
| F-03: THz spectroscopy as a probe | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Subgap absorption is widely observed | 1 | Supported | none | Medium |
| A-02 | Mattis-Bardeen threshold | 1 | Supported | none | High |
| A-03 | What strong-disorder BCS theory predicts | 2 | Contradicted | Minor | High |
| A-04 | Collective modes dismissed | 2 | Contradicted | Major | Medium |
| B-01 | Uncorrelated disorder keeps the threshold | 2 | Partially Supported | Major | Medium |
| B-02 | Disorder is strong yet not localizing | 1 | Supported | none | Medium |
| B-03 | Correlations reorganize but keep local statistics | 2 | Supported | none | High |
| B-04 | Spectral gap falls below mean pairing amplitude | 2 | Supported | none | High |
| B-05 | Correlations give weight below 2Δ | 2 | Supported | none | Medium |
| B-06 | Inhomogeneity alone is insufficient | 2 | Partially Supported | Major | Medium |
| B-07 | Extended weak regions host the low-energy states | 2 | Partially Supported | Major | Medium |
| B-08 | Pairing correlation length in Fig. 1(f) | 1 | Contradicted | Minor | High |
| B-09 | Dynes-like phenomenology | 2 | Unsupported | Minor | High |
| C-01 | Two-sided film increases sensitivity | 1 | Supported | none | Medium |
| C-02 | Conductivity extraction and range | 1 | Partially Supported | Minor | Medium |
| C-03 | Residual resistivity ratio | 1 | Contradicted | Minor | High |
| C-04 | Thermal quasiparticles negligible at 2.5 K | 1 | Supported | none | High |
| C-05 | Measured subgap tail | 2 | Supported | none | Medium |
| C-06 | Zimmermann comparison | 1 | Supported | none | High |
| C-07 | Superfluid response follows two-fluid forms | 1 | Supported | none | High |
| D-01 | Two twin orientations | 1 | Supported | none | Medium |
| D-02 | Characteristic domain size | 1 | Partially Supported | Major | High |
| D-03 | Domains exceed the coherence length | 1 | Supported | none | Medium |
| D-04 | Twins as the correlated disorder | 2 | Unsupported | Major | Medium |
| E-01 | Model reproduces the measured spectrum | 2 | Partially Supported | Major | High |
| E-02 | Quantitative over the entire range | 2 | Contradicted | Major | High |
| E-03 | Three adjustable parameters | 1 | Partially Supported | Minor | High |
| E-04 | High-frequency part set by V_u alone | 2 | Unsupported | Minor | Medium |
| E-05 | Each parameter controls one feature | 2 | Unsupported | Major | High |
| E-06 | Fit is strong evidence for the mechanism | 3 | Unsupported | Major | High |
| E-07 | Correlation length agrees with TEM | 2 | Partially Supported | Major | High |
| F-01 | Correlated disorder is the mechanism | 3 | Partially Supported | Major | High |
| F-02 | Correlation length is the key parameter | 2 | Partially Supported | Major | High |
| F-03 | THz spectroscopy as a probe | 2 | Partially Supported | Major | High |
| F-04 | Implications for resonators | 2 | Unsupported | Minor | Medium |
| F-05 | Extension to electrodynamics | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Seibold et al. 2017, ref. [20] | full_text | confirmed |
| C-002 | Fan et al. 2022, ref. [21] | abstract | confirmed |
| C-003 | Sherman et al. 2015, ref. [4] | abstract | confirmed |
| C-004 | Khvalyuk and Feigel'man 2026, ref. [23] | abstract | confirmed |
| C-005 | Ghosal et al. 2001, ref. [24] | full_text | confirmed |
| C-006 | Bolle et al. 2026, ref. [18] | full_text | confirmed |
| C-007 | Noat et al. 2013, ref. [32] | full_text | confirmed |
| C-008 | Cheng et al. 2016, ref. [5] | abstract | confirmed |
| C-009 | Lin et al. 2013, ref. [31] | full_text | confirmed |
| C-010 | Skvortsov and Feigel'man, arXiv:1305.6300 | full_text | confirmed |
| C-011 | Feigel'man and Skvortsov, arXiv:1112.2874 | abstract | corrected |
| C-012 | Cea et al., arXiv:1401.3637 | abstract | confirmed |
| C-013 | Fominov and Skvortsov 2016, ref. [19] | abstract | confirmed |
| C-014 | Zimmermann et al. 1991, ref. [2] | metadata | unverified |
| C-015 | Villegier et al. 2009, ref. [29] | metadata | unverified |
| C-016 | Neverov et al. 2024, ref. [26] | metadata | unverified |
| C-017 | Semenov et al. 2009, ref. [30] | metadata | unverified |
| C-018 | Mattis and Bardeen 1958, ref. [1] | metadata | unverified |
| C-019 | Dynes et al. 1978, ref. [27] | metadata | unverified |
| C-020 | Lobo et al. 2010, ref. [15] | metadata | unverified |
| C-021 | Stolyarov et al. 2018, ref. [16] | metadata | unverified |
| C-022 | Gorshunov et al. 2008, supplement ref. [2] | metadata | unverified |

## Appendix C: Limits of this review

- Refs. [2] and [29] were not read (no open copy, or the repository host was refused by the network policy). Refs. [1], [15], [16], [26], [27], [30] and supplement [2] were checked as records only; no negative verdict rests on them.
- Sources on arXiv were read as preprints; published versions were not opened. Several were read only as abstracts or excerpts.
- Values from figures were digitized from embedded rasters; raw data and code were not available.
- The mean-free-path and coherence-length figures are this review's order-of-magnitude estimates (golden rule, clean-lattice ξ0), not results of the paper. The lattice size is counted from Fig. 1(a).
- The BdG calculations were not re-run.
