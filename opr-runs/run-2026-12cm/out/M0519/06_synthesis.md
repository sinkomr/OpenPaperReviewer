# Review of "Controlled Magnon Chirality and Its Reversal by Anisotropy in Altermagnetic FeF$_2$"

| | |
|---|---|
| Paper | arXiv:2611.18182v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports half-polarized neutron diffraction and inelastic scattering on an FeF2 crystal. It claims that field cooling sets the imbalance between time-reversed magnetic domains, that the chiral magnon splitting of this altermagnet is resolved, and that the chirality reverses near Q = (0.5, 0.5, 1) because of a transverse single-ion anisotropy. All seven headline claims are Supported: the difference signal follows the cooling history (A-02, A-06, B-01), a sign-structured splitting is present (B-02), and the reversal is visible (C-01) and reproduced by an independent spin-wave check (C-03). The weaker points are quantitative. The size of the splitting (0.08 meV) is inferred by line-shape fitting and is about twice the value the earlier study of the same crystal estimated, which is not mentioned (B-03); several error bars are misstated or incomplete (A-03, C-04, C-08). No Critical or Major problem was found.

**In plain language.** A magnet of this kind has two kinds of spin wave that twist in opposite directions, and neutrons with a chosen spin direction can tell them apart. The experiment shows that cooling the crystal in a small field chooses which twist dominates, and that the twist flips in one region of the measurements. The main results hold up; some of the quoted numbers are less certain than stated.

## 2. What the paper establishes

- Cooling in opposite fields gives opposite domain imbalance, seen as an inverted difference signal (A-02, A-05, A-06). The reversal of the field is a well-chosen control.
- A chiral signal with the expected sign pattern is measured along (H,H,1.5), which requires two split chiral branches (B-01, B-02, B-05).
- The chirality reverses near (0.5,0.5,1), where the exchange-only model gives none (C-01, C-02, E-03). A transverse anisotropy of about -0.14 meV reproduces it in the reviewer's independent spin-wave calculation (C-03), and unpolarized data would hardly see it (C-05).
- The fitted dispersion and exchange constants agree with the data and with the earlier study (D-01, D-05); the beam polarization and ordered moment are consistent (D-08, D-09).
- The piezomagnetic origin of the field response is offered as consistent with the data, which it is (A-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- A-01: no zero-field-cooled result supports the stated spontaneous imbalance.
- A-03: the error on f from the quoted error on R is about +/-0.03, not +/-0.06.
- A-04: a domain fraction is undefined at 100 K; only R = 1 is meaningful.
- A-08: residual strain as the source of the net moment is not measured.
- A-09: gzz - gxx = 0.17 is derived from literature inputs and the fitted D, not observed.
- B-03 and B-06: the earlier estimate of 0.035 meV on the same crystal is not quoted or reconciled with 0.08 meV.
- B-04: sensitivity to 0.05 meV is not demonstrated.
- C-04: the error on E omits J7a - J7b; it is about +/-0.06 meV, and the value would be near -0.09 meV with the earlier J7a - J7b.
- C-06: at the exact zone centre the two modes are degenerate, so a zero-field optical signature is not shown.
- C-07: removing the off-diagonal g term changes the reversed width only from 0.135 to 0.125 r.l.u. in the reviewer calculation.
- C-08: with the quoted error on E, gxy = 0.015 +/- 0.018.
- D-02: the effective permeability can trade against anisotropic exchange, which is not discussed.
- D-03 and D-04: no fit statistic for J6; the method behind the Table I errors is not stated.
- D-06: only the sign of E agrees with ZnF2, and the sign was chosen from that work.
- E-04: the source could be read only as an abstract.
- Cosmetic: "principle axis"; "Solid lins"; a reference to Eq. (5) where Eqs. (3) and (4) appear to be meant.

## 5. Concerns raised at intake

None: this was a standard review.

## 6. References

The earlier analysis of the same crystal supports the paper's account of prior work but gives half the splitting [C-001]. The polarized-neutron theory [C-003] and the MnF2 measurement [C-004] support their uses. The piezomagnetism study of FeF2 supports its use at abstract level and carries a correction [C-006]. The magnon-phonon comment supports the statement it is cited for [C-009]. Komuro et al. [C-007], Sadhukhan and Mazin [C-005] and Tinkham [C-010] could not be read in full, so the specific values or predictions attributed to them are unchecked. Of the 63 references with identifiers, 60 matched their records; three showed minor differences ([12], [57], [63]); [44] and [48] carry corrections; nine others, without a DOI or arXiv identifier, were not checked.

## 7. Methods

Sound: the field-reversal control, the separation of sum and difference channels, the polarization calibration, and the open exclusion of phonon-hybridized regions. Gaps: error propagation to f, E and gxy; no covariance or chi-square; correlation of f with the splitting; anisotropic exchange not discussed; anisotropy constants compared across conventions; no data or code statement.

## 8. What would settle the open questions

1. A joint fit of the polarized spectra and unpolarized widths with f, J7a - J7b, E and anisotropic exchange free, with covariance (B-03, C-04, D-02).
2. The (0.5,0.5,1) cuts after cooling in the opposite field (C-01).
3. A field-nulled cooling run at (2,2,1) (A-01).
4. Field cooling under controlled uniaxial stress, or magnetometry of the excess moment (A-08).
5. A synthetic-data test of the 0.05 meV sensitivity (B-04), and deposit of data and code.

No Critical finding needs resolving.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: we demonstrate that we can control magnetic domain imbalance in a single crystal of FeF2 … | established |
| A-06: the manipulation of the domain fraction, changing from f > 0.5 to f < 0.5, directly … | established |
| A-07: The magnetic domain control that we demonstrate in this work is consistent with the … | established |
| B-01: magnon chirality is clearly visible in the half-polarized difference spectra, with red … | established |
| B-02: Our half-polarized inelastic neutron scattering measurements directly resolve the … | established |
| C-01: we observe a clear reversal of chirality near Q = (0.5, 0.5, 1) | established |
| C-03: This reversal of the chirality is well explained by the presence of a transverse … | established |

A-07 is established only as a statement of consistency. B-02 is established for the presence of the splitting, not for its size (B-03). C-03 shows the transverse term is sufficient, not that it is the only explanation.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | we observe spontaneous domain imbalance in FeF2 | 1 | Unsupported | Minor | High |
| A-02 | we demonstrate that we can control magnetic domain imbalance in a … | 2 | Supported | none | High |
| A-03 | Fits to the integrated intensities I+ and I− yield a flipping ratio … | 1 | Partially Supported | Minor | High |
| A-04 | above the magnetic ordering temperature for FeF2 and results in a … | 1 | Partially Supported | Minor | High |
| A-05 | results in best-fit domain fractions of f = 0.65 ± 0.03 and f = 0.38 … | 2 | Supported | none | Medium |
| A-06 | the manipulation of the domain fraction, changing from f > 0.5 to f < … | 2 | Supported | none | High |
| A-07 | The magnetic domain control that we demonstrate in this work is … | 2 | Supported | none | Medium |
| A-08 | Our findings suggest that the small residual strain in an as-grown … | 2 | Partially Supported | Minor | Medium |
| A-09 | We observe that this anisotropy is in fact non-zero in FeF2 (∼ 0.17) … | 2 | Partially Supported | Minor | High |
| B-01 | magnon chirality is clearly visible in the half-polarized difference … | 2 | Supported | none | High |
| B-02 | Our half-polarized inelastic neutron scattering measurements directly … | 2 | Supported | none | Medium |
| B-03 | yields a value of ∆AM = 0.08 ± 0.02 meV for the pure altermagnetic … | 2 | Partially Supported | Minor | Medium |
| B-04 | simultaneous fitting of the sum and difference of the two magnon … | 2 | Partially Supported | Minor | Medium |
| B-05 | This pattern is in agreement with the predicted altermagnetic chiral … | 2 | Supported | none | High |
| B-06 | Along (H, H, 1.5), the measured chiral signal is in good agreement … | 2 | Partially Supported | Minor | Medium |
| C-01 | we observe a clear reversal of chirality near Q = (0.5, 0.5, 1) | 2 | Supported | none | High |
| C-02 | where the altermagnetic exchange splitting vanishes and no chirality … | 1 | Supported | none | High |
| C-03 | This reversal of the chirality is well explained by the presence of a … | 2 | Supported | none | Medium |
| C-04 | allowing us to estimate this parameter to be E = −0.14 ± 0.05 meV | 2 | Partially Supported | Minor | Medium |
| C-05 | this transverse anisotropy E has no visible effect on the unpolarized … | 2 | Supported | none | Medium |
| C-06 | E is expected to induce chirality at the Brillouin zone center, where … | 2 | Unsupported | Minor | Medium |
| C-07 | We find that the effects of the anisotropic g-tensor on the chiral … | 2 | Partially Supported | Minor | Medium |
| C-08 | The corresponding off-diagonal g-tensor components are gxy = gyx = … | 2 | Partially Supported | Minor | High |
| D-01 | The experimental dispersions along (H, H, 1.5) are described … | 1 | Supported | none | High |
| D-02 | This analysis yields µeff = (0.85 ± 0.13) µ0 for FeF2 | 2 | Partially Supported | Minor | Medium |
| D-03 | the measured magnon dispersions along (H, H, 1.5) provide evidence … | 2 | Partially Supported | Minor | Medium |
| D-04 | the observation of two distinct dispersions along (H, H, 1.5) allows … | 2 | Partially Supported | Minor | Medium |
| D-05 | Our best fit values of D = 0.83 meV, J2 = 0.46 meV, J1 = −0.029 meV, … | 1 | Supported | none | High |
| D-06 | The presence of a small negative transverse anisotropy E for FeF2 is … | 2 | Partially Supported | Minor | Medium |
| D-07 | calculations using density functional theory in Ref. [35] yield … | 1 | Supported | none | Medium |
| D-08 | This procedure gives the ordered magnetic moment size µordered = 4.07 … | 1 | Supported | none | Medium |
| D-09 | yields FR = 16.8 ± 1.5 and a corresponding polarization factor of P = … | 1 | Supported | none | High |
| E-01 | magnon chirality has been directly verified by polarized neutron … | 1 | Supported | none | Medium |
| E-02 | Previous inelastic neutron scattering measurements reported … | 1 | Supported | none | High |
| E-03 | the previously published model, which predicts zero chirality on the … | 1 | Supported | none | High |
| E-04 | Komuro et al. [50] predict that a monoclinic strain σyz will lead to … | 1 | Cannot Evaluate | Minor | Low |
| E-05 | In altermagnets, the exchange symmetry of two mutually compensating … | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sears et al., PRL 136, 226701 (2026) | full text (preprint) | confirmed |
| C-002 | Satooka et al., arXiv:cond-mat/0101264 | full text | confirmed |
| C-003 | McClarty et al., PRB 111, L060405 (2025) | full text (preprint) | confirmed |
| C-004 | Faure et al., Science 394, 544 (2026) | full text (preprint) | confirmed |
| C-005 | Sadhukhan and Mazin, PRB 113, 054413 (2026) | abstract | confirmed |
| C-006 | Joshi et al., Sci. Rep. 9 (2019) | abstract | corrected |
| C-007 | Komuro et al., PRB 111, 214445 (2025) | abstract | confirmed |
| C-008 | Sun et al., PRL 135, 186703 (2025) | abstract | confirmed |
| C-009 | Lovesey, arXiv:2606.27975 | full text | confirmed |
| C-010 | Tinkham, Proc. R. Soc. A 236 (1956) | abstract (part I) | unverified |

Statuses are those set in verification (07_verification.md).

## Appendix C: Limits of this review

- Of Tinkham's two papers only the abstract of the first was read (in verification); Sadhukhan and Mazin, Joshi et al., Komuro et al. and Sun et al. were read as abstracts only.
- Sears, McClarty and Faure were read as preprints.
- Values from Fig. 14 were digitized by eye; the refits are indicative.
- The spin-wave check is the reviewer's own two-sublattice code, not the authors' software; the anisotropic-exchange test covered one bond.
- No raw data or code were available.
- Nine references without a DOI or arXiv identifier were not checked; background references were checked for their record only.
