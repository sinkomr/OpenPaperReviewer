# Review of "Optimised growth of epitaxial D019 Mn3Ge(0001) thin films via single target sputtering"

| | |
|---|---|
| Paper | arXiv:2610.34736v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that D019 Mn3Ge(0001) films can be made from a single Mn5Ge target on Ru-buffered sapphire by depositing tetragonal D022 at 250 C and annealing at 500 C, and that their magnetisation shows preserved non-collinear antiferromagnetic order. The growth and the structural transition are well supported. The magnetic conclusion is not. The high-field slope of the plotted loops is about 25-40 times that of bulk Mn3Ge single crystals, the substrate subtraction behind it is not described, and the contrast with "saturating" films from other groups rests, for the one such source that could be read, on curves with a linear background deliberately removed. "Optimised" and "ultra-high quality" have no series or benchmark behind them.

**In plain language.** The authors show how to make a thin crystal film of a magnetic material, and the structural pictures support that it has the intended crystal form. Their magnetic measurements do not show what they are said to show: the signal is far larger at high fields than in good bulk crystals, and the paper does not show how the much larger signal of the supporting wafer was removed.

## 2. What the paper establishes

- A c-oriented D019 film epitaxial on Ru/c-sapphire after annealing (A-04, B-09, C-01), shown by RHEED, XRD, phi-scans and atomic-resolution STEM.
- An annealing-induced D022 to D019 transition from a single Mn5Ge target (A-04), with smoother and more uniform films afterwards (C-01, C-02).
- Mn and Ge diffuse below the Ru, and the capped film shows little oxygen (C-07, C-08).
- The D022 films are unsaturated at 7 T, as expected for a tilted hard-magnet axis (D-01, D-02).
- The D019 loops rise linearly to 7 T with a larger low-field step in plane (E-07, E-09).

Done well: two independent structural probes of each phase, simulation overlays, class-correlation analysis of 4D-STEM data, and XRR parameters tabulated in full.

## 3. Main problems

### 3.1 Critical

#### I-1: The magnetisation does not show preserved non-collinear order (E-08, E-13, E-06)

Calculation: Figs. 5b and S12 give a slope of 37-41 emu/cm3/T, or 0.21-0.24 μB/f.u./T, and about 1.56 μB/f.u. at 7 T. Bulk single crystals give about 0.006-0.008 μB/f.u./T and about 0.055 μB/f.u. at 5 T [C-001, C-002], against about 1.1 for the film. For field along c the excess is about 15-20 times. The paper calls its loops consistent with bulk; its Sec. IV says the measured magnetisation is "larger" than bulk, without a size or a cause. Absence of saturation of such a term does not show the order. The Mn3Ge film study cited for saturation [C-004] obtained its saturating curve "by subtracting a linear background from the raw magnetometry data": the same shape as bulk after the same step. The closing contrast is with films of related antiferromagnets (Mn3Sn, Mn3Ga), and only the abstracts of those two studies were reached [C-013, C-014].

Hypothesis, not established: incomplete substrate subtraction. Assuming 0.5 mm sapphire, the substrate slope is about 7 times the film's, so a 15% error would equal the whole linear term. It would be falsified by a blank Ru/sapphire measurement subtracted on an area-matched basis that leaves the slope unchanged. Other candidates are paramagnetic or disordered Mn-rich material [C-010].

### 3.2 Major

#### I-2: Magnetic order, moment and Néel temperature are stated more firmly than shown (E-01, E-02, E-04)

A weak moment compatible with the triangular structure is seen, but no transport or diffraction signature of the order (E-01). The value 0.0086 µB/Mn reproduces from 4.5 emu/cm3, yet ±0.0002 omits the volume, and the paper's thicknesses run from 31.5 to about 43 nm (E-02). The 291 K onset is observed on one curve; bulk orders near 380 K [C-001, C-002] and thicker epitaxial films still have a moment at 300 K [C-004], so calling it TN of D019 Mn3Ge needs evidence (E-04).

#### I-3: "Optimised" and "ultra-high quality" are not demonstrated (A-01, A-02, A-05, C-05)

The D019 films are made, but one recipe is shown, with no series, replicate count or direct-growth control. The only quality number is a 0.92 nm XRR roughness from a fit whose Mn3Ge density, 8.2 g/cm3, is 12% above the X-ray density of about 7.35 g/cm3. Epitaxial D019 on the same template was already grown directly by co-sputtering [C-004], so the claim that the D022 step enables the quality needs a comparison.

## 4. Minor and cosmetic points

- A-03: "entirely" D022(112) conflicts with the reported polycrystalline regions.
- A-06, A-07: prior-work contrasts could not be checked. A-08: no time saving is quantified.
- B-01: RHEED relation d = a√2 is inverted. B-02: azimuth and indexing not stated.
- B-03: D022(112) and D019(0002) nearly coincide (d = 2.150 and 2.154 Å), so the 0.1 deg shift does not identify the phases. B-04: other phases are not excluded.
- B-05: c(D022) uncertainty is about ±0.035 Å. B-06: caption's 7.57 Å should be about 7.23 Å. B-07: positions give 4.31, not 4.30 Å.
- B-08: plotted peak width gives about 33 nm, not 40.4 nm, without a stated correction. B-10: six peaks do not show magnetic coherence.
- C-03: origin of extra spots untested. C-04: XRR density unphysical. C-06: EDX quantification not stated.
- D-03: tilt angle is 53.5 deg, not 58.4 deg; Eq. (2) exceeds 1. D-04, D-05: explanations for D022 soft component and small moment are untested.
- E-03: 0.0086 is not equal to 0.007 within the quoted error, and the offset 0.020 is about three times bulk.
- E-05: attributing the lower onset to thickness is not supported by any thickness series.
- E-10: exchange bias is about 3.7 mT; 8 mT is the separation of the two loop centres. E-12: coupling origin is not shown.
- E-11: the exchange bias does not evidence clean non-collinear order; the cited bulk work attributes it to ferrimagnetic clusters [C-006].
- F-01: the cited theory gives zero spin Hall current along c, the usual bilayer direction for (0001) films.
- F-02 (cosmetic): D022 also has desirable properties.
- The reference list has a placeholder URL at [20]; no data or code location is given.

## 6. References

Read in full (as preprints): [2], [3], [5], [7], [31]; [23] by searched passages. [7] does not support the saturation contrast; [5] supports the spin Hall statement only for in-plane geometry; [31] attributes exchange bias to ferrimagnetic clusters. Abstract only: [9], [13], [14], [28], [29]. Not reached: [12], [26]. Record check: [19] carries a registered correction and [24] an addendum; no verdict rests on either.

## 7. Methods

Structural methods are largely sound, with gaps in uncertainty and calibration reporting (Topics 2, 3). Magnetometry lacks a blank, a subtraction procedure and a stated volume (Topic 4). Film thickness is inconsistent across measurements (Topic 5). Exchange bias lacks a definition and reference loop (Topic 6). No data location (Topic 7).

## 8. What would settle the open questions

1. Blank Ru/sapphire loops, raw data and the subtraction procedure (smallest set for I-1, with item 2).
2. A table of specimens, areas and thicknesses used to normalise M.
3. Anomalous Hall loops to 400 K with in-plane field.
4. A growth and anneal series with rocking curves and AFM, and a directly grown D019 control.
5. A bounded XRR refit and corrected values (Eq. 2, Fig. 1 caption, exchange bias).
6. Zero-field-cooled and temperature-dependent exchange-bias loops.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: ultra-high-quality D019 from Mn5Ge | established in part |
| A-02: optimised growth | established in part |
| A-04: D022 to D019 on annealing | established |
| E-01: non-collinear AFM order confirmed | established in part |
| E-02: 0.0086 µB/Mn | established in part |
| E-04: TN 291 K | established in part |
| E-07: no saturation at high field | established |
| E-08: preserved order, unlike other films | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | D019 films of ultra-high quality from a Mn5Ge target | 2 | Partially Supported | Major | High |
| A-02 | Optimised growth | 2 | Partially Supported | Major | High |
| A-03 | As-grown films entirely D022(112) | 2 | Partially Supported | Minor | High |
| A-04 | D022 to D019 transition on annealing | 2 | Supported | — | High |
| A-05 | Quality enabled by the D022 intermediate | 2 | Unsupported | Major | High |
| A-06 | Prior single-target films were mixed phase or orientation | 1 | Cannot Evaluate | Minor | Low |
| A-07 | Transition is the reverse of that on STO | 1 | Cannot Evaluate | Minor | Low |
| A-08 | Single target is time-efficient | 1 | Unsupported | Minor | High |
| B-01 | As-grown RHEED in-plane lattice constant | 1 | Partially Supported | Minor | High |
| B-02 | Annealed RHEED in-plane lattice constant | 1 | Partially Supported | Minor | Medium |
| B-03 | XRD shift as sign of the transition | 1 | Partially Supported | Minor | High |
| B-04 | No other phases in XRD | 1 | Partially Supported | Minor | Medium |
| B-05 | D022 c lattice parameter | 1 | Partially Supported | Minor | High |
| B-06 | Figure caption's D022 out-of-plane parameter | 1 | Contradicted | Minor | High |
| B-07 | D019 c lattice parameter | 1 | Partially Supported | Minor | High |
| B-08 | Coherence length over the whole thickness | 1 | Partially Supported | Minor | Medium |
| B-09 | Hexagonal epitaxy from phi-scans | 2 | Supported | — | High |
| B-10 | Domain phase relationship enables long-range order | 2 | Unsupported | Minor | High |
| C-01 | Microstructure before and after anneal | 1 | Supported | — | Medium |
| C-02 | Grain growth on annealing | 1 | Supported | — | Medium |
| C-03 | Incommensurate superstructure | 2 | Unsupported | Minor | Medium |
| C-04 | XRR thickness and roughness | 1 | Partially Supported | Minor | Medium |
| C-05 | Exceptional quality demonstrated | 2 | Partially Supported | Major | High |
| C-06 | Mn:Ge ratio 3.4 | 1 | Partially Supported | Minor | Medium |
| C-07 | AlOx cap prevents oxidation | 1 | Supported | — | Medium |
| C-08 | Interdiffusion below the Ru | 1 | Supported | — | High |
| D-01 | D022 loops unsaturated to 7 T | 1 | Supported | — | Medium |
| D-02 | Non-saturation expected from tilted easy axis | 1 | Supported | — | Medium |
| D-03 | Easy axis 58.4 deg from the normal | 1 | Contradicted | Minor | High |
| D-04 | Soft component from polycrystalline regions | 2 | Unsupported | Minor | Medium |
| D-05 | Small D022 moment and coercivity from excess Mn | 2 | Unsupported | Minor | Medium |
| E-01 | Non-collinear AFM order confirmed | 2 | Partially Supported | Major | High |
| E-02 | Zero-field magnetisation 0.0086 µB/Mn | 2 | Partially Supported | Major | High |
| E-03 | Agreement with bulk moment | 1 | Partially Supported | Minor | Medium |
| E-04 | Néel temperature 291 K | 2 | Partially Supported | Major | Medium |
| E-05 | Lower TN from reduced thickness | 2 | Unsupported | Minor | Medium |
| E-06 | Other thin films saturate, against theory | 2 | Contradicted | Major | Medium |
| E-07 | No saturation at high field | 2 | Supported | — | Medium |
| E-13 | Loops consistent with bulk crystals | 3 | Contradicted | Major | High |
| E-08 | Absence of saturation shows preserved AFM order | 3 | Unsupported | Critical | High |
| E-09 | In-plane remanence exceeds out-of-plane | 1 | Supported | — | Medium |
| E-10 | Exchange bias 8 mT | 1 | Contradicted | Minor | High |
| E-11 | Exchange bias as evidence of AFM nature | 2 | Partially Supported | Minor | Medium |
| E-12 | Exchange bias not from interface material | 2 | Unsupported | Minor | High |
| F-01 | Spin Hall signals maximised in (0001) films | 2 | Partially Supported | Minor | High |
| F-02 | Only D019 has the desirable properties | 1 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Kiyohara, T. Tomita, S. Nakatsuji, Giant anomalous Hall effect in the chiral antiferromagnet Mn3Ge, Physical Review Applied 5, 064009 (2016) | full_text | confirmed |
| C-002 | A. K. Nayak et al., Large anomalous Hall effect driven by a nonvanishing Berry curvature in the noncolinear antiferromagnet Mn3Ge, Science Advances 2, e1501870 (2016) | full_text | confirmed |
| C-003 | Y. Zhang et al., Strong anisotropic anomalous Hall effect and spin Hall effect in the chiral antiferromagnetic compounds Mn3X, Physical Review B 95, 075128 (2017) | full_text | confirmed |
| C-004 | D. Hong et al., Large anomalous Nernst and inverse spin-Hall effects in epitaxial thin films of kagome semimetal Mn3Ge, Physical Review Materials 4, 094201 (2020) | full_text | confirmed |
| C-005 | H. Kurt et al., Magnetic and electronic properties of D022-Mn3Ge (001) films, Applied Physics Letters 101, 132410 (2012) | abstract | confirmed |
| C-006 | J. F. Qian et al., Exchange bias up to room temperature in antiferromagnetic hexagonal Mn3Ge, Journal of Physics D: Applied Physics 47, 305001 (2014) | full_text | confirmed |
| C-007 | X. Wang et al., Manipulation of crystalline structure, magnetic performance, and topological feature in Mn3Ge films, APL Materials 9, 111107 (2021) | abstract | confirmed |
| C-008 | X. Wang et al., Giant manipulation of the non-collinear orientation and topological-like Hall effect in antiferromagnetic Mn3Ge, Nano Letters (2025) | abstract | confirmed |
| C-009 | C. Garg et al., Ferrimagnetic Heusler tunnel junctions with fast spin-transfer torque switching enabled by low magnetization, Nature Nanotechnology 20, 360 (2025) | full_text | confirmed |
| C-010 | M. A. Garcia et al., Sources of experimental errors in the observation of nanoscale magnetism, Journal of Applied Physics 105, 013925 (2009) | full_text | confirmed |
| C-011 | X. Wang et al., Investigating the strain controlled epitaxial growth of Mn3Ge films through thickness modulation, Applied Surface Science 602, 154247 (2022) | metadata | unverified |
| C-012 | N. Yamada et al., Magnetic properties of epsilon-Mn3Ge, Physica B+C 149, 311 (1988) | metadata | unverified |
| C-013 | A. Markou et al., Noncollinear antiferromagnetic Mn3Sn films, Physical Review Materials 2, 051001 (2018) | abstract | confirmed |
| C-014 | I. M. Cota-Martínez et al., Phase transition observation in Weyl semimetal candidate Mn3Ga epitaxial thin films evidenced by transverse magnetoresistance, Journal of Alloys and Compounds 1061, 187419 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- Preprint versions were read for [2], [3], [5], [7], [23], [31] and the Garcia benchmark; published versions were not opened.
- Full texts of [9], [12], [13], [14], [26], [28], [29] were not reached (publisher refusals, hosts outside the session's network settings, or no open copy).
- Bulk slopes were read by eye from small figures (about ±20% to ±30%); the conclusion survives a factor of several.
- Thickness and peak widths were measured from rendered figures.
- The substrate estimate assumes a substrate thickness and susceptibility the paper does not give.
- No raw data were available.
