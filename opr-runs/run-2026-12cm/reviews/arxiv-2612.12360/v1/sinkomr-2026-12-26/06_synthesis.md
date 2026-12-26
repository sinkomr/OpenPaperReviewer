# Review of "Evidence for Size-Induced Ferroelectricity in Antiferroelectric DyScO3"

| | |
|---|---|
| Paper | arXiv:2612.12360 v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that thinning DyScO3 turns it from an antiferroelectric Pnma phase into a ferroelectric R3c-like phase, seen in a focused-ion-beam lamella, in films on SrTiO3 and in DFT, and it derives a very large energy-storage density from this. What holds: a thinned lamella contains a second region without the antiparallel Dy pattern of the first; films of 2 and 5 nm show written PFM contrast that lasts an hour; DFT finds a polar R3c state lower in energy than Pnma in slabs of 4-10 unit cells. What does not: antiferroelectricity is never demonstrated, the R3c assignment is not established, the "measured" polarization is computed from a scaling law for another crystal symmetry, and the energy-storage figures are built from an assumed switching field. The single most important reason is that no experiment shows DyScO3 switching from an antipolar to a polar state under a field.

**In plain language.** The authors thinned an insulating oxide and saw its atomic arrangement change, and very thin layers responded to voltage in a way that ferroelectrics do (other effects can do so too). They did not show that the material is an antiferroelectric, and they did not measure how much charge or energy it can hold. The large energy numbers come from a drawn curve, not from a test.

## 2. What the paper establishes

- The two lamella regions differ in projected periodicity: half-order reflections are present in one and weak or absent in the other (B-01).
- The alternating Dy-Dy bond angle of about ±7° in region 1 dies away across the boundary (B-02).
- bp/cp is about 1% larger in region 2 than in region 1 of the same image; the absolute values are not reliable (B-03).
- An EELS onset near 6 eV persists in region 2 (B-05; values in B-04 with caveats).
- Films of 2 and 5 nm show clear written-domain PFM contrast that 15 nm films do not (E-02, E-03).
- In the computed slabs both Pnma terminations gain energy monotonically as they thin (D-01), and R3c lies below Pnma from 4 to 10 unit cells (D-02).
- The quoted breakdown formula agrees with the published relation for insulators, as an ideal bound (G-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Antiferroelectricity is not demonstrated (H-02, H-03, A-01, F-03, F-01)

An antiferroelectric is conventionally recognised by a ferroelectric phase induced by an applied field, with a double loop. No field experiment on DyScO3 shows this. The paper suggests the loop is out of reach because the switching field exceeds the breakdown field (p. 4). Toledano and Guennou (arXiv:1601.05687) do argue that the loop may be latent, but their symmetry-based definition needs a transition between non-polar phases, which the paper says bulk DyScO3 does not have (p. 4). A size-driven change to a polar phase is not a field-induced one, and the polar phases are themselves not established (I-2, I-7). The argument instead runs from antiparallel cation shifts (shared with ordinary tilted Pnma dielectrics) and from a double loop in LaScO3 containing 15% BaTiO3, while pure LaScO3 is linear (Fig. S13a). The structural figure cited for disorder in that ceramic is not in the supplement: SI Fig. S14 is LaAlO3, and cited Figures S15 and S16 do not exist. The family-wide statement for R = La-Dy inherits the gap. **Would resolve it:** field-induced switching (I-E peaks or a double loop) in DyScO3 or lightly doped DyScO3 with the phases identified.

#### I-2: Region 2 is not identified as a ferroelectric R3c phase (B-12, B-11, B-03)

*Fact (from the paper):* the assignment uses one zone axis, the loss of half-order spots, diagonal Dy-Sc offsets in one image, and an axis angle of "~87.4°". No rhombohedral oxygen-tilt pattern is shown. *Fact (source):* bulk orthorhombic DyScO3 has a pseudocubic angle of 87.19° between the two axes perpendicular to its in-phase axis (arXiv:2307.12651). *Hypothesis (this review):* region 2 could be a Pnma domain viewed along its in-phase axis, where the two Dy layers overlap, the columns do not zigzag and half-order contrast is weak. This does not by itself explain the diagonal Dy-Sc offset, which would then need specimen tilt in the bent foil; tilt is known to move apparent column positions (doi:10.1016/j.ultramic.2015.10.008, abstract, mainly ABF). The hypothesis would be ruled out by diffraction of region 2 along a second axis showing R3c tilts and no orthorhombic reflections. The image metrology is also unreliable at the level used: spacings of 4.09-4.24 Å against a bulk 3.954 Å, and bp/cp = 1.025 in region 1 where 1.00 is expected. **Would resolve it:** tilt-series or precession electron diffraction of region 2, and displacement maps with measured tilt.

#### I-3: The polarization was not measured (C-05, C-03)

The abstract says ~65.4 µC cm⁻² is an experimental measurement. Section 2.1 obtains it from P² = λ(c/a − 1), calibrated on tetragonal PbTiO3, with c/a replaced by bp/cp from the STEM image: 87 × sqrt(0.0362/0.064) = 65.4. The same formula gives 54.7 for region 1, and zero for the paper's own DFT R3c cell (bp/cp = 1.0), whose computed P is 51.8. No switching current or loop was measured on DyScO3. The other image-based estimates (56.9, 112.5) contain arithmetic errors; corrected they are 63.3 and 95.5 (section 4). The closeness of 63.3 to 65.4 does not make either a measurement: the ABF conversion states no charges, assumes a third component from a projection, and uses offsets not separated from tilt. **Would resolve it:** switched-charge (PUND) measurement on the films.

#### I-4: The energy-storage values are constructed, not limits (G-03, G-05, G-02, G-06)

The DyScO3 P-E curves are drawn: assumed permittivity, P_max = 65.4, a slope borrowed from PbZrO3, no loss, and a switching field placed at about 0.7 of each chosen maximum field. For a lossless switching loop,

U_e ≈ E_sw × P_max + (small linear part)

with dU_e/dE_sw ≈ 0.65 C m⁻² ≈ 65 J cm⁻³ per MV cm⁻¹ (calculation). At 7 MV cm⁻¹ a linear dielectric with εr = 15-30 stores 33-65 J cm⁻³, and the rectangle P_max × E_m is 458 J cm⁻³; the quoted 299.8 can be moved anywhere between these by the choice of E_sw. The slope of 41.2 J cm⁻² MV⁻¹ follows from scaling E_sw with E_m, and is compared with a trend line through measured relaxor films to give "1.13 times". The text (p. 12) and the Fig. 5 caption state the ideal-efficiency and insulation assumptions, but the switching field is not justified and the abstract and conclusion compare the result with measured devices. **Would resolve it:** a measured or first-principles critical field and polarization for DyScO3, with the uncertainty carried into U_e, or presentation as an illustration without ranking.

### 3.2 Major

#### I-5: A size-driven transition in the lamella is not established (H-01, B-06, B-07, B-08, B-09)

The two regions are 26.7 and 25.0 nm thick on average (Fig. S5), a difference of 1.7 nm, and the paper also invokes release of mechanical constraint, tested by one qualitative comparison. The "ferrielectric" asymmetry of region 1 (about 20 against 29 pm) comes from one image with no tilt control or thick reference. SHG on a second lamella shows a signal above its surroundings, without a bulk reference, power law or spectrum; a normal-incidence polar plot repeats every 180° for any crystal, so its two lobes show no polar sense. The onset thickness also differs widely: ~30 nm here, "~10 nm" quoted from earlier work whose abstract says ≈5 nm, and below 10 nm in the films. What survives: thin DyScO3 shows changes worth pursuing. **Would resolve it:** one wedge with measured thickness and tilt, analysed from thick to thin.

#### I-6: DFT does not reach the thickness of the lamella (D-03)

Read from Fig. 3k, E(R3c) − E(Pnma 100) is about −0.14 to −0.05 eV/f.u. from 4 to 10 unit cells, so R3c is favoured there, as the paper says, and +0.17 eV/f.u. in bulk. No slab between 10 cells and bulk was computed, so where the order reverses is not established; the lamella is about 63 cells (25 nm). A 1/N approach to the bulk value would favour Pnma at that thickness, but the four slab points do not follow one such law, so this is an indication only (this review). The films of 2-5 nm are within or near the computed range. Terminations and electrostatic boundary conditions are not stated. **Would resolve it:** slabs with defined terminations up to the experimental thickness, or a justified crossover.

#### I-7: The film results do not yet show ferroelectricity or the film structures (E-04, E-06, E-07)

Written contrast and hour-long retention are real observations, but charge injection and electrostatic forces can produce both, and loops too (arXiv:1701.01128; doi:10.1021/acsnano.5b02227, abstract). ±7 V across 2-5 nm is 14-35 MV cm⁻¹ if dropped entirely across the film. The 2 nm LaAlO3 film without written contrast is a useful comparison, and KPFM before imaging and resonance tracking are reported. No substrate control, post-writing potential map, off-field loop statement or drive dependence is given. The coercive-voltage trend has no error bars, replicates or fitted law, and loops are not shown for 15 and 30 nm. The R3c and ferrielectric labels for films rest on images with drawn overlays and no displacement analysis. **Would resolve it:** PUND on capacitors; KPFM of written areas; off-field, drive-dependent loops; fitted displacement maps.

#### I-8: The substrate puts DyScO3 in compression (D-05)

The paper chose SrTiO3 as a tensile substrate that favours the larger R3c cell. SrTiO3 (3.905 Å) is smaller than DyScO3 (pseudocubic 3.95 Å): the mismatch is about −1.1% (calculation). The reverse system, SrTiO3 on DyScO3, is under 0.94% tension (arXiv:cond-mat/0609585). Compressive strain is therefore a competing cause of film behaviour that is not considered. **Would resolve it:** reciprocal space maps, and films on a substrate with a different mismatch.

## 4. Minor and cosmetic points

- A-02: the cited abstract gives a critical thickness of ≈5 nm, not ~10 nm.
- B-04: bandgaps are read at a sloping-line/baseline crossing, not the energy-loss axis as written; no uncertainties.
- B-10: two SHG lobes are required by parity.
- C-01: no uncertainty on the 38.2 pm vector.
- C-02: 2.5 × 38.2 = 95.5, not 112.5 (112.5 follows from a third component equal to δz).
- C-04: the stated components give 63.3, not 56.9.
- D-04: Fig. S7a gives 3.5-4.9% volume difference, not ~5.4%.
- E-01: AFM flatness does not establish crystal quality; no XRD or thickness calibration.
- E-03: the 10 nm loop still shows amplitude and a phase step.
- E-05 (cosmetic): hysteresis diminishes with increasing, not decreasing, thickness.
- E-08: structures of films ≥10 nm are asserted, not shown.
- E-09: LaAlO3 "prominent responses" in the text against no written contrast in Fig. S14; ref. 49 concerns plasma-treated manganites.
- F-02: one double-loop-like trace, one polarity; the S13c legend labels appear swapped.
- G-04: 557.4 J cm⁻³ uses the incorrect 112.5.
- H-04: device outlook without device measurements.
- Also: both legend entries in Fig. 3d read δy; the venue of ref. 41 is mis-stated; refs. 4 and 22 are the same work.

## 6. References

Supports in part: ref. 18 (symmetry breaking on thinning, different critical thickness), ref. 24 (size-induced AFE-FE in NaNbO3), ref. 11 (size effect; the doping-window use could not be confirmed), ref. 41 (formula, read second-hand). Could not access well enough to judge: refs. 37 (the 2.5 coefficient), 38 (PbTiO3 values), 42 (PbZrO3 slope), 49 (LaAlO3 use). All 54 checked bibliographic records exist; one has a naming and venue discrepancy (ref. 41).

## 7. Methods

Sound: atomic-resolution imaging with stated fitting method and simulations of the reference phase; EELS thickness map; PFM with resonance tracking, retention series and a comparison film; DFT settings stated. Gaps: no STEM calibration, scan-distortion or tilt control; phase assignment from one zone axis; no PFM artefact tests; SHG without reference; slab terminations unstated; energy storage from an assumed loop; ceramics without phase analysis; sample counts not given.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1-3):

1. Switched-charge and I-E measurements on DyScO3 capacitors (ultrathin film with bottom electrode), across thickness, to test for field-induced switching and to measure P.
2. Diffraction of lamella region 2 along at least two zone axes.
3. A measured or computed critical field before any U_e is quoted or ranked.

Then:

4. One tilt-mapped wedge lamella with thickness from thick to thin.
5. PFM controls (KPFM, off-field loops, bare substrate) and XRD of the films.
6. DFT crossover thickness with stated terminations.
7. The missing supplementary figure and corrected numbers.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| H-01: size-induced AFE to R3c-like FE transition in crystals and films | established in part |
| B-12: region 2 is R3c-like | not established |
| E-04: films below 10 nm are ferroelectric | established in part |
| C-05: polarization ~65.4 µC cm⁻² experimentally measured | contradicted |
| G-03: U_e limit 299.8 J cm⁻³ at 7 MV cm⁻¹ | not established |
| G-05: slope 1.13 times the best relaxors | not established |
| H-02: DyScO3 is a new antiferroelectric | not established |
| H-03: RScO3 family is a new type of antiferroelectric | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | RScO3 tends to be antiferroelectric | 3 | Unsupported | Major | Medium |
| A-02 | Earlier result: critical thickness ~10 nm | 1 | Partially Supported | Minor | Medium |
| B-01 | Two regions with different FFTs | 2 | Supported | none | Medium |
| B-02 | Dy-Dy bond angle and lattice rotation | 1 | Supported | none | High |
| B-03 | Tetragonality rises across the boundary | 2 | Partially Supported | Major | Medium |
| B-04 | Bandgaps from EELS | 1 | Partially Supported | Minor | Medium |
| B-05 | Wide gap preserved | 1 | Supported | none | Medium |
| B-06 | Mechanical constraint drives the transition | 2 | Unsupported | Major | Medium |
| B-07 | Asymmetric Dy shifts in region 1 | 3 | Partially Supported | Major | Medium |
| B-08 | Ferrielectric phase near 30 nm | 3 | Unsupported | Major | Medium |
| B-09 | SHG shows a nonpolar-to-polar transition | 3 | Unsupported | Major | Medium |
| B-10 | Two-lobe pattern as asymmetry | 1 | Unsupported | Minor | High |
| B-11 | Collective polar Dy shifts in region 2 | 3 | Partially Supported | Major | Medium |
| B-12 | Region 2 is R3c-like | 3 | Unsupported | Critical | Medium |
| C-01 | Dy displacement vector in region 2 | 1 | Partially Supported | Minor | Medium |
| C-02 | Polarization of 112.5 µC/cm2 | 2 | Contradicted | Minor | High |
| C-03 | Polarization 65.4 from tetragonality | 2 | Unsupported | Major | High |
| C-04 | Polarization 56.9 from ABF | 2 | Contradicted | Minor | High |
| C-05 | 65.4 µC/cm2 experimentally measured | 2 | Contradicted | Critical | High |
| D-01 | Pnma slab energy rises when thinner | 1 | Supported | none | High |
| D-02 | R3c favoured at nanometre thickness | 2 | Supported | none | Medium |
| D-03 | DFT corroborates experiment | 2 | Partially Supported | Major | Medium |
| D-04 | Volume inflation of 5.4% | 1 | Contradicted | Minor | High |
| D-05 | SrTiO3 gives tensile strain | 1 | Contradicted | Major | High |
| E-01 | Films are flat and high quality | 1 | Partially Supported | Minor | High |
| E-02 | Piezoresponse in films below 10 nm | 2 | Supported | none | Medium |
| E-03 | No signal at 10 nm and above | 2 | Partially Supported | Minor | Medium |
| E-04 | Films below 10 nm are ferroelectric | 3 | Partially Supported | Major | Medium |
| E-05 | Hysteresis trend with thickness, as worded | 1 | Contradicted | Cosmetic | High |
| E-06 | Inverse-size scaling law of Ec | 2 | Partially Supported | Major | Medium |
| E-07 | 2 nm R3c and 5 nm ferrielectric films | 3 | Unsupported | Major | Medium |
| E-08 | Thicker films stay antiferroelectric | 2 | Unsupported | Minor | High |
| E-09 | LaAlO3 only undergoes AFD-FD transition | 2 | Unsupported | Minor | Medium |
| F-01 | Doping disrupts antipolar order | 2 | Cannot Evaluate | Major | High |
| F-02 | Double loops in modified LaScO3 | 2 | Partially Supported | Minor | Medium |
| F-03 | LaScO3 ceramics show DyScO3 is AFE | 3 | Unsupported | Major | High |
| G-01 | Breakdown field up to 19.7 MV/cm | 1 | Supported | none | Medium |
| G-02 | Emulated Ue values at 3, 5, 7 MV/cm | 2 | Unsupported | Major | High |
| G-03 | Ue limit 299.8 J/cm3 at 7 MV/cm | 2 | Unsupported | Critical | High |
| G-04 | Doubled Ue with P = 112.5 | 2 | Unsupported | Minor | High |
| G-05 | Scaling coefficient 1.13 times that of relaxors | 3 | Unsupported | Critical | High |
| G-06 | Outperforms nearly all reported data | 3 | Unsupported | Major | High |
| H-01 | Size-induced AFE to FE transition | 3 | Partially Supported | Major | Medium |
| H-02 | DyScO3 is a new antiferroelectric | 3 | Unsupported | Critical | High |
| H-03 | RScO3 family as new antiferroelectrics | 3 | Unsupported | Critical | High |
| H-04 | Route to devices and new AFEs | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lichtensteiger, arXiv:2307.12651 | full_text | confirmed |
| C-002 | Vasudevarao et al., arXiv:cond-mat/0609585 | full_text | confirmed |
| C-003 | Chen et al., doi:10.1002/adma.202413708 | abstract | confirmed |
| C-004 | Zhou et al., doi:10.1016/j.ultramic.2015.10.008 | abstract | confirmed |
| C-005 | Jones and Nellist, doi:10.1017/S1431927613001402 | abstract | confirmed |
| C-006 | Vasudevan, arXiv:1701.01128 | full_text | corrected |
| C-007 | Balke et al., doi:10.1021/acsnano.5b02227 | abstract | confirmed |
| C-008 | Toledano and Guennou, arXiv:1601.05687 | full_text | corrected |
| C-009 | Zeng, arXiv:1307.6358 | full_text | confirmed |
| C-010 | Xu et al., doi:10.1002/adma.202210562 | abstract | confirmed |
| C-011 | Mani, doi:10.1103/PhysRevLett.115.097601 | abstract | confirmed |
| C-012 | Wei et al., doi:10.1126/sciadv.adx3747 | abstract | confirmed |
| C-013 | Wei et al., doi:10.1021/acsami.6b13821 | abstract | confirmed |
| C-014 | Nelson et al., doi:10.1021/nl1041808 | abstract | unverified |
| C-015 | Liu et al., doi:10.1038/s41467-025-58267-7 | full_text | confirmed |
| C-016 | Wang, doi:10.1109/ICMEL.2006.1651032 | abstract | confirmed |
| C-017 | Yao et al., doi:10.1002/adma.202206541 | abstract | confirmed |

## Appendix C: Limits of this review

- Publisher and repository hosts were refused by the session network; refs. 11, 18, 24, 38, 42 were read as abstracts only and ref. 37 is unverified.
- The SrTiO3 lattice constant 3.905 Å is a standard value recalled by the reviewer; the direction of the mismatch is checked against C-002.
- Values from figures were read from the embedded images; reading uncertainties are stated where a finding depends on them.
- No raw images, PFM data or DFT files were available. Cited Figures S15 and S16 and the disorder data are absent.
- The benchmarks for SHG and DFT practice are unverified judgement.
- Phase 7 (fresh context) checked the review's numbers, quotations and sources; the log is 07_verification.md.
