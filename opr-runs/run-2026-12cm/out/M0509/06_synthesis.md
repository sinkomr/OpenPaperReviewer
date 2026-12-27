# Review of "Spectroscopic evidence for unconventional surface magnetism in the Kondo insulator FeSb2"

| | |
|---|---|
| Paper | arXiv:2611.19804, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES on the (010) surface of FeSb2: surface-state contours split anisotropically, the splitting stops being visible on warming and is absent in a Te-doped sample, and from this it argues for surface magnetism, possibly altermagnetic. The splitting and its anisotropy are well shown and agree with other ARPES work. The magnetic interpretation is not established. The most important reason is symmetry: a (010) surface keeps no operation that exchanges the two Fe sublattices, the bulk d-wave form cited by the paper vanishes on the very line where the splitting is largest, and ordinary spin-orbit splitting at a surface with one mirror can produce the observed anisotropy. The temperature and doping tests do not separate the two.

**In plain language.** The experiment sees an energy band on the crystal's surface appear doubled, and the doubling is stronger in one direction than another. The authors suggest the surface has become magnetic. Nothing measured detects magnetism, and a well-known non-magnetic effect can cause the same doubling. The particular kind of magnetism proposed does not fit the surface's symmetry.

## 2. What the paper establishes

- Surface states on (010) FeSb2 show a splitting that is largest along kz and smallest along kx (B-01), with α contours doubled by a similar amount (B-06). This agrees with two other ARPES studies [C-002, C-003].
- The states are surface states (B-02) and the bulk is a non-magnetic insulator (A-01).
- The splitting cannot be seen at 90 K and above (C-01). Measuring on cooling, with a spectrum taken before warming, rules out irreversible surface degradation as the cause (C-05). This is a well-designed step.
- One FeSb1.8Te0.2 sample shows similar contours and a single narrow peak, too narrow to hide the undoped splitting (D-02, D-03).
- The bulk nodal planes are stated correctly (A-03); surface Kondo breakdown is a possibility (A-04); a node on the minimal direction is rightly left open (B-03).

## 3. Main problems

### 3.1 Critical

#### I-1: No measurement separates magnetism from spin-orbit splitting (E-01, E-02, E-03, E-04)

The case against a Rashba-type origin has three parts, and none holds.

- **Symmetry (E-03).** The paper calls the needed anisotropic term unusual for a three-dimensional system. The states are two-dimensional. At (010) only the mirror normal to c survives, and with time reversal the allowed linear terms are A kx σz + kz (B σx + C σy), with independent coefficients. The splitting is 2 sqrt(A² kx² + (B² + C²) kz²): large along kz and small along kx is an ordinary outcome [derivation in group E; C-011].
- **Temperature.** See I-3: loss of resolution is shown, not closure.
- **Doping (E-04).** Replacing 10 % of Sb by Te changes band filling, surface potential and disorder, on which a Rashba splitting depends. None is measured.

So E-01 ("magnetic order rather than Rashba") and the title (E-02) are not established. No spin, dichroism, time-reversal or other magnetic signal is reported. What would resolve it: spin-resolved ARPES (spin odd in k for time-reversal-symmetric spin-orbit splitting, even for a collinear exchange splitting) or a surface magnetic probe.

#### I-2: The altermagnetic argument does not fit the surface or the data (F-01, F-02)

- The cited bulk calculation gives a splitting proportional to sin(kx a) sin(ky b) [C-001]. It is zero at kx = 0, where Fig. 3 finds the maximum ("along kx = 0"), and it does not force a zero at kz = 0.
- The paper's argument uses an operation ST exchanging the Fe sublattices to force a node at kz = 0. In this structure every such operation either reverses the b axis or moves atoms by half a cell along it (Fig. 1a; [C-001]), so a (010) surface has none. An altermagnet is defined by such an operation [C-006].
- The surviving mirror maps each sublattice to itself, which makes a collinear-order splitting even in kz, with nothing forcing it to vanish there.

States extending deep into the crystal could keep an approximate bulk character, but that would give a node on kx = 0, the opposite of what is seen. What would resolve it: a slab calculation of an ordered (010) surface.

### 3.2 Major

#### I-3: The temperature test cannot show that the splitting closes (C-02, C-04)

At 90 K and above the MDCs are one broad peak (FWHM about 0.17 Å^-1, against a low-temperature separation of 0.077). The reviewer's refit of the plotted curves shows that a pair still split by 0.045-0.055 Å^-1 would be matched by one Lorentzian to about 1 % of peak height, so symmetry of the line shape does not discriminate (Topic 2). The paper's own error bar at 90 K reaches 0.060 Å^-1, about the 80 K value; its jump in width at 80-90 K, which the paper calls likely not physical, points the same way. The established statement is that the splitting stops being resolvable. The plotted 110 and 120 K "single Lorentzian" curves also carry small shoulders that a single Lorentzian cannot have. A constrained, resolution-convolved fit with an upper limit on Δk would settle it.

![Fig. 3d of the paper: fitted splitting against temperature](figures/fig3d.png)

*Look at the error bar at 90 K, which reaches almost the 80 K value. From Fig. 3d of Xu et al., arXiv:2611.19804v1; cropped.*

## 4. Minor and cosmetic points

- B-04: the "not a rigid shift" comparison (Fig. 2g, h) does not show different band shapes. On that cut the inner band sits at the Fermi cutoff, and a rigid shift of about 40 meV would look much the same. Laser ARPES reports similar velocities for the two bands [C-003]. Radial cuts would settle it.
- F-04: collinear order without spin-orbit coupling gives E(s,k) = E(s,-k), with or without inversion [C-006], so it cannot give p-wave splitting. Both works cited for the resemblance obtain it from non-collinear order [C-007, C-008]. The corollary should be withdrawn or restated; no other conclusion rests on it.
- D-01: FeSb1.8Te0.2 is x = 0.1 in the cited study's Fe(Sb1-xTex)2 notation, where it reports canted antiferromagnetism; a ferromagnetic phase is reported at x = 0.2 only [C-004, abstract]. Magnetisation of the measured crystal is needed.
- A-02: the cited calculation stabilises the altermagnetic state by doping; for stoichiometric FeSb2 its mean-field ground state is an ordinary antiferromagnet, nearly degenerate with it [C-001].
- A-05: surface conduction does not show Kondo breakdown.
- B-05, B-07: rest on a supplement that is not available ("link to be inserted by publisher").
- B-08: the plotted values give about 4 % of the zone (26 cells), not 4.5 % (22).
- C-03: the downward trend to 80 K is about one error bar, from a single temperature series.
- E-05: only long-period folding is excluded. E-06: conventional antiferromagnetism gives no exchange splitting only where a symmetry that a surface can break survives. E-07: rests partly on B-04 and omits spin-orbit coupling.
- F-03: a residual splitting on kx does not imply a ferromagnetic component.
- G-01, G-02, G-03: outlook that presupposes the unshown order.
- Cosmetic: the Fig. 2 caption puts cut 11 in panel (f) (it is (d)); the thick line in Fig. 2a sits at cut 15, not 16; energy axes in Figs. 2d-f, 3a-b and 4b lack the minus sign below EF.
- The same splitting and anisotropy were reported in earlier work [C-002]; the paper cites it and says it now resolves more detail, but should state explicitly that the anisotropy was reported there.

## 6. References

Support their use: [8], [25], [28], [18], [22], [12]. In part: [16] (doped, bulk), [6] (another system), [33] (odd-parity splitting, but from non-collinear order), [23] (ferromagnetism at x = 0.2 only; abstract). Contradicts: [32], for the collinear case (it states the opposite). Could not access: [31] (abstract does not mention ferromagnetism).

## 7. Methods

Low-temperature spectra are sharp, and the warm-then-cool protocol is sound. There is no methods section: sample growth and composition checks, resolution, polarisation, spot size, pressure and sample numbers are missing. MDC fitting changes model at 90 K. Cuts are drawn on another sample's map, and symmetry of the splitting about kz = 0 is not shown. Data and supplement are not available.

## 8. What would settle the open questions

1. Spin-resolved ARPES across kz at low temperature (smallest set for I-1, with 2).
2. A slab calculation with spin-orbit coupling, non-magnetic and ordered (I-1, I-2).
3. A surface magnetic or time-reversal probe.
4. Constrained fits of raw MDCs with upper limits on Δk above 80 K.
5. Surface dosing to change band bending without bulk substitution.
6. Radial dispersions of both bands; the supplement; a methods section; magnetisation of the Te-doped crystal.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: anisotropic splitting | established |
| C-04: suppressed with temperature | established in part |
| D-03: no splitting in the Te-doped sample | established |
| E-01: magnetic order rather than Rashba | not established |
| E-02: spectroscopic evidence for surface magnetism | not established |
| F-02: consistent with surface altermagnetic order | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | bulk non-magnetic insulator | 1 | Supported | none | High |
| A-02 | predicted bulk altermagnet | 2 | Partially Supported | Minor | High |
| A-03 | bulk nodal planes | 1 | Supported | none | High |
| A-04 | surface Kondo breakdown possible | 1 | Supported | none | Medium |
| A-05 | surface metallicity supports breakdown | 2 | Unsupported | Minor | Medium |
| B-01 | anisotropic splitting | 2 | Supported | none | High |
| B-02 | surface origin | 1 | Supported | none | High |
| B-03 | node may be gapped | 1 | Supported | none | High |
| B-04 | not a rigid shift | 2 | Unsupported | Minor | Medium |
| B-05 | splitting at all ky | 1 | Cannot Evaluate | Minor | High |
| B-06 | α splitting | 1 | Supported | none | Medium |
| B-07 | no γ splitting resolved | 1 | Cannot Evaluate | Minor | High |
| B-08 | 4.5 % of zone | 1 | Partially Supported | Cosmetic | Medium |
| C-01 | not observable above 90 K | 1 | Supported | none | High |
| C-02 | single Lorentzian excludes splitting | 2 | Unsupported | Major | Medium |
| C-03 | Δk falls 50-80 K | 2 | Partially Supported | Minor | Medium |
| C-04 | suppressed with temperature | 2 | Partially Supported | Major | Medium |
| C-05 | changes intrinsic | 1 | Supported | none | High |
| D-01 | Te gives ferromagnetic metal | 1 | Partially Supported | Minor | Medium |
| D-02 | similar Fermi surfaces | 1 | Supported | none | High |
| D-03 | no splitting when doped | 2 | Supported | none | Medium |
| E-01 | magnetic rather than Rashba | 3 | Unsupported | Critical | High |
| E-02 | evidence for surface magnetism | 3 | Unsupported | Critical | High |
| E-03 | Rashba term unusual | 2 | Unsupported | Major | High |
| E-04 | Te excludes Rashba | 2 | Unsupported | Major | Medium |
| E-05 | distortion unlikely | 2 | Partially Supported | Minor | Medium |
| E-06 | antiferromagnetism ruled out | 2 | Partially Supported | Minor | Medium |
| E-07 | ferromagnetism unlikely | 2 | Unsupported | Minor | Medium |
| F-01 | node forced at kz = 0 | 3 | Contradicted | Major | High |
| F-02 | consistent with altermagnetism | 3 | Contradicted | Critical | High |
| F-03 | ferromagnetic component | 2 | Unsupported | Minor | High |
| F-04 | p-wave-like collinear order | 3 | Contradicted | Minor | High |
| G-01 | application platform | 2 | Unsupported | Minor | High |
| G-02 | other Kondo insulators | 2 | Unsupported | Minor | High |
| G-03 | gate tunability | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | I. I. Mazin, doi:10.1073/pnas.2108924118 | full_text | confirmed |
| C-002 | K.-J. Xu et al., doi:10.1073/pnas.2002361117 | full_text | confirmed |
| C-003 | Z. Cao et al., arXiv:2609.24854 | full_text | confirmed |
| C-004 | R. Hu, doi:10.1103/PhysRevB.79.064510 | abstract | confirmed |
| C-005 | P. Sun, doi:10.1002/andp.201100033 | abstract | confirmed |
| C-006 | L. Šmejkal, doi:10.1103/PhysRevX.12.031042 | full_text | confirmed |
| C-007 | S. Hayami, doi:10.1103/PhysRevB.101.220403 | full_text | confirmed |
| C-008 | Y. Yu et al., arXiv:2501.02057 | full_text | confirmed |
| C-009 | A. K. M. A. Shawon et al., arXiv:2605.01088 | full_text | confirmed |
| C-010 | V. Alexandrov, doi:10.1103/PhysRevLett.114.177202 | full_text | confirmed |
| C-011 | Sz. Vajna et al., doi:10.1103/PhysRevB.85.075404 | full_text | confirmed |
| C-012 | K.-J. Xu et al., arXiv:2605.30293 | full_text | confirmed |
| C-014 | R. Hu et al., arXiv:1604.02139 | full_text | confirmed |
| C-016 | A. Damascelli, arXiv:cond-mat/0208504 | full_text | confirmed |

## Appendix C: Limits of this review

- The supplement was not available.
- [C-004] and [C-005] were read as abstracts only; D-01 rests on [C-004] (with [C-014]).
- [C-001], [C-002], [C-003], [C-006], [C-007], [C-008] and most other sources were read as preprints, not the published versions.
- References not listed in Appendix B were checked, at most, as records.
- The refit used curves traced from the figure file, not raw data.
- No person has checked this review.
