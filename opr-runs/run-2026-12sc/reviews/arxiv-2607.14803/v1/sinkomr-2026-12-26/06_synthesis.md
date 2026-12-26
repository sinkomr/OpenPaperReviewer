# Review of "c-axis strain tuning of superconductivity and symmetric elastoresistivity in CsV3Sb5"

| | |
|---|---|
| Paper | arXiv:2607.14803v1 |
| Notices on the paper | none found (arXiv listing; Crossref record of the published version, doi:10.1103/l499-9f6c) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The preprint version v1 was reviewed; a published version exists and was not opened, so some points may have been changed there.

## 1. Summary

The paper compresses CsV3Sb5 along c, combines this with earlier in-plane strain data and separates the two fully symmetric strain responses of Tc, TCDW and the resistivity. The direct measurements hold: c-axis compression raises Tc linearly by about 1.25 K at 0.32% and lowers the CDW anomaly. The quantitative separation is weaker than stated. With the paper's own cited elastic constants, the out-of-plane strain of a crystal clamped on the titanium platform is -0.34 εxx, not -0.28 εxx; this removes the near-zero in-plane coefficient of Tc. The paper's Table I gives TCDW a larger coupling to in-plane than to out-of-plane strain, against the statement that the out-of-plane channel dominates both. The m13 sign statement holds only below about 90 K, and the mean-field exponent is not established.

**In plain language.** Squeezing this layered metal from top to bottom clearly makes it superconduct at a higher temperature and weakens a competing electronic ordering. The paper then tries to split the effect into "sideways" and "up-down" parts. The up-down part is important, but several of the stronger statements about the split go further than the data and calculations support.

## 2. What the paper establishes

- A working c-axis compression of a thin platelet with transport contacts (A-01, A-02, E-01).
- Tc rises monotonically and linearly with compression to 0.32%, with no broadening or saturation (B-01, B-02, B-03), at about 3.7-3.9 K per percent of measured strain, several times the in-plane slope (C-01).
- The CDW anomaly moves down under compression, consistent with competition (B-04, B-08).
- The resistive responses to the two strains have opposite signs and are close to linear (D-01, D-02).
- In-plane mA1g peaks at the transition; the c-axis response rises gradually below it (D-03).
- The CDW couples strongly to both symmetric channels, given the in-plane slopes Table I implies, and A1g,2 dominates the tuning of Tc (C-04, C-05).
- c-axis deformation and stress are the more effective control of both transitions, by a wide margin for Tc and per unit stress (C-03). The earlier statement about similar in-plane slopes matches the cited abstract (A-06).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The strain decomposition uses an inconsistent out-of-plane strain and carries no uncertainties (A-04, A-05, C-07)

The platform fixes εyy = -0.32 εxx. A free top face then gives εzz = -(c13/c33)(εxx + εyy) = -(16/32)(0.68) εxx = -0.34 εxx, with the DFT constants of Frachet et al. [C-001]. The paper uses -0.28 εxx, the value for free uniaxial stress (εyy = -0.44 εxx). Re-solving Eqs. (2)-(3) with Table I inputs changes a1 for Tc from +0.09 and -0.21 to -0.67 and -0.94 K/%, so neither "near-vanishing" nor the sign change survives. a2 and m13 move little (m11+m12 at 80 K from 22 to 20). The constants are described by their source as crude, the in-plane slopes are not printed, and no coefficient in Table I or Fig. 4(e,f) has an error bar in the main text; the paper refers the Table I uncertainties to its supplement. *Resolved by:* measured strain components, or the corrected relation with propagated uncertainty.

#### I-2: "Dominant" and "far exceeds" hold for Tc and per unit stress, not for TCDW per unit strain (C-02, C-06)

Table I gives |a1| = 32 and 29 against |a2| = 14 and 13 K/% for TCDW. The applied-strain slopes implied for TCDW are about 14-15 (in plane) and 16-17 K/% (c axis), so c-axis strain is only slightly more efficient. c-axis dominance is true for Tc, and for TCDW under uniaxial or hydrostatic stress, where the softer c axis strains more (the paper's own argument, p. 4; Frachet et al. support it thermodynamically [C-001]). The ranking rests on in-plane slopes that are not printed: the implied value is close to Liu et al.'s -12.6 K/% [C-003], whereas with Qian et al.'s -4.7 K/% [C-002] a1 would be near zero. *Resolved by:* naming the loading meant, and printing the slopes used.

#### I-3: The CDW slope rests on one loaded state (B-05)

Fig. 2(h) draws each "linear fit" through two points, 0 and 0.445%, the loaded one read from the lower of two broad features. The direction of the shift is secure; its size per unit strain, which enters the TCDW row of Table I, has no linearity test or uncertainty. The caption of Fig. 2(c,d) calls these strains representative. *Resolved by:* TCDW at several strains, on loading and unloading.

#### I-4: The residual-resistivity subtraction assumes something the data argue against (D-04, D-05)

In Fig. 2(a,b) the 6 K resistance rises by about 10% at 0.32% compression, mostly ρ0 by the fit of Fig. 4(c). Dividing dρ/dε by ρ - ρ0 then diverges on cooling by construction; the review estimates about 30 of the 43 units plotted at 30 K could come from this (assumes a linear ρ0 change; range 16-47). A factor common to all temperatures cannot explain the rise, since ρ near 75 K changes by only about 3%. The evidence concerns the c-axis data; in-plane enhancement after subtraction is also reported by Frachet et al. [C-001].

#### I-5: The m13 statements need a temperature range and a consistency check (D-06, D-08)

Fig. 4(f) gives m13 the same sign as m11+m12 at 90, 92 and 94 K, with a dip at the in-plane peak. So "opposite sign" holds below about 90 K. The c-axis sweeps in Fig. 3(c,d) give -m' of about 1.0 and 4.6 at 96 and 90 K, while Fig. 4 shows -0.3 and 2.7. The measured -m' still rises monotonically with no peak, so the growth below about 88 K stands.

![Fig. 4(e) and 4(f) of the paper](figures/fig4ef.png)

*What to look at: in panel (f), -m13 is negative at 90-94 K (m13 has the same sign as m11+m12) and dips where panel (e) peaks. From Fig. 4(e,f) of Yang et al., arXiv:2607.14803v1; cropped.*

#### I-6: The mean-field exponent is not established (D-09)

The fits give TCDW = 90.06 and 92.11 K against 94 K. With TCDW fixed at 94 K the review's refit of points read from the figure gives β = 0.64-0.70; at 92 K, 0.54-0.56 (the data fit better with the lower temperature, so the exponent turns on a TCDW that is not fixed independently). The transition is first order [C-001], [C-007]. The c-axis response does follow the onset of CDW order.

## 4. Minor and cosmetic points

- Yc = 35 GPa rests on an epoxy correction not shown (A-03).
- Table I: the TCDW pressure derivatives do not follow from the stated inputs: the a column needs TCDW ≈ 113 K, the c column ≈ 83 K, and 2pa + pc = -0.30 /GPa (about -25 to -28 K/GPa) differs from Eq. (4) with the same coefficients (-16.3 K/GPa). Signs and ordering survive (C-09).
- The statement that piezo experiments "inherently" overestimate the in-plane response holds where m13 < 0 (about 65-88 K here), not at 92 K and above (D-07).
- Assignment of the upper dρ/dT feature, and its irrelevance to Tc, are untested (B-06, B-07).
- Eq. (4) predicts about -16 K/GPa for TCDW; measured suppression averages about -43 K/GPa up to 1.42 GPa [C-006]; its Tc prediction (+8 K/GPa) is of the measured order [C-005] (C-08).
- "1.6 to 2 times smaller" should read about 1.6 to 2.4 (C-10); the cause of the difference is untested (C-11).
- Fig. 1(h): 70 K on the panel, 100 K in the caption. The Young's modulus sentence is printed twice. Fig. 4(b) legend and text define m' with opposite signs. Fig. 2(a,b) is labelled ρ/ρ(6 K) but does not equal 1 at 6 K. Fig. 4(b) "difference channel = 0" sits near -1.
- The quoted TCDW of 94 K and the dρ/dT peak at 87 K are different markers.

## 6. References

[21] Frachet et al.: numbers correct as cited; its 0.28 ratio belongs to free uniaxial stress (supports in part). [19] Liu et al.: formula as cited, but the ratio inserted differs from its definition. [18] Qian et al.: supports the c-axis argument; its in-plane slopes are smaller than those Table I implies, which the paper does not discuss. [19] also reports a TCDW slope (-12.6 K/%) close to the implied one. [22]: abstract only; the slopes used could not be checked, and the abstract expects a small purely in-plane response, unlike Table I's a1 for TCDW.

## 7. Methods

Sound: direct strain measurement by image correlation; single-crystal Montgomery ρxx and ρyy; a well-conditioned pair of geometries; clear Tc shifts; in-plane sweeps and coefficients agree. Gaps: strain calibration details, two-point CDW slope, strain condition on the platform, ρ0 treatment, c-axis sweep versus coefficient mismatch, power-law fits, no uncertainties, sample count or data statement.

## 8. What would settle the open questions

1. (Smallest set, with 2 and 3) Print ka and kc with uncertainties and redo the decomposition with εzz = -(c13/c33)(εxx+εyy) over a range of constants, or measure εzz.
2. ρ0 and raw and subtracted coefficients at each strain.
3. TCDW at several strains, and c-axis sweeps with fitted slopes at 88-96 K.
4. Table I conversion formulas; power-law fits with fixed TCDW; comparison with hydrostatic data.
5. Supplemental Material, sample count, data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: unambiguous separation of A1g,1 and A1g,2 | established in part |
| B-01: Tc rises linearly | established |
| B-04: TCDW suppressed | established |
| C-01: Tc slope along c much larger | established |
| C-02: out-of-plane tuning far exceeds in-plane | established in part |
| C-03: c-axis control dictates the competition | established |
| C-05: A1g,2 dominates Tc | established |
| C-06: A1g,2 dominates TCDW | established in part |
| D-03: peaked in-plane, gradual c-axis onset | established |
| D-06: m13 comparable and opposite | established in part |
| D-08: order-parameter-like onset of m13 | established in part |
| D-09: mean-field exponent and coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-sample Montgomery measurement | 1 | Supported | none | Medium |
| A-02 | Zero-force point | 1 | Supported | none | High |
| A-03 | c-axis Young modulus | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Strain state on the titanium platform | 1 | Contradicted | Major | High |
| A-05 | Unambiguous disentanglement of the two A1g channels | 2 | Partially Supported | Major | High |
| A-06 | Earlier in-plane result | 1 | Supported | none | Medium |
| B-01 | Linear rise of Tc | 2 | Supported | none | High |
| B-02 | No saturation | 1 | Supported | none | High |
| B-03 | No splitting of the superconducting transition | 1 | Supported | none | High |
| B-04 | Suppression of TCDW | 2 | Supported | none | High |
| B-05 | CDW slope from a linear fit | 2 | Partially Supported | Major | High |
| B-06 | Origin of the two features | 2 | Unsupported | Minor | Medium |
| B-07 | Tc unaffected by the unstrained fraction | 2 | Partially Supported | Minor | Medium |
| B-08 | Competition between CDW and superconductivity | 1 | Supported | none | High |
| C-01 | Tc slope along c exceeds the in-plane one | 2 | Supported | none | Medium |
| C-02 | Out-of-plane efficiency far exceeds in-plane | 2 | Partially Supported | Major | High |
| C-03 | c-axis control dictates the competition | 2 | Supported | none | Medium |
| C-04 | CDW couples to both channels | 2 | Supported | none | Medium |
| C-05 | A1g,2 dominates the tuning of Tc | 2 | Supported | none | Medium |
| C-06 | A1g,2 dominates the tuning of TCDW | 2 | Partially Supported | Major | High |
| C-07 | Tc insensitive to in-plane symmetric strain | 2 | Unsupported | Major | Medium |
| C-08 | Hydrostatic response governed by c-axis strain | 2 | Partially Supported | Minor | Medium |
| C-09 | Relative pressure derivatives of Table I | 2 | Contradicted | Minor | Medium |
| C-10 | Comparison with Frachet et al. | 1 | Contradicted | Minor | High |
| C-11 | Cause of the difference | 2 | Unsupported | Minor | Medium |
| D-01 | Linear resistive response | 1 | Supported | none | Medium |
| D-02 | Opposite signs of the two responses | 1 | Supported | none | High |
| D-03 | Peak in plane, onset along c | 2 | Supported | none | Medium |
| D-04 | Strain-insensitive residual resistivity | 2 | Contradicted | Major | Medium |
| D-05 | Continuous increase below 60 K | 2 | Unsupported | Major | Medium |
| D-06 | m13 comparable and opposite | 2 | Partially Supported | Major | High |
| D-07 | Piezo experiments overestimate the in-plane response | 2 | Partially Supported | Minor | High |
| D-08 | Order-parameter-like onset of m13 | 2 | Partially Supported | Major | Medium |
| D-09 | Mean-field exponent and coupling | 2 | Partially Supported | Major | Medium |
| E-01 | Method as a robust probe | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Frachet et al., PRL 132, 186001 (read as arXiv v1) | full_text | confirmed |
| C-002 | Qian et al., PRB 104, 144506 (arXiv v2) | full_text | confirmed |
| C-003 | Liu et al., PRX 14, 031015 (arXiv v2) | full_text | confirmed |
| C-004 | Yang et al., Chin. Phys. B 32, 127101 | abstract | confirmed |
| C-005 | Chen et al., PRL 126, 247001 (arXiv v1) | full_text | confirmed |
| C-006 | Yu et al., arXiv:2102.10987 | full_text | confirmed |
| C-007 | Mu et al., Chin. Phys. Lett. 38, 077402 (arXiv v2) | full_text | confirmed |
| C-008 | Nie et al., Nature 604, 59 (paper's reference, triage only) | metadata | unverified |
| C-009 | Kuo et al., PRB 88, 085113 (paper's reference, triage only) | metadata | unverified |
| C-010 | Kuo et al., Science 352, 958 (paper's reference, triage only) | metadata | unverified |
| C-011 | Park et al., Rev. Sci. Instrum. 91, 083902 (paper's reference, triage only) | metadata | unverified |
| C-012 | Ortiz et al., PRL 125, 247002 (paper's reference, triage only) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material [26] was not supplied; arXiv has no ancillary files; the publisher page of the published version returned HTTP 403. A-03 and part of A-05 and C-09 depend on it.
- [22] was read as an abstract only; its slopes were reconstructed from Table I.
- Values from plots carry reading errors of about 5-10% (slopes) and ±0.3-0.5 units (Fig. 4). The exponent refit uses points read from the figure and no error weights.
- C-008 to C-012 were checked by record only; no statement of the review rests on them. The other background references were not record-checked or opened.
- Preprint versions were read for C-001, C-002, C-003, C-005 and C-007.
- A web search during the review listed a third-party summary page of this paper; it was not opened or used.
