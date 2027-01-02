# Review of "Revisiting the Low-Temperature State of the Non-Kramers Triangular Magnet PrMgAl11O19"

| | |
|---|---|
| Paper | arXiv:2612.18110v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports neutron diffraction, susceptibility, heat capacity, muon spin relaxation (µSR) and inelastic neutron scattering (INS) on one powder batch of PrMgAl11O19, and concludes that the data are compatible with Pr3+ ions whose ground doublet is locally split into two singlets, with magnetic fluctuations persisting at low temperature. The observations largely stand: a hexagonal average structure, no long-range order, one broad heat-capacity hump with near-T² behaviour below 2 K, a slow muon relaxation to 0.27 K, and a broad magnetic signal near 1.2 meV. The interpretive steps are weaker than the text suggests. The main reason is that the split-singlet reading is checked only on the heat-capacity peak position; with the paper's own INS numbers and no exchange it misses the peak height and, at the quoted width, the low-temperature law. The quoted 2 meV width depends on how background is treated, and the case against Pr off-centering does not document the model that was rejected.

**In plain language.** The measurements show that this material's tiny magnets do not line up into a regular pattern even very close to absolute zero. The authors suggest a reason, which the data allow but do not yet demonstrate. A few numbers and formulas in the text disagree with the paper's own figures.

## 2. What the paper establishes

- A single-Pr-site hexagonal model describes the 20 K neutron data well, with about half Mg on one 4f site (A-03, A-09); neutron contrast makes the Al/Mg result more informative than X-rays.
- No magnetic Bragg peaks down to 1.8 K, no heat-capacity anomaly to 0.2 K and no muon precession to 0.27 K, so no long-range order (A-10, C-01, D-06).
- One broad C/T maximum near 5 K with no double hump, and Cm ∝ T^α with α near 2 from 0.2 to 2 K (C-01, C-02, C-05).
- A slow muon relaxation persists to 0.27 K, and longitudinal fields of a few hundred gauss decouple the signal (D-03, D-08, D-09).
- A magnetic low-energy INS signal centred at 1.0 to 1.25 meV, shown by temperature dependence and polarization analysis (E-05, E-07). The detailed-balance formula used is correct (E-04).
- The authors' own limits are stated in several places: origin of the width, of the µSR relaxation and of the QSL question (E-10, F-04, F-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The off-centering test is not documented and tests a different position (A-04, A-05, A-06)

No R factors, coordinates, occupancy or detection limit are given for the two-site refinement. The extra site is said to lie 1.59 Å from Al. The published position of Cao et al. (0.6 Å off 2d, occupancy 0.024 per 6h site) lies 2.62 Å from the nearest Al by my calculation from Table I [C-002], so the rejected model appears not to be the proposed one. The powder data show that a second site is not needed; they are not shown to exclude it. **To resolve:** refine at the published coordinates with the occupancy free and report the detectable fraction.

#### I-2: The split-singlet picture is checked only on the peak position (F-05; C-07 Minor)

Δ = 1.2 meV does put the two-level C/T maximum at 4.3 K. The same model puts its height at 0.74 J/mol K², against about 0.32 measured. A Gaussian spread of Δ with the INS centre and quoted 2 meV width still gives 0.50, with Cm(0.2 K) about 16 times the measured value and T^1.3 instead of T^2.06. The last two depend on the width (1.1 meV gives 3 times and T^1.9); the excess peak height does not go away (0.63). The entropy to 15 K is about 3.2 J/mol K, 56 % of R ln 2. These are my calculations without exchange (θ ≈ −7 K is not small), so they do not rule the picture out. The paper says no unique level scheme is established, but its headline "compatible with" has no quantitative test behind it. **To resolve:** fit Cm(T,H) and S(T) with a stated distribution and exchange.

#### I-3: The INS width depends on the background treatment (E-06, E-08)

The estimator (SFx+SFy+SFz)/2 − NSFx keeps half of any polarization-independent background, while 2SFx − SFy − SFz, from the same data, removes it [C-012]. The paper notes that the estimator vanishes on the energy-gain side, but its x-NSF map is far weaker there (about 1 unit) than at 0.8 to 2.3 meV (5 to 10), so the gain side does not bound the background under the peak. Reading Figs. 7e to 7g, I estimate that 3 to 6 of the estimator's 6 to 11 units are retained background, and that the background-free combination has a FWHM of about 1.1 meV (colour-map readings, indicative). Refitting digitised Fig. 7g with a flat background held at 0, 2, 4 or 5 units gives FWHM 2.1, 1.7, 1.2 or 0.9 meV with similar chi-squared. In the authors' favour, the detailed-balance spectrum (Fig. 7d) removes temperature-independent background and gives 2.1(3) meV; the linear-background fit gives 1.4(1). The width is therefore between about 1 and 2 meV. **To resolve:** background-free combination from the raw data, free-background and damped-oscillator fits.

#### I-4: The CEF assignment is not discriminated (E-09)

A Q-integrated peak that weakens on warming fits a split doublet and also correlated spin excitations. Ma et al. report a continuum with non-monotonic Q dependence in single crystals [C-001], and Bu et al. concluded that the corresponding signal in the Zn compound is not a CEF excitation [C-004]; Kumar et al. read it as the singlet splitting [C-003]. The paper's maps contain Q information that is not analysed. **To resolve:** plot I(Q) of the 1.2 meV signal against the Pr3+ form factor.

## 4. Minor and cosmetic points

- **D-07, D-10 (µSR):** the conclusion of no long-range order or observed freezing stands (F-07). The quasi-static width at 0.27 K (30 G, 2.6 µs⁻¹) is about 13 times λ = 0.19 µs⁻¹, and the long-time signal sits near a 1/3 tail damped by λ. So "no recovery of the tail" does not by itself test for static freezing, and the "small" quasi-static part is small in gauss, not as a share of the relaxation. The paper's hedges (sensitivity, possible intrinsic contribution) mean a caveat is enough. A global zero- and longitudinal-field fit would settle it.
- **C-07:** peak-position agreement only; see I-2.
- **B-02:** the text's high-temperature moment, 4.42 µB, does not match Fig. 2; the plotted line gives 3.81 µB (θ agrees).

![Inverse susceptibility with the Curie-Weiss line](figures/fig2_cw_fit.png)

*The green line runs from about 17.7 to 183.5 over 0 to 300 K, a slope of 0.552, hence 3.81 µB. From Fig. 2 of Devi et al., arXiv:2612.18110v1; cropped.*

- **D-04:** the Arrhenius law is written λ ∝ exp(−Ea/kBT); the data require exp(+Ea/kBT). Ea itself agrees (my estimate 56 K).
- **F-02:** the point-charge splitting calculation is in Ref. 16, not Ref. 15. **F-01:** Ref. 12 has no INS; the Zn-compound INS is Ref. 14.
- **B-04:** 2.96 µB and −6.4 K come from an earlier powder study quoted by Ref. 13. **F-10:** Ref. 13 (preprint) tests freezing to 1.8 K, not 50 mK.
- **A-08:** Ref. 16 proposes random two-site disorder, which a diffraction average cannot reject as a "coherent distortion".
- **A-01, B-01, E-03:** XRD pattern, ZFC/FC curves and the energy-gain difference are not shown.
- **A-07, B-05, C-09:** no 1.8 K refinement; CEF model unspecified; two-site heat-capacity analysis not shown.
- **C-10, D-02, D-05, E-01:** field dependence below 3 K unanalysed; µSR model ambiguous; Δ is twice the Zn value at 2 to 10 K; 0.8 to 2.3 meV is the analysis window, not the signal's extent.
- **C-03 (cosmetic):** 30 kOe data start near 1 K, not 0.2 K. Units are missing on several lengths (Å).

## 6. References

Refs. 14, 31, 32, 35 and 24 support their use (24 supports XYZ analysis, though not the combination used). Refs. 12, 13, 15, 16, 17 and 26 support it in part, as noted above. Ref. 30's preprint supports the TbBO3 statement; Yb(BaBO3)3 was not found in its text and the published version was not opened. No record mismatch or notice was found among the references with a DOI.

## 7. Methods

Sound: one batch across all probes; high-resolution neutron refinement with Al/Mg contrast; heat capacity to 0.2 K and µSR to 0.27 K; polarized INS. Gaps: undocumented two-site refinement; level scheme not tested against the full heat capacity; µSR not globally modelled; INS background and Q dependence; unspecified CEF model; no data availability statement.

## 8. What would settle the open questions

1. Cm(T,H) and entropy fitted with one splitting distribution plus exchange (I-2).
2. I(Q) of the 1.2 meV signal and a background-free polarization combination (I-3, I-4).
3. Global ZF/LF µSR fit and AC susceptibility on the same powder (D-07).
4. Two-site refinement at the published coordinates with a detection limit, or PDF analysis (I-1).
5. Correct the moment, the Arrhenius sign and the citations.

There are no Critical findings; items 1 and 2 would resolve the Major findings on the physical interpretation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: Neutron diffraction is consistent with a hexagonal average structure described by a single crystallographic… | established |
| A-06: We therefore find no conclusive evidence for the proposed Pr-site off-centering within the sensitivity… | established in part |
| A-10: reveals no detectable magnetic Bragg reflections down to 1.8 K | established |
| C-01: a broad maximum in C/T is detected near T ≈ 4.5 K, consistent with… | established |
| C-02: while the zero-field magnetic heat capacity follows an approximately quadratic temperature dependence below 2… | established |
| C-05: A fit to Cm = AT α for the zero-field data yields α =… | established |
| D-03: The µSR measurements are consistent with persistent fluctuations down to 0.27 K | established |
| D-06: with no evidence of bulk static electronic order. | established |
| E-07: INS further reveals a broad magnetic feature centered near 1.2 meV | established |
| E-08: with a fitted intrinsic Gaussian FWHM of about 2 meV. | established in part |
| E-09: which we interpret as a low-energy CEF excitation of Pr3+ | established in part |
| F-05: Together, these observations are compatible with a locally split non-Kramers manifold in which singlet… | established in part |
| F-07: find no evidence for long-range magnetic order or spin freezing in PrMgAl11 O19 down… | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD single phase | 1 | Partially Supported | Minor | Medium |
| A-02 | Lattice parameters | 1 | Supported | none | Medium |
| A-03 | Average hexagonal structure with one Pr site describes the data | 1 | Supported | none | High |
| A-04 | Second Pr site does not improve the fit | 2 | Unsupported | Major | High |
| A-05 | Trial model places Pr unrealistically close to Al | 2 | Cannot Evaluate | Major | High |
| A-06 | No conclusive evidence for the proposed off-centering | 2 | Partially Supported | Major | Medium |
| A-07 | No temperature-dependent structural change 20 to 1.8 K | 1 | Partially Supported | Minor | Medium |
| A-08 | Results do not support a coherent distortion | 2 | Partially Supported | Minor | High |
| A-09 | About half Mg at one 4f site | 1 | Supported | none | High |
| A-10 | No magnetic Bragg peaks down to 1.8 K | 1 | Supported | none | High |
| B-01 | No ZFC/FC splitting | 1 | Unsupported | Minor | High |
| B-02 | High-temperature Curie-Weiss moment | 1 | Contradicted | Minor | High |
| B-03 | Low-temperature Curie-Weiss fit | 1 | Supported | none | High |
| B-04 | Agreement with earlier fits | 1 | Partially Supported | Minor | High |
| B-05 | Two-level CEF model describes the susceptibility | 1 | Partially Supported | Minor | High |
| B-06 | Unsaturated magnetization consistent with Ising anisotropy | 1 | Supported | none | High |
| C-01 | Broad C/T maximum near 4.5 K, no ordering anomaly | 1 | Supported | none | High |
| C-02 | No double-feature anomaly | 2 | Supported | none | High |
| C-03 | Fields measured down to 0.2 K | 1 | Contradicted | Cosmetic | High |
| C-04 | Broad peak nearly unchanged to 30 kOe | 1 | Supported | none | High |
| C-05 | Cm follows T^2.057 below 2 K | 2 | Supported | none | Medium |
| C-06 | Exponent agrees with earlier values | 1 | Supported | none | High |
| C-07 | 1.2 meV split singlet matches the heat capacity | 2 | Partially Supported | Minor | Medium |
| C-08 | More low-energy weight is needed | 1 | Supported | none | High |
| C-09 | Two-site fit could not be resolved | 1 | Cannot Evaluate | Minor | High |
| C-10 | No prominent field-dependent splitting | 2 | Partially Supported | Minor | Medium |
| D-01 | High-temperature relaxation is nuclear | 1 | Supported | none | High |
| D-02 | Gaussian-broadened Gaussian model fits all spectra | 1 | Partially Supported | Minor | High |
| D-03 | Persistent fluctuations down to 0.27 K | 2 | Supported | none | Medium |
| D-04 | Arrhenius behaviour above 40 K | 1 | Contradicted | Minor | High |
| D-05 | Local-field width comparable to the Zn compound | 1 | Partially Supported | Minor | High |
| D-06 | No evidence of bulk static electronic order | 1 | Supported | none | High |
| D-07 | No 1/3-tail recovery, so no static freezing | 2 | Unsupported | Minor | Medium |
| D-08 | Longitudinal fields decouple progressively | 1 | Supported | none | High |
| D-09 | Local fields are weak | 1 | Supported | none | High |
| D-10 | Quasi-static contribution is small | 2 | Partially Supported | Minor | Medium |
| D-11 | Plateau parallels other frustrated magnets | 1 | Supported | none | Medium |
| D-12 | Weak fields may come from hyperfine-enhanced Pr nuclei | 2 | Supported | none | Medium |
| D-13 | muSR does not exclude singlet ground states | 1 | Supported | none | High |
| E-01 | Broad signal at 3.5 K, weak at 35 K | 1 | Partially Supported | Minor | High |
| E-02 | Linear-background fit | 1 | Supported | none | High |
| E-03 | Gain-side difference is negative | 1 | Unsupported | Minor | High |
| E-04 | Detailed-balance reconstruction | 2 | Supported | none | Medium |
| E-05 | Polarization shows magnetic origin | 1 | Supported | none | Medium |
| E-06 | Estimator of the total magnetic cross section | 2 | Partially Supported | Major | High |
| E-07 | Broad magnetic feature near 1.2 meV | 2 | Supported | none | High |
| E-08 | Intrinsic width about 2 meV | 2 | Partially Supported | Major | Medium |
| E-09 | Feature is a low-energy CEF excitation | 2 | Partially Supported | Major | Medium |
| E-10 | Origin of the width not determined | 1 | Supported | none | High |
| F-01 | Energy close to earlier INS studies | 1 | Partially Supported | Minor | High |
| F-02 | Point-charge calculations show meV splitting | 2 | Partially Supported | Minor | High |
| F-03 | Random-strain precedent | 1 | Supported | none | High |
| F-04 | Disorder motivates a splitting distribution | 1 | Supported | none | High |
| F-05 | Compatible with split singlets and persistent relaxation | 2 | Partially Supported | Major | Medium |
| F-06 | Pr3BWO9 precedent | 1 | Supported | none | High |
| F-07 | No long-range order or spin freezing | 2 | Supported | none | Medium |
| F-08 | No specific QSL state established | 1 | Supported | none | High |
| F-09 | Double feature not reproduced elsewhere | 1 | Supported | none | Medium |
| F-10 | Ma et al. result as cited | 1 | Partially Supported | Cosmetic | Medium |
| F-11 | Importance of both fluctuations and CEF | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ma, Z. et al., Possible gapless quantum spin liquid behavior in the triangular-lattice Ising antiferromagnet PrMgAl11O19, Phys. Rev. B 109, 165143 (2024) | full_text | confirmed |
| C-002 | Cao, Y. et al., Synthesis, disorder and Ising anisotropy in a new spin liquid candidate PrMgAl11O19, Mater. Futures 3, 035201 (2024) | full_text | confirmed |
| C-003 | Kumar, S. et al., Induced-quantum magnetism on a triangular lattice of non-Kramers ions in PrMgAl11O19, arXiv:2410.07885 (published as Phys. Rev. B 111, 174444 according to the paper) | full_text | confirmed |
| C-004 | Bu, H. et al., Gapless triangular-lattice spin-liquid candidate PrZnAl11O19, Phys. Rev. B 106, 134428 (2022) | full_text | confirmed |
| C-005 | Li, N. et al., Ising-type quantum spin liquid state in PrMgAl11O19, Phys. Rev. B 110, 134401 (2024) | full_text | confirmed |
| C-007 | Kumar, S. et al., Crystal-field-driven magnetoelectric coupling in the non-Kramers hexaaluminate PrMgAl11O19, J. Alloys Compd. 1061, 187535 (2026) | full_text | confirmed |
| C-008 | Khatua, J. et al., Spin-liquid-like spin dynamics in the frustrated antiferromagnet TbBO3, Phys. Rev. B 113, 174406 (2026) | full_text | confirmed |
| C-009 | Cao, Y. et al., Magnetic ground state and persistent spin fluctuations in triangular-lattice antiferromagnet NdZnAl11O19, Phys. Rev. B 112, 144409 (2025) | full_text | confirmed |
| C-010 | Nagl, J. et al., Excitation spectrum and spin Hamiltonian of the frustrated quantum Ising magnet Pr3BWO9, Phys. Rev. Research 6, 023267 (2024) | full_text | confirmed |
| C-011 | Martin, N. et al., Disorder and quantum spin ice, Phys. Rev. X 7, 041028 (2017) | full_text | confirmed |
| C-012 | Schweika, W., XYZ-polarisation analysis of diffuse magnetic neutron scattering from single crystals, J. Phys.: Conf. Ser. 211, 012026 (2010) | full_text | confirmed |
| C-013 | McCusker, L. B. et al., Rietveld refinement guidelines, J. Appl. Cryst. 32, 36 (1999) | metadata | unverified |
| C-014 | Gao, B. et al., Spin excitation continuum from degenerate states in the mixed ferro-antiferromagnetic exchange system CeMgAl11O19, Sci. Adv. 12, eaed7778 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- All sources except Cao et al. [C-002] were read as arXiv preprints; published versions may differ. Ref. 16 has no confirmed journal record.
- McCusker et al. [C-013] was not opened; checklist item P-16 rests on unverified judgement.
- Gagarin et al. (Ref. 27) and the other background references were checked by record only.
- Values from figures were read or digitised from the PDF; raw data are not available.
- The heat-capacity estimates neglect exchange; the µSR check uses a plain Gaussian static field, not the paper's GbG form; the INS refit uses points read by eye from Fig. 7g and a Gaussian resolution; the SF and NSF levels are read from colour maps and are coarse.
- Nuclear scattering lengths, muon-site dipole field scales and the Pr hyperfine field used in estimates are recalled values.
