# Review of "Interfacial polarity control of anomalous Hall effect in LaCoO3-SrIrO3 heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.07501v1 |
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

The paper grows four LaCoO3/SrIrO3 stacks, reversing both stacking order and substrate termination, and reports an anomalous Hall effect (AHE) in exactly the two whose nominal interface is LaO/IrO2. That on/off pattern is shown. The explanation, that those two are electron doped and the AHE is an intrinsic effect switched by band filling, is not. Charge was not measured on any transport film; published measurements on the same LCO-on-SIO geometry, and theory the paper itself cites, move electrons out of SrIrO3 there; and the paper's ordinary Hall slopes do not follow the nominal doping. The intrinsic-mechanism argument rests on three points covering 6% in conductivity.

**In plain language.** The authors can switch a magnetic electrical signal on or off by changing the order in which atomic layers are stacked. That is a real observation. Their explanation for why it happens (adding or removing electrons) has not been demonstrated, and some existing evidence points the other way.

## 2. What the paper establishes

- Atomically resolved images support the intended interface terminations, including the inverted ones on the SrRuO3/SrTiO3 template (A-01, A-02, A-03). The four-stack matrix with reversed termination is a well-designed control.
- AHE with hysteresis appears in LS and R-SL and not in SL or R-LS (C-01, C-02, C-03). The R-SL signal is 16 times smaller than in LS. One film per configuration is shown.
- The ordinary Hall slopes group by stacking order as stated (B-05).
- In 3 uc SrIrO3-on-top films, the two terminations shift the photoemission bands in opposite directions relative to a reference (narrower form of B-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The doping sign assigned to the transport films is not measured and is contradicted (C-04, B-04, B-01)

LS and SL are labelled electron and hole doped from formal layer charges (Fig. 1). A study of a 10-layer LaCoO3 on 10-layer SrIrO3 bilayer on TiO2-terminated SrTiO3, the LS geometry, finds Co reduced toward 2+ and SrIrO3 depleted of electrons, with AHE present [C-002, the paper's reference 22]. A later study by the same group finds Ir depleted by X-ray absorption, in superlattices containing both interface types and in a 10/10 bilayer of the LS geometry [C-005]. First-principles work cited by the paper moves charge from SrIrO3 to the cobaltate at this kind of interface [C-003; C-004, with n-type read as LaO/IrO2, the convention of C-005]. C-004 also moves charge into SrIrO3 at the p-type interface, the reverse of the labels on that side too. In the paper's own data, the single-band electron density from the 100 K slopes is 2.9e20 cm^-3 in LS and 3.0e21 cm^-3 in SL, the reverse of the labels. SrIrO3 is multiband and film quality may differ, so this last point is indicative only. The paper's photoemission (Fig. 3) does show the labelled signs, but only in 3 uc SrIrO3-on-top films, not in LS. The outside data are not measurements on the authors' films, and growth conditions differ, which is why confidence is Medium. A valence measurement (EELS or XAS) on the four transport films would settle it.

#### I-2: The band-filling mechanism is not demonstrated (E-01)

No band filling is measured in a transport film and no calculation is given at measured fillings. The paper itself says ARPES, transport and theory are on different geometries. Theory finds intrinsic AHE for both interface polarities [C-004]. A continuous filling control on one structure would test the claim.

#### I-3: The data cannot identify an intrinsic mechanism (D-02, D-03)

The LS plateau is three points with conductivity from 331 to 350 S/cm. The fitted exponent is -0.6; with an assumed 5% error on the anomalous resistivity its uncertainty is about ±1.3. The films (330 to 830 S/cm) lie far below the regime in which a scattering-independent plateau is established, roughly 1e4 to 1e6 S/cm [C-001]. The R-SL points change by 9% over a 4% range (exponent about -2.4, uncertain by about ±1.8), too little to show that they replicate LS (D-03, Major). An intrinsic contribution is not excluded, and calculations predict one [C-004].

### 3.2 Major

#### I-4: ARPES covers only thin SrIrO3-on-top films (B-02)

No LaCoO3-on-SrIrO3 interface is probed. The downward shift for R-S3L10 is about 30 meV at fixed energy, against 85 meV between fitted band maxima.

#### I-5: LaCoO3 magnetism is never measured (C-05)

Termination could switch LaCoO3 ferromagnetism or interface exchange off. Without magnetometry or XMCD the data show dependence on the interface, not that carrier transfer rather than magnetism governs it.

#### I-6: The cited theory does not support electron-doping selectivity (E-02)

Reference 28 does predict double Weyl points and AHE, as the paper says, but has SrIrO3 losing electrons; reference 29 predicts AHE for both polarities. So the theory does not back electron-only AHE. Both were read at abstract level.

#### I-7: Contribution of the 1 uc SrRuO3 layer (A-04)

The evidence is in Figure S2, which is missing. At 300 K both SrRuO3-containing films have rho_xx = 1.21 mOhm cm and both others 1.95. If rho is normalised to 10 uc SrIrO3, the difference corresponds to a parallel 1 uc layer of about 320 uOhm cm, which is metallic. A cited source reports monolayer SrRuO3 to be a metal [C-006]. This could affect the R-series resistivities, Hall slopes and conductivities, though it cannot by itself explain AHE in R-SL and not R-LS.

#### I-8: Broader framing as polarity engineering (E-05)

The atomic sequence is shown to be a usable switch. Charge polarity and topology as its causes are not.

## 4. Minor and cosmetic points

- The e/Ir values (B-03) reproduce as carriers per 2D cell with two pockets; per Ir in a 3 uc film they would be about three times smaller unless confined to one layer. No uncertainties.
- The ordinary Hall fit range is not given, and the LS 5 K loop is still open at ±6 T and closes only near ±9 T (C-06).
- The LS plateau is only near-constancy over 6% (D-01).
- LS > SL and R-LS > R-SL in rho_xx does not hold at 300 K (E-03).
- Fig. 4i does not give the sigma_xx plotted for LS and R-LS (D-04): 324 to 513 S/cm for LS against up to 573 in Fig. 2d, and 404 to 826 against about 360 to 745 for R-LS in Fig. 4g. SL and R-SL agree. The low-temperature plateau and the on/off pattern do not depend on the mismatch.

## 6. References

Reference 22 supports the AHE citation but reports the opposite charge-transfer direction, which the paper does not mention. References 28 and 29 support a role for charge transfer and Weyl points, not electron-only AHE. Reference 30 places these films outside the intrinsic-plateau regime. Reference 36 reports a metallic monolayer SrRuO3. Reference 33 has an erratum that was not read [C-010]. Several background records were not checked (rate limits).

## 7. Methods

Sound: terminations imaged, antisymmetrised Hall data, correct tensor inversion, a reversed-termination control matrix. Gaps: no chemical map; no valence or magnetic measurement on transport films; no replicates or uncertainties; scaling over too narrow a range; inconsistent resistivity data; missing supplementary figures; data on request only.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1 and 2):
1. Co L and Ir L XAS or EELS on LS, SL, R-LS, R-SL, including buried interfaces.
2. Disorder or gate series on one stack: sigma_xy versus sigma_xx at fixed low temperature, with carrier density.

Also:
3. XMCD or SQUID magnetometry on all four films.
4. rho_xx(T) source data for Figs. 2d, 4g, 4i; Figures S1 and S2; a no-SrIrO3 template control.
5. Replicate growths, and stated fit windows with uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: charge sign controlled by stacking and termination | established in part |
| B-02: ARPES confirms sign reversal | established in part |
| C-03: AHE configuration reverses with termination | established |
| C-04: AHE only under electron doping | contradicted |
| C-05: not merely proximity to ferromagnetic LCO | established in part |
| D-02: intrinsic origin | not established |
| E-01: governed by band filling | not established |
| E-05: polarity as design variable | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | LS and SL interfaces | 1 | Supported |  | Medium |
| A-02 | R-LS and R-SL interfaces | 1 | Supported |  | Medium |
| A-03 | SrO-terminated template | 2 | Supported |  | Medium |
| A-04 | Is the 1 uc SrRuO3 layer electrically silent? | 2 | Cannot Evaluate | Major | Medium |
| B-01 | Control of the induced charge sign | 2 | Partially Supported | Major | Medium |
| B-02 | ARPES confirmation | 2 | Partially Supported | Major | Medium |
| B-03 | Charge modulation values | 2 | Partially Supported | Minor | Medium |
| B-04 | Sign reversal between LS and SL | 2 | Contradicted | Major | Medium |
| B-05 | Hall-slope families | 1 | Supported |  | High |
| C-01 | AHE in LS | 2 | Supported |  | High |
| C-02 | No AHE in SL | 2 | Supported |  | Medium |
| C-03 | Reversal with termination | 2 | Supported |  | Medium |
| C-04 | AHE only under electron doping | 3 | Contradicted | Critical | Medium |
| C-05 | More than proximity to LCO | 2 | Partially Supported | Major | Medium |
| C-06 | Hall decomposition | 1 | Partially Supported | Minor | Medium |
| D-01 | LS plateau | 2 | Partially Supported | Minor | High |
| D-02 | Intrinsic origin | 2 | Unsupported | Critical | Medium |
| D-03 | R-SL replicates LS | 2 | Unsupported | Major | Medium |
| D-04 | Conductivity inputs | 1 | Contradicted | Minor | High |
| E-01 | Band filling governs the AHE | 3 | Unsupported | Critical | Medium |
| E-02 | Agreement with theory | 2 | Partially Supported | Major | Medium |
| E-03 | Resistivity ordering | 1 | Partially Supported | Minor | High |
| E-04 | Priority of the sign reversal | 2 | Supported |  | Low |
| E-05 | Polarity as design variable | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Nagaosa et al.: doi:10.1103/RevModPhys.82.1539 | full_text | confirmed |
| C-002 | A. K. Jaiswal et al.: doi:10.1002/adma.202109163 | full_text | confirmed |
| C-003 | S. Rom et al.: doi:10.1063/5.0113188 | abstract | confirmed |
| C-004 | S. Rom et al.: doi:10.1103/PhysRevMaterials.9.035003 | abstract | confirmed |
| C-005 | A. K. Jaiswal et al.: arXiv:2603.25514 | full_text | confirmed |
| C-006 | B. Sohn et al.: doi:10.1038/s41467-021-26444-z | abstract | confirmed |
| C-007 | H. G. Lee et al.: doi:10.1002/adma.201905815 | abstract | confirmed |
| C-008 | W. Sun et al.: doi:10.1063/5.0099149 | abstract | confirmed |
| C-009 | A. K. Jaiswal et al.: doi:10.1002/adfm.202308346 | abstract | confirmed |
| C-010 | S. Hahn et al., erratum to reference 33: doi:10.1103/lf4k-zt7n | metadata | unverified |

## Appendix C: Limits of this review

Figures S1 and S2 were not available. References 24, 28, 29, 31, 35 and 36 were read at abstract level only; the erratum to reference 33 was not read; the publisher copy of reference 28 was blocked by the network policy. Values from figures were read or digitised by this review and carry the stated reading errors. The SrRuO3 metallic-resistivity benchmark is from recall and unverified. Some background reference records were not checked, so the paper's reference list is not fully verified. No raw data were available.
