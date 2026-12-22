# Review of "Crystal Field-Phonon Coupling in ErFeO3 Single Crystal Via Inelastic Neutron Scattering"

| | |
|---|---|
| Paper | arXiv:2610.23015, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.356 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports inelastic neutron scattering on one ErFeO3 crystal near Q = (2,0,4) at 300, 650 and 750 K, with DFT phonons, and concludes that there is strong coupling between Er3+ crystal-field (CF) levels and acoustic phonons. The data show a clear transverse acoustic branch, CF peaks near 5 and 12 meV at 300 K, and a shift of the upper peak to about 11 meV and narrower transverse widths at high temperature. The evidence for coupling does not hold. The main reason is that the paper's own fitted results do not show key signatures described: the fitted transverse CF intensities fall on heating, a phonon-like dispersion of the transverse 11 meV peak rests on one small step between two points, and no anticrossing is shown. Temperature effects on the CF levels, including transitions between excited levels, are not considered.

**In plain language.** The paper says that electrons in erbium atoms and vibrations of the crystal are strongly mixing. The measurements do show peaks that change when the crystal is heated. But the specific signs of mixing described in the text mostly do not appear in the paper's own fitted numbers, and simpler causes of the changes were not ruled out. The coupling may exist, but it has not been shown.

## 2. What the paper establishes

- The dispersing transverse mode is an acoustic phonon (B-01), and its intensity grows on heating (B-06).
- At 300 K there are weakly dispersing CF peaks near 5 and 12-13 meV (B-02, C-02); their energies along the longitudinal line are flat.
- At high temperature the longitudinal second CF peak is not resolved at q = 0.1 (C-03), and the 12 meV feature at q = 0.3 is reasonably assigned to CF scattering (C-06).
- Transverse widths of the upper peak at q = 0.4-0.5 roughly halve on heating (B-09).
- The fitting used resolution-convoluted models (A-05). The measurement design, two q directions and three temperatures around a strong zone centre, is suitable for the question.

## 3. Main problems

### 3.1 Critical

#### I-1: Intensity enhancement and weight transfer are not in the fitted data (D-06, D-07, B-10, B-12)

Fig. 2b gives transverse intensities of 2.35-2.5k at 300 K against 1.15-1.55k (650 K) and 0.65-1.55k (750 K) for q = 0.3-0.5. Longitudinal values (Fig. 4b) are mixed. The bump at q = 0.4-0.5 is taller in Fig. 1 because it is narrower: heights computed from the areas of Fig. 2b and widths of Fig. 2c reproduce Fig. 1. No phonon intensity loss is measured. Integrated intensities of both modes, normalised by Bose and Boltzmann factors, would resolve this.

#### I-2: Transverse phonon-like dispersion and branch repulsion are not shown (B-11, B-13)

In the q > 0.3 region the 11 meV peak rises by 0.4-0.45 meV between q = 0.4 and 0.5 while the TA rises by 0.9-0.95 meV (Fig. 2a). This rests on two points, is about twice the error bars and does not continue to q = 0.3. The longitudinal peak does move with q (C-07), but against an unvalidated calculation. No repulsion appears in any figure, although the text moves from a conditional sentence about repulsion to "the observed branch repulsion" (p. 6). Scans through the crossing region with two resolved branches would settle it.

#### I-3: Strong coupling is not established (D-10, D-09, D-05, D-11)

No coupling constant, gap or model is given and no control at another |Q|. The transverse energy shift is largest at q = 0.3 and smaller at 0.5, where the phonon comes closest. A wider statement about orthoferrites rests on this one compound. A coupled CF-phonon model tested against the |Q| dependence would be needed [C-006, C-007].

### 3.2 Major

#### I-4: Depopulation from 300 K is too small to carry the argument (B-05, D-04)

With the published Er3+ levels [C-002], the ground-doublet population is 0.292, 0.209 and 0.199 at 300, 650 and 750 K. Relative to base temperature this is strong suppression, but from 300 K, the comparison the argument uses, it is a fall of only about 30%. A visible CF peak at high temperature is therefore expected, and a phonon near 11 meV (weak branches in Fig. 5a) would add to it.

#### I-5: Shifts may be ordinary temperature effects or excited-state transitions (D-03, C-05)

The level scheme [C-002] puts excited transitions near 5.2, 7.0, 7.6 and 12.2 meV; the same source reports a 7.5 meV peak that appears on heating from base temperature. Fig. 3a already has a shoulder near 7 meV at 300 K. The second CF peak shifts at all transverse q, including q = 0.1. The first CF has no high-temperature transverse data.

#### I-6: The DFT does not validate the assignments (D-01, C-01, C-07, C-09)

DFT and measured TA differ by 2-3 meV at q = 0.1-0.2 (Fig. 2a). The longitudinal DFT energy at q = 0.1 is 6.9 meV against the assigned LA peak at 3.7 meV, which would also be slower than the TA wave (about 2.8 against 3.5 km/s, with assumed lattice constants). Loose resemblance of the 11-12 meV trend to this curve, and persistence of the peak, do not show coupling.

#### I-7: Temperature trend and "both branches" are overstated (D-02, D-08)

650 and 750 K do not differ beyond the error bars in the transverse fits, and Fig. 4c shows no longitudinal narrowing. The energy shift of the second CF peak does appear in both directions.

## 4. Minor and cosmetic points

- A-01: the Er3+ ground term is 4I15/2, not 7I15/2.
- A-02: Fe ordering temperature is given as about 670 K; a recent neutron-scattering paper states 620 K [C-003]. This matters for interpreting 650 K.
- A-03: refs [9] and [10] do not report vibronic states [C-004, C-005]; [8] does for all three compounds [C-006].
- A-04: the second CF level in the cited work is about 13.4 meV, not 12.5 [C-001].
- B-03, B-08: quoted energies (11.8 meV) and onset (q >= 0.3) differ from Fig. 2a.
- B-04: the 300 K narrowing is about 1.5 sigma.
- B-07, C-04, C-08, D-12: attributions or statements not shown.
- Fig. 4c legend colours are swapped relative to Fig. 4a,b; p. 8 gives 11.4 meV where Fig. 4a reads about 11.0.
- Fig. 4a has a point at 3.75 meV whose symbol is not in the legend.

## 6. References

[14] supports the first CF energy but gives a higher second one. [8] supports its use. [9] and [10] do not support the statement they are cited for (read as abstracts). Other references had their records looked up only; their content was not checked, apart from the abstract of [12] used as a benchmark.

## 7. Methods

The INS design is suitable and the TA branch is well traced; resolution-convoluted fitting was used and error bars are plotted. Missing are Ef and resolution, fit details and definition of intensity, any |Q| control, population analysis, DFT settings (supercell, magnetic order, 4f treatment) and a data statement.

## 8. What would settle the open questions

1. (Resolves the Critical findings) Scans at a second, low-|Q| position and at low temperature, to separate CF from phonon intensity.
2. (Resolves the Critical findings) A coupled CF-phonon model with a coupling constant, including excited-state transitions, compared with both branches and intensities.
3. Dense q scans through the nominal crossing with tabulated fit parameters.
4. A DFT calculation validated on the measured acoustic branches.
5. Deposit of raw scans and fit inputs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-11: CF acquires TA-like dispersion | not established |
| D-01: DFT supports coupling | established in part |
| D-02: temperature trend | established in part |
| D-03: renormalisation on both directions | established in part |
| D-04: weakened CF peaks re-emerge | established in part |
| D-05: renormalisation signature of hybridisation | established in part |
| D-06: intensity enhancement signature | contradicted |
| D-07: spectral-weight transfer | contradicted |
| D-08: linewidth narrowing and both branches | established in part |
| D-09: modifications caused by coupling | established in part |
| D-10: compelling evidence for strong coupling | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ground multiplet label | 1 | Contradicted | Cosmetic | High |
| A-02 | Neel temperature | 1 | Contradicted | Minor | Medium |
| A-03 | vibronic states in Ho pyrochlores and others | 1 | Partially Supported | Minor | Medium |
| A-04 | previous CF energies | 1 | Partially Supported | Minor | High |
| A-05 | resolution-convoluted fits | 1 | Supported | none | Medium |
| B-01 | TA phonon assignment | 1 | Supported | none | High |
| B-02 | two CF peaks at 300 K | 1 | Supported | none | High |
| B-03 | softening of second CF at 300 K | 2 | Partially Supported | Minor | High |
| B-04 | narrowing at 300 K | 2 | Unsupported | Minor | Medium |
| B-05 | thermal suppression of CF transitions | 2 | Partially Supported | Major | Medium |
| B-06 | TA intensity rises | 1 | Supported | none | High |
| B-07 | first CF peak vanishes on heating | 2 | Unsupported | Minor | Medium |
| B-08 | peak near 11.8 meV persists | 2 | Partially Supported | Minor | High |
| B-09 | high-T peak sharper | 2 | Supported | none | Medium |
| B-10 | high-T peak more intense | 2 | Partially Supported | Major | High |
| B-11 | CF acquires TA-like dispersion | 2 | Unsupported | Critical | Medium |
| B-12 | intensity borrowing | 2 | Unsupported | Major | Medium |
| B-13 | branch repulsion and strong hybridisation | 2 | Unsupported | Major | High |
| C-01 | LA phonon at 3.7 meV | 2 | Unsupported | Major | Medium |
| C-02 | no LA coupling at 300 K | 1 | Supported | none | Medium |
| C-03 | second CF absent at q = 0.1 | 1 | Supported | none | Medium |
| C-04 | 10 meV peak is the LA phonon | 2 | Unsupported | Minor | Medium |
| C-05 | first CF shifts to 7 meV | 2 | Unsupported | Major | Medium |
| C-06 | 12 meV peak is second CF | 2 | Supported | none | Medium |
| C-07 | second CF follows LA dispersion | 2 | Partially Supported | Major | Medium |
| C-08 | first CF merges with LA | 2 | Unsupported | Minor | Medium |
| C-09 | second CF coupled at zone boundary | 2 | Unsupported | Major | Medium |
| D-01 | DFT supports coupling | 2 | Partially Supported | Major | High |
| D-02 | temperature trend | 2 | Partially Supported | Major | Medium |
| D-03 | renormalisation on both directions | 2 | Partially Supported | Major | High |
| D-04 | weakened CF peaks re-emerge | 2 | Partially Supported | Major | High |
| D-05 | renormalisation signature of hybridisation | 2 | Partially Supported | Major | Medium |
| D-06 | intensity enhancement signature | 2 | Contradicted | Critical | High |
| D-07 | spectral-weight transfer | 2 | Contradicted | Critical | High |
| D-08 | linewidth narrowing and both branches | 2 | Partially Supported | Major | High |
| D-09 | modifications caused by coupling | 2 | Partially Supported | Major | High |
| D-10 | compelling evidence for strong coupling | 2 | Unsupported | Critical | High |
| D-11 | generalisation to orthoferrites | 2 | Unsupported | Major | High |
| D-12 | model system | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Deng, arXiv:2505.04976 ([14]) | full_text | confirmed |
| C-002 | O'Brien et al., arXiv:2109.07667 | full_text | confirmed |
| C-003 | Bhosale et al., ErFeO3 excitation spectrum, arXiv:2604.27857 | full_text | confirmed |
| C-004 | Matsuhira et al. 2000 ([9]) | abstract | confirmed |
| C-005 | Zhou et al. 2012 ([10]) | abstract | confirmed |
| C-006 | Gaudet et al. 2018 ([8]) | full_text | confirmed |
| C-007 | Cermak et al. 2019 ([12]) | abstract | confirmed |

## Appendix C: Limits of this review

- Most of the paper's background references were not opened; their records were looked up only, and no finding rests on their content.
- [9], [10] and [12] were read as abstracts only; the PNAS full text was not reachable.
- Values were read from plots; no numerical data were available.
- The population estimate uses one published level scheme and unchanged matrix elements. No finite-temperature CF spectrum was simulated.
- Lattice constants used in the velocity estimate (about 5.3 and 7.6 angstrom) are assumed and not from a checked source; the ratio of the two velocities depends weakly on them.
