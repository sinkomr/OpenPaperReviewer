# Review of "Enabling the Ambient Pressure Growth of ScB2 Crystals for AlGaN Power Electronics"

| | |
|---|---|
| Paper | arXiv:2609.36493v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ScB2 crystals pulled at ambient pressure from Sc-rich and B-rich self-flux zones in a laser floating-zone furnace, and proposes them as substrates for AlGaN. The growth itself, the AlB2-type structure, Sc inclusions in Sc-rich material and the lattice match near 50 % Al stand. The claims about crystal quality at boule scale are wider than the evidence: they rest on small regions, rocking curves at unstated positions and a photoemission comparison between differently prepared surfaces. The work function of about 5 eV, given in the abstract, has no data or method anywhere.

**In plain language.** The authors made crystals of scandium diboride without a high-pressure furnace, which appears to work. Parts of the boron-rich crystals look good. The paper does not show that whole crystals are flawless or ready to scale up as chip substrates, and one reported property is given without any measurement.

## 2. What the paper establishes

- Self-flux traveling-solvent growth of ScB2 at ambient pressure (B-01), with the AlB2-type P6/mmm structure (C-01) and lattice constants measured on one crystal of each kind (C-02).
- No extra powder reflections in the B-rich samples between 22 and 60 deg (C-05).
- Sc metal inclusions in Sc-rich material, seen by powder XRD, SEM/EDS and micro-CT (C-06, D-10 in part).
- A lattice match of the a axis to Al0.5Ga0.5N within about 0.25 % (0.00 % for the B-rich crystal; A-02).
- Ambient-pressure growth as an opportunity for scalable manufacture, in that limited sense; no scale-up is shown (F-02).
- A polished (0002) rocking width of 47.7 arcsec against 24 arcsec instrumental width, locally good c-axis orientation (D-04, D-07 in part).

## 3. Main problems

### 3.1 Critical

#### I-1: Work function without data (E-04)

The value of about 5 eV for (11-20) appears in the abstract and results with no spectrum, technique, surface preparation or uncertainty. The XPS methods describe no such measurement, and a text search of the companion preprint [C-002] finds none. The value may be right; it has not been shown. UPS or Kelvin-probe data with a stated method would resolve it.

### 3.2 Major

#### I-2: Boule-scale quality claimed from local measurements (B-03, B-04, D-02, D-03)

"Inclusion-free" 4-5 x 30-50 mm boules, single domain after nucleation and free of grain boundaries, are supported by one polished slice, one EBSD map about 0.4 mm across, one pair of Laue patterns and rocking curves on cut pieces at unstated positions. The paper itself reports a B-rich crust, growth instability and termination (p.7) and voids (Fig. S7). micro-CT was done only on the Sc-rich boule. A single omega-scan peak cannot exclude twist boundaries, sub-boundaries narrower than the peak, or boundaries outside the beam. Tomography and orientation mapping along a whole B-rich boule would settle it.

#### I-3: Rocking curves read as near-perfection (D-06, D-08)

The (10-10) and (20-20) widths, 255 and 132 arcsec, fall as 1/sin(theta) (ratio 1.93 against 2.00). In a Williamson-Hall reading [C-004] that is limited lateral coherence, about 0.2 um, with little tilt, not evidence of long-range periodicity. This is a calculation assuming shared optics and region and no curvature or footprint effect; a (30-30) rocking curve and reciprocal-space map would test it. "Nearly perfect" is not established.

#### I-4: Photoemission comparison confounded (E-01, E-03)

The B-rich surface was cleaved at 60 K; the Sc-rich one was annealed at 600 C and scratched with a blade, and is oxidized. The difference cannot be assigned to the crystals' electronic environment. Core levels averaged over 50 um also cannot show intact layers or a uniform surface potential. Matched surfaces, and LEED or STM, are needed.

#### I-5: Suitability outruns the data (F-01)

Lattice match makes ScB2 a candidate. "Ideal" needs expansion, chemical stability under nitride growth and epitaxy, none tested here (the companion gives expansion and roughness but no AlGaN growth [C-002]).

## 4. Minor and cosmetic points

- Space group printed as P63/mmm (191) in the introduction; it is P6/mmm (A-01).
- SBB c is farther from the literature value than SBS c, against the text; literature constants are in nm, labelled Å (C-03).
- Growth rate 0.2-2 mm/h in the abstract, 1-1.5 mm/h in methods (B-02).
- One asterisked powder peak near 39.6 deg does not fit Sc metal (C-06).
- "Carbides" in the Fig. 6 caption conflicts with the text's binder/polishing explanation (D-10).
- The +omega tail excess is clear in (10-10), marginal in (20-20) (pixel reading of Fig. 5); an omega scan cannot show compressive strain or point defects, and the paper itself hedges the inference (D-05).
- A weak O 1s feature is visible in the cleaved SBB survey (E-02).
- Transport is listed under "this work" but was measured in the companion preprint (E-06); work function does not imply resistivity (E-05); 53 W/mK in the companion is modest (E-07).
- Cited support for Al-polarity and substrate suitability is weak or unread (A-04, A-05); "[31]" on p.11 looks misplaced.
- The ZrB2 comparison gives no numbers (D-09); exclusivity of the prior growth report could not be checked (A-03).
- Cause of crust-driven termination, of the c/a difference and of the Sc loss are inferred (B-05, B-06, C-04); growth axis and SBS alignment are shown on limited data (C-07, D-01, D-04, D-07).
- The phase diagram in Fig. 2a has no source; no data statement or CIF.
- No suggestion that the other borides named were tried (F-03).

## 6. References

The record of every reference with an identifier that was looked up matched. The companion preprint supports the resistivity but contains no work function. Ref. 24 confirms the lattice constants (abstract only). Refs. 18, 22 and 26 could not be read. The abstracts of refs. 14, 15 and 25 do not address the statements they are cited for; full texts were not read, so no negative citation verdict is given.

## 7. Methods

Growth and structure determination are sound in outline, and the multi-technique detection of Sc inclusions is good practice. Gaps: no run statistics; SBB not refined; rocking curves without stated positions, mapping or order analysis; EBSD along one direction on small areas; unmatched XPS surfaces; no work-function method; no data deposit.

## 8. What would settle the open questions

Smallest set for the Critical finding: the work-function measurement and method.

1. UPS or Kelvin-probe data for (11-20).
2. Rocking curves of (10-10), (20-20), (30-30) on one spot and reciprocal-space maps.
3. Tomography and orientation mapping along a whole B-rich boule.
4. XPS on identically prepared surfaces; LEED.
5. SBB structure refinement with occupancies and composition along the boule.
6. An AlGaN growth trial.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: lattice match to 50 % Al | established |
| B-01: ambient-pressure growth | established |
| B-03: inclusion-free large boules | established in part |
| B-04: three challenges resolved | established in part |
| C-01: P6/mmm structure | established |
| C-02: lattice constants | established |
| D-02: B-flux single domain | established in part |
| D-03: free of grain boundaries | established in part |
| D-08: nearly perfect crystals | established in part |
| E-01: superior XPS environment | established in part |
| E-04: work function about 5 eV | not established |
| F-01: ideal substrate candidate | established in part |
| F-02: scalable manufacturing route | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | literature lattice and space group | 1 | Contradicted | Cosmetic | High |
| A-02 | lattice match to 50 % Al | 1 | Supported | none | High |
| A-03 | only one prior growth report | 1 | Cannot Evaluate | Minor | Low |
| A-04 | Sc termination and Al polarity | 2 | Unsupported | Minor | Medium |
| A-05 | diborides and carbides as substrates | 1 | Partially Supported | Minor | Medium |
| B-01 | ambient-pressure growth | 2 | Supported | none | High |
| B-02 | growth rate range | 1 | Partially Supported | Minor | High |
| B-03 | inclusion-free 4-5 x 30-50 mm boules | 2 | Partially Supported | Major | High |
| B-04 | three challenges resolved | 2 | Partially Supported | Major | High |
| B-05 | stoichiometric melt tests | 1 | Partially Supported | Minor | Medium |
| B-06 | crust causes termination | 2 | Partially Supported | Minor | Medium |
| C-01 | AlB2-type P6/mmm structure | 1 | Supported | none | High |
| C-02 | measured lattice constants | 1 | Supported | none | Medium |
| C-03 | SBB closer to literature | 1 | Contradicted | Minor | High |
| C-04 | c/a and defect chemistry | 2 | Partially Supported | Minor | Medium |
| C-05 | SBB single phase | 1 | Supported | none | High |
| C-06 | Sc inclusions in SBS | 1 | Partially Supported | Minor | Medium |
| C-07 | native growth along [100] | 1 | Partially Supported | Minor | Medium |
| D-01 | SBS domains aligned | 1 | Partially Supported | Minor | Medium |
| D-02 | SBB single domain | 2 | Partially Supported | Major | High |
| D-03 | free from grain boundaries | 2 | Partially Supported | Major | High |
| D-04 | rocking-curve widths | 2 | Partially Supported | Minor | Medium |
| D-05 | tail asymmetry and point defects | 2 | Unsupported | Minor | Medium |
| D-06 | narrow (20-20) and periodicity | 2 | Unsupported | Major | Medium |
| D-07 | polishing and surface roughness | 2 | Partially Supported | Minor | Medium |
| D-08 | nearly perfect crystals | 2 | Partially Supported | Major | High |
| D-09 | comparison with ZrB2 | 2 | Cannot Evaluate | Minor | Low |
| D-10 | SBB composition uniform | 1 | Partially Supported | Minor | High |
| E-01 | superior XPS environment | 2 | Partially Supported | Major | High |
| E-02 | only Sc and B | 1 | Partially Supported | Minor | Medium |
| E-03 | layers intact and uniform potential | 2 | Unsupported | Major | High |
| E-04 | work function about 5 eV | 2 | Unsupported | Critical | High |
| E-05 | work function implies conductivity | 2 | Partially Supported | Minor | High |
| E-06 | transport measured in this work | 1 | Partially Supported | Minor | High |
| F-01 | ideal substrate candidate | 2 | Partially Supported | Major | High |
| F-02 | scalable manufacturing | 2 | Supported | none | Medium |
| F-03 | other borides | 2 | Unsupported | Minor | High |
| E-07 | transport may improve Baliga figure | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. Levchenko et al., doi:10.1016/j.jssc.2006.05.022 | abstract | confirmed |
| C-002 | M. Chandrashekhar et al., arXiv:2609.24856 | full_text | confirmed |
| C-003 | J. Z. Domagala et al., arXiv:1603.00793 | full_text | confirmed |
| C-004 | B. K. Barick et al., arXiv:1706.07920 | full_text | confirmed |
| C-005 | K. Kubota et al., doi:10.1063/5.0323168 | abstract | confirmed |
| C-006 | M. Dahlqvist and J. Rosen, doi:10.1016/j.mtla.2022.101629 | abstract | confirmed |
| C-007 | E. N. Crites et al., doi:10.1021/acs.cgd.6c00364 | abstract | confirmed |
| C-008 | H. Zhai, doi:10.1039/C9TC02095K | abstract | confirmed |
| C-009 | Q. Wang, doi:10.1088/1361-648X/ab439e | abstract | confirmed |
| C-010 | P. H. Mayrhofer et al., doi:10.1063/1.1887824 | abstract | confirmed |
| C-011 | W. A. Phelan et al., doi:10.1038/srep20860 | abstract | confirmed |
| C-012 | K. Hori, doi:10.1016/j.jcrysgro.2007.09.040 | metadata | unverified |
| C-013 | S. Kawamichi et al., doi:10.1016/j.jcrysgro.2006.10.030 | metadata | unverified |
| C-014 | P. Peshev, doi:10.1016/0025-5408(70)90017-6 | metadata | unverified |
| C-015 | D. M. Roberts et al., doi:10.1103/PRXEnergy.3.033007 | abstract | confirmed |
| C-016 | H. Kinoshita et al., doi:10.1143/JJAP.42.2260 | abstract | confirmed |

## Appendix C: Limits of this review

- Publisher pages were blocked; refs. 12, 13, 18, 22, 24 (beyond abstract), 26 and 38 and most background references were not read.
- No CIF or raw data; rocking-curve widths and asymmetry were read from the rasterised figure.
- No independent search established whether earlier ambient-pressure ScB2 growth exists.
- Core checklist benchmark sources are not cited here and were not opened.
