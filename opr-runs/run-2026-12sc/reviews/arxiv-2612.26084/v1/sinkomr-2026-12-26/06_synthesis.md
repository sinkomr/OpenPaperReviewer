# Review of "Uniaxial orbital magnetism in lightly doped superconducting cuprates"

| | |
|---|---|
| Paper | arXiv:2612.26084v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports polarized neutron diffraction on detwinned, strongly underdoped YBa2Cu3O6.4 and finds a magnetic signal at (0.5,0) and (0,0.5). That signal is well seen: it appears in both directions and in two experiments, and each of the two peaks is far broader across its wave vector than along it. The stronger statements are less secure. The quoted a/b intensity ratios of 2.1 and 3 compare peak heights of scans with different widths; integrated, the imbalance is about 1.4 to 1.6. An "orbital order" is not identified by these data alone: the correlations are short across and along c, and the orbital character is carried over from other dopings. The link to charge nematicity rests on a shared direction and roughly similar onset temperatures taken from other samples. The supplement, which holds the raw data and flipping ratios, was not available.

**In plain language.** Neutrons show a weak magnetic pattern in a copper-oxide superconductor, arranged in stripe-like patches. The patches are somewhat more common in one crystal direction than the other, though by less than some quoted numbers suggest. Whether it comes from tiny current loops, and whether it is connected to another kind of electronic ordering, remains to be shown.

## 2. What the paper establishes

- A spin-flip (magnetic) signal near (0.5,0) and (0,0.5) at 5 K (B-01).
- Each peak describes correlations much longer along its wave vector than across it (B-05); at (0.5,0) the signal is stronger than at (0,0.5) (C-01).
- The in-plane components are equal at the two positions, and the imbalance sits in the c-axis component (C-04, C-07).
- The c-polarized part at (0.5,0) grows on cooling below roughly 200 to 250 K, over a nearly constant in-plane part (D-01, D-04).
- The direction of the excess, a*, is that of the reported spin anisotropy (F-03).
- Methods done well: detwinned crystals with the chain superstructure used to check the detwinning (A-04); XYZ polarization analysis; data DOIs for two instruments.

## 3. Main problems

No finding is Critical: each headline claim survives in some form.

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The size of the a/b anisotropy depends on how intensities are compared (C-03; minor points B-08, C-02, C-05)

The text says widths agree between the two experiments, which holds for the H-scans only: the K-scan of Fig. 2b is about 1.6 to 1.9 times broader than the H-scan (fitted 0.066 against 0.041 r.l.u.). The ratio 2.1 is a ratio of peak heights; multiplying by width gives about 1.4. The Ic ratio of 3 compares a fitted H-scan with a single K point; Fig. 1 on one instrument gives 1.9, and the integrated intensity in Fig. 1 gives a total ratio near 1.6. The text partly attributes differences to resolution but quotes no integrated values. The abstract's "strong" anisotropy should be stated as a moderate one. These areas are along the scan direction only and assume similar transverse and vertical widths, which are not shown for Fig. 2. Resolution-corrected integrals with uncertainties would resolve it.

![Fig. 2a and 2b side by side](figures/fig2ab.png)

*Compare the widths of the H-scan (left) and K-scan (right). From Fig. 2a-b of Liège et al., arXiv:2612.26084v1; cropped.*

#### I-2: A short-range magnetic signal is not yet an identified orbital order (E-01)

The transverse correlation length is about 10 Å and the c-axis length about 13 Å, so "order" means short-range correlations. No form-factor or structure-factor comparison is made for this sample, the in-plane component (20 to 60%) is left unexplained, and the orbital reading comes from other dopings. The narrower statement established is: strongly anisotropic short-range magnetic correlations, mainly c-polarized at (0.5,0), compatible with loop-current models. A multi-Q survey with quantitative model fits would settle it.

#### I-3: The link to nematicity is a coincidence of direction and temperature scale (F-06; minor point F-04)

No nematic or charge quantity is measured. The onset near 200 K (about ±25 K in Fig. 3d) is compared with nematic onsets from other samples: about 150 K at p near 0.085, and roughly 165 K if Fig. 3d is interpolated to 0.07. The orthorhombic chain structure could align both anisotropies separately. A shared direction motivates the link; it does not provide it.

#### I-4: Replacement of q = 0 by q = 1/2, and its growth, are weakly supported (D-09)

The q = 0 null covers one reflection. The growth compares 0.5 ± 0.1 and 0.3 ± 0.1 mbarn with 0.3 ± 0.1 in YBCO6.6: only one of the two positions is higher, by about 1.4 combined standard errors.

## 4. Minor and cosmetic points

- Tc is 20 K in the main text and 30 K in Methods; ref. 23, cited for the sample, reports no x = 0.4 array (A-01).
- a and b lattice constants appear interchanged (A-02).
- Flipping ratios and corrections are only in the missing supplement (A-05).
- The statement that widths agree with Fig. 1f holds for the H-scan; the Thales K-scan is broader, as expected from the resolution the paper mentions on p. 6 (B-08).
- The ratios 2.1 and 3 are peak-height values; the paper's later model reading uses a factor of two (C-02, C-05).
- The two onset temperatures agree only roughly and come from different samples (F-04).
- Magnetic peaks are centred near 0.51 to 0.53, not 0.50, without comment (B-02).
- ξ∥ ≳ 80 Å and "one order of magnitude" need width uncertainties; 35 Å and a factor of about 3.5 are safe (B-03, B-06).
- The stated transverse width gives about 11 Å, not 8 ± 1 Å, and the drawn fits are wider than 0.12 r.l.u. (B-04).
- Component shares of 80% and 50% apply to Fig. 2 only; Fig. 1 gives about 62% and 46% (C-06).
- Absolute intensities cannot be checked, and their difference alone does not show anisotropy (C-08, C-09).
- The in-plane L peak is unresolved, so the c-width difference and the explanation built on it are not established (C-12, C-13).
- Ic levels off near 40 ± 11 at high temperature, not zero (D-02).
- The (0,0.5) temperature dependence is only in the supplement (D-03).
- The q = 0 test uses one reflection and no baseline reference; the 0.05 mbarn bound is not derived (D-05, D-06).
- The Hg1201 comparison rests on an upper bound of 1.7 mbarn (D-08).
- The orbital character and exclusion of alternatives are stated more firmly than the cited works show (E-02, E-03); the domain drawings come without a computed structure factor (E-05).
- The resistivity anisotropy rises gradually, not with a sharp 200-250 K onset (F-05).
- Refs. 33 and 34 report q = 0 magnetism, not the charge-order or stripe patterns they are cited to contrast (F-08).

## 6. References

Refs. 22 and 24 support their use. Refs. 17, 23 and 35 support part of it. Refs. 33 and 34 do not support the contrast drawn. Ref. 18, cited with ref. 17 for in-plane isotropy, used a twinned sample and cannot show it. Reference records match except the year of ref. 4; ref. 25 was not checked.

## 7. Methods

Polarization analysis on detwinned crystals is well suited to the question. The gaps are: no uncertainties on fitted positions and widths; incomplete resolution information; comparisons of peak heights across unequal widths; one Bragg reflection for the q = 0 test; absolute calibration not shown; supplement not posted.

## 8. What would settle the open questions

Smallest set for the main findings first.

1. Resolution-corrected integrated intensities at (0.5,0) and (0,0.5), with errors, for each instrument.
2. The supplement: raw spin-flip and non-spin-flip data, flipping ratios, the (0,0.5) temperature scan.
3. A multi-Q survey in this sample with quantitative comparison of loop-current and spin models.
4. Nematic (spin or transport) anisotropy on the same crystals, ideally under a tuning parameter.
5. q = 0 data with a reference reflection and at (0,1,0).
6. One Tc with a susceptibility curve; table of widths, resolutions and lengths.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: peaks at (0.5,0) and (0,0.5) | established |
| B-05: strongly elongated correlations | established |
| C-03: strong anisotropy along a* | established in part |
| D-04: settles below 200-250 K | established |
| E-01: uniaxial orbital magnetic order | established in part |
| F-03: same direction as spin anisotropy | established |
| F-06: missing link to charge nematicity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Critical temperature and doping of the sample | 1 | Contradicted | Minor | High |
| A-02 | Lattice parameters | 1 | Contradicted | Cosmetic | High |
| A-03 | Ortho-II chain order and chain correlation length | 1 | Supported |  | High |
| A-04 | Detwinning fraction | 1 | Supported |  | Medium |
| A-05 | Polarization corrections | 1 | Cannot Evaluate | Minor | High |
| B-01 | A spin-flip peak at both (0.5,0) and (0,0.5) | 2 | Supported |  | Medium |
| B-02 | Peak position | 2 | Partially Supported | Minor | Medium |
| B-03 | Long longitudinal correlation length | 2 | Partially Supported | Minor | Medium |
| B-04 | Transverse correlation length | 2 | Contradicted | Minor | High |
| B-05 | Each q=1/2 response is strongly elongated | 2 | Supported |  | High |
| B-06 | An order of magnitude between the two lengths | 2 | Partially Supported | Minor | Medium |
| B-07 | Isotropy at larger doping | 1 | Supported |  | Medium |
| B-08 | Widths agree between the two experiments | 2 | Partially Supported | Minor | Medium |
| C-01 | Intensity ratio in the HK plane | 2 | Supported |  | Medium |
| C-02 | Intensity ratio from the XYZ experiments | 2 | Partially Supported | Minor | Medium |
| C-03 | Strong anisotropy along a* | 2 | Partially Supported | Major | Medium |
| C-04 | In-plane components equal at both positions | 2 | Supported |  | Medium |
| C-05 | Out-of-plane ratios of 2 and 3 | 2 | Partially Supported | Minor | Medium |
| C-06 | Out-of-plane share of the total | 2 | Partially Supported | Minor | Medium |
| C-07 | Imbalance carried by the out-of-plane component | 2 | Supported |  | Medium |
| C-08 | Magnetic intensity in absolute units | 2 | Cannot Evaluate | Minor | Medium |
| C-09 | Clear anisotropy from the structure factors | 2 | Unsupported | Minor | High |
| C-10 | Intensity at larger doping | 1 | Supported |  | High |
| C-11 | L dependence peaks at zero | 2 | Supported |  | Medium |
| C-12 | Different c-axis widths of the two components | 2 | Unsupported | Minor | Medium |
| C-13 | c-axis widths explain the sample-orientation dependence | 2 | Unsupported | Minor | Medium |
| D-01 | Temperature dependence at (0.5,0,0) | 2 | Supported |  | Medium |
| D-02 | Out-of-plane part vanishes, in-plane part constant | 2 | Partially Supported | Minor | Medium |
| D-03 | Same trends at (0,0.5,0) | 2 | Cannot Evaluate | Minor | High |
| D-04 | Signal settles below about 200-250 K | 2 | Supported |  | Medium |
| D-05 | No q=0 signal | 2 | Partially Supported | Minor | Medium |
| D-06 | Upper bound on q=0 intensity | 2 | Cannot Evaluate | Minor | Medium |
| D-07 | q=0 signal at YBCO6.45 | 1 | Supported |  | High |
| D-08 | Comparison with Hg1201 | 1 | Partially Supported | Minor | High |
| D-09 | The q=1/2 response replaces the q=0 one and grows | 2 | Partially Supported | Major | Medium |
| E-01 | A uniaxial orbital magnetic order | 3 | Partially Supported | Major | Medium |
| E-02 | Orbital character of both signals | 2 | Partially Supported | Minor | Medium |
| E-03 | Only translation-breaking loop currents describe the signal | 2 | Partially Supported | Minor | Medium |
| E-04 | Cluster populations | 2 | Supported |  | Medium |
| E-05 | Anapole domain patterns | 2 | Partially Supported | Minor | Medium |
| F-01 | Pseudogap instabilities | 1 | Supported |  | Medium |
| F-02 | Nematic phase at low doping | 1 | Supported |  | High |
| F-03 | Same direction as the spin anisotropy | 2 | Supported |  | High |
| F-04 | Matching onset temperatures | 2 | Partially Supported | Minor | Medium |
| F-05 | Comparison with resistivity anisotropy | 2 | Partially Supported | Minor | Medium |
| F-06 | A missing link to charge nematicity | 3 | Partially Supported | Major | Medium |
| F-07 | Electronic changes below 8.5% doping | 1 | Supported |  | Medium |
| F-08 | Contrast with ladders and stripes | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. 17, Bounoua et al., Commun. Phys. 5, 268 (2022), arXiv:2111.00525 | full_text | confirmed |
| C-002 | Ref. 18, Bounoua et al., Phys. Rev. B 108, 214408 (2023) | full_text | confirmed |
| C-003 | Ref. 19, Bounoua et al., arXiv:2602.17311 | full_text | confirmed |
| C-004 | Ref. 22, Hinkov et al., Science 319, 597 (2008) | full_text | confirmed |
| C-005 | Ref. 23, Haug et al., New J. Phys. 12, 105006 (2010) | full_text | confirmed |
| C-006 | Ref. 24, Balédent et al., Phys. Rev. B 83, 104504 (2011) | full_text | confirmed |
| C-007 | Ref. 35, Ando et al., Phys. Rev. Lett. 88, 137005 (2002) | full_text | confirmed |
| C-008 | Ref. 33, Bounoua et al., Commun. Phys. 3, 123 (2020) | full_text | confirmed |
| C-009 | Ref. 34, Balédent et al., Phys. Rev. Lett. 105, 027004 (2010) | full_text | confirmed |
| C-010 | Ref. 32, LeBoeuf et al., Phys. Rev. B 83, 054506 (2011) | abstract | confirmed |
| C-011 | Ref. 21, Blanco-Canosa et al., Phys. Rev. B 90, 054513 (2014) | abstract | confirmed |
| C-012 | Ref. 30, Anderson et al., npj Quantum Mater. 10, 93 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material (A-C, Figs. S1-S4) was not available.
- ILL raw data were not opened.
- Widths and values were read or fitted from the drawn curves and figure files; drawn fit curves are not the underlying data fits.
- Refs. 1-16, 20, 25-29 and 31 were not opened (record checks only, ref. 25 not checked); they are background here.
- Refs. 21 and 32 were read at abstract level.
