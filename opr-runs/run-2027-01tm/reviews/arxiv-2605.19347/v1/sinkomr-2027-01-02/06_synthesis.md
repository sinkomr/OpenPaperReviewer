# Review of "Higher-order Weyl nodes driven by helical magnetic order in EuAgAs"

| | |
|---|---|
| Paper | arXiv:2605.19347, v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports neutron, resonant x-ray and photoemission measurements on EuAgAs and DFT calculations. The diffraction results stand: magnetic order below 12 K with half-integer-type wavevectors, so not the assumed A-type order, and a second wavevector appearing below about 9 K. Photoemission shows no change across the transitions. Two central steps go further than the evidence. The polarimetry fits a helix with equal numbers of left- and right-handed domains, but the same numbers follow from collinear order spread over three domain orientations; the cited EuCuAs study says this, and did an extra step that is not reported here. The "higher-order" Weyl nodes of the title are read from a band plot along one line, with no topological charge calculated. The single most important reason is that neither the helix nor the node charge is singled out by what is shown.

**In plain language.** The crystal's magnetic pattern repeats about every two unit cells, and the measurements show that well. Whether the tiny magnets spiral or point back and forth in pairs is not settled by these data. The special electronic points named in the title come from a computer calculation that does not check the property that would make them special.

## 2. What the paper establishes

- Two magnetic probes show order below 12 K (B-01), with two nearby wavevectors visible in one crystal (B-03, B-04, B-05, B-07).
- The magnetic cell is about doubled along c, excluding A-type order (B-06); an independent preprint agrees on q = (0,0,1/2) [C-006].
- Susceptibility and the q2 intensity change near 8-9 K (A-04, B-02).
- At 2 K the ordered moments at q ≈ (0,0,1/2) lie in the ab plane, and the data agree quantitatively with a period-4 helix (narrowed C-01). This review's calculation reproduces the plotted Pyy values to about 0.02. A later Mössbauer preprint finds the moments 53° from c [C-012]; the SNP values do not fit such a tilt at this q.
- ARPES shows two pairs of linear bands that do not change through both transitions (D-01, D-02), and the calculated features sit above the measured Fermi level (D-06).
- Calculations for the assumed helix show band folding (E-01).
- Methods done well: polarization ratios that sidestep Eu neutron absorption, hot neutrons with an Er filter, raw scans shown.

## 3. Main problems

### 3.1 Critical

#### I-1: No topological charge is shown for the "higher-order" Weyl nodes (E-02, E-03, F-01)

Fig. 5j shows bands meeting in pairs at A along Γ-A, and p. 5 offers that dispersion as the indication of nontrivial Chern numbers. No Chern number, Berry flux, dispersion away from the line or symmetry argument for |C| = 2 is given, and Methods describes none. The other support is the resemblance to EuCuAs, where C = ±2 nodes are reported [C-001]. That study assigns the helical magnetic group Cc2, which has only a twofold rotation, while rotation-protected double Weyl nodes need a four- or sixfold axis [C-010]; any C = ±2 here is therefore not protected in that way and has to be computed. The paper's wording, effective C = ±2 from a pair of C = ±1 nodes, allows for this, but neither node's charge or position is shown. The conclusion that the compound hosts robust topological states (F-01) goes further still: nothing topological is observed, as the abstract itself says. The nodes may well exist; they have not been shown.

*Settled by:* a Wilson-loop or Berry-flux calculation around each crossing, with node positions off the Γ-A line.

### 3.2 Major

#### I-2: The polarimetry does not single out a helix (C-01, C-03, C-04, C-05, C-08)

All chiral elements in Fig. 3b are zero. For a helix this means equal left- and right-handed domains, and then the matrices equal those of collinear in-plane order averaged over three 120° domains. With x along the scattering vector, z in the ab plane and α the angle between Q and c*, both give Pxx = -1 and Pzz = -Pyy = sin²α/(1+cos²α): -Pyy = 0.15 for (1 0 7/2) and 0.74 for (-1 -1 3/2), against 0.13 and 0.75 read from the figure. The EuCuAs paper states that SNP cannot distinguish the two in this case and field-cooled its crystal to unbalance the domains [C-001]; the note added cites that paper for the opposite statement. An independent preprint refines collinear ↑↑↓↓ order from unpolarized data [C-006], which also cannot decide. Consequences: "reveals a transverse helix" holds only as "consistent with a helix" (C-01); the helix assigned to TN2 < T < TN1 has no polarization data at all, since SNP was done at 2 K (C-05); the character of q2 is not measured (C-04, C-08). A helix remains plausible, but the paper does not test it: a helix gives these values for any domain populations while collinear order needs near-equal ones, a continuous transition favours a helix, and an incommensurate collinear wave would need unequal moments.

*Settled by:* SNP on a domain-biased crystal, at 2 K and about 10 K, with both models fitted.

#### I-3: The calculated inner pocket does not match the measured one (D-04)

At the Fermi level the outer band agrees (±0.165 measured, ±0.162 Å⁻¹ calculated) but the inner does not (±0.093 against ±0.053 Å⁻¹, reading ±0.005), and the Fermi contours in Fig. 5f and 5h differ in the same way. This is after a 0.5 eV shift chosen to match. A kz mismatch could explain it; neither kz is stated. The statement that ARPES supports the calculated band structure holds for the number and shape of the bands, not for the size of the inner pocket.

*Settled by:* an overlay of calculation on data at a stated, matched kz.

## 4. Minor and cosmetic points

- The beat period is c/(q1 - q2), about 50c at 2 K (43-67c), not [2π(q1 - q2)]⁻¹c ≈ 8c (C-09).
- Coexistence of q1 and q2 in one volume, needed for any long-range modulation, is not shown (C-07).
- Second-harmonic peaks arise from the rank-two resonant term even for a perfect helix [C-008, C-009], so they do not indicate a distorted one (B-10, B-11).
- The small heat-capacity anomaly at TN2 attributed to [10] does not appear in that work's preprint [C-002]; the published version was not opened (C-10, Cannot Evaluate).
- Introduction gives a 0.8 eV shift; Fig. 5 uses 0.5 eV (D-03).
- Growth is called self-flux "as described" in a EuAuAs paper whose preprint uses Bi flux [C-007] (A-01).
- Fit quality is given for neither model nor all ten reflections; one Pij reads near -1.07 (C-02).
- The unresolved-pair description of the EuCuAs nodes was not found in that paper's main text (E-04).
- A period-4 helix keeps time reversal combined with a translation by c; the text says time reversal is broken without this qualification (E-05).
- Folded bands are said to carry negligible weight with no unfolded calculation (D-05).
- The text speculates that the q2 transition is absent near the surface; REXS resolution does not settle it (B-09).
- Methods topic 6: sample mass "6.5 g" is probably mg; no composition measured. Topic 1: (-1 -1 3/2) is outside the stated (H,0,L) plane.

## 6. References

Reference 8 supports the EuCuAs charge in part and contradicts the use made of it for SNP. Reference 10 supports the A-type proposal and susceptibility; its preprint shows no TN2 heat-capacity anomaly. References 11, 13 and 15 support their uses (13 in part). Reference 16 does not support a self-flux recipe (preprint). Reference 12 could not be read.

## 7. Methods

SNP is well chosen for an absorbing sample but lacks domain control and rival fits. Neutron scans are shown raw; the two line shapes are unexplained. REXS confirms the onset but cannot resolve the two wavevectors. ARPES is consistent across temperature; the DFT comparison lacks kz. The DFT has no topological-charge calculation. Composition is not reported. Neutron data have DOIs; other data are promised.

## 8. What would settle the open questions

1. Wilson-loop or Berry-flux calculation of the A-point crossings (I-1).
2. SNP after field or strain cooling, helix and ↑↑↓↓ fitted to all reflections (I-2).
3. Calculation-on-data overlay at matched kz (I-3).
4. SNP on the resolved q2 peak, and near 10 K.
5. Composition analysis and dense heat capacity on the same batch.

Items 1 and 2 are the smallest set that resolves the Critical finding and the main Major one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: transitions at 12 K and 8 K | established (second one with no thermodynamic signature) |
| B-03: two propagation vectors | established |
| B-06: doubled cell, not A-type | established |
| C-01: SNP reveals a transverse helix | established in part |
| E-01: band folding predicted | established |
| E-02: higher-order Weyl nodes predicted | not established |
| D-06: features above measured Fermi level | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth method | 1 | Contradicted | Minor | Medium |
| A-02 | Structure check | 1 | Supported | none | Medium |
| A-03 | Earlier A-type proposal | 1 | Supported | none | Medium |
| A-04 | Two susceptibility anomalies | 1 | Supported | none | High |
| A-05 | Agreement with earlier susceptibility | 1 | Supported | none | Medium |
| B-01 | Magnetic peaks below TN1 | 1 | Supported | none | High |
| B-02 | Two successive transitions | 2 | Supported | none | Medium |
| B-03 | Two propagation vectors | 2 | Supported | none | High |
| B-04 | Temperature dependence of δ1 | 1 | Supported | none | High |
| B-05 | δ2 constant | 1 | Supported | none | High |
| B-06 | Doubled supercell, not A-type | 2 | Supported | none | High |
| B-07 | Coexistence of modulations | 1 | Supported | none | High |
| B-08 | Only q1 in REXS | 1 | Supported | none | Medium |
| B-09 | No q2 transition near the surface | 2 | Unsupported | Minor | Medium |
| B-10 | Origin of 2q peaks | 2 | Unsupported | Minor | Medium |
| B-11 | Helix distortion from 2q | 2 | Unsupported | Minor | Medium |
| C-01 | SNP reveals a transverse helix | 2 | Partially Supported | Major | High |
| C-02 | Quality of agreement | 1 | Partially Supported | Minor | High |
| C-03 | Polarization discriminates helix from collinear | 2 | Contradicted | Major | High |
| C-04 | Both structures near period 4 | 2 | Unsupported | Major | High |
| C-05 | Helix between TN2 and TN1 | 2 | Unsupported | Major | High |
| C-06 | Turn angle | 1 | Supported | none | High |
| C-07 | Long-range modulation | 2 | Unsupported | Minor | High |
| C-08 | Second helical component | 2 | Unsupported | Major | High |
| C-09 | Beat period | 1 | Contradicted | Minor | High |
| C-10 | Heat capacity at TN2 | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | Paramagnetic dispersion | 1 | Supported | none | High |
| D-02 | No change across the transitions | 1 | Supported | none | High |
| D-03 | Shift quoted as 0.8 eV | 1 | Contradicted | Minor | High |
| D-04 | ARPES supports the calculation | 2 | Partially Supported | Major | Medium |
| D-05 | Folded bands invisible | 1 | Partially Supported | Minor | Medium |
| D-06 | Features above measured E_F | 1 | Supported | none | High |
| E-01 | Band folding in the helical phase | 1 | Supported | none | High |
| E-02 | Higher-order Weyl nodes | 2 | Unsupported | Critical | Medium |
| E-03 | Nontrivial Chern numbers | 2 | Unsupported | Major | Medium |
| E-04 | EuCuAs precedent | 1 | Partially Supported | Minor | Medium |
| E-05 | Symmetry breaking gives Weyl nodes | 2 | Partially Supported | Minor | Medium |
| F-01 | Helical order with topological states | 2 | Unsupported | Major | High |
| F-02 | Data availability | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Soh: doi:10.1038/s41535-023-00604-4 | full_text | confirmed |
| C-002 | Laha: doi:10.1103/PhysRevB.103.L241112 | full_text | confirmed |
| C-003 | Jin: doi:10.1103/PhysRevB.104.165424 | full_text | confirmed |
| C-004 | Liu: doi:10.1103/PhysRevB.111.L121113 | full_text | confirmed |
| C-005 | Zhang: doi:10.1016/j.mtphys.2023.101228 | metadata | unverified |
| C-006 | El Gazzah: arXiv:2605.16242 | full_text | confirmed |
| C-007 | Malick: doi:10.1103/PhysRevB.105.045103 | full_text | confirmed |
| C-008 | Nagao: arXiv:0805.4503 | full_text | confirmed |
| C-009 | Scagnoli: arXiv:1305.1160 | full_text | confirmed |
| C-010 | Fang: doi:10.1103/PhysRevLett.108.266802 | full_text | confirmed |
| C-011 | Mudgal: arXiv:2605.23836 | full_text | confirmed |
| C-012 | Kowalczyk: arXiv:2609.18354 | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material was supplied or found.
- Reference 12 not read. References 10, 11, 13, 16 and Fang et al. read as preprints, published versions not opened; C-10 and A-01 rest on preprints.
- Supplement of reference 8 not opened.
- Neutron, REXS and ARPES raw data not analysed; figure values read by eye or from pixels.
- References 1-7, 9, 14 and 17-25 checked at most as records.
- The domain-average equivalence is this review's calculation plus the statement in [C-001]; it assumes equal domain populations, which zero-field cooling is expected but not shown to give.
