# Review of "Paramagnon softening upon doping in oxychloride cuprate superconductors"

| | |
|---|---|
| Paper | arXiv:2610.05160v2 |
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

The paper reports Cu L3 RIXS on Na-doped Ca2CuO2Cl2 at x = 0.10 and 0.18, combined with earlier data, and exact-diagonalization calculations. The core experimental observation holds: the maximum of the spin-excitation line moves down strongly along (h,h) and little at the zone boundary (0.5,0), with strong broadening. The nodal softening figure and the wording about theory and about spin flip need narrowing. The most important reason is that the softening of about 150 meV is that of the line maximum ω_max: the undamped oscillator energy implied by the paper's own fits falls by only about 50 meV at (0.25,0.25). The unchanged energy at (0.5,0) holds for ω_max and ω_q, the quantities the paper reports, though the implied undamped energy rises there. Calculation and experiment agree qualitatively, not accurately.

**In plain language.** The authors shone X-rays on a copper-oxide material to see how its magnetic ripples change when charge carriers are added. The ripples become much fuzzier, and in one direction their most likely energy drops a lot. How much it "drops" depends on which energy of a fuzzy peak one reports, and the computer model matches the trend but not the numbers.

## 2. What the paper establishes

- Strong broadening of the paramagnon with doping (C-02, C-04), visible in the raw spectra.
- The energy at (0.5,0), as ω_max or ω_q, does not soften with doping (C-01).
- The ω_max of the fitted line is much lower at doped (0.25,0.25) than undoped (the narrowed form of C-03), in both the grazing-out and high-yield configurations.
- Grazing-out geometry selects predominantly spin-flip (π_in) or non-spin-flip (σ_in) spectra; polarimetry at (0.5,0) supports this (B-02, narrowed).
- The one-band Hubbard model gives, without retuning, much larger softening along (h,h) than at (0.5,0) (narrowed D-01, D-02), and broader doped spectra (D-11).
- Supporting items that stand: the selection rules (A-03), the self-absorption check (A-04), the crystal-field energies (A-05), the admission that theory overestimates softening (D-03), and the Raman softening trend (E-04, sources read as preprints).
- Well done: raw spectra and fits for the dispersion are shown, both ω_max and ω_q are plotted, cluster-by-cluster spectra are given, and the raw data have dataset DOIs.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The size of the nodal softening depends on the energy definition (C-03)

The DHO of Eq. B5 has ω0² = ω_q² + Γ². Using ω_q from Fig. 12 and Γ from Fig. 6e (reading uncertainty on ω0 about ±20 meV):

| q | x | ω_max (meV, Fig. 6) | ω_q | Γ | ω0 |
|---|---|---|---|---|---|
| (0.25,0.25) | 0 | 287 | about 287 | small | about 287 |
| (0.25,0.25) | 0.10 | 185 | 165 | 215 | 271 |
| (0.25,0.25) | 0.18 | 148 | 90 | 215 | 233 |
| (0.5,0) | 0 | 328 | about 328 | about 20 | about 328 |
| (0.5,0) | 0.10 | 325 | 325 | 200 | 382 |
| (0.5,0) | 0.18 | about 350 | 340 | 222 | 406 |

Eq. B6 applied to these ω_q and Γ returns ω_max within about 6 meV of the plot, so the inputs are consistent. The fall at (0.25,0.25), x = 0.18, is 139 meV in ω_max (high yield with an interpolated non-spin-flip term), 111 meV in ω_max at grazing-out, about 200 meV in ω_q and about 50 meV in ω0. The paper states that it uses ω_max (Sec. III C, App. B3), which gives a like-for-like comparison with computed spectra, but the abstract speaks of "the paramagnon energy". Peng et al. [C-003] report rising undamped frequencies in Bi2201. The same choice does not overturn C-01: ω_max and ω_q are both flat at (0.5,0), and a rising ω0 is no softening; that rise should still be stated. Resolution: tabulate ω0, ω_q, Γ and ω_max with uncertainties and say which quantity each number refers to.

#### I-2: "Only spin-flip excitations" is too strong (B-01)

The paper's own polarimetry at (0.25,0) shows a weak parallel-channel signal (Fig. 3c), its cross-fits show non-spin-flip bands under π_in (Figs. 4h, 5, 13, 15), and App. D says the contribution is much larger than the single-ion estimate. Spin flip dominates; it is not alone. Polarimetry at x = 0.18 would settle the size.

#### I-3: Calculation agrees qualitatively, not accurately (D-01, D-02)

Undoped energies are 25–32% high. At 12.5% doping the calculation gives 104 meV at (0.125,0.125), where the x = 0.10 data give about 190 meV, and it rises towards (0.25,0.25) where the data are flat within error (Fig. 6b). Computed softening is about 204 meV at (0.25,0.25) (measured about 100–110), 86 meV at (0.25,0) (35–45) and 46 meV at (0.5,0) (none). Sec. IV A itself calls the agreement qualitative; the abstract and conclusion should too.

#### I-4: The three-site explanation is not tested (D-10)

Only the Hubbard model with and without t′′ is computed. No calculation isolates three-site terms or the hole-delocalization energy, and t′ is not varied. t–t′–t′′–J calculations with and without three-site terms would test it.

## 4. Minor and cosmetic points

- Data labels (A-01 itself is supported): Ref. 16 as read gives x = 0.16 for the data plotted here as x = 0.14.
- C-01: the undamped energy at (0.5,0) implied by the fits rises with doping (I-1); say so.
- E-02: "re-emerging" holds for the π_in admixture along (h,h); the signal is also present in σ_in at x = 0.10, as Sec. IV B says.
- E-03: the statement that the x = 0.18 signal is not magnetic is not shown (q = 0 Raman against finite-q RIXS); the paper itself calls the question open.
- E-05: the B1g vertex (Eq. E6) vanishes on kx = ky and weights momenta near (π,0) [C-004], so the B1g bimagnon cannot mainly be (h,h) magnons. The suggestion should be withdrawn; no conclusion rests on it.
- A-02: no M(T) curves or Tc-to-x relation.
- B-02, B-05, B-06: the cross-fit is validated only where the admixture is small; configurations differ by up to about 30 meV.
- B-03: "no" non-spin-flip in π_in along (h,0) should be "not resolved".
- B-04: the admixture at 10° is 12% by Table I, not 5%.
- C-05, F-01, F-02: "all other cuprates", "universality" and the cited nodal softening need the energy definition; Ref. 15 reports ω0 rising. F-01: a citation is missing ("16? –18").
- C-06: the nodal maximum is flat within error; no shift of the magnetic wave vector is shown.
- C-07 (cosmetic): "softening only along the (h, 0) direction" should read (h,h).
- D-04: Fig. 6 does not show the spin-wave result it is cited for.
- D-05, D-06: finite-size stability is asserted beyond what 16-site clusters show.
- D-07, D-09: t′′ changes the computed nodal softening from about 0.13 to 0.19 eV on one cluster, which does not by itself explain the difference from Ref. 17.
- D-08: the 0.40 eV feature at (0.5,0) does not move without t′′, but the highest maximum becomes the one near 0.14 eV (Fig. 17b).
- E-01: non-spin-flip energies agree within about 50 meV only.
- F-03 (cosmetic): Ref. 4, as titled, concerns gap symmetry; it could not be read.
- Figure labels (methods Topic 4): the Heisenberg curve in Fig. 6b is displaced on the Γ–X side; Fig. 8's legend calls the x = 0.10 reference points "x=0"; Figs. 14–16 repeat panel letter (g). Refs. 23 and 72 are the same article. Sec. III D cites wrong panels of Fig. 7 for (0.25,0) and (0.25,0.25).

## 6. References

Ref. 16 supports the reused data; its x = 0.16 set is labelled 0.14 here. Ref. 17 supports small zone-boundary changes, not the t′′ argument. Ref. 15 supports nodal softening only for the propagation frequency. Ref. 59 (review of Raman) argues against the (h,h) assignment. Refs. 23 and 20 support their use in part. Ref. 13 was read as an abstract. Refs. 27 (read as an arXiv preprint) and 58 support the plotted Raman softening. Refs. 18 and 19 support nodal softening. Ref. 4 could not be read.

## 7. Methods

Sound: three complementary RIXS configurations, documented self-absorption correction, fits shown, model parameters fixed in advance, cluster comparison. Gaps: polarimetry coverage; energy definition; non-spin-flip term included in some datasets and not others; undefined error bars; doping labels of reused data; finite-size stability. The anisotropy survives the fit-model difference because the grazing-out points, treated alike in both directions, show it.

## 8. What would settle the open questions

1. A table of ω0, ω_q, Γ, ω_max with uncertainties at all dopings (most decisive; needs no new beam time).
2. Refits of all datasets with and without the non-spin-flip term.
3. Polarimetry at (0.25,0.25) and (0.5,0) on the x = 0.18 crystal.
4. ED or DQMC peak positions with cluster spread; a test with three-site terms.
5. A momentum decomposition of the computed B1g response; incident-energy detuning for the non-spin-flip signal.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: only spin flip in the paramagnon window | established in part |
| C-01: bandwidth at X unchanged | established (for ω_max and ω_q) |
| C-02: broadening at X | established |
| C-03: nodal softening up to about 150 meV | established in part |
| D-01: theory accurately reproduces the dependence | established in part |
| D-02: nodal softening and none at X reproduced | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Underdoped sample same as in Ref. 16 | 1 | Supported | none | Medium |
| A-02 | Doping and Tc of the x = 0.18 crystal | 1 | Cannot Evaluate | Minor | High |
| A-03 | Selection rules | 1 | Supported | none | High |
| A-04 | Self-absorption correction and lineshape | 1 | Supported | none | High |
| A-05 | Crystal-field parameters | 1 | Supported | none | High |
| B-01 | Only spin-flip excitations in the paramagnon window | 2 | Partially Supported | Major | High |
| B-02 | Grazing-out geometry separates the channels | 2 | Partially Supported | Minor | Medium |
| B-03 | No non-spin-flip in π_in along (h,0) | 2 | Partially Supported | Minor | Medium |
| B-04 | Size of the admixture at 10° grazing | 1 | Contradicted | Minor | High |
| B-05 | Cross-fit agrees with polarimetry | 2 | Partially Supported | Minor | Medium |
| B-06 | High-yield values match other configurations | 2 | Partially Supported | Minor | Medium |
| C-01 | Bandwidth at X unchanged | 2 | Supported | none | Medium |
| C-02 | Broadening at X | 2 | Supported | none | High |
| C-03 | Nodal softening of up to about 150 meV | 2 | Partially Supported | Major | Medium |
| C-04 | Width saturates above x = 0.10 | 2 | Supported | none | Medium |
| C-05 | Little change along (h,0), as in all hole-doped cuprates | 2 | Partially Supported | Minor | Medium |
| C-06 | Nodal maximum shifts from the commensurate wave vector | 2 | Unsupported | Minor | Medium |
| C-07 | Softening only along (h,0) | 1 | Contradicted | Cosmetic | High |
| D-01 | Theory accurately reproduces the dependence on wave vector | 2 | Partially Supported | Major | High |
| D-02 | Theory captures nodal softening and no softening at X | 2 | Partially Supported | Major | High |
| D-03 | Softening overestimated in simulations | 2 | Supported | none | High |
| D-04 | Linear spin-wave overestimate | 2 | Unsupported | Minor | High |
| D-05 | Larger clusters would not change much | 2 | Unsupported | Minor | Medium |
| D-06 | Transferability across clusters | 1 | Partially Supported | Minor | High |
| D-07 | Effect of t′′ at (0.25,0.25) | 2 | Partially Supported | Minor | Medium |
| D-08 | t′′ leaves the X peak position unaffected | 2 | Partially Supported | Minor | Medium |
| D-09 | t′′ explains the difference from earlier work | 2 | Unsupported | Minor | Medium |
| D-10 | Three-site terms are less important here | 2 | Unsupported | Major | Medium |
| D-11 | Enhanced broadening reproduced | 2 | Supported | none | Medium |
| E-01 | Non-spin-flip energy independent of doping | 2 | Partially Supported | Minor | Medium |
| E-02 | Non-spin-flip residual re-emerges at maximum doping | 2 | Partially Supported | Minor | Medium |
| E-03 | Non-spin-flip at x = 0.18 is not magnetic | 2 | Unsupported | Minor | Medium |
| E-04 | B1g bimagnons soften with doping | 2 | Supported | none | Medium |
| E-05 | B1g bimagnon made mainly of (h,h) magnons | 2 | Contradicted | Minor | High |
| F-01 | Universality of the doping dependence | 2 | Partially Supported | Minor | Medium |
| F-02 | Literature: clear nodal softening | 1 | Partially Supported | Minor | Medium |
| F-03 | d-wave pairing via spin fluctuations [4] | 1 | Cannot Evaluate | Cosmetic | Low |
| F-04 | Importance of doping dependence of magnetic excitations | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lebert et al., Paramagnon dispersion and damping in doped NaxCa2-xCuO2Cl2, Phys. Rev. B 108, 024506 (2023) | full_text | corrected |
| C-002 | Jia et al., Persistent spin excitations in doped antiferromagnets revealed by resonant inelastic light scattering, Nature Communications 5, 3314 (2014) | full_text | confirmed |
| C-003 | Peng et al., Dispersion, damping, and intensity of spin excitations in the monolayer (Bi,Pb)2(Sr,La)2CuO6+delta cuprate superconductor family, Phys. Rev. B 98, 144507 (2018) | full_text | confirmed |
| C-004 | Devereaux and Hackl, Inelastic light scattering from correlated electrons, Reviews of Modern Physics 79, 175 (2007) | full_text | confirmed |
| C-005 | Li et al., Evolution of the Magnetic Excitations in Electron-Doped La2-xCexCuO4, Phys. Rev. Lett. 132, 056002 (2024) | full_text | confirmed |
| C-006 | Robarts et al., Anisotropic damping and wave vector dependent susceptibility of the spin fluctuations in La2-xSrxCuO4 studied by resonant inelastic x-ray scattering, Phys. Rev. B 100, 214510 (2019) | full_text | confirmed |
| C-007 | Guarise et al., Anisotropic softening of magnetic excitations along the nodal direction in superconducting cuprates, Nature Communications 5, 5760 (2014) | abstract | confirmed |
| C-008 | Kirtley et al., Angle-resolved phase-sensitive determination of the in-plane gap symmetry in YBa2Cu3O7-delta, Nature Physics 2, 190 (2006) | metadata | unverified |
| C-009 | Minola et al., Collective Nature of Spin Excitations in Superconducting Cuprates Probed by Resonant Inelastic X-Ray Scattering, Phys. Rev. Lett. 114, 217003 (2015) | full_text | corrected |
| C-010 | Kar and Manousakis, Hole spectral functions in lightly doped quantum antiferromagnets, Phys. Rev. B 84, 205107 (2011) | full_text | confirmed |
| C-011 | Fawaz et al., Raman scattering in cuprate oxychlorides high-temperature superconductors single-crystals, arXiv:2609.22400 (2026); cited by the paper as HAL hal-05742802 | full_text | confirmed |
| C-012 | Le Tacon et al., Dispersive spin excitations in highly overdoped cuprates revealed by resonant inelastic x-ray scattering, Phys. Rev. B 88, 020501 (2013) | full_text | confirmed |
| C-013 | Muschler et al., Electron interactions and charge ordering in CuO2 compounds, The European Physical Journal Special Topics 188, 131 (2010) | full_text | confirmed |
| C-014 | Šimkovic et al., Two-dimensional Hubbard model at finite temperature: Weak, strong, and long correlation regimes, Physical Review Research 4, 043201 (2022) | full_text | confirmed |
| C-015 | Meyers et al., Doping dependence of the magnetic excitations in La2-xSrxCuO4, Physical Review B 95, 075139 (2017) | full_text | confirmed |
| C-016 | Ivashko et al., Damped spin excitations in a doped cuprate superconductor with orbital hybridization, Physical Review B 95, 214508 (2017) | full_text | confirmed |

## Appendix C: Limits of this review

- Plot values were read from rendered figures (about ±5 meV plus the error bar); ω0 is computed from read values (about ±20 meV).
- Sources were read mostly as preprints or manuscripts; published versions were not opened. Ref. 16 labels might differ in the journal version.
- Ref. 4 (metadata only) not read; Ref. 13 abstract only. Ref. 27 was read as an arXiv preprint, taken to be the HAL work the paper cites. Refs. 10 and 15–21 aside, many background references were checked for record only, and some not at all.
- Raw data and fit code were not examined.
- The arXiv listing abstract was compared only through a summary.
