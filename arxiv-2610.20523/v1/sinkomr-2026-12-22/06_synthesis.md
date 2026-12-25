# Review of "Growth-induced trade-off between polarity, electrical isolation, and structural quality in AlN grown on Si(111) by plasma-assisted molecular beam epitaxy"

| | |
|---|---|
| Paper | arXiv:2610.20523v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps AlN grown directly on high-resistivity Si(111) by plasma-assisted MBE over three substrate temperatures and several Al fluxes. The empirical map holds: N-rich growth gives resistive stacks with no sign of N-polarity and broader rocking curves; Al-rich growth gives N-polar signatures, narrower curves and much lower sheet resistance; raising the temperature from 575 to 775 °C narrows the curves and lowers the resistance. The weakest headline point is the 276 kΩ/sq "N-polar" stack: the resistance is shown, the polarity of that sample is not. The location and cause of the conduction are also not measured.

**In plain language.** The authors grew thin insulating films on silicon under different recipes and measured how well each stack blocks current and how orderly the crystal is. Recipes that give the wanted crystal orientation and a neater crystal also tend to leak more. The best compromise they report does not come with proof that it has the wanted orientation.

## 2. What the paper establishes

- The trade-off over the growth window: E-01, E-02, E-03, C-01, C-07, D-01, D-02. The resistance contrasts (up to about three decades) are far larger than sample-to-sample scatter.
- Rocking-curve trends from two reflections (Fig. 3) and the AFM contrast (D-01 to D-04).
- Polarity of representative hot-grown films by two methods, RHEED reconstructions and KOH etching, that agree (E-01).
- A continuous interface without widespread reaction in the imaged film (D-05).
- The conductivity trends are compatible with Al acceptor doping of Si, as published SIMS work finds (C-08, C-10).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The headline 276 kΩ/sq stack is not shown to be N-polar (C-05, B-04)

The 276 kΩ/sq sample was grown at 575 °C with fAl = 5 nm/min (fAl/fN = 1.11). The paper says 575 °C samples had spotty RHEED even when Al-rich (p. 2), so the reconstructions cited for "the samples grown under Al-rich conditions" cannot include it, and no KOH image is attributed to it. The N-polar label in Fig. 2 is assigned to every flux above stoichiometry. The paper's rule that N-polarity follows from Al-rich nucleation (p. 2) rests on representative samples; Fig. 1 is for growth at 775 °C. Roshko et al. obtain inversion domains with Si present when the flux is switched from Al-rich to stoichiometric or N-rich [C-006]; that a steady ratio of 1.11 at 575 °C could give mixed polarity is this review's inference. What stands: a stack grown slightly Al-rich at 575 °C has 276 kΩ/sq. Resolve with KOH before and after, or CBED/STEM, on that sample.

## 4. Minor and cosmetic points

- C-09 (where the current flows is not established): the text expects conduction through p-type Si to dominate, but there is no depth profile, substrate control or removal experiment, and no Hall densities or mobilities. Excess Al of 8 to 67 nm AlN-equivalent was supplied at Al-rich fluxes (calculation, Topic 3) and its fate is not stated. Other candidate paths are a surface Al-Si layer (its formation is reported [C-006]; that it conducts here is this review's inference) and interface acceptors or polarization charge [C-008]. Speculation: N-polar AlN puts negative bound charge at the Si interface, which would add holes only for N-polar films, the same correlation the paper attributes to Al doping; the Al-polar p-type samples show it cannot be the whole story. Falsifier for the Al-doping account: SIMS finds no Al increase with Rsh falling, or conduction persists with the Al-doped depth removed.
- D-08: reacted regions in highly Al-rich samples are mentioned but withheld; the affected samples and their extent are not stated.
- C-06 (Contradicted): "more than one order of magnitude higher than that of samples grown at TS = 775 °C" is false for the 620 and 218 kΩ/sq samples; true for the Al-rich ones (18 to 43 times).
- C-02: plotted values span 6.4 to about 7800 kΩ/sq (3.1 decades), not "more than four" from "approximately 5".
- A-07, A-05: an Al spacing of 10/9 times Si (4.27 Å) would raise the mismatch to AlN; probably inverted.
- C-12, C-11: the one n-type sample (620 kΩ/sq) is at the substrate's resistance; the substrate itself is the simplest source.
- C-04: Hall signs without the underlying data.
- E-05: the cited papers do not place the 8 W/mm N-polar devices on Si(111); ref 3 reports 30 GHz.
- D-09, C-13: abstracts of refs 6 and 20 do not show the diffusion results attributed to them; full texts not reached.
- B-02, B-05, B-06, B-07: missing patterns, KOH temperature and time, unetched reference; flux was not varied between nucleation and growth.
- D-06, D-07: EDX line scans not shown; dislocations not identified.
- E-07, E-08: no device or RF test; changing flux mid-growth can invert polarity [C-006].
- Fig. 2 guide lines, notably at 675 °C, do not follow their points (C-03).

## 6. References

Refs 10, 16, 22 and 24 support their use. Ref 2 supports the power figure but not the Si platform; ref 3 reports another frequency. Refs 19 and 21 support in part (21's abstract reports 1x1 or 3x6, not 3x3 with 6x6). Refs 6 and 20 could not be read beyond the abstract. Two relevant works not cited: Bah et al. 2020 [C-007] and Chandrasekar et al. 2017 [C-008].

## 7. Methods

Sound: the growth matrix, two-reflection XRD, two-method polarity test on representative samples. Gaps: contacts and Hall data (Topic 1), controls on the conduction path (Topic 2), excess Al (Topic 3), per-sample polarity (Topic 4), replication and guide lines (Topic 6), withheld data (Topic 7).

## 8. What would settle the open questions

1. Polarity of the 575 °C, 5 nm/min sample (KOH before/after or CBED). Resolves I-1.
2. HCl etch and re-measurement; substrate with the same thermal cycle and no AlN.
3. SIMS and C-V on N-rich and Al-rich stacks at 575 and 775 °C.
4. Per-sample Hall density, mobility and contact I-V.
5. Repeat growth of the headline condition.
6. Images of the reacted regions and which samples have them.

Item 1 resolves the one Major issue; items 2 and 3 address the open question of the conduction path. There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: N-rich gives resistive Al-polar stacks | established |
| E-01: Al-rich promotes N-polarity | established |
| C-07: Al-rich increases conductivity | established |
| C-08: consistent with Al doping of Si | established |
| D-01: higher TS improves quality | established |
| D-02: Al-rich improves quality | established |
| E-02: higher TS also raises conductivity | established |
| E-03: trade-off among the three | established |
| C-05: N-polar stack with 276 kΩ/sq at 575 °C | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 75-nm-thick AlN films were grown on 2-inch high-resistivity (>… | 1 | Supported | none | High |
| A-02 | The reported surface temperature of 830◦ C for this… | 1 | Supported | none | Medium |
| A-03 | These conditions resulted in a growth rate of 4.5… | 1 | Supported | none | Medium |
| A-04 | Prior to AlN growth, 1 monolayer (ML) of Al… | 1 | Supported | none | Medium |
| A-05 | Such an Al ML can also lead to a… | 1 | Partially Supported | Minor | Medium |
| A-06 | Subsequently, Al and N fluxes were supplied simultaneously and… | 1 | Supported | none | High |
| A-07 | These satellite peaks are attributed to an Al ML… | 1 | Partially Supported | Minor | Medium |
| B-01 | N-rich conditions resulted in spotty RHEED patterns [Fig. 1(c)… | 1 | Supported | none | High |
| B-02 | However, the samples grown at 575◦ C exhibited spotty… | 1 | Partially Supported | Minor | Medium |
| B-03 | The epitaxial relations Si⟨11̄0⟩//AlN⟨112̄0⟩ and Si⟨112̄⟩//AlN⟨101̄0⟩ are also observed.… | 1 | Supported | none | High |
| B-04 | More importantly, the samples grown under Al-rich conditions exhibited… | 2 | Partially Supported | Major | Medium |
| B-05 | whereas the Al-rich samples developed hexagonal pyramids [Fig. 1(h)… | 2 | Partially Supported | Minor | Medium |
| B-06 | Samples grown under N-rich conditions exhibited rough surfaces without… | 2 | Partially Supported | Minor | Medium |
| B-07 | Interestingly, the Al/Si(111)−γ phase, which is expected to facilitate… | 2 | Partially Supported | Minor | Medium |
| C-01 | N-rich conditions result in relatively highly resistive Al-polar AlN/Si… | 2 | Supported | none | Medium |
| C-02 | The measured Rsh spans more than four orders of… | 1 | Partially Supported | Minor | High |
| C-03 | Samples grown at lower fAl and lower TS tend… | 1 | Supported | none | High |
| C-04 | All the samples exhibit p-type conductivity (filled squares), except… | 2 | Partially Supported | Minor | Medium |
| C-05 | By reducing the substrate temperature to 575◦ C while… | 2 | Partially Supported | Major | Medium |
| C-06 | an N-polar AlN/Si stack with a sheet resistance Rsh… | 1 | Contradicted | Minor | High |
| C-07 | Al-rich conditions promote N-polarity and improved structural quality but… | 2 | Supported | none | Medium |
| C-08 | consistent with unintentional Al doping of the Si substrate… | 2 | Supported | none | Medium |
| C-09 | because of the large difference in bandgap energy between… | 2 | Partially Supported | Minor | Medium |
| C-10 | Al acceptor doping in Si is likely enhanced by… | 1 | Supported | none | Medium |
| C-11 | while Si donor doping is likely to be enhanced… | 2 | Unsupported | Minor | Medium |
| C-12 | The apparent n-type conduction of the sample grown at… | 2 | Unsupported | Minor | Medium |
| C-13 | Indeed, considerable Si out-diffusion has been reported for AlN… | 1 | Cannot Evaluate | Minor | Low |
| D-01 | the structural quality of the AlN films improves with… | 1 | Supported | none | High |
| D-02 | under Al-rich conditions compared to N-rich conditions, as evidenced… | 1 | Supported | none | Medium |
| D-03 | This improvement in structural properties can be attributed to… | 1 | Supported | none | Medium |
| D-04 | The root-mean-square (RMS) roughness values of the surfaces in… | 1 | Supported | none | Medium |
| D-05 | The sample grown at the highest TS and fAl… | 2 | Supported | none | Medium |
| D-06 | Approximately 10 nm tails are observed in the Al… | 1 | Cannot Evaluate | Minor | Low |
| D-07 | these results suggest that the broadening of the rocking… | 2 | Partially Supported | Minor | Medium |
| D-08 | evidence of chemical reactions was found in a few… | 2 | Cannot Evaluate | Minor | Medium |
| D-09 | the conductivity behavior observed in Fig. 2 is consistent… | 2 | Partially Supported | Minor | Medium |
| E-01 | We show that Al-rich conditions promote N-polarity… | 2 | Supported | none | Medium |
| E-02 | Increasing the substrate temperature further improves the structural quality… | 2 | Supported | none | Medium |
| E-03 | revealing a growth-induced trade-off among polarity, electrical isolation, and… | 2 | Supported | none | Medium |
| E-04 | how the growth conditions governing polarity selection simultaneously affect… | 2 | Supported | none | Medium |
| E-05 | Such devices have demonstrated record output power densities of… | 2 | Unsupported | Minor | Medium |
| E-06 | Recently, N-polar heterostructures on Si have been demonstrated using… | 1 | Supported | none | High |
| E-07 | These results provide guidelines for optimizing AlN/Si templates for… | 2 | Partially Supported | Minor | Medium |
| E-08 | further optimization of electrical isolation and structural quality may… | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Romanczyk et al., doi:10.1109/ted.2017.2770087 | abstract | confirmed |
| C-002 | Romanczyk et al., doi:10.1063/5.0058587 | abstract | confirmed |
| C-003 | Bai et al., arXiv:2510.08933 | full text | corrected |
| C-004 | Wei et al., doi:10.1063/5.0006496 | abstract | confirmed |
| C-005 | Zhang et al., doi:10.1126/sciadv.abo6408 | full text | confirmed |
| C-006 | Roshko et al., doi:10.1002/pssb.201900611 | full text | corrected |
| C-007 | Bah et al., doi:10.1038/s41598-020-71064-0 | full text | confirmed |
| C-008 | Chandrasekar et al., doi:10.1038/s41598-017-16114-w | full text | confirmed |
| C-009 | Dasgupta et al., doi:10.1143/jjap.51.115503 | abstract | confirmed |
| C-010 | Ganguly et al., doi:10.7567/apex.7.105501 | abstract | confirmed |
| C-011 | Dasgupta et al., doi:10.1063/1.3118593 | abstract | confirmed |
| C-012 | Ledyaev et al., doi:10.7567/jjap.53.050306 | abstract | confirmed |
| C-013 | Cho et al., doi:10.1116/6.0005286 | full text | confirmed |
| C-014 | Yasutake et al., doi:10.1116/1.581321 | abstract | confirmed |
| C-015 | Cordier et al., doi:10.1002/pssa.201700637 | abstract | corrected |
| C-016 | Barbier-Cueil et al., doi:10.1063/5.0329237 | abstract | confirmed |
| C-017 | Shin et al., doi:10.7567/jjap.57.060306 | abstract | confirmed |
| C-018 | Heying et al., doi:10.1063/1.1322370 | abstract | confirmed |
| C-019 | Then et al., doi:10.1016/j.pedc.2024.100074 | record only | unverified |
| C-020 | Cheng et al., doi:10.1143/JJAP.47.1553 | record only | unverified |
| C-021 | Frayssinet et al., doi:10.1002/pssa.201600419 | record only | unverified |
| C-022 | Fan et al., doi:10.1063/5.0219167 | record only | unverified |
| C-023 | Wang et al., doi:10.1021/acsami.1c23381 | record only | unverified |
| C-024 | Telieps and Bauer, doi:10.1016/0039-6028(85)90890-8 | record only | unverified |
| C-025 | Kotlyar et al., doi:10.1380/ejssnt.2005.55 | record only | unverified |
| C-026 | Groger and Barczewski, doi:10.1002/sia.1027 | record only | unverified |
| C-027 | Pampili, doi:10.1021/acs.cgd.4c00235 | record only | unverified |
| C-028 | Cho, doi:10.1063/1.3702572 | record only | unverified |
| C-029 | Cho, doi:10.1063/1.4739941 | record only | unverified |

## Appendix C: Limits of this review

- Many sources were read only as abstracts (see Appendix B); full texts of paper refs 6, 20, 21 and 24 were not reached. Refs 1, 4, 5, 9, 11 to 14, 23, 25 and 26 were checked only as bibliographic records (unverified in Appendix B); nothing in the findings rests on them.
- No supplementary material exists; raw data, EDX line scans and reaction images are not available.
- Plot values were read from the figures (about 5 % in Rsh, 0.02° in FWHM).
- Physical constants used in estimates (lattice constants, atomic densities, Al vapour pressure, polarization, Si mobilities) are recalled, not checked against a source.
