# Review of "Raman optical activity and helicity-dependent phonon splitting in chiral CoSi"

| | |
|---|---|
| Paper | arXiv:2606.06909v2 (listing: Phys. Rev. B 114, 254305, 2026; published version not opened) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

"Citation verification: all" means every outside source this review relies on was opened; several were read as arXiv preprints, and one (Ref. 44) only as an abstract.

## 1. Summary

The paper reports two circular-polarization Raman effects in one L-CoSi crystal: a large intensity asymmetry of a doubly degenerate E phonon that reverses between opposite {111} faces and vanishes on {110}, and sub-wavenumber helicity-dependent shifts of triply degenerate T phonons. Both experimental effects hold up, including in a refit of the plotted spectra, which also shows that the front face and the {110} face carry T-mode shifts consistent with the chiral interpretation, though the paper does not report them. One headline statement needs narrowing: the large ROA is shown for E(1) only, because E(2) is blended with T(3). A caveat is also due on theory: at the 785 nm photon energy used, the calculation gives g of about 0.3 for E(1) against 1.2–1.3 measured. No finding is Critical.

**In plain language.** The crystal scatters left- and right-circularly polarized light differently, and some of its vibrations have slightly different frequencies for the two. Those measurements look solid. One of the two vibrations said to show the large intensity difference cannot actually be separated from a neighbour. The computer model shows an effect of the right kind but, at the laser colour used, much smaller than measured; the paper should say so.

## 2. What the paper establishes

- E(1) has |g_ROA| of 1.2–1.3, an intensity ratio of 3.9–4.8 (B-02), of the same sign in Stokes and anti-Stokes (B-03, D-03), reversing between faces (B-04, B-05), absent on {110} (B-06) and near zero at 633 nm (B-07). The face reversal is an effective control against optical bias.
- T(1), T(2) and T(4) shift between LR and RL with mode-dependent signs (C-01, C-03), while E(1) does not (C-04), a strong internal null. The calculated relative signs agree (C-06), and magnitudes agree within about 40% on the reported values (C-08). Structural chirality as the source is well supported by symmetry (C-07, C-05), for L-CoSi.
- The symmetry arguments checked here are correct: no linear E splitting (D-01), a complex resonant tensor is needed (D-02), and the odd-in-n̂ intensity part vanishes on {110} (D-05). The octupole assignment is consistent with the data as the lowest-rank allowed invariant (D-04, D-07).
- The handedness and measurement procedure (A-01, A-02), mode assignments (A-05), wave vector and broadening arguments (C-09, C-10), existence of a calculated asymmetry (E-01), qualitative resonance consistency (E-03) and the summary claims (F-01, F-02) stand.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The large ROA is demonstrated for one E mode, not "E phonons" (B-01)

The abstract says doubly degenerate E phonons show a large, about fourfold, contrast. The numbers given are all for E(1). E(2) at 309 cm⁻¹ overlaps T(3) at 304 cm⁻¹ and the paper states they are not separated (Sec. III C). In a refit of the composite, g is about −0.29 on the front face and +0.07 on the back, which does not establish a large E(2) asymmetry. The parallel-circular spectra (Fig. S2) suggest E(2) is roughly half or more of the composite, which makes a fourfold contrast unlikely on the back face unless T(3) is asymmetric the opposite way. Established: a fourfold contrast for E(1). To resolve: separate T(3) and E(2), or word the claim for E(1).

## 4. Minor and cosmetic points

- E-02 (the most consequential of these): the calculation does not match the measured size at the experimental photon energy. Fig. 5 and the large asymmetry there are at 1.20 eV (g of E(1) about 1.1). Read from the vertices of Fig. 6, interpolating to 1.58 eV, g is about 0.34 (ratio about 1.4) against |g| = 1.18–1.31 (ratio 3.9–4.8); the 633 nm (1.96 eV) null is outside the computed range. Band-energy errors, the omitted scattering channel (S2), spin-orbit coupling or convergence may contribute; none is tested. It is Minor because the paper claims quantitative agreement only for the T splittings, and the resonant origin rests also on symmetry and the 633 nm data. State the calculated values at 1.58 and 1.96 eV, with all time orderings and convergence tests.
- A-04: S3 says E modes appear only in cross-circular spectra, but Fig. S2 shows an E(1) peak in LL and RR (about 7% of the cross-circular area), and A modes appear in LR and RL (about 18% of parallel). Report the polarization extinction.
- A-03: LL = RR constrains the product of incident and analyser biases, not the ratio that enters LR/RL. The face reversal is the control that does the work.
- C-02: Table III quotes fit errors only. The front-face spectra give T(2) +0.58 and T(4) −0.69 cm⁻¹ against +0.8 and −0.4 on the back; a reproducibility of about 0.2–0.3 cm⁻¹ is more realistic.
- D-06: the bound |L·n̂| ≲ 0.01 ħ cannot be read from Fig. 4b and is not tabulated.
- Opportunity, not an error: report the front-face splittings, and the {110} T(2) shift (+0.55 cm⁻¹ in the refit, 0.8 × the {111} value expected); both strengthen the paper's case (Methods, Topics 2 and 3). The caption of Fig. 3 and Sec. III B should say that the suppression is of the intensity asymmetry.
- Front and back Stokes peak positions differ by about 2.4 cm⁻¹ (Fig. 2a,b); Table II frequencies carry no uncertainty.
- No data-availability statement; spectral resolution and number of repeats not given. Ref. 8 lacks volume and article number.

## 5. Concerns raised at intake

None: standard review.

## 6. References

Refs. 48, 9, 10, 52, 53 and 8 support their use (read as arXiv versions) [C-001, C-002, C-003, C-007, C-005, C-006]. Ref. 25 supports in part: optical data are reported, but n = 2.5 and κ = 2.3 at 785 nm are not printed in the version read [C-004]. Ref. 44: only the abstract was reached, so the Table II comparison column is unchecked [C-008]. All DOI links in the reference list resolve; Ref. 20 has a publisher correction to equations, which no claim leans on [C-010].

## 7. Methods

Sound: face-reversal and {110} geometries, LR/RL pairing, spatial maps, phonon frequencies. Gaps: polarization purity not reported; splitting uncertainties are fit errors; areas of weak or blended peaks depend on line shape; the resonant calculation lacks convergence tests and experimental-energy comparison; no data deposit.

## 8. What would settle the open questions

1. Separation of T(3) and E(2), or restriction of the claim to E(1) (I-1).
2. Calculated g_ROA at 1.58 and 1.96 eV, converged and with all channels (E-02).
3. Δω statistics over many spots on both faces and on {110}.
4. Polarization extinction and an achiral reference.
5. The same measurement on R-CoSi, where the T splittings should reverse.

Item 1 resolves the Major finding.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: E phonons have large, fourfold ROA | established in part |
| B-04: sign reverses front/back | established |
| B-06: suppressed on {110} | established |
| C-01: T modes split with helicity | established |
| C-06: signs reproduced by calculation | established |
| C-07: structural chirality is the source | established |
| C-08: magnitudes within about 40% | established |
| D-04: suppression supports the octupole assignment | established |
| D-07: two symmetry channels | established |
| E-01: calculated E asymmetry in the resonant regime | established |
| F-01: a probe of chiral and axial multipolar symmetry | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | handedness assignment | 1 | Supported | none | Medium |
| A-02 | LR/RL shifts minimized | 1 | Supported | none | High |
| A-03 | LL = RR controls optical bias | 1 | Partially Supported | Minor | High |
| A-04 | E modes only in cross-circular | 1 | Contradicted | Minor | High |
| A-05 | mode assignments | 1 | Supported | none | High |
| B-01 | E phonons large ROA | 2 | Partially Supported | Major | High |
| B-02 | g_ROA values | 2 | Supported | none | High |
| B-03 | same sign Stokes/anti-Stokes | 1 | Supported | none | High |
| B-04 | reversal front/back | 2 | Supported | none | High |
| B-05 | uniform over maps | 1 | Supported | none | High |
| B-06 | suppressed on {110} | 1 | Supported | none | High |
| B-07 | suppressed at 633 nm | 1 | Supported | none | Medium |
| C-01 | T splitting | 2 | Supported | none | High |
| C-02 | fit uncertainties | 2 | Partially Supported | Minor | Medium |
| C-03 | mode-dependent signs | 2 | Supported | none | High |
| C-04 | no E shift | 1 | Supported | none | High |
| C-05 | splitting same on both faces | 1 | Supported | none | Medium |
| C-06 | calculated signs | 2 | Supported | none | Medium |
| C-07 | chirality as source | 2 | Supported | none | Medium |
| C-08 | within 40% | 1 | Supported | none | Medium |
| C-09 | probed q | 1 | Supported | none | Medium |
| C-10 | broadening keeps ratios | 1 | Supported | none | High |
| D-01 | no linear E splitting | 1 | Supported | none | High |
| D-02 | resonant origin of asymmetry | 2 | Supported | none | High |
| D-03 | time-reversal even | 1 | Supported | none | High |
| D-04 | octupole assignment | 2 | Supported | none | Medium |
| D-05 | odd part vanishes on {110} | 1 | Supported | none | High |
| D-06 | E angular momentum bound | 1 | Cannot Evaluate | Minor | High |
| D-07 | two symmetry channels | 2 | Supported | none | High |
| E-01 | calculated asymmetry | 2 | Supported | none | Medium |
| E-02 | calculation supports 785 nm resonance | 2 | Partially Supported | Minor | High |
| E-03 | energy dependence consistent | 1 | Supported | none | Medium |
| F-01 | probe of symmetry | 2 | Supported | none | Medium |
| F-02 | both in one sample | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tsunetsugu and Kusunose 2026 (arXiv:2508.13570v1) | full_text | confirmed |
| C-002 | Watanabe et al. 2025 (arXiv:2506.21824v2) | full_text | confirmed |
| C-003 | Watanabe et al. 2026 (arXiv:2507.09237v3) | full_text | confirmed |
| C-004 | Xu et al. 2020 (arXiv:2005.01581v2) | full_text | confirmed |
| C-005 | Miao et al. 2018 (arXiv:1804.10676v1) | full_text | confirmed |
| C-006 | Suganuma et al. 2026, pyrite (arXiv:2603.21756v2) | full_text | confirmed |
| C-007 | Zhang et al. 2018 (arXiv:1705.07244v1) | full_text | confirmed |
| C-008 | Racu et al. 2007 | abstract | confirmed |
| C-009 | Ishito et al. 2023, Te (arXiv:2212.02720v2) | full_text | confirmed |
| C-010 | Ishito et al., publisher correction to Ref. 20 | full_text | confirmed |

## Appendix C: Limits of this review

- The published Phys. Rev. B version was not opened.
- Refits use vertices from the published vector figures, not raw data; they cannot detect processing applied before plotting. Fit choices and digitization limit them to about 0.1 in g and 0.05–0.2 cm⁻¹ in shifts.
- The DFT and Raman calculations were not rerun.
- The {110} weighting (0.8) is this review's calculation under the assumptions in Methods, Topic 3.
- Fig. 4b values could not be read.
- Sources were read as preprints, except the Ref. 20 correction notice; Ref. 44 as abstract only.
