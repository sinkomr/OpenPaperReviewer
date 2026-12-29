# Review of "A fermionic 171Yb clock-magic microscope enabled by matter-wave refocusing"

| | |
|---|---|
| Paper | arXiv:2612.24789v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports site-resolved imaging of fermionic 171Yb in a 759 nm clock-magic lattice, with a single atomic layer prepared by laser cooling and matter-wave refocusing instead of evaporation. The headline results hold: one dominant plane forms at a quarter period of the light sheet, single sites are resolved, the occupations are reproducible between exposures to 99.82(2) %, and pinning is 98.40(3) % per 1 s over a region of about 7000 sites. The main weakness is in the account of the preparation: the statement that refocusing keeps the atoms of the other layers comes with no atom number, and the paper's own profiles are compatible with substantial loss. The quoted 95+5−6 % central-layer fraction also depends on discarding weak layers, so its error bar is too narrow.

**In plain language.** The authors built a microscope that sees individual ytterbium atoms held in a grid of laser light, and found a neat way to squash several layers of atoms into one. The microscope results are well supported. How pure the single layer is, and how many atoms survive the squashing, are less certain than the text suggests.

## 2. What the paper establishes

- **Imaging (A-01, D-01, D-02).** Single sites of a 380 nm lattice are resolved, with lattice vectors, point spread function and effective aperture calibrated from the atoms.
- **Preparation without evaporation (A-02, B-01, B-05, B-06, B-08).** A light sheet held for a quarter period turns several occupied planes into one dominant plane; the optimum sits at the expected 188 µs.
- **Cold sample (C-01, C-02, A-04).** No red sideband is resolved on any axis; the ground-state fraction is near 1, with a wide lower error.
- **Reconstruction and pinning (D-05, E-01, D-06, D-07).** The fidelity estimate separates hopping and loss by exposure separation and is checked with triplets; the radial pinning profile is flat over the quoted region.
- **Light shift (E-04, E-07, E-09).** Rings that grow with optical-pumping frequency show directly that the light shift limits where cooling works in a non-magic setting.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The atoms kept by the refocusing are not measured (B-03)

**What the paper says.** Refocusing "retains the atoms initially captured in the undesired layers" (Sec. I), listed against slicing, which discards most of the loaded atoms.

**What the evidence shows.** No atom number is given. The profile points and fit curves of Fig. 2(a,c) are vector objects, which this review read from the PDF (calculation; the raw shots were not available). In the paper's own drawn fit, the central-layer signal grows 1.4 times and the total layer signal after refocusing is 0.50 of that before. Refits of the points give a growth of 1.7 to 1.85 and a total of 0.60 to 0.92 with a fitted offset (about 1.0 and 0.42 with zero offset). Moving every atom from a 32 % central start to a 90 % end would need a growth of about 2.8. The group's earlier work reports about 30 % loss for ground-state clock sideband cooling in 2D [C-001], and at least one such cooling round lies between the two images.

**Limits of this check.** Absorption signal need not be proportional to atom number for clouds of very different density, the offset level is ambiguous, and the paper's fit may use a wider column than the figure shows. The numbers therefore show that full retention is not established; they do not measure the loss, or say whether cooling or refocusing causes it.

**What survives.** One dominant plane does form (B-05), with most atoms in it. The advantage over slicing may well be real, but its size is unknown.

**What would resolve it.** Calibrated atom number before the first round and after each round, for the whole cloud and the central layer.

## 4. Minor and cosmetic points

- **B-04:** the 95+5−6 % follows from dropping layers below 3 standard errors (stated in the SI). The paper's drawn fit in Fig. 2(c) gives 90 %, and refits keeping all five layers give 0.75 to 0.99. The fraction is better read as roughly 0.8 to 1, which is consistent with the calculated 92 %.
- **B-02:** the calculated 92 % is for atoms on the sheet axis with perfect centring (SI); the main text does not say so.
- **E-02:** the quoted 0.77 % hopping includes reading errors. From the paper's own numbers (loss + 2×hop = 2.37 % against a fitted change rate of 2.01 %), the physical hop rate is near 0.6 %.
- **E-06:** pinning is not maximal "everywhere": Fig. S4(c) falls to 0.74 by 62 sites.
- **E-08:** the near-magic and non-magic runs differ in polarization, cooling after preparation, MOT load, trap frequencies and network, not only in the magic condition.
- **E-05 (Unsupported):** the scan of field angle that selects 15° is not shown.
- **F-02:** Ref. [45] cooled the vertical axis by Doppler cooling with a trap frequency far below the linewidth, so it did not require resolved trap frequencies on all axes [C-004].
- **E-03 (cosmetic):** the 89.7 % is defined differently in the main text and the SI.
- The introduction's statement about the 171Yb scattering length (A-03) is correct [C-010] but has no reference.
- C-01: the spectrum along x has structure the fit does not follow, and thermometry used a 500 ms MOT load against 60 to 150 ms for imaging.
- D-05: 99.82 % measures reproducibility between exposures at few-percent filling; errors repeated in every exposure are invisible, as the SI says.

## 6. References

Deep-dives: [56], [57], [58], [46] and [35] support their use. [45] supports its use in part (F-02). [42] to [44] support the Sr microscopy statement (F-01), checked for that statement only. Other references were checked for their records only.

## 7. Methods

- **Layer imaging:** the collapse to one plane is clear; the fraction needs a wider error (B-04) and the efficiency needs atom numbers (I-1).
- **Thermometry:** the boundary of the sideband ratio is handled with a likelihood scan; the line shape and sample choice leave small gaps.
- **Reconstruction and pinning:** well constructed, with an exposure-separation estimator, a triplet check and a radial profile; no ground-truth test.
- **Magic angle:** persuasive ring images; no angle scan or calculated map.
- **Calibrations:** recomputed values agree.
- **Data:** available on request only; no code statement.

## 8. What would settle the open questions

1. Atom number before and after each refocusing round (resolves I-1).
2. Layer populations from the raw images with no amplitude cut (B-04).
3. Reconstruction of simulated images at the measured noise, filling and PSF.
4. Loss and hop rates corrected for reading errors.
5. Pinning and region size against field angle with everything else fixed.
6. Deposit of profiles, spectra, occupation maps and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: site-resolved imaging in a clock-magic lattice | established |
| A-02: single layer from laser cooling and refocusing only | established |
| B-05: recapture into a single plane | established |
| C-01: 3D ground-state fraction 0.95+0.05−0.17 | established |
| D-01: single lattice sites resolved | established |
| D-05: reconstruction fidelity 99.82(2) % | established |
| E-01: pinning 98.40(3) % over about 7000 sites | established |
| F-03: recooling could enable continuous simulators (a possibility) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Site-resolved imaging in a clock-magic lattice | 2 | Supported | none | High |
| A-02 | Laser cooling plus refocusing only | 2 | Supported | none | High |
| A-03 | Direct evaporation ruled out for 171Yb | 1 | Supported | none | High |
| A-04 | Vertical mean occupation 0.9 after CSC | 1 | Supported | none | Medium |
| B-01 | Harmonic quarter-period mapping | 1 | Supported | none | High |
| B-02 | Calculated 88 % and 92 % central-layer fractions | 2 | Partially Supported | Minor | High |
| B-03 | Refocusing retains atoms from other layers | 2 | Partially Supported | Major | Medium |
| B-04 | Measured 95 % central-layer fraction | 2 | Partially Supported | Minor | Medium |
| B-05 | Atoms recaptured into a single plane | 2 | Supported | none | High |
| B-06 | Optimum at 188 µs | 1 | Supported | none | Medium |
| B-07 | Sheet trap frequency | 1 | Supported | none | High |
| B-08 | 1.35 s preparation | 1 | Supported | none | High |
| C-01 | 3D ground-state fraction 0.95 | 2 | Supported | none | Medium |
| C-02 | Recooling needed | 1 | Supported | none | High |
| D-01 | Single sites resolved | 2 | Supported | none | High |
| D-02 | PSF, NA 0.66 | 1 | Supported | none | High |
| D-03 | Simple threshold fails | 1 | Supported | none | Medium |
| D-04 | Unsupervised training on experimental images | 1 | Supported | none | High |
| D-05 | Reconstruction fidelity 99.82(2) % | 2 | Supported | none | Medium |
| D-06 | Decoder output close to PSF | 1 | Supported | none | High |
| D-07 | Fast reconstruction | 1 | Supported | none | High |
| E-01 | Pinning 98.40(3) % over about 7000 sites | 2 | Supported | none | High |
| E-02 | Loss 0.83 % and hopping 0.77 % per exposure | 2 | Partially Supported | Minor | Medium |
| E-03 | 89.7 % on initial site at exposure 8 | 1 | Partially Supported | Cosmetic | High |
| E-04 | Near-magic tilt makes the shift nearly uniform | 2 | Supported | none | Medium |
| E-05 | 15° gives highest pinning | 1 | Unsupported | Minor | High |
| E-06 | Near-uniform shift maximises pinning everywhere | 2 | Partially Supported | Minor | High |
| E-07 | Non-magic region of about 700 sites | 1 | Supported | none | Medium |
| E-08 | Factor of ten attributed to the near-magic condition | 2 | Partially Supported | Minor | Medium |
| E-09 | Cooling follows contours of light shift | 1 | Supported | none | High |
| F-01 | Clock-magic microscopy only for Sr | 1 | Supported | none | Medium |
| F-02 | Comparison with earlier Yb imaging | 1 | Partially Supported | Minor | Medium |
| F-03 | Recooling could enable reuse and continuous operation | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. M. Kroeze, R. A. Villela, E. Zu, T. O. Höhn, and M. Aidelsburger, Isotope-Agnostic Motional Ground-State Cooling of Neutral Yb Atoms, Phys. Rev. Res. 7, L042061 (2025) | full_text | confirmed |
| C-002 | A. Impertro, J. F. Wienand, S. Häfele, H. von Raven, S. Hubele, T. Klostermann, C. R. Cabrera, I. Bloch, and M. Aidelsburger, An unsupervised deep learning algorithm for single-site reconstruction in quantum gas microscopes, Commun. Phys. 6, 166 (2023) | full_text | confirmed |
| C-003 | J. W. Lis, A. Senoo, W. F. McGrew, F. Rönchen, A. Jenkins, and A. M. Kaufman, Midcircuit Operations Using the Omg Architecture in Neutral Atom Arrays, Phys. Rev. X 13, 041035 (2023) | full_text | confirmed |
| C-004 | R. Yamamoto, J. Kobayashi, T. Kuno, K. Kato, and Y. Takahashi, An ytterbium quantum gas microscope with narrow-line laser cooling, New J. Phys. 18, 023016 (2016) | full_text | confirmed |
| C-005 | M. Miranda, R. Inoue, Y. Okuyama, A. Nakamoto, and M. Kozuma, Site-Resolved Imaging of Ytterbium Atoms in a Two-Dimensional Optical Lattice, Phys. Rev. A 91, 063414 (2015) | full_text | confirmed |
| C-006 | T. O. Höhn, R. A. Villela, E. Zu, L. Bezzo, R. M. Kroeze, and M. Aidelsburger, Determining the 3P0 Excited-State Tune-Out Wavelength of 174Yb in a Triple-Magic Lattice, PRX Quantum 7, 010303 (2026) | full_text | confirmed |
| C-007 | S. Buob, J. Höschele, V. Makhalov, A. Rubio-Abadal, and L. Tarruell, A Strontium Quantum-Gas Microscope, PRX Quantum 5, 020316 (2024) | full_text | confirmed |
| C-008 | A. W. Young, W. J. Eckner, N. Schine, A. M. Childs, and A. M. Kaufman, Tweezer-programmable 2D quantum walks in a Hubbard-regime lattice, Science 377, 885 (2022) | full_text | confirmed |
| C-009 | C. Gas-Ferrer, A. Rubio-Abadal, S. Buob, L. Bezzo, J. Höschele, and L. Tarruell, Spin-Resolved Microscopy of 87Sr SU(N) Fermi-Hubbard Systems, Phys. Rev. X 16, 041042 (2026) | full_text | confirmed |
| C-010 | M. Kitagawa, K. Enomoto, K. Kasa, Y. Takahashi, R. Ciuryło, P. Naidon, and P. S. Julienne, Two-color photoassociation spectroscopy of ytterbium atoms and the precise determinations of s-wave scattering lengths, Phys. Rev. A 77, 012719 (2008) | full_text | confirmed |

## Appendix C: Limits of this review

- Sources were read as arXiv versions; published versions were not opened.
- The other references of the paper were not read; only their records were checked. References [53] and [52] were not opened.
- Raw images, spectra and atom numbers were not available. The refits use the averaged profiles and fit curves read from the figure, within its plotted range.
- In Fig. 2(a) the drawn fit lies about 0.1 OD below the plotted points on average; the cause could not be determined.
- Novelty (F-01) rests on the cited works and a brief web search.
