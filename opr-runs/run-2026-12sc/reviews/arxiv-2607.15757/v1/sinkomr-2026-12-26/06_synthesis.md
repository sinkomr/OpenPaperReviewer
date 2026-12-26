# Review of "Contactless terahertz mapping of wafer-scale superconducting NbTiN thin films"

| | |
|---|---|
| Paper | arXiv:2607.15757, v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps the room-temperature sheet resistance (Rs) of ten NbTiN wafers by terahertz transmission and measures Tc, gap and sheet kinetic inductance (Lk) on three pieces of one wafer. The mapping works, and the loss of uniformity below 30 nm film thickness is clear. The statements built on smaller differences go further than the data: the dependence on deposition device rests on two wafers per device with other things changed; the 6-inch wafer is uniform like a 4-inch one only over its central 4-inch area; and the Lk deviations agree with the Rs deviations only between the two outer pieces, not piece by piece against the centre. The main reason is that no quantity carries an uncertainty.

**In plain language.** Terahertz light can check how even a superconducting film is across a whole wafer without touching it, and the paper shows this at room temperature. Very thin films are clearly less even. The finer comparisons, such as which coating machine is better or how closely the low-temperature behaviour follows the room-temperature map, are not yet firmly shown.

## 2. What the paper establishes

- Room-temperature terahertz transmission gives full-wafer Rs maps of unpatterned films (B-01, E-01). Three checks agree with it: the transmission level gives about the reported Rs by hand calculation, the diced pieces reproduce the position dependence to about 1 point (A-04, partly), and DC and low-temperature THz values of the same wafer are consistent (Methods, Topic 4).
- Films thinner than 30 nm are markedly less uniform, from about 0.6 % to 7.8 % at 5 nm (B-03).
- The central 4-inch area of the 6-inch wafer is about as uniform as a 4-inch wafer from the same device (B-06).
- Fast normal-state scattering, the fall of σ1 on cooling, Tc values, the MB analysis route and an Lk consistent with the dirty-limit estimate are shown (A-02, C-01, C-02, C-04, C-05).
- Tc varies by about 1 % and no gap difference is resolved across three pieces (C-06).
- Lk ∝ Rs/Δ0 applies, and predicting Lk maps from Rs maps is a reasonable proposal (D-04, D-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Device and diameter conclusions go beyond the wafers compared (B-05, B-07)

The Gaussian widths over 4-inch areas are 1.77 and 2.50 % (device A) against 1.23 and 1.10 % (device B). That is two wafers or areas per device, with different power, nitrogen flow and rotation speed, 17–35 % different film resistivity at the same nominal thickness, and a finer map step for A. The A histograms also show isolated tall bins that look like a discretised fit output. A difference is seen; "strongly depend on the deposition devices" is not established (B-05).

"The diameter of wafer does not" affect homogeneity: the full 6-inch wafer has 2.66 % against 1.23 % for the 4-inch wafer of the same device and thickness. Only the central 4-inch area (1.10 %) matches (B-07). The results section limits the statement to that area; the conclusion does not.

What would resolve it: several wafers per device and size, one map grid, films matched in Rs, and uncertainties on the widths.

#### I-2: The superconducting-state variations are compared without uncertainties (D-02, E-02)

| Piece (against D3) | δRs, THz-FDS (Fig. 1c) | δLk0 (Fig. 5) |
|---|---|---|
| D1 | −2.7 % | +0.4 % |
| D5 | +3.9 % | +8.8 % |

The abstract says the Lk deviations "match" those of Rs. Against the centre piece they differ by about 3 and 5 points. The authors' best reply is that between D5 and D1 the ratios do agree (Lk0 1.084; Rs 1.068 by THz, 1.087 by DC). That is correct and keeps a narrower statement: the edge piece D5 has higher Lk, in the direction and of the order its higher Rs predicts. Without an uncertainty on Lk0, a match and a factor-of-two difference cannot be told apart piece by piece (D-02). For the same reason the statement that the low-temperature data "prove" the method characterizes variations of superconducting properties holds only in a weaker form: gap differences are smaller than the fit residuals (E-02).

What would resolve it: repeat measurements giving Lk0 and 2Δ0 to about 1 %, on more than three pieces.

## 4. Minor and cosmetic points

- A-01: the two devices did not give films of comparable Rs.
- A-03: about half a substrate fringe is fitted; substrate-thickness treatment and fit resolution are not stated.
- A-04: the diced repeat shows repeatability, not accuracy.
- A-05: all three transitions have a shoulder near 10 Ω/sq; the inset bars appear to be ±FWHM.
- B-02: Gaussian widths are fitted to non-Gaussian histograms.
- B-04: above 30 nm there is no trend, but the 50 nm point is twice the others.
- B-08, B-10: the grain-growth explanation is not tested.
- B-09: the 20 nm initial layer could not be checked; the source's abstract concerns films on MgO and gives no such number.
- C-03: thermal quasiparticles explain much of the 10 K sub-gap σ1, but at 4.5 K it lies above the paper's own Mattis-Bardeen curve, which is near zero there; below about 10 cm⁻¹ setup artefacts are a likely candidate (a hypothesis, not shown).
- C-07, C-08: 2Δ0 and Lk0 have no uncertainty.
- D-01: the correlation of Lk0 with Rs rests on one of three pieces.
- D-03: the dirty-limit relation mixes frequency and wavenumber conventions.
- E-03: no scan time is given for "fast"; the low-temperature part needs dicing.
- Outside the claims: ψ(ν) as printed has a surplus 1/c and uses ñ rather than ñ − 1; with Δd = 0 assumed, no result changes.

## 6. References

[37], [39] and [40] support the uses checked (read as arXiv preprints). [57] could be read only as an abstract and does not settle the 20 nm number. THz sheet-conductance wafer mapping has precedent for graphene (Buron et al. 2012, abstract read), which the paper does not mention; no verdict depends on it.

## 7. Methods

- THz-FDS mapping: works and is repeatable; fit details and uncertainty missing.
- THz-TDS: absolute scale agrees with DC; low-frequency signal and Δd sensitivity not treated.
- Uncertainty and replication: the main gap.
- Cross-technique consistency: good for absolute Rs.
- Data and code: no statement.

## 8. What would settle the open questions

1. Lk0 and 2Δ0 with uncertainties from repeat mounting, on D1–D5 (resolves I-2).
2. Replicate wafers per device and size on a common map grid, with Std uncertainties (resolves I-1).
3. Description of the Rs fit, substrate thickness and fit resolution.
4. A TDS noise floor and the effect of the fit window and Δd.
5. Structural measurements across a thin wafer.

There is no Critical finding; items 1 and 2 are the smallest set that resolves the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: thickness affects Rs homogeneity | established |
| B-05: deposition device strongly affects it | established in part |
| B-07: wafer diameter does not affect it | established in part |
| C-06: Tc and gap vary little | established |
| D-02: Lk deviations match Rs deviations | established in part |
| E-01: feasibility of evaluating wafers before lithography | established |
| E-02: proves characterization of properties and variations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | growth tuning for comparable films | 1 | Partially Supported | Minor | High |
| A-02 | Drude extraction with fast scattering | 1 | Supported | none | High |
| A-03 | Rs from a Fabry–Pérot fit | 1 | Partially Supported | Minor | Medium |
| A-04 | diced against on-wafer | 1 | Partially Supported | Minor | High |
| A-05 | Gaussian Tc and width | 1 | Partially Supported | Minor | High |
| B-01 | centre values and ranges | 1 | Supported | none | Medium |
| B-02 | Std from a Gaussian fit | 1 | Partially Supported | Minor | High |
| B-03 | thickness dependence | 2 | Supported | none | High |
| B-04 | constant Std above 30 nm | 1 | Partially Supported | Minor | High |
| B-05 | dependence on deposition device | 2 | Partially Supported | Major | Medium |
| B-06 | central 4-inch area against wI | 1 | Supported | none | High |
| B-07 | diameter does not affect homogeneity | 2 | Partially Supported | Major | High |
| B-08 | growth structure as cause | 2 | Unsupported | Minor | Medium |
| B-09 | 20 nm initial layer | 1 | Cannot Evaluate | Minor | Low |
| B-10 | grain overlap improves homogeneity | 2 | Unsupported | Minor | Medium |
| C-01 | Tc values | 1 | Supported | none | High |
| C-02 | σ1 falls on cooling | 1 | Supported | none | High |
| C-03 | sub-gap σ1 from thermal quasiparticles | 1 | Partially Supported | Minor | High |
| C-04 | MB fit of σ1 | 1 | Supported | none | Medium |
| C-05 | Lk from σ2 | 1 | Supported | none | Medium |
| C-06 | Tc and gap vary little | 1 | Supported | none | Medium |
| C-07 | 2Δ0 values | 1 | Partially Supported | Minor | High |
| C-08 | Lk0 values | 1 | Partially Supported | Minor | Medium |
| D-01 | positive correlation | 1 | Partially Supported | Minor | High |
| D-02 | Lk deviations match Rs deviations | 2 | Partially Supported | Major | High |
| D-03 | dirty-limit relation | 1 | Partially Supported | Cosmetic | High |
| D-04 | Lk proportional to Rs/Δ0 | 1 | Supported | none | High |
| D-05 | predicting Lk maps from Rs maps | 2 | Supported | none | Medium |
| E-01 | feasibility before lithography | 2 | Supported | none | Medium |
| E-02 | proves characterization of properties and variations | 2 | Partially Supported | Major | Medium |
| E-03 | fast, contactless, non-destructive | 2 | Partially Supported | Minor | High |
| E-04 | [37] needs contacting or lithography | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al. 2015 [57] | abstract | confirmed |
| C-002 | Pracht et al. 2013 [39] | full_text | confirmed |
| C-003 | Pracht et al. 2016 [40] | full_text | confirmed |
| C-004 | Thoen et al. 2017 [37] | full_text | confirmed |
| C-005 | JCGM 100:2008 (checklist benchmark) | metadata | unverified |
| C-006 | Sheahen 1966 [60] | abstract | confirmed |
| C-007 | Buron et al. 2012 | abstract | corrected |
| C-008 | Neu and Schmuttenmaer 2018 [53] | abstract | unverified |
| C-009 | Barna and Adamik 1998 [54] | none | unverified |
| C-010 | Thornton 1974 [55] | none | unverified |
| C-011 | Zhang et al. 2013 [56] | none | unverified |

## Appendix C: Limits of this review

- [57] full text not reached (OpenAlex, arXiv title search, web search); "confirmed" covers what its abstract says, not the 20 nm figure.
- [54]–[56] were not opened; no verdict rests on them.
- [37], [39], [40] read as arXiv preprints.
- Neu and Schmuttenmaer [53], cited for the transmission formula, was read only as an abstract and nothing rests on it; the remark on ψ(ν) is a dimensional check on the paper's own equations.
- The core-card benchmark sources were not opened in this run; no verdict rests on them.
- Values read from plots carry the reading uncertainties stated; raw data were not available.
- Most background references were not checked.
