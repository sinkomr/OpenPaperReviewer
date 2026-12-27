# Review of "Coexistence of superconductivity and magnetic order in BaFe2S3: evidence for orbital-selective delocalization"

| | |
|---|---|
| Paper | arXiv:2610.38966v1 (with its Supplementary Information) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows BaFe2S3 under pressure with x-ray and neutron diffraction, Fe Kβ emission spectroscopy and resistivity. It reports that stripe antiferromagnetism persists with a moment near 1.4 µB to 7.7 GPa while the local moment falls by nearly 80 %, attributes this to orbital-selective delocalization, and states that superconductivity and magnetic order coexist. The diffraction results stand. The coexistence does not as shown: it rests on nominal pressure ranges from different specimens and set-ups, on a weak superconducting signature, and on no volume-fraction measurement, while the lattice volumes suggest the neutron and x-ray pressure scales differ by about 1.5 GPa in the decisive range. This last point is the single most important reason. The near-80 % suppression applies only above the range where order exists, and the orbital-selective picture is a possible reading rather than a demonstrated one.

**In plain language.** The authors squeezed a magnetic material until it showed signs of superconducting. Their data show that the magnetism survives strong squeezing. They do not show that magnetism and superconductivity exist together in the same piece of material at the same pressure. The explanation offered for the behaviour is reasonable but not yet tested.

## 2. What the paper establishes

- The low-pressure structure lacks C centring, and Cmcm describes the lattice from 1.5 to 16.5 GPa (B-01, B-03). The x-ray work uses a helium medium with deposited structures.
- Stripe-type order is present to a nominal 7.7 GPa with an ordered moment of 1.3-1.4(2) µB and is not seen at 9.9 GPa (C-02, C-03, C-04). Unsubtracted neutron data and fits are shown, and Mössbauer work reaches a consistent picture [C-001].
- The Kβ intensity ratio falls strongly under pressure and levels near 0.2 above 12 GPa (D-05), using an established technique (D-01).
- Resistivity falls with pressure; at 7.5 GPa it is weakly metallic at high temperature and semiconducting below (E-02); no downturn appears at 9.8 GPa (E-06), where ρ is close to T² (E-08).
- The transition and superconductivity with Tc up to 24 K under pressure are established in the literature (A-02) [C-003].

## 3. Main problems

### 3.1 Critical

#### I-1: Coexistence of superconductivity and magnetic order is not shown (F-01)

Neutrons (ground powder, methanol-ethanol, Pb gauge) find order to 7.7 GPa; resistivity (a crystal, Daphne 7373, room-temperature ruby) finds a 3 % downturn at 7.5 GPa and a large one at 8.2 GPa (Fig. 4b). No point or specimen has both, neither probe measures a superconducting volume fraction, and phase separation is not excluded. Earlier Mössbauer data keep order to 9.1 GPa [C-001], and other transport studies place superconductivity from about 10 GPa [C-002, C-007]. Coexistence in a narrow range remains possible. Resolve with a volume-sensitive magnetic probe and susceptibility on one loading.

### 3.2 Major

#### I-2: Superconducting signature and pressure window (E-03, E-07)

At 7.5 GPa the drop is about 3 % (Fig. 4b), with no zero resistance, field or susceptibility test; this is the only downturn below the 7.7 GPa at which order was measured. The window of 6.5 to 9.0 GPa uses a lower bound from the 5.5 GPa curve, which stops near 87 K (Fig. 4a; E-05), an upper bound from one 9.8 GPa curve, and differs from other studies [C-002, C-007], which the paper does not discuss. The 8.2 GPa drop (about 55-60 %) is probably partial superconductivity (E-04). Field dependence, susceptibility and repeat runs would resolve it.

#### I-3: Pressure scale between probes (C-01)

Recomputed from Tables S1 and S2, the neutron cell at 5.5 GPa (468.3 Å3) is 3.8 % larger than the x-ray cell at 5.5 GPa (450.99 Å3). On the x-ray V(P) the neutron 5.5 and 7.7 GPa cells sit near 3.9 and 6.2 GPa. Non-hydrostatic stress or poor lattice constants may contribute. If the offset is one of pressure, the overlap in I-1 shrinks or vanishes. Comparing the Pb and x-ray scales explicitly would resolve it.

#### I-4: The 80 % suppression and the range of the order (D-04)

Ambient-normalized S/S0 is about 0.32-0.58 between 5 and 9.4 GPa and reaches 0.15-0.26 only from 12 GPa, above the range of order (Fig. 3b). Where order exists the fall is therefore about 40-70 %. S0 is not stated: read as a spin ratio, the 7.1 GPa value allows the 1.3 µB ordered moment if the ambient spin is 2, but falls short for much smaller S0. Covalency can also change the Kβ signal [C-016], and the probes were at 300 K and 10 K. State S0, and measure XES at low temperature.

#### I-5: Orbital selectivity and what follows from it (F-02, F-06, F-09)

No probe resolves orbitals, which the Discussion says itself; the Abstract and closing paragraph nonetheless state the mechanism, two populations "revealed by our measurements", no need for phase separation, and a model system. Covalency change, a uniform moment reduction or a partial spin crossover are not excluded, and Mössbauer work explains the magnetic pressure dependence without orbital selectivity [C-001] and saw phase separation in one of two runs at 9.9 GPa. Worded as "consistent with an orbital-selective scenario", F-02 stands.

## 4. Minor and cosmetic points

- A-01 (Minor): TN and stripe order hold; the quoted moment range is high and ref. 16 does not exist as titled.
- A-03 (Minor): The theoretical picture has support, but one of the five references (ref. 18) could not be found at all.
- A-04 (Minor): The cited work's abstract describes no DMRG and no stripe-ordered state; an uncited DMRG study supports part of the statement.
- A-05 (Minor): Ref. 22 used x-ray emission spectroscopy and neutrons, not resonant inelastic x-ray scattering.
- A-06 (Minor): "Previous studies were limited to low pressure" is contradicted: Mössbauer spectroscopy had followed the order to 9.9 GPa [C-001]. The work should be cited and compared.
- B-02 (Minor): The data bracket the transition between 0.3 and 1.5 GPa; 'near 1 GPa' is not measured.
- B-04 (Minor): Ref. 24 does report a jump near 1 GPa, but a second neutron study found none and the transition here is only bracketed.
- B-05 (Minor): No Fe-S-Fe angle or exchange constant is reported.
- B-06 (Minor): No pattern or composition is given, and ref. 23 was not readable beyond its record.
- C-05 (Minor): A persisting moment does not by itself show a separate, shielded set of electrons.
- D-02 (Minor): The overall fall is large, but the 9.4 GPa point rises above the 7.1 GPa point.
- D-03 (Minor): There is no 8 GPa measurement, and neighbouring points give 0.32 and 0.47 of ambient.
- D-06 (Minor): The ambient point is plotted at 0.93 and the 1.8 GPa point at 1.00, so the data are not normalized to ambient.
- E-01 (Minor): Resistivity falls strongly with pressure, but no activation analysis is shown.
- E-04 (Minor): The 22 K onset is a rounded resistivity maximum, with no stated criterion or field test.
- E-05 (Minor): The 5.5 GPa curve stops near 87 K, so absence of superconductivity there is not shown.
- E-09 (Minor): The 12 GPa data are clearly concave in T² and correspond to an exponent near 1.5.
- E-10 (Minor): The 12 GPa coefficient comes from a T² fit that the data do not follow, and no uncertainty is given.
- E-11 (Minor): The cited study's list of media does not include Daphne 7373, and no hydrostaticity measure is shown.
- E-12 (Cosmetic): Ref. 30 is an organic Mott insulator; ref. 31 concerns a quasi-one-dimensional organic metal with a spin-density wave.
- F-03 (Minor): No probe separates two electron populations; "revealed by our measurements" overreaches.
- F-04 (Minor): No density of states, correlation strength or Fe-S bond length is measured or computed here.
- F-05 (Minor): No itinerant density is measured, and the paper's more metallic 9.8 and 12 GPa samples show no superconductivity.
- F-07 (Minor): Ref. 22 gives 2.8 µB as the ambient-pressure block-order moment and 2.1(2) and 1.9(3) µB under 4.2 and 7.7 GPa.
- F-08 (Minor): A two-compound speculation with no itinerant fraction or density of states, which the paper itself calls tentative.
- The Supplement calls itself the companion of a Scientific Reports article; the version reviewed is the arXiv preprint.
- The two resistivity points at 9.8 and 12 GPa show no superconductivity where the discussion expects itinerancy to favour it (F-05).

## 6. References

Records of all 44 references were looked up. Ref. 16 is registered under a different title and a different compound (Ba1-xKxFe2Se3) [C-008], although it is cited for the ambient moment and TN. Ref. 18 could not be found [C-009]. Ref. 22 does not report resonant inelastic x-ray scattering, and its 2.8 µB is the ambient value [C-006]. Ref. 9 does not contain the 24 K value, which is in ref. 11 [C-002, C-003]. Ref. 24 supports the 1 GPa anomaly [C-004], although another study saw no moment change [C-005]. Ref. 20 (abstract only) names neither DMRG nor stripe order [C-011]. Ref. 44 does not list Daphne 7373 among its media (abstract only) [C-012].

## 7. Methods

Sound: helium-loaded single-crystal diffraction with deposited structures; neutron data shown with and without background; one synthesis batch; XES with a non-magnetic reference. Gaps: no superconductivity test beyond resistance; no common pressure scale; IAD normalization unstated; one magnetic reflection with a 46 % agreement factor at 2 GPa; no upper limit at 9.9 GPa; T² fit that the 12 GPa data do not follow; XES and transport data only on request.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical finding.

1. muSR, NMR or Mössbauer and ac susceptibility on the same loading at 7-10 GPa.
2. Field and current dependence of the 7.5 and 8.2 GPa downturns, and repeat runs.
3. A common pressure calibration: compare neutron, x-ray and transport-cell scales.
4. Low-temperature XES with stated S0 and line-shape analysis.
5. Orbital-resolved spectroscopy, or a calculation on the measured structures that gives both moments.
6. Resistivity to low temperature at 5.5 GPa; free-exponent fits at 9.8 and 12 GPa.
7. Corrections to refs. 16, 18, 22 and 44, and discussion of the Mössbauer and transport literature.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: stripe order robust to 7.7 GPa | established |
| C-04: ordered moment about 1.4 µB, suppressed between 7.7 and 9.9 GPa | established |
| D-04: local moment suppressed nearly 80 % while order persists | established in part |
| F-01: superconductivity and magnetic order coexist | not established |
| F-02: orbital-selective mechanism | established in part (compatible, not discriminated) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ambient-pressure magnetic ground state | 1 | Partially Supported | Minor | High |
| A-02 | Applying pressure drives BaFe2 S3 through an… | 1 | Supported |  | High |
| A-03 | Orbital-selective background | 2 | Partially Supported | Minor | Medium |
| A-04 | Theory cited for stripe order plus itinerancy | 2 | Partially Supported | Minor | Medium |
| A-05 | BaFe2Se3 precedent | 2 | Partially Supported | Minor | High |
| A-06 | Novelty of the pressure range | 2 | Contradicted | Minor | High |
| B-01 | At ambient pressure and low temperature, BaFe2 S3… | 2 | Supported |  | Medium |
| B-02 | Transition pressure | 2 | Partially Supported | Minor | High |
| B-03 | the Cmcm symmetry remains stable upon further compression,… | 1 | Supported |  | Medium |
| B-04 | the transition pressure (∼ 1 GPa) coincides remarkably well… | 2 | Partially Supported | Minor | High |
| B-05 | Superexchange explanation | 2 | Unsupported | Minor | Medium |
| B-06 | Sample characterization | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Neutron pressure scale | 2 | Partially Supported | Major | Medium |
| C-02 | Stripe order persists to 7.7 GPa | 2 | Supported |  | Medium |
| C-03 | the magnetic reflections do not show significant broadening… | 1 | Supported |  | Medium |
| C-04 | Ordered moment and its suppression | 2 | Supported |  | Medium |
| C-05 | Shielded localized electrons | 2 | Unsupported | Minor | Medium |
| D-01 | XES is a bulk-sensitive, element-selective technique that… | 1 | Supported |  | High |
| D-02 | Continuity of the suppression | 2 | Partially Supported | Minor | Medium |
| D-03 | Quoted suppression values | 2 | Partially Supported | Minor | High |
| D-04 | Eighty per cent suppression alongside robust order | 3 | Partially Supported | Major | Medium |
| D-05 | Above 10 GPa, the local moment reaches a plateau at… | 2 | Supported |  | Medium |
| D-06 | Normalization of S/S0 | 1 | Contradicted | Minor | High |
| E-01 | Deviation from activated transport | 1 | Partially Supported | Minor | High |
| E-02 | Around 7 GPa, a high-temperature metallic response develops… | 1 | Supported |  | Medium |
| E-03 | Superconductivity at 7.5 GPa | 3 | Unsupported | Major | Medium |
| E-04 | Onset at 8.2 GPa | 2 | Partially Supported | Minor | Medium |
| E-05 | Absence at 5.5 GPa | 2 | Unsupported | Minor | High |
| E-06 | is absent at 5.5 and 9.8… | 3 | Supported |  | Medium |
| E-07 | Superconducting pressure window | 2 | Unsupported | Major | High |
| E-08 | At higher pressures (9.8 and 12 GPa), the low-temperature… | 1 | Supported |  | Medium |
| E-09 | Fermi-liquid behaviour at 12 GPa | 1 | Contradicted | Minor | High |
| E-10 | Trend of A | 2 | Unsupported | Minor | Medium |
| E-11 | Daphne 7373 hydrostaticity | 2 | Unsupported | Minor | Medium |
| E-12 | Organic analogy | 1 | Partially Supported | Cosmetic | Medium |
| F-01 | Coexistence of superconductivity and antiferromagnetism | 3 | Unsupported | Critical | Medium |
| F-02 | Orbital-selective mechanism | 3 | Partially Supported | Major | Medium |
| F-03 | Two populations revealed | 3 | Unsupported | Minor | High |
| F-04 | Density of states increase | 2 | Unsupported | Minor | Medium |
| F-05 | Threshold for superconductivity | 2 | Unsupported | Minor | High |
| F-06 | Phase separation and criticality not needed | 3 | Unsupported | Major | High |
| F-07 | BaFe2Se3 moment under pressure | 2 | Contradicted | Minor | High |
| F-08 | Tc and itinerant fraction | 2 | Unsupported | Minor | High |
| F-09 | Model-system conclusion | 3 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Materne et al., Bandwidth controlled insulator-metal transition in BaFe2S3: A Mössbauer study under pressure, Phys. Rev. B 99, 020505 (2019) | full_text | confirmed |
| C-002 | H. Takahashi et al., Pressure-induced superconductivity in the iron-based ladder material BaFe2S3, Nat. Mater. 14, 1008 (2015) | full_text | confirmed |
| C-003 | T. Yamauchi et al., Pressure-Induced Mott Transition Followed by a 24-K Superconducting Phase in BaFe2S3, Phys. Rev. Lett. 115, 246402 (2015) | abstract | confirmed |
| C-004 | S. Chi et al., Magnetic Precursor of the Pressure-Induced Superconductivity in Fe-Ladder Compounds, Phys. Rev. Lett. 117, 047003 (2016) | full_text | confirmed |
| C-005 | L. Zheng et al., Gradual enhancement of stripe-type antiferromagnetism in the spin-ladder material BaFe2S3 under pressure, Phys. Rev. B 98, 180402 (2018) | full_text | confirmed |
| C-006 | W.-G. Zheng et al., Universal stripe order as a precursor of the superconducting phase in pressurized BaFe2Se3 spin ladder, Commun. Phys. 5, 183 (2022) | full_text | confirmed |
| C-007 | T. Aoyama and K. Ohgushi, Magnetotransport properties of iron-based ladder compounds BaFe2S3 and BaFe2Se3 under high pressure, arXiv:2607.07326 (2026) | full_text | confirmed |
| C-008 | J. M. Caron et al., Orbital-selective magnetism in the spin-ladder iron selenides Ba1−xKxFe2Se3, Phys. Rev. B 85, 180405 (2012) | full_text | confirmed |
| C-009 | Paper ref. 18 as printed: Y. Nambu et al., Orbital-selective Mott transition in the iron-based ladder compound BaFe2S3, Phys. Rev. B 92, 054520 (2015) | none | unverified |
| C-010 | N. D. Patel et al., Magnetic properties and pairing tendencies of the iron-based superconducting ladder BaFe2S3: combined ab initio and density matrix renormalization group study, arXiv:1604.03621 (2016) | full_text | confirmed |
| C-011 | L. Craco and S. Leoni, Microscopic description of localization-delocalization transitions in BaFe2S3, Phys. Rev. B 98, 195107 (2018) | abstract | confirmed |
| C-012 | S. Klotz et al., Hydrostatic limits of 11 pressure transmitting media, J. Phys. D 42, 075413 (2009) | abstract | confirmed |
| C-013 | Y. Oubaid et al., New insight on the phase diagram of the superconducting iron spin ladder BaFe2S3, arXiv:2503.10942 (2025) | full_text | confirmed |
| C-014 | D. Ootsuki et al., Coexistence of localized and itinerant electrons in BaFe2X3 (X = S and Se) revealed by photoemission spectroscopy, Phys. Rev. B 91, 014505 (2015) | full_text | confirmed |
| C-015 | R. Arita et al., Ab initio downfolding study of the iron-based ladder superconductor BaFe2S3, Phys. Rev. B 92, 054515 (2015) | abstract | confirmed |
| C-016 | S. Lafuerza et al., Chemical sensitivity of Kβ and Kα X-ray emission from a systematic investigation of iron compounds, Inorg. Chem. 59, 12518 (2020) | abstract | confirmed |
| C-017 | G. Vankó et al., Probing the 3d spin momentum with X-ray emission spectroscopy, J. Phys. Chem. B 110, 11647 (2006) | abstract | confirmed |
| C-018 | T. Vuletić et al., Coexistence of superconductivity and spin density wave orderings in the organic superconductor (TMTSF)2PF6, Eur. Phys. J. B 25, 319 (2002) | abstract | confirmed |
| C-019 | H. Taniguchi et al., Superconductivity at 14.2 K in layered organics under extreme pressure, J. Phys. Soc. Jpn. 72, 468 (2003) | abstract | confirmed |
| C-022 | J. Herbrych et al., Novel magnetic block states in low-dimensional iron-based superconductors, Phys. Rev. Lett. 123, 027203 (2019) | abstract | confirmed |
| C-023 | L. Craco and S. Leoni, Pressure-induced orbital-selective metal from the Mott insulator BaFe2Se3, Phys. Rev. B 101, 245133 (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- C-009 (the paper's ref. 18) was not found, so verification is partial.
- Several sources were read as abstracts only (C-003, C-011, C-012, C-015 to C-019, C-022, C-023); some arXiv versions were read in place of the published ones.
- References outside the reading list were checked for their records only.
- CCDC and ILL data were not opened; no raw XES or transport data were available.
- Values from figures carry the stated reading uncertainties.
- No person has checked this review.
