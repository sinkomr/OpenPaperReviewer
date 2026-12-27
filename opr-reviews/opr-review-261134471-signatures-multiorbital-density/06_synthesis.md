# Review of "Signatures of multiorbital density waves in the electronic Raman response of bilayer nickelates"

| | |
|---|---|
| Paper | arXiv:2611.34471, version v1 (25 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper computes the electronic Raman response of a mean-field, eight-band model of low-pressure La3Ni2O7 with a pre-existing checkerboard charge disproportionation and a spin-modulated double-stripe SDW, and argues that the B2g and B1g peaks sit at two different combinations of the orbital-resolved order parameters, (Mz2+Mx2)/2 and sqrt(Mz2^2+Mx2^2). What holds: within the model, the two channels peak at different energies with B1g higher and stronger, in a ratio (about 0.62) close to experiment (about 0.57), which shows that particle–hole excitations of one SDW state can produce the measured hierarchy without collective magnetic modes (E-04, F-04, F-11). What does not: every textual description of how the spectra change with pressure runs opposite to the paper's own figures, so the claimed reproduction of the "contrasting pressure dependence" of the two channels is contradicted by Fig. 3(b,d,f) (F-05, F-06); the specific formulas for the two scales are not discriminated by the calculations, because the ratio Mx2/Mz2 stays near 0.6 in every case measured; and the estimate Mx2/Mz2 ∼ 0.15 from experiment does not survive the same inversion applied to the model's own spectra (F-08). The single most important reason: the figures and the text disagree on the pressure trends that the conclusions rely on.

**In plain language.** Raman scattering shines polarized light on a crystal and measures the energy the light loses; in La3Ni2O7, two light polarizations show peaks at different energies, and researchers disagree on whether these come from electrons jumping across gaps opened by magnetic order or from flipping pairs of magnetic moments. This paper's calculation shows that the electron-jump picture can give two peaks in the right order and roughly the right ratio. But the paper says its model also reproduces how the two peaks respond differently to pressure, and its own graphs show the two peaks responding the same way. Its estimate of how strongly each of two electron orbitals is magnetized is too uncertain to rely on.

## 2. What the paper establishes

- **A model with clearly stated ingredients and a fully derived formalism.** The mean-field free energy, its derivatives and the numerical extremization are derived in full (App. A, Topic 2); the Raman vertex is computed from the full orbital-resolved tight-binding Hamiltonian rather than single-band form factors, which retains orbital and orthorhombic effects (Sec. III, Topic 3). Dropping Coulomb screening is justified for the B1g and B2g channels [C-006].
- **Spin-modulated stripe on a charge-disproportionated background (B-01, B-03, B-09).** With ΔCO > 0 the SDW develops unequal moments on the two Ni sites; with ΔCO = 0 it does not (Fig. 1(a), Fig. 4). This is consistent with the large–tiny spin stripe reported by NQR [C-007] (B-07).
- **Orbital-selective band reconstruction (C-01, C-02, C-05).** Fig. 2 shows SDW gaps of predominantly single-orbital character along Y–Γ–X–M and mixed-orbital gaps along Γ–M, and the B2g and B1g vertices weight these two regions.
- **Two distinct peaks with the experimental hierarchy (D-06, D-10, F-04, E-04, F-11, G-01).** In every calculation the B2g peak lies below the B1g peak, B1g is about twice as strong, and the peak ratio (about 0.62) is close to the measured 0.57–0.58 [C-001, C-002]. The channel labels match the experimental convention of [26, 27] (A-04, in substance). This is a sufficiency demonstration: the hierarchy does not require collective magnetic excitations, and the peaks are not at either single order parameter.
- **Temperature dependence (D-05)** and the plateaus ωpeak/TSDW ≈ 2.5 (B2g) and ≈ 4 (B1g) (D-07) are as stated. Read from the figures, the model's B1g peak hardens with pressure in step with TSDW, which agrees with the experiment of [28] [C-003], although the paper's text does not describe it that way (see 3.1).
- The F-08 arithmetic is reproducible: 370/650 cm−1 [C-001] inverted with the paper's formulas gives Mx2/Mz2 = 0.15.

## 3. Main problems

### 3.1 Critical

**The computed pressure dependence contradicts the paper's description and its claimed agreement with experiment (F-05, F-06; also D-03, D-04, D-08, F-12).**
- What the paper says: under pressure, the B2g peak loses intensity and softens (D-03), the B1g peak stays put, weakens and broadens (D-04), ωB2g/ωB1g decreases (D-08), and in the Conclusions "the B2g peak softens relative to the SDW transition temperature under pressure, whereas the dominant B1g feature remains comparatively robust", reproducing "the contrasting pressure dependence of the two symmetry channels" (F-05, F-06).
- What the figures show: in Fig. 3(b) the B2g peak grows from about 0.084 to 0.104 eV^-1 and moves up from about 0.09 to 0.105 tz⊥; in Fig. 3(f) the B1g peak grows from about 0.185 to 0.27 eV^-1, moves up from about 0.13 to 0.17 tz⊥ and sharpens; in Fig. 3(d) ωB2g/TSDW (about 2.35 → 2.45), ωB1g/TSDW (about 3.8 → 4.0) and their ratio (about 0.62) are nearly flat. Fig. 3(h) and Fig. 1(a) (TSDW rising with pressure) confirm the legend order. Fig. 7(a) shows the same for A1g (D-09). The two channels evolve together, not in contrast.
- Against experiment: [28] [C-003] finds the B1g peak persisting and hardening with TSDW (constant 2Δ/kBTSDW ≈ 7.5) while the B2g peak is not resolved under pressure. The model's B1g behaviour matches; its B2g, which strengthens, does not.
- What would resolve it: tabulated peak energies, heights and widths for each curve of Fig. 3(b,f) and Fig. 7(a), and either corrected text or corrected figures; then a direct comparison of computed and measured pressure slopes.

### 3.2 Major

**The two energy-scale formulas are not discriminated by the calculations (E-01, E-02, C-03, E-03).** The scale lines drawn in Fig. 3 have a constant ratio of 0.686–0.689 in every panel measured, which means Mx2/Mz2 ≈ 0.6 throughout; any combination proportional to Mz2 would "track" the peaks as well. Across ΔCO the B2g scale moves 22% while the B2g peak stays fixed (Fig. 3(a)). The sqrt(Mz2^2+Mx2^2) gap is asserted on Fig. 2(b) without values or derivation (C-03), and the relation of a peak at M-type energies to a band splitting of order 2M is not discussed. Would settle it: calculations that vary Mx2/Mz2 widely, with Mz2, Mx2 tabulated and peak positions plotted against each candidate scale.

**The orbital-ratio estimate Mx2/Mz2 ∼ 0.15 does not hold up (F-08, G-02, G-03).** The peak ratio is confined to 0.5–0.707 and is symmetric under Mx2/Mz2 → Mz2/Mx2, so the hierarchy must be imported and small changes in the ratio change the estimate greatly (0.10–0.27 from the experimental numbers alone). Applied to the paper's own spectra (peak ratio ≈ 0.62), the inversion gives ≈ 0.3 where the model's scales correspond to ≈ 0.6. Would settle it: apply the inversion to computed spectra across parameters and report recovered against true values.

**The response omits vertex corrections, contrary to App. D's description (A-06).** Eq. (D23) is a bare bubble with mean-field propagators; the statement that it contains "dressed bubble and ladder diagrams" is contradicted by the paper's own derivation, which drops the field fluctuations that generate them. RPA corrections from U and JH in the ordered state (amplitude and excitonic effects) are absent. Would settle it: RPA-corrected spectra in one case, or the description corrected.

**The comparison with experiment is partial (F-03, F-10, D-01).** Agreement on peak order, ratio and intensity is real; but absolute energies relative to TSDW are about 1.5 times lower than measured (model 2.4 and 3.9 at T/TSDW = 0.76; experiment ≈ 3.5 and 6.2 [C-001]), the broad B1g line shape is not clearly reproduced, the pressure trend is not reproduced, and the two-magnon alternative, which [27] [C-002] shows reproduces the same features, is not computed on the same footing. The effect of the charge order on intensity is described as a substantial enhancement, while Fig. 3(a,e) shows a modest B2g tail increase and no B1g enhancement (D-01).

## 4. Minor and cosmetic points

- Fig. 1(b): the charge disproportionation decreases by about 2% on cooling into the SDW state; the text says it is "further enhanced" (B-04), and the feedback claim built on it is unsupported (B-05).
- Fig. 1(a) is plotted against absolute T, so the trend "at a given reduced temperature" is not shown (B-02).
- Fig. 3(e): the high-energy B1g peak dominates already at ΔCO = 0; it does not "develop" with ΔCO (D-02).
- "The approximate magnitude of the B1g ratio is consistent with recent experimental observations [29]": [29] is a phonon/structural study with no such ratio [C-004]; related experiments give 6.2 [C-001] and 7.5 [C-003] versus the model's 4 (F-07).
- The main text and Appendix C/Fig. 5 describe the experiments' polarization convention differently; the computed channels do match [26, 27] (A-04).
- Single-QY selection is asserted for the parameters used; [38] shows it for JH = U/10 without imposed charge order (A-03). Robustness to U and JH is asserted, not shown (A-07).
- µSR [39] reports a probable CDW forming below TSDW, which the argument that charge order precedes the SDW does not address (B-08).
- Line-shape attribution to dispersive versus flat bands has no band-resolved decomposition (E-05); the B1g shoulder is about 1.6 times the B2g peak, not "comparable" (E-06).
- The "contrast with the superconducting state" in the abstract is asserted without argument (G-04); the link of d3z2−r2 predominance to local-moment probes rests on F-08 (F-09).
- ARPES consistency is qualitative; [41] reports incommensurate folding, the model a commensurate one (C-04).
- The end of Sec. III says "the similar pressure evolution of the peaks", the abstract and conclusions say "contrasting".
- Cosmetic: "[Fig. 1(h)]" should be Fig. 3(h); "Ref. [our paper]" placeholder in App. D; Ref. [50] author list truncated ("D. J. ino"); "0+/tz⊥ ≈ .006 meV" is dimensionally inconsistent; "spin-spinless" (abstract) vs "spin-large spin-low" (body); Ref. [47] is cited under a title different from its arXiv record; Figs. 3(c,g) and 7 use ΔCO/U = 0.04 while the other panels use 0.06.
- Not stated: tz⊥ in eV, filling, k-mesh, Δxz per pressure, Mz2 and Mx2 values; code said to be "openly available" with no link.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [26] He et al. [C-001], full text: supports the peak energies, line shapes and hierarchy cited, and the Mx2/Mz2 arithmetic; settles the channel convention (x, y along Ni–O–Ni bonds).
- [27] Gim et al. [C-002], full text: supports the hierarchy; offers a two-magnon explanation that reproduces the same features; supports F-09 only in part.
- [28] Zhou et al. [C-003], full text: supports in part (B2g peak "not resolved" under pressure rather than a measured suppression); its B1g hardening with constant 2Δ/kBTSDW agrees with the paper's figures, not with its text.
- [29] Zhang et al. [C-004], full text: does not support the B1g-ratio comparison it is cited for (phonon study); appropriate for the structural background.
- [38] Braz et al. [C-005], full text of the arXiv version: supports in part (pressure mapping and QY selection for a different JH and without imposed charge order).
- Also opened: Devereaux & Hackl [C-006] (full text, arXiv version) for the Raman formalism; Plokhikh et al. [43] [C-009] (full text) for the 2% lattice-parameter claim (1.3% found); abstracts only of [35] [C-007], [39] [C-008] and [41] [C-010].
- Record checks of all 56 identified references: all exist as cited; benign year/spelling differences for [14], [19], [21], [42]; [47] cited under a different title from its record. No notices.

## 7. Methods

- Model and parameters (Topic 1): clearly constructed; gap in parameter disclosure and in robustness (one U, JH; Mx2/Mz2 never varied).
- Mean-field solution (Topic 2): sound formulation; competing-order check not shown.
- Raman formalism (Topic 3): orbital-resolved vertex is a strength; bare bubble without vertex corrections, mislabelled as including ladders; interband vertex terms and the M versus 2M scale not discussed.
- Reading results off spectra (Topic 4): figures mutually consistent, text opposite on pressure trends in five places; formula tracking non-discriminating.
- Comparison with experiment (Topic 5): genuine agreement on hierarchy and ratio; gaps on absolute scale, temperature, pressure, the alternative mechanism and one wrong citation.
- Availability (Topic 6): no code link, missing numerical inputs.

## 8. What would settle the open questions

1. **(Resolves the Critical findings.)** Tabulate the peak energies, heights and widths behind Fig. 3(b,d,f) and Fig. 7(a), and reconcile the text with them; then compare the computed pressure slopes of each channel with [28].
2. Spectra for calculations that vary Mx2/Mz2 widely (via U, JH or Δxz), with Mz2, Mx2 tabulated, showing which combination each peak follows.
3. Apply the Mx2/Mz2 inversion to the computed spectra and report recovered versus true values; give an uncertainty for the experimental estimate.
4. RPA-corrected Raman spectra for one parameter set.
5. Spectra at T/TSDW ≈ 0.3 and a table of computed versus measured ω/TSDW, line widths and intensity ratios.
6. The two-magnon response computed for the same model, compared with the particle–hole response on the same observables.
7. Free energies of QY, QX and double-Q states at the parameters used; code and inputs released.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: spin-large spin-low stripe on charge-disproportionated state | established |
| D-01: charge order enhances Raman intensity in both channels | established in part |
| E-01: B2g peak at (Mz2+Mx2)/2 from weakly hybridized bands | established in part |
| E-02: B1g peak at sqrt(Mz2^2+Mx2^2) from strongly hybridized states | established in part |
| E-04: peaks not identifiable with a single SDW gap | established |
| F-03: unified interpretation of several Raman signatures | established in part |
| F-04: stronger, higher-energy B1g response reproduced | established |
| F-05: contrasting pressure dependence of the two channels reproduced | contradicted |
| F-06: B2g softens relative to TSDW under pressure, B1g robust | contradicted |
| F-08: Mx2/Mz2 ∼ 0.15 from the data of Ref. [26] | established in part (only as a conditional estimate; the condition fails on the model's own spectra) |
| F-10: features can arise from particle–hole excitations | established in part |
| G-01: multiorbital structure generates distinct orbital-selective signatures | established |
| G-02: a means of disentangling orbital contributions | established in part |
| G-03: Raman as a sensitive probe of multiorbital density-wave order | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Amam hoppings plus staggered potential for Am2m | 1 | Supported | none | High |
| A-02 | Crystal-field splitting used as the pressure parameter | 2 | Supported | none | Medium |
| A-03 | Single-QY order | 2 | Partially Supported | Minor | Medium |
| A-04 | B1g/B2g labels follow the experimental convention | 2 | Partially Supported | Minor | Medium |
| A-05 | Orthorhombic lattice parameters differ by about 2% | 1 | Supported | none | High |
| A-06 | Response contains dressed bubble and ladder diagrams | 2 | Contradicted | Major | High |
| A-07 | U and JH tuning unimportant | 2 | Unsupported | Minor | Medium |
| B-01 | Spin-large spin-low double stripe on top of charge order | 2 | Supported | none | Medium |
| B-02 | Pressure reduces spin modulation at a given reduced temperature | 1 | Unsupported | Minor | Medium |
| B-03 | Charge disproportionation finite above TSDW | 1 | Supported | none | High |
| B-04 | Charge disproportionation further enhanced in the SDW state | 2 | Contradicted | Minor | High |
| B-05 | Self-consistent spin–charge feedback | 2 | Unsupported | Minor | Medium |
| B-06 | Charge-rich sites carry larger moments | 1 | Supported | none | Medium |
| B-07 | Consistency with µSR and NQR | 2 | Supported | none | Medium |
| B-08 | Charge disproportionation precedes the SDW | 2 | Partially Supported | Minor | Medium |
| B-09 | No spin imbalance without charge order | 1 | Supported | none | High |
| C-01 | α–α gap set by Mx2 | 1 | Supported | none | Medium |
| C-02 | γ–tβ gap set by Mz2 | 1 | Supported | none | Medium |
| C-03 | Strongly hybridized gap of size sqrt(Mz2^2 + Mx2^2) | 2 | Partially Supported | Major | Medium |
| C-04 | Consistency with ARPES | 2 | Partially Supported | Minor | Medium |
| C-05 | Vertices weight different Brillouin-zone regions | 1 | Supported | none | High |
| D-01 | Charge order enhances intensity in both channels | 2 | Partially Supported | Major | Medium |
| D-02 | Broad high-energy B1g feature develops and dominates | 2 | Contradicted | Minor | High |
| D-03 | Pressure suppresses and softens the B2g peak | 2 | Contradicted | Major | High |
| D-04 | B1g peak stable in frequency, weaker and broader under pressure | 2 | Contradicted | Major | High |
| D-05 | Temperature dependence | 1 | Supported | none | High |
| D-06 | B2g peak below the B1g peak throughout | 2 | Supported | none | High |
| D-07 | ωpeak/TSDW plateaus near 4 (B1g) and 2.5 (B2g) | 2 | Supported | none | High |
| D-08 | Reduction of ωB2g/ωB1g with pressure | 2 | Contradicted | Major | High |
| D-09 | Pressure suppresses the A1g response | 1 | Contradicted | Minor | High |
| D-10 | B1g response substantially stronger | 2 | Supported | none | High |
| E-01 | B2g peak at (Mz2+Mx2)/2, from weakly hybridized bands | 2 | Partially Supported | Major | Medium |
| E-02 | B1g dominant peak at sqrt(Mz2^2 + Mx2^2) | 2 | Partially Supported | Major | Medium |
| E-03 | Independently determined scales track the peaks | 2 | Partially Supported | Minor | Medium |
| E-04 | Peaks not identifiable with a single SDW gap | 2 | Supported | none | Medium |
| E-05 | Line shapes from dispersive vs flat bands | 2 | Unsupported | Minor | Medium |
| E-06 | Channel difference not an overall coupling enhancement | 2 | Partially Supported | Minor | Medium |
| F-01 | Experimental hierarchy of B1g and B2g | 1 | Supported | none | High |
| F-02 | Experimental pressure suppression of B2g, robust B1g | 1 | Partially Supported | Minor | High |
| F-03 | Unified interpretation of several Raman signatures | 2 | Partially Supported | Major | Medium |
| F-04 | Stronger B1g response and higher B1g energy reproduced | 2 | Supported | none | Medium |
| F-05 | Contrasting pressure dependence reproduced | 2 | Contradicted | Critical | High |
| F-06 | B2g softens relative to TSDW, B1g robust | 2 | Contradicted | Critical | High |
| F-07 | Magnitude of the B1g ratio consistent with experiment | 2 | Unsupported | Minor | Medium |
| F-08 | Mx2/Mz2 ∼ 0.15 from the data of Ref. [26] | 2 | Partially Supported | Major | Medium |
| F-09 | Predominance of d3z2−r2 compatible with local-moment probes | 2 | Unsupported | Minor | Low |
| F-10 | Principal features can arise from particle–hole excitations | 2 | Partially Supported | Major | Medium |
| F-11 | Separation of scales does not require collective modes | 2 | Supported | none | Medium |
| F-12 | Contrasting pressure dependence does not require collective modes | 2 | Contradicted | Major | High |
| G-01 | Multiorbital structure generates distinct orbital-selective signatures | 2 | Supported | none | Medium |
| G-02 | A means of disentangling orbital contributions | 2 | Partially Supported | Major | Medium |
| G-03 | Symmetry-resolved Raman as a sensitive probe of multiorbital density-wave order | 2 | Partially Supported | Major | Medium |
| G-04 | Contrast with the superconducting state | 2 | Unsupported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. He et al., Anisotropic electronic correlations in the spin density wave state of La3Ni2O7, Nat. Commun. 17, 6272 (2026), doi:10.1038/s41467-026-72810-0 | full_text | confirmed |
| C-002 | D.-H. Gim et al., Spectroscopic evidence of competing diagonal spin interactions and spin disproportionation in the bilayer nickelate La3Ni2O7, arXiv:2602.05365 (2026) | full_text | confirmed |
| C-003 | X. Zhou et al., Unconventional pressure evolution of spin-density-wave state in La3Ni2O7, arXiv:2608.17505 (2026) | full_text | confirmed |
| C-004 | H. Zhang et al., Identifying the structure of La3Ni2O7 in the pressurized superconducting state, arXiv:2511.15265 (2025) | full_text | confirmed |
| C-005 | L. B. Braz et al., Density waves in low-pressure bilayer nickelates, Phys. Rev. B 114, 225124 (2026), doi:10.1103/2rms-xtlm (read as arXiv:2606.29527v2) | full_text | confirmed |
| C-006 | T. P. Devereaux and R. Hackl, Inelastic light scattering from correlated electrons, Rev. Mod. Phys. 79, 175 (2007), doi:10.1103/RevModPhys.79.175 (read as arXiv:cond-mat/0607554) | full_text | confirmed |
| C-007 | M. Yashima et al., Large-tiny spin-stripe SDW order in La3Ni2O7 via 139La-NQR spectroscopy, arXiv:2610.20446 (2026) | abstract | confirmed |
| C-008 | R. Khasanov et al., Pressure-enhanced splitting of density wave transitions in La3Ni2O7−δ, Nat. Phys. 21, 430 (2025), doi:10.1038/s41567-024-02754-z | abstract | confirmed |
| C-009 | I. Plokhikh et al., Unraveling spin density wave order in layered nickelates La3Ni2O7 and La2PrNi2O7 via neutron diffraction, arXiv:2503.05287 (2025) | full_text | confirmed |
| C-010 | C. C. Au-Yeung et al., Oxygen-centred planar orbitals in the electronic structure and spin-density-wave reconstruction of multilayer nickelates, Nat. Phys. (2026), doi:10.1038/s41567-026-03286-4 | abstract | confirmed |

## Appendix C: Limits of this review

- The review was run in a single agent: the tool in this session offered no way to start sub-agents, so the Phase 7 verification was not done by a fresh agent (see 07_verification.md).
- Values read from figures (peak positions and heights, line positions) come from rendered PDF pages at 100–500 dpi; scale-line positions were located by a pixel scan, peak positions by eye. They are approximate (a few per cent) but the directions of the trends are unambiguous.
- Only abstracts were read for [35], [39] and [41]; [40], [42], [45]–[48] and [31]–[34], [36] were not opened beyond their records. He et al.'s Supplementary Materials were not opened. The APS version of [38] was not reachable (403); its arXiv version was read.
- The paper's code is not available, so no calculation was reproduced; no claim was checked by recomputing spectra.
- The review was requested as part of a batch of experimental papers; this paper is a theory paper, and the checklist was adapted accordingly (Phase 1).
