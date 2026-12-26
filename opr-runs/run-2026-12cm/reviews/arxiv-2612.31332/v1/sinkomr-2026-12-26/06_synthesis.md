# Review of "Investigation of single graphene quantum dots - hexagonal boron nitride heterostructures"

| | |
|---|---|
| Paper | arXiv:2612.31332, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper deposits rod-shaped C114tBu10 graphene quantum dots (GQDs) on exfoliated hBN and studies single spots by photoluminescence at 300 K and 12 K. The central experimental result holds: single GQDs can be isolated (antibunching), they are bright in air, their emission behaves very differently from spot to spot, and the spread of zero-phonon-line (ZPL) positions and lifetimes is larger at 12 K. Three stronger statements need narrowing. The plotted 12 K ZPLs are about 1-3 meV wide, not hundreds of µeV. The "strong reduction in vibronic coupling" at 12 K rests on peak heights compared with a room-temperature reference, while the same molecule in polystyrene at 12 K gives similar values. The identification of 12 K emitters and the attribution of their spread to the hBN substrate are less secure than worded. The single most important reason is that key quantitative comparisons lack a matched reference or a measured instrument response.

**In plain language.** The team stuck tiny, light-emitting carbon molecules onto a flat crystal and watched them one at a time. They show that single molecules can be seen and that each one behaves differently. Claims about how sharp the light colours are, and how much the surface changes the molecules, are stronger than the plotted data show.

## 2. What the paper establishes

- Single GQDs on hBN can be isolated, shown by antibunching and a concentration control (A-01, A-03).
- At 300 K, spectra, mean ZPL (665 nm) and mean lifetime (2.47 ns) stay close to solution values (B-01, B-02, B-03); the dots emit for minutes in air (B-05) and are far less stable on SiO2 (A-09).
- Behaviour varies from steady emission to slow and fast switching (B-06, B-09, B-11, B-12, C-04, C-08, D-01, D-04).
- ZPL and lifetime distributions are broader at 12 K (C-14, C-15, D-02), with stable and diffusing examples (C-11, E-06). The histogram totals match the stated 75, 132 and 49.
- Low-energy and C=C sidebands are resolved at 12 K (C-01, C-02).
- Blank-flake, blank-solvent and high-concentration controls, and PS and SiO2 references, were measured. The noise analysis states its Welch procedure and model.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Linewidths are wider than stated (C-10)

The abstract and p. 8 state FWHM of a few hundred µeV. The vector paths of the spectra that p. 8 cites as representative give 1.07-3.2 meV (Fig. 5c) and 1.45 meV (Fig. 3b, orange), with about ±0.3 meV reading error. No instrument response or fit is shown. Ref 23, from overlapping authors, gives about 0.7 meV as their resolution [C-001]; that allows narrower lines but none is shown. Resolution: an expanded spectrum of the narrowest emitter with the measured response.

#### I-2: The vibronic-coupling argument lacks a matched reference and integrated weights (E-01, E-02, E-03)

Peak-height ratios rise when a ZPL narrows, with no change in coupling. The 12 K histogram is compared with a room-temperature solution value (about 2.5). C114 in polystyrene at 12 K, from ref 23 [C-001], has a ZPL/C=C height ratio of about 15 by my digitisation. The paper's narrow 12 K spectra have height ratios of 22-36 but ZPL/C=C area ratios of only 2.0-3.4, against 2.3-3.4 in that polystyrene spectrum; the ZPL line holds 23-31 % of the emission up to 0.21 eV below it, against 26-28 %. The paper states (p. 9) that the ZPL is hard to separate from the low-energy sideband, but still concludes a strong reduction. This is one reference spectrum, so a real reduction on some sites is not excluded. At 300 K the comparison is like for like and some hBN emitters (5 to 8 of 42) exceed the polystyrene range, which is why the modification claim survives in part. No defect or site is identified. Resolution: integrated weights for hBN and polystyrene samples at 12 K on one setup.

*Basis of the numbers:* areas and widths were computed from the vector paths of Figs. 3(b) and 5(c) (ZPL ±6 meV; C=C 130-215 meV); the polystyrene values were digitised from the raster panel of ref 23, Fig. S7.

#### I-3: Emitter identification and attribution of the 12 K spread (A-06, D-05)

A control spectrum on flakes without GQDs has a line near 652 nm with a replica near 720 nm (Fig. S7c), close to the most populated GQD bin (656-658 nm); no control statistics are given. Residues, clusters or other emitters are therefore not excluded from the distribution that is said to reflect hBN directly, and the cited refs 26-29 concern hBN defect emitters, not molecules [C-008, C-009, C-016, C-017]. Resolution: control histograms at 12 K and per-spot antibunching with full spectra, especially in the red tail.

## 4. Minor and cosmetic points

- Quantum yield on hBN is not measured: an unshortened mean lifetime argues against strong quenching but does not fix the yield (A-04).
- The low-energy sidebands match C114 modes [C-001], but are not shown to exclude other emitters; room-temperature fits of hBN colour centres use similar low energies [C-003] (A-07).
- The defect origin of the vibronic change is a hedged hypothesis with no site measurement (E-04).
- PS statistics: p. 5 gives 68 molecules with ratios of 2 to 4.5; Fig. S2 shows bars up to 6.5 totalling about 71.
- The stated 655 nm selection filter is not reflected in Fig. 6(a, b) (A-05).
- Solution lifetime is given as 2.6 ns (text), 2.4 ns (Fig. S1d) and 2.5 ns (Fig. 6 line) (B-04).
- The 300 K ratio minimum is below the stated 1.5 (B-07); 12 K lifetimes reach 1.0-1.25 ns, not 1.5 (C-16).
- The "majority" between 657 and 662 nm is at most 37 % (C-13); "657 to 705 nm" conflicts with "up to 725 nm" (C-12).
- Q = 1.7-2.1 is 2.7-3.1 times Poisson variance, and S6's flat floor is about 3 times shot noise (B-08, C-05).
- The S4 corner (0.09 Hz) is at the edge of the measured band (B-10); PSD amplitudes are not tabulated (C-09).
- State counting and trap assignment (C-06, C-07); cooling stability (C-03); mechanism at low T (D-03); polystyrene time traces not available (B-13).
- Perylene has five rings, not seven, and terrylene eight, not five (E-08).
- Ref 16 is printed with the wrong title.
- Ref 13 does not show a like-for-like stability comparison (E-09); "extends to other molecules" (E-07) and "paves the way" (E-05) depend on I-2.
- No dipole-moment value is given (A-02). The SI says "several million counts per second" where Fig. S4(b) reaches about 1.8 million.
- No data or code statement.

## 6. References

Refs 11, 12, 16, 19 and 22 support their use. Ref 23 supports the low-temperature comparison in part and, read against the paper's own numbers, supplies the matched-temperature reference that weakens I-2. Ref 13 and refs 26-29 support narrower statements than cited. Refs 7, 8, 26 and 27 were checked at abstract level; ref 9's abstract does not give the figure the paper cites it for, so that figure is unverified; refs 20 and 21 (theses) were not opened. Records with identifiers match except the title of ref 16.

## 7. Methods

Sound: controls by design, concentration series, described PSD method, stated n for ZPL and lifetime. Gaps: no spectrometer resolution, no integrated vibronic weights, no control statistics, different spots and intensities between temperatures, unexplained subsets (132, 42, 29 at 12 K), no uncertainties or data statement.

## 8. What would settle the open questions

1. Integrated ZPL, phonon-wing and C=C weights at 12 K for all hBN spots and for PS-embedded GQDs on the same setup.
2. Measured spectrometer response and an expanded fit of the narrowest ZPLs.
3. Blank-flake ZPL statistics at 12 K, and per-spot g2 for the spots in the distributions.
4. Same-spot measurements from 300 K to 12 K.
5. Ratio statistics on flakes with controlled defects.

Items 1-3 would resolve most of the Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: single GQDs isolated on hBN | established |
| C-10: linewidths of hundreds of µeV | established in part |
| D-01: highly diverse local environment | established |
| D-02: diversity evolves with temperature | established |
| D-05: ZPL dispersion directly reflects hBN inhomogeneity | established in part |
| E-01: vibronic coupling modified at specific sites | established in part |
| E-06: emission can be stable and narrow at 12 K | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single GQDs isolated on hBN | 2 | Supported | none | High |
| A-02 | High quantum yield and dipole moment | 1 | Partially Supported | Minor | Medium |
| A-03 | An individual molecule shown | 1 | Supported | none | High |
| A-04 | Quantum yield preserved on hBN | 2 | Partially Supported | Minor | Medium |
| A-05 | 655 nm selection filter | 1 | Contradicted | Minor | High |
| A-06 | Controls separate GQDs from background | 2 | Partially Supported | Major | Medium |
| A-07 | Low-energy sidebands as fingerprint | 2 | Partially Supported | Minor | Medium |
| A-08 | No single GQDs on perovskite | 1 | Supported | none | High |
| A-09 | Instability on SiO2 | 1 | Supported | none | Medium |
| B-01 | Room-temperature spectra | 1 | Supported | none | High |
| B-02 | Mean ZPL 665 nm | 1 | Supported | none | High |
| B-03 | Mean lifetime 2.47 ns | 1 | Supported | none | High |
| B-04 | Solution lifetime 2.6 ns | 1 | Contradicted | Minor | High |
| B-05 | Photostability in air | 1 | Supported | none | High |
| B-06 | Emission varies on a flake | 1 | Supported | none | Medium |
| B-07 | Ratio range at 300 K | 1 | Contradicted | Minor | High |
| B-08 | Near-Poissonian emission | 1 | Partially Supported | Minor | Medium |
| B-09 | S1 shows 1/f noise | 1 | Supported | none | High |
| B-10 | S4 cut-off near 0.1 Hz | 2 | Partially Supported | Minor | High |
| B-11 | S4 blinking not from triplet | 1 | Supported | none | High |
| B-12 | S4 coupled to one TLS | 2 | Supported | none | Low |
| B-13 | Contrast with polystyrene | 2 | Cannot Evaluate | Minor | Low |
| C-01 | 12 K line positions | 1 | Supported | none | High |
| C-02 | Ratio typical of other hosts | 1 | Supported | none | Medium |
| C-03 | Stable through cooling | 1 | Partially Supported | Minor | Medium |
| C-04 | Many stable emitters at 12 K | 1 | Supported | none | Medium |
| C-05 | S6 is a clean emitter | 2 | Partially Supported | Minor | Medium |
| C-06 | S7 has at least four states | 1 | Partially Supported | Minor | Medium |
| C-07 | S8 coupled to one close trap | 2 | Partially Supported | Minor | Medium |
| C-08 | Grey state at 12 K | 1 | Supported | none | Medium |
| C-09 | Fit parameters given in SI | 1 | Contradicted | Minor | High |
| C-10 | Linewidths of hundreds of µeV | 2 | Partially Supported | Major | Medium |
| C-11 | Spectral diffusion examples | 1 | Supported | none | Medium |
| C-12 | Narrow ZPLs span 657-705 nm | 1 | Contradicted | Minor | Medium |
| C-13 | Majority within 657-662 nm | 1 | Contradicted | Minor | High |
| C-14 | Broader ZPL spread at 12 K | 1 | Supported | none | Medium |
| C-15 | Broader lifetimes at 12 K | 1 | Supported | none | High |
| C-16 | 12 K lifetime range | 1 | Contradicted | Minor | High |
| C-17 | Fewer than half near 2 ns | 1 | Supported | none | Medium |
| D-01 | Highly diverse local environment | 2 | Supported | none | Medium |
| D-02 | Diversity evolves with temperature | 2 | Supported | none | Medium |
| D-03 | Environment modified at low T | 2 | Partially Supported | Minor | Medium |
| D-04 | Coupling to one or several TLS | 2 | Supported | none | Medium |
| D-05 | Dispersion reflects hBN inhomogeneity | 2 | Partially Supported | Major | Medium |
| E-01 | Vibronic coupling modified on hBN | 3 | Partially Supported | Major | Medium |
| E-02 | Ratios above 20 mean weak coupling | 3 | Unsupported | Major | Medium |
| E-03 | More photons in the ZPL | 3 | Partially Supported | Major | Medium |
| E-04 | Specific defects are the cause | 3 | Unsupported | Minor | Medium |
| E-05 | Route to engineering emitters | 2 | Unsupported | Minor | Medium |
| E-06 | Stable and narrow at 12 K | 1 | Supported | none | High |
| E-07 | Reduction extends beyond terrylene | 3 | Partially Supported | Minor | Medium |
| E-08 | Ring counts of terrylene and perylene | 1 | Contradicted | Cosmetic | High |
| E-09 | Perylene stability between hBN | 1 | Partially Supported | Minor | Medium |
| E-10 | Terrylene linewidths on hBN | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Huynh, T. T. et al., Single Graphene Quantum dots in a single molecular nanoparticle, arXiv (2026) | full_text | confirmed |
| C-002 | Medina-Lopez, D. et al., Interplay of structure and photophysics of individualized rod-shaped graphene quantum dots with up to 132 sp2 carbon atoms, Nat. Commun. 14, 4728 (2023) | full_text | confirmed |
| C-003 | Wigger, D. et al., Phonon-assisted emission and absorption of individual color centers in hexagonal boron nitride, arXiv (2019) | full_text | confirmed |
| C-004 | Levy-Falk, H. et al., Collective fluorescence of graphene quantum dots on a surface, Opt. Mater. Express 16, 2032 (2026) | full_text | confirmed |
| C-005 | Zhao, S. et al., Single photon emission from graphene quantum dots at room temperature, Nat. Commun. 9, 3470 (2018) | full_text | confirmed |
| C-006 | Smit, R. et al., Sharp zero-phonon lines of single organic molecules on a hexagonal boron-nitride surface, Nat. Commun. 14, 7960 (2023) | full_text | confirmed |
| C-007 | de Haas, T. et al., Charge Transfer-Induced Weakening of Vibronic Coupling for Single Terrylene Molecules Adsorbed onto Hexagonal Boron Nitride, J. Phys. Chem. Lett. 16, 349 (2025) | full_text | confirmed |
| C-008 | Sontheimer, B. et al., Photodynamics of quantum emitters in hexagonal boron nitride revealed by low-temperature spectroscopy, Phys. Rev. B 96, 121202 (2017) | full_text | confirmed |
| C-009 | White, S. et al., Phonon dephasing and spectral diffusion of quantum emitters in hexagonal boron nitride, Optica 8, 1153 (2021) | full_text | confirmed |
| C-010 | Fang, T. et al., Aromatic molecular emitters in a hexagonal boron nitride stack, arXiv (2026) | full_text | confirmed |
| C-011 | Mirzaei, M. et al., Nano-electron volt Fourier-limited transition of a single surface-adsorbed molecule, Science 392, 1384 (2026) | abstract | confirmed |
| C-012 | Marquardt, C. et al., Homogeneous and inhomogeneous line shape of the electronic excitation of a single molecule on a surface, Phys. Rev. B 104, 045415 (2021) | abstract | confirmed |
| C-013 | Imada, H. et al., Single-molecule laser nanospectroscopy with micro-electron volt energy resolution, Science 373, 95 (2021) | abstract | unverified |
| C-014 | Levy-Falk, H., Spectroscopie optique de boîtes quantiques de graphène et de nanocristaux de pérovskites halogénées, PhD thesis, Université Paris-Saclay (2024) | none | unverified |
| C-015 | Zhao, S., Propriétés optiques de nanorubans et boîtes quantiques de graphène, PhD thesis, Université Paris-Saclay (2018) | none | unverified |
| C-016 | Tran, T. T. et al., Resonant Excitation of Quantum Emitters in Hexagonal Boron Nitride, ACS Photonics 5, 295 (2018) | abstract | confirmed |
| C-017 | Konthasinghe, K. et al., Rabi oscillations and resonance fluorescence from a single hexagonal boron nitride quantum emitter, Optica 6, 542 (2019) | abstract | confirmed |

## Appendix C: Limits of this review

- Theses (refs 20, 21) [C-014, C-015] not opened; B-13 cannot be evaluated. The intersystem-crossing rates on p. 6 are unverified; B-11 also rests on the triplet rate of ref 19 [C-005]. Ref 9 [C-013] read as an abstract only; its "500 µeV" figure on p. 2 is unverified. Refs 7, 8, 26 and 27 [C-011, C-012, C-016, C-017] read as abstracts. None of these carries a finding.
- Several sources were read as preprints (refs 11, 13, 19, 22, 23, 28, 29, Wigger et al.).
- Widths, areas and histogram counts were read from the paper's figures; the raw spectra are not available. The polystyrene comparison is a single spectrum from another study.
- The author names were not searched and no other reviews of this paper were consulted.
