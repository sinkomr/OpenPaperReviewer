# Review of "Spin waves, spin-lattice coupling and chirality in altermagnetic MnTe"

| | |
|---|---|
| Paper | arXiv:2612.40724v1 |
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

The paper reports polarization-, temperature- and wavelength-resolved Raman spectra of α-MnTe. It establishes two features that are present at low temperature and absent at 330 K: a broad band near 525 cm⁻¹ that linear spin-wave theory explains well as two-magnon scattering, and a narrow peak at 377 cm⁻¹ with a clear polarization dependence and resonance with red light. The reading of the 377 cm⁻¹ peak as a phonon-assisted magnon from anisotropy modulation is compatible with the data but not demonstrated: the model is about 4.6 times too broad, its amplitude is fitted, the coupling is not computed and alternatives are not tested. The A2g band is a small residual of large spectra whose sum rule fails by as much as the signal; a band survives, but its link to chirality or altermagnetism is not shown. No finding is Critical.

**In plain language.** The authors shine laser light on a magnetic crystal and look at the colour shifts of the scattered light. One broad signal is convincingly from pairs of magnetic waves. A second sharp signal is real, but the explanation that it is a magnetic wave created together with a lattice vibration is one possibility, not a proven one. A third, very weak signal said to show "handedness" is at the edge of what the data can support.

## 2. What the paper establishes

- Two weak features well below the phonons in intensity (B-01), with the 377 cm⁻¹ peak's fixed energy and suppression in a(b*c)a (E-01) and its resonance toward long wavelengths (E-02).
- The two-magnon assignment and energy from neutron-derived exchange constants, with no energy adjustment (C-02).
- A correct symmetry decomposition (D-06), no resolvable circular dichroism (B-05), and a correct argument that anisotropy modulation, unlike isotropic exchange, couples one magnon to a phonon (E-09).
- The model's polarization ratios for the 377 cm⁻¹ peak agree with the data (E-06): this review's integrals of Fig. 3 give XX:RR:XY:RL = 1:0.86:0.19:0.28 against 1:0.86:0.14:0.27.
- Background on ARPES splitting (A-03) and the La2CuO4 peak (D-04).

Broad polarization coverage on two surfaces and the wavelength series are strengths of the measurement.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The assignment of the 377 cm⁻¹ peak is stated more strongly than shown (E-05, E-07)

The model maximum (47.1 meV) is close to the peak (46.7 meV), but any weighted joint density of zone-boundary phonons (up to about 17 meV) and magnons (about 35 meV) reaches that range. The calculated width is 13.8 meV against about 3 meV (stated by the paper), and the model has intensity at 325-350 cm⁻¹ where the data have almost none (Fig. 4). The vertex tensors are set by hand and the amplitude is fitted. A static estimate by this review (zero-point amplitude about 0.05 Å, D = 0.048 meV, d⁻⁵ scaling over 2.9 Å) gives a change of D of about 0.004 meV, or a matrix element of about 0.02 meV with the spin factors; it does not bound a resonant Raman vertex, but it shows that the strength of this channel needs a calculation. Spin-phonon coupling in MnTe has independent support from phonon shifts [C-001]; that does not identify this mechanism. The paper itself words the assignment as an attribution and states the width mismatch, but its conclusion goes on to say "demonstrate". The data support "compatible with".

#### I-2: "Appear only below TN" is not located at TN (B-02)

Both features are absent at 330 K, but no spectrum between 200 and 330 K is shown. The broad band is already gone at 150 K, and Fig. S6 plots about 20 counts mW⁻¹ s⁻¹ cm⁻¹ of 377 cm⁻¹ weight at 330 K, above TN = 307 K (15 K value about 135), without an error bar. This review finds no peak in the 330 K curve, so that point is likely baseline uncertainty. Resonance with a temperature-dependent gap is an untested alternative. The broad band's magnetic origin has independent support from the spin-wave calculation (C-02); the 377 cm⁻¹ peak's does not.

#### I-3: The A2g evidence for chirality (D-01)

If the decomposition were exact, Iaa + Iab* = Irr + Irl. In the paper's 15 K curves the difference is about 2 counts at 510-540 cm⁻¹ and 3 counts at 372-382 cm⁻¹. Three algebraically equivalent forms of A2g then differ in level by about 2 counts:

![A2g computed three ways](figures/a2g_three_ways.png)

*What to look at: the three curves share a band near 525 cm⁻¹ but not a baseline. Redrawn by this review from the vector curves of Fig. 3 of arXiv:2612.40724v1 (15 K; Ill taken equal to Irr; 15-point running mean).*

The band (about 0.4-0.9 counts above a local baseline at 15-100 K, none at 200 or 330 K) is robust. That it "indicates chiral excitations" holds as a statement of A2g symmetry; handedness or an altermagnetic origin is not shown. The conclusion says "compatible with" chirality and the Results leave the altermagnetic link open; the abstract says "indicates". The paper states a noise level of about 0.2 counts and substantial uncertainty in the A2g weights (SM), but does not address the unclosed sum rule.

## 4. Minor and cosmetic points

- Table V's XX background does not reproduce Fig. 4(a): the plot used about 20.39 − 0.01365ν, the table gives 15.6667 − 0.0119ν, about 4 counts lower (C-04).

![XX background](figures/xx_background.png)

*What to look at: the gap between the dashed line and the background actually removed. Redrawn by this review from the vector curves of Figs. 2 and 4(a) of arXiv:2612.40724v1.*

- The claim that no Raman results on magnons or spin-phonon coupling exist is contradicted by the paper's own reference [19] [C-001] (A-05).
- The SM says the 377 cm⁻¹ intensity varies by at most a factor of two over 457-561 nm; Fig. S3 and the main text show it vanishing (E-03).
- "Polarization variation is small" (Fig. 3 caption): the 377 cm⁻¹ weight varies fivefold (E-04).
- The anomalous Hall effect is listed as not arising from spin-orbit coupling; it does [C-002] (A-01).
- "Magnons couple only in the GHz range": a MnTe magnon is seen optically near 0.84 THz [C-007] (A-02).
- Fig. 1 puts the Néel vector along a without support; films show <1-100>, and along a the weak ferromagnetism invoked is forbidden [C-002, C-003] (A-06, D-05).
- The 17.2 meV infrared phonon called A2u was measured in a geometry that excites E1u [C-006, C-007] (B-04).
- A tellurium origin proposed for the 122 and 141 cm⁻¹ peaks in reference [18] is not mentioned [C-008] (B-03).
- URu2Si2 is offered as a case without crystal-field excitations; its source invokes them [C-004] (D-03).
- Two-magnon intensities differ from theory by up to a factor of about 1.3, the 377 cm⁻¹ peak by up to 2.6; c(aa)c and a(b*b*)a differ by 1.5 where the model gives equality (C-03). The b*-c plane has no 50 or 100 K data (C-01).
- A2g detection at 150 K is marginal and "smaller than 1 count" is a height above baseline (D-02).
- The printed second-order anisotropy formula vanishes for the 3d5 S state (E-08). The J10 = J11 comparison is not shown (E-10). The altermagnetic "fingerprint" and ultrafast-control prospects are not supported (E-11, E-12).
- RIXS dichroism is along A−L in the version read, not Γ−L (A-04, cosmetic). Wording: "crysal", "theorerical", "the the", supplementary URL placeholder; SM Table I is attributed to [13] in the text and [9] in the caption.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Supporting their use: [8] (read as preprint), [9], [34], [45] [C-012]. Supporting in part: [14] (different line in reciprocal space), [18] (its tellurium assignment omitted), [30] (energy yes, symmetry no). Contradicting the statement attached: [19] (abstract only), [35]. The Néel-axis sources are film studies. [22] was checked only as a record [C-014, unverified].

## 7. Methods

Measurement coverage and the two-magnon energy calculation are sound. The gaps are no error bars, an unclosed polarization sum rule, a background table that does not match the plot, a phonon-magnon vertex with hand-set parameters, only one temperature above TN, and no data or code statement.

## 8. What would settle the open questions

1. Spectra between 200 and 330 K with integrated weights and uncertainties (I-2).
2. All circular and linear settings at one spot, sum-rule residual and A2g error bars (I-3).
3. Computed spin-orbit derivatives giving the absolute phonon-magnon coupling and a line shape, or a field, strain or isotope response that separates candidate mechanisms (I-1).
4. A Te reference and spot mapping; infrared reflectivity with E parallel to c.
5. Corrected Table V, deposited raw spectra and code.

No Critical finding exists, so no minimal set for Critical findings is needed; items 1-3 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: both features appear only below TN | established in part |
| C-02: two-magnon excitations explained by spin-wave theory | established |
| D-01: A2g component indicates chiral excitations | established in part |
| E-05: 377 cm⁻¹ peak is phonon-assisted magnon via anisotropy modulation | established in part |
| E-07: calculations demonstrate magneto-elastic coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Spin-orbit-free origin of the listed properties | 1 | Contradicted | Minor | High |
| A-02 | Magnons only in the GHz range | 1 | Contradicted | Minor | Medium |
| A-03 | ARPES splitting up to 0.8 eV | 1 | Supported | none | High |
| A-04 | RIXS dichroism path | 1 | Partially Supported | Cosmetic | Medium |
| A-05 | No earlier Raman work on magnons or spin-phonon coupling | 2 | Contradicted | Minor | Medium |
| A-06 | Néel axis parallel to a | 2 | Unsupported | Minor | Medium |
| B-01 | Two weak features above the phonons | 1 | Supported | none | High |
| B-02 | Features appear only below TN | 2 | Partially Supported | Major | High |
| B-03 | Origin of the low-energy phonons | 1 | Partially Supported | Minor | Medium |
| B-04 | 278 cm-1 as A2u overtone | 2 | Partially Supported | Minor | Medium |
| B-05 | No circular dichroism | 1 | Supported | none | High |
| C-01 | Two-magnon band in all configurations | 1 | Partially Supported | Minor | High |
| C-02 | Two-magnon excitations explained by spin-wave theory | 1 | Supported | none | High |
| C-03 | Theory reproduces energies and polarization dependence | 2 | Partially Supported | Minor | High |
| C-04 | Stated backgrounds and Fig. 4 | 1 | Contradicted | Minor | High |
| D-01 | A2g component indicates chiral excitations | 2 | Partially Supported | Major | Medium |
| D-02 | A2g temperature range, size and wavelength dependence | 2 | Partially Supported | Minor | Medium |
| D-03 | Precedents without crystal-field excitations | 1 | Contradicted | Minor | High |
| D-04 | La2CuO4 A2g peak | 1 | Supported | none | High |
| D-05 | A2g compatible with weak ferromagnetism | 2 | Partially Supported | Minor | High |
| D-06 | Symmetry decomposition for A2g | 1 | Supported | none | High |
| E-01 | 377 cm-1 energy and suppression | 1 | Supported | none | High |
| E-02 | Resonance toward long wavelengths | 2 | Supported | none | High |
| E-03 | SM statement of a factor of two | 1 | Contradicted | Minor | High |
| E-04 | Small polarization variation | 1 | Contradicted | Minor | Medium |
| E-05 | Phonon-assisted magnon from anisotropy modulation | 2 | Partially Supported | Major | Medium |
| E-06 | Model symmetry weights | 2 | Supported | none | High |
| E-07 | Calculations demonstrate magneto-elastic coupling | 2 | Partially Supported | Major | High |
| E-08 | Second-order anisotropy tensor | 1 | Partially Supported | Minor | Medium |
| E-09 | Linear coupling from anisotropy, not isotropic exchange | 1 | Supported | none | High |
| E-10 | Insensitivity to altermagnetic splitting | 1 | Cannot Evaluate | Minor | Medium |
| E-11 | Fingerprint of altermagnetism | 2 | Unsupported | Minor | High |
| E-12 | Platform for ultrafast magnetic control | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Zhang et al., Spin-phonon coupling and two-magnons scattering behaviors in hexagonal NiAs-type antiferromagnetic MnTe epitaxial films, Journal of Raman Spectroscopy 51, 1383 (2020) | abstract | confirmed |
| C-002 | R. D. Gonzalez Betancourt et al., Spontaneous anomalous Hall effect arising from an unconventional compensated magnetic phase in a semiconductor, Phys. Rev. Lett. 130, 036702 (2023) | full_text | confirmed |
| C-003 | O. J. Amin et al., Nanoscale imaging and control of altermagnetism in MnTe, Nature 636, 348 (2024) | full_text | confirmed |
| C-004 | H.-H. Kung et al., Chirality density wave of the hidden order phase in URu2Si2, Science 347, 1339 (2015) | full_text | confirmed |
| C-005 | N. Chelwani et al., Magnetic excitations and amplitude fluctuations in insulating cuprates, Phys. Rev. B 97, 024407 (2018) | full_text | confirmed |
| C-006 | S.-I. Kimura et al., Control of band structure in the altermagnetic candidate MnTe by temperature and strain, Phys. Rev. B 114, L111101 (2026) | full_text | confirmed |
| C-007 | E. Uykur et al., Revisiting the symmetry and optical phonons of altermagnetic alpha-MnTe, Phys. Rev. B 113, 224107 (2026) | full_text | confirmed |
| C-008 | Y. Cui et al., Intrinsic Raman Modes and Crystal Symmetry of Altermagnetic alpha-MnTe, arXiv (2026) | full_text | confirmed |
| C-009 | Z. Liu, M. Ozeki, S. Asai, S. Itoh, T. Masuda, Chiral Split Magnon in Altermagnetic MnTe, Phys. Rev. Lett. 133, 156702 (2024) | full_text | confirmed |
| C-010 | T. Osumi et al., Observation of a giant band splitting in altermagnetic MnTe, Phys. Rev. B 109, 115102 (2024) | full_text | confirmed |
| C-011 | D. Jost et al., Chiral altermagnon in MnTe, Science 394, 541 (2026) | full_text | confirmed |
| C-012 | T. P. Devereaux, R. Hackl, Inelastic light scattering from correlated electrons, Rev. Mod. Phys. 79, 175 (2007) | full_text | confirmed |
| C-014 | S. R. Mobasser, T. R. Hart, Raman Scattering From Phonons And Magnons In Magnetic Semiconductor, MnTe, Proc. SPIE 524, 137 (1985) | metadata | unverified |

## Appendix C: Limits of this review

- [19] read only as an abstract (no open copy found); [22] only as a record. Published versions of most sources were not opened; preprints were read.
- References without identifiers were not record-checked.
- No raw data: numbers attributed to "digitized" curves were read from vector paths, reading uncertainty about ±0.2 counts and ±5 cm⁻¹. Ill was not plotted and is taken equal to Irr.
- The E1u identification (B-04) and the vanishing second-order tensor (E-08) are this review's derivations.
- Ab initio and model calculations were not re-run.
