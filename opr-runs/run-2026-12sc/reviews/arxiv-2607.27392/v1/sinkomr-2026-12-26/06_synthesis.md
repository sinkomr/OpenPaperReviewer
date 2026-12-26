# Review of "Anomalous Microwave Response in YBCO Resonators beyond the Two-Level-System Model"

| | |
|---|---|
| Paper | arXiv:2607.27392v1 |
| Notices on the paper | none found on the arXiv page; a journal version (doi:10.1103/j3j9-hngq) exists and was not reviewed |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ten YBCO coplanar-waveguide resonators on two chips from 70 mK to 40 K. Below about 6 K both the resonance frequency and the internal quality factor Qi rise with temperature, and the paper argues that two-level systems (TLS) cannot be the whole explanation. The measurements and that central negative conclusion stand: most of the loss does not depend on drive power, the frequency curve does not have the TLS shape, and the loss keeps falling to 6 K. The positive explanation is much weaker. The added paramagnetic term fits the frequency data, but its fitted size would need about 10 to 30 spin-1/2 moments per YBCO unit cell if it came from local moments (claim D-02), and the alternative, Andreev bound states, is not fitted or tested. Several supporting statements also need correction: TLS theory does not predict a frequency shift that saturates at hf/k, the two curves in Fig. 4(b) are not the equations named in its caption, and the abstract's range of maximum Qi disagrees with the paper's own table.

**In plain language.** The team measured tiny superconducting circuits made from a high-temperature superconductor at temperatures near absolute zero. They see a behaviour that looks like a well-known source of loss (atomic-scale defects in insulating layers), and give good reasons why that cannot be the full story. Their suggested cause, magnetic defects inside the superconductor, would need far more magnetic atoms than the material can hold, so the cause remains open.

## 2. What the paper establishes

- **Performance (B-01, F-03, F-04).** Qi at 70 mK is 4.8×10³ to 1.0×10⁴ and peaks at 6.8×10³ to 1.66×10⁴ near 6 to 8 K. The first points of the temperature sweeps match Table A1.
- **Low-temperature behaviour (B-06, B-07, E-02).** All ten resonators show the two rises, continuing far above hf/k, and the loss follows an approximately logarithmic law.
- **TLS alone is not enough (B-05, C-01, C-02, F-05).** The reviewer digitized the figures from their vector data and refitted them: a TLS-shaped frequency shift misses the data even with its amplitude free (rms 0.025 to 0.028×10⁻³ against 0.0081×10⁻³ for the paper's paramagnetic curve).
- **Fitting (C-04, C-05, F-01).** An added Curie-Weiss-shaped kinetic-inductance term with a near-quadratic λ(T) describes the frequency shift to 40 K.
- **Good practice shown.** Ten resonators across two films, complex-Qc circle fits, a power sweep, and a full table of fit parameters. The paper says itself that it cannot distinguish moments from bound states and that the origin of the logarithmic loss is unknown.

## 3. Main problems

### 3.1 Critical

None. No finding removes a headline claim in every narrower form.

### 3.2 Major

#### I-1: The paramagnetic mechanism is not supported (D-01, D-02)

**Calculation.** Eq. 6 uses µr = 1 + c/(T+θ), so c/θ is the zero-temperature susceptibility: Table A1 gives 0.08 to 0.14. The Curie law, c = n µ0 µeff²/(3kB) with µeff = 1.73 µB, gives c = n × 7.8×10⁻³⁰ K m³. For c = 0.86 K (chip 1) the density is n = 1.1×10²⁹ m⁻³, about 19 moments per unit cell containing three Cu sites; chip 2 (c = 0.56 K) gives about 12; the table's range is about 10 to 34. The paper calls the moments dilute (Sec. VI). A 1 % moment fraction per planar Cu would give c near 10⁻³ K. The relation λ_eff = √µ λ is standard [C-002].

This would be wrong if Table A1 used a different convention for c from Eq. 6; a factor of ten would still not rescue the dilute-moment reading.

The other candidate, surface Andreev bound states, has a clean-limit 1/T form [C-002], which the paper says is cut off by broadening. In a reviewer refit, a 1/(T+Γ) term fits as well as the paper's curve only if Γ is about 8 K or more. No bound-state expression (broadened forms exist [C-003]) or broadening scale is tested (D-03, partially supported, minor). What stands is that an extra term of this shape describes the upturn; its origin is open. **To resolve:** state the moment density implied by c; fit the broadened bound-state form; measure ∆fr/fr(T) under a dc field and on a non-YBCO reference.

#### I-2: Power dependence is not absent on chip 2 (B-04)

Chip 1 changes by 1 to 7 % over 50 dB. On chip 2 one resonator falls from 7.41×10³ to 5.85×10³ (−21 %) and another rises from 6.69×10³ to 7.91×10³ (+18 %), about 4 to 6 error-bar half-heights. The rise has the sign of TLS saturation; the fall does not. Photon numbers and the sweep temperature are not given. The conclusion that most of the loss is not TLS-like survives. **To resolve:** Qi against photon number at a stated temperature, and a discussion of the chip 2 changes.

![Fig. 2(a): Qi against drive power](figures/fig2a_power.png)

*Look at the two blue chip 2 traces that cross at low power. From Fig. 2(a) of Zheng et al., arXiv:2607.27392v1; cropped, reproduced for comment.*

#### I-3: Maximum-Qi range in the abstract (B-02)

The abstract and Sec. II give 8×10³ to 1.2×10⁴ near 6 K. Table A1 gives 6831 to 16564, Fig. 2(c) peaks at 5.6 to 7.9 K, and Sec. V says about 7×10³ to 1.7×10⁴ near 6 to 8 K. The last is correct and should replace the other.

## 4. Minor and cosmetic points

- **C-03 (Contradicted, minor).** TLS theory does not predict a frequency shift that saturates at hf/k. For T ≫ hf/kB the paper's Eq. 2 becomes (FδTLS/π)[ln(2πkBT/hf) + Ψ(½)], which keeps growing; McRae et al. give the same expression [C-001]. At 4.93 GHz, in units of FδTLS, it is 0.42 at 1 K and 1.15 at 10 K. The saturation argument should be dropped for ∆fr/fr; the line-shape argument (C-01, C-02) carries the conclusion.
- **E-08.** No d-wave quasiparticle loss calculation is compared with the low-temperature data, so the Sec. I statement that existing models cannot capture the trend is not shown. Low-temperature d-wave conductivity is not a simple function of carrier number [C-018, abstract only]. Sec. IV and the abstract already leave the origin open.
- **F-02.** σ1 is derived above the Qi maximum but no τ is extracted or compared with a d-wave τ(T). The Sec. VI sentence should speak of σ1, not τ.
- **E-03 (Contradicted, minor).** Neither curve in Fig. 4(b) is what the caption says. The solid curve is exactly 1/Qi = 1.451×10⁻⁴ − 1.506×10⁻⁵ ln T, not Eq. 11 (Qi = A + B ln T); Eq. 11 with the Table A1 values does fit the data. The dashed curve is exactly 1/Qi = 1.335×10⁻⁴ + 6.47×10⁻⁵ tanh(hf/2kT), with a constant term absent from Eq. 10.

![Fig. 4(b): data with the two plotted curves](figures/fig4b_fits.png)

*The solid line bends upward on the logarithmic axis, which Eq. 11 cannot do. From Fig. 4(b) of Zheng et al., arXiv:2607.27392v1; cropped, reproduced for comment.*

- **E-01.** The saturation of the "TLS fit" comes from that unstated constant; with it, TLS indeed cannot follow the rise from 1 to 6 K.
- **A-03.** The ±6 nm and ±9 nm on λab(0) are scatter only. A reviewer estimate (assumed Lk/Lg ≈ 0.08) puts about 8 % change in λ per 0.5 % error in the simulated frequency.
- **A-05.** One chip per film type cannot attribute the λ difference to growth chemistry.
- **B-03.** The cited YBCO resonator data were taken at 2 to 24 K, not 70 mK.
- **D-05.** The cited works give no microwave power for suppressing bound states; one of them discusses a dc field.
- **E-04.** σ1 assigns all loss to quasiparticles; it is an effective value.
- **E-05.** Hosseini et al. report τ ≈ 20 ps below 20 K in crystals, not 1 ps [C-004]; ωτ is then about 0.6 at 5 GHz.
- **E-06.** References [38–40] concern irradiation defects and underdoped electron-doped films, not "heavy impurities".
- **E-09.** The link between the loss and the frequency term is speculation resting on a shared temperature range.
- Cosmetic, not registered as claims: Fig. 1(b,c) is at −130 dBm in the caption and −120 dBm in the text; Appendix A lists an undefined fit parameter "n"; "both Qi and ∆fr/fr continue to decrease" (Sec. II); a = 0.54 ± 0.16 for resonator 2E may be a typo.
- Not a claim finding: the −80 dBm values in Fig. 2(a) differ from the Table A1 base values for some resonators (2A about 7.48×10³ against 6.54×10³; 1D 6.66×10³ against 7.06×10³).
- Uncited prior work: a millikelvin YBCO resonator study [C-011].

## 6. References

Supports the use made of it: McRae et al. for the TLS formula [C-001], Barash et al. [C-003], Probst et al. [C-009]. Supports in part: Prozorov and Giannetta (field, not power) [C-002], Velluire-Pellat et al. [C-006], Fohmann et al. [C-007], Duthaluru et al. [C-008]. Does not support: Hosseini et al. for τ ≈ 1 ps at low temperature (supports the σ1 trend) [C-004]; Zhuravel et al. 2018 for a suppression power scale [C-005]. Could not access: Bonn et al. 1993 beyond the abstract [C-012].

## 7. Methods

- Resonance fitting is standard; Qc and fit uncertainties are not reported.
- Power sweep: no photon number, temperature or discussion of chip 2.
- Frequency fits: the shape comparison is robust; the fitted c was not checked for physical size, and θ and c depend on the assumed quasiparticle law.
- Fig. 4(b) does not plot the stated equations.
- λ(0): simulation uncertainties not propagated.
- No reference resonator, no data or code statement.

## 8. What would settle the open questions

1. Moment density implied by c, and whether Eq. 6 is the convention used in Table A1.
2. ∆fr/fr(T) and Qi(T) under a small dc field, and in a thinner film or different edge orientation.
3. A reference resonator (low-Tc metal) on the same stack or in the same package.
4. Broadened Andreev bound-state fit.
5. Qi against photon number at stated temperature.
6. A disordered d-wave σ1(T) calculation against the low-temperature loss.
7. Replotted Fig. 4(b); uncertainty budget for λ(0).

There are no Critical findings; items 1 and 2 address the most consequential Major one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Qi 4×10³ to 10⁴ at 70 mK | established |
| B-02: maximum Qi 8×10³ to 1.2×10⁴ near 6 K | established in part |
| B-04: no observable power dependence | established in part |
| B-06: both rise with temperature | established |
| B-07: no saturation at hf/k | established |
| C-04: paramagnetic term describes the upturn better | established |
| D-01: consistent with dilute moments or bound states | established in part |
| E-02: approximately logarithmic loss | established |
| F-04: millikelvin performance | established |
| F-05: not explained by TLS alone | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film stack and Tc | 1 | Supported | none | Medium |
| A-02 | Complex Qc in the circle fit | 1 | Supported | none | High |
| A-03 | Zero-temperature penetration depths | 2 | Partially Supported | Minor | Medium |
| A-04 | Consistency across geometries | 1 | Supported | none | Medium |
| A-05 | λ difference set by growth method | 2 | Unsupported | Minor | High |
| B-01 | Qi at 70 mK | 2 | Supported | none | High |
| B-02 | Maximum Qi range | 2 | Partially Supported | Major | High |
| B-03 | Agreement with similar films | 1 | Partially Supported | Minor | High |
| B-04 | No power dependence | 2 | Partially Supported | Major | High |
| B-05 | Loss not TLS dominated | 2 | Supported | none | Medium |
| B-06 | Both responses rise at low T | 1 | Supported | none | High |
| B-07 | No saturation at hf/k in the data | 2 | Supported | none | High |
| C-01 | TLS plus quasiparticle fit fails | 2 | Supported | none | High |
| C-02 | TLS minimum would be seen | 1 | Supported | none | Medium |
| C-03 | Trend beyond hf/k excludes TLS (frequency) | 2 | Contradicted | Minor | High |
| C-04 | Paramagnetic term describes the shift better | 2 | Supported | none | High |
| C-05 | Exponent β | 1 | Supported | none | High |
| D-01 | Upturn from dilute moments or bound states | 2 | Partially Supported | Major | High |
| D-02 | Localized magnetic moments | 2 | Contradicted | Major | High |
| D-03 | Andreev bound states | 2 | Partially Supported | Minor | Medium |
| D-04 | Thin-film limit removes µr | 1 | Supported | none | High |
| D-05 | Drive too weak to suppress bound states | 1 | Partially Supported | Minor | High |
| D-06 | Li and Zn induce moments | 1 | Supported | none | Medium |
| E-01 | TLS loss fit saturates too early | 2 | Partially Supported | Minor | High |
| E-02 | Approximately logarithmic loss | 2 | Supported | none | High |
| E-03 | Fig. 4(b) shows fits to Eqs. 10 and 11 | 1 | Contradicted | Minor | High |
| E-04 | σ1 values and trend | 2 | Partially Supported | Minor | Medium |
| E-05 | Scattering time of about 1 ps | 1 | Partially Supported | Minor | High |
| E-06 | Kondo seen in cuprates with heavy impurities | 1 | Partially Supported | Minor | Medium |
| E-07 | Kondo scattering unlikely | 2 | Supported | none | Medium |
| E-08 | Not captured by d-wave quasiparticle models | 2 | Unsupported | Minor | High |
| E-09 | Loss tied to the paramagnetic degrees of freedom | 2 | Unsupported | Minor | Medium |
| F-01 | High-T frequency shift follows λ(T) | 1 | Supported | none | High |
| F-02 | High-T response matches d-wave τ | 2 | Unsupported | Minor | High |
| F-03 | Maximum Qi 7e3 to 1.7e4 | 2 | Supported | none | High |
| F-04 | Millikelvin performance established | 2 | Supported | none | Medium |
| F-05 | TLS framework alone is not enough | 2 | Supported | none | Medium |
| F-06 | Response may mimic TLS | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. R. H. McRae et al., Materials loss measurements using superconducting microwave resonators, Rev. Sci. Instrum. 91, 091101 (2020) | full_text | confirmed |
| C-002 | R. Prozorov and R. W. Giannetta, Magnetic penetration depth in unconventional superconductors, Supercond. Sci. Technol. 19, R41 (2006) | full_text | confirmed |
| C-003 | Y. S. Barash, M. S. Kalenkov, J. Kurkijärvi, Low-temperature magnetic penetration depth in d-wave superconductors, Phys. Rev. B 62, 6665 (2000) | full_text | confirmed |
| C-004 | A. Hosseini et al., Microwave spectroscopy of thermally excited quasiparticles in YBa2Cu3O6.99, Phys. Rev. B 60, 1349 (1999) | full_text | confirmed |
| C-005 | A. P. Zhuravel et al., Imaging the paramagnetic nonlinear Meissner effect in nodal gap superconductors, Phys. Rev. B 97, 054504 (2018) | full_text | confirmed |
| C-006 | Z. Velluire-Pellat et al., Hybrid quantum systems with high-Tc superconducting resonators, Sci. Rep. 13, 14366 (2023) | full_text | confirmed |
| C-007 | K. Fohmann et al., Dually tunable YBCO coplanar waveguide resonators based on helium-ion-generated Josephson inductances, arXiv:2605.30425 (2026) | full_text | confirmed |
| C-008 | S. Duthaluru et al., Real-time monitoring of neon film growth for electron-on-neon qubits, arXiv:2511.20765 (2025) | full_text | confirmed |
| C-009 | S. Probst et al., Efficient and robust analysis of complex scattering data under noise in microwave resonators, Rev. Sci. Instrum. 86, 024706 (2015) | full_text | confirmed |
| C-010 | J. Bobroff et al., Spinless impurities in high-Tc cuprates: Kondo-like behavior, Phys. Rev. Lett. 83, 4381 (1999) | abstract | confirmed |
| C-011 | M. Arzeo, F. Lombardi, T. Bauch, Microwave Losses in YBCO Coplanar Waveguide Resonators at Low Power and Millikelvin Range, IEEE Trans. Appl. Supercond. 25 (2015) | abstract | confirmed |
| C-012 | D. A. Bonn et al., Microwave determination of the quasiparticle scattering time in YBa2Cu3O6.95, Phys. Rev. B 47, 11314 (1993) | abstract | confirmed |
| C-013 | P. J. Hirschfeld and N. Goldenfeld, Effect of strong scattering on the low-temperature penetration depth of a d-wave superconductor, Phys. Rev. B 48, 4219 (1993) | abstract | confirmed |
| C-014 | T. Sekitani, M. Naito, N. Miura, Kondo effect in underdoped n-type superconductors, Phys. Rev. B 67, 174503 (2003) | abstract | confirmed |
| C-015 | J. Bobroff et al., Persistence of Li induced Kondo moments in the superconducting state of cuprates, Phys. Rev. Lett. 86, 4116 (2001) | abstract | confirmed |
| C-016 | F. Rullier-Albenque et al., Disorder, metal-insulator crossover and phase diagram in high-Tc cuprates, EPL 81, 37008 (2008) | full_text | confirmed |
| C-017 | F. Rullier-Albenque, H. Alloul, R. Tourbot, Disorder and transport in cuprates: weak localization and magnetic contributions, Phys. Rev. Lett. 87, 157001 (2001) | full_text | confirmed |
| C-018 | P. J. Hirschfeld, W. O. Putikka, D. J. Scalapino, Microwave conductivity of d-wave superconductors, Phys. Rev. Lett. 71, 3705 (1993) | abstract | confirmed |

## Appendix C: Limits of this review

- The review is of arXiv v1. The journal version was not opened.
- Plot values were digitized from the figures' vector paths; the authors' raw data are not available. Refits use simplified quasiparticle terms (a T² law) and are checks of shape, not reproductions of the paper's analysis.
- The density estimate takes Eq. 6 and Table A1 at face value with a spin-1/2 effective moment.
- The λ sensitivity uses an assumed kinetic-to-geometric inductance ratio.
- Sources read as arXiv preprints: C-001 to C-005, C-009, C-016, C-017. Read as abstract only: C-010 to C-015, C-018. References [13], [27] and [36] had no open copy; [31] was not opened; most background references were checked as records at most.
- All sources cited by the review were opened, several as abstracts only; the publications behind the core checklist cards are not cited by the review and were not opened.
