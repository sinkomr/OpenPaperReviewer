# Review of "Large upper critical field beyond the Pauli limit in the Chevrel-phase superconductor K1+δMo6Se8"

| | |
|---|---|
| Paper | arXiv:2612.24027v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium (Phases 0–6 and, separately, 7) |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport, magnetization, heat-capacity, point-contact and density-functional results on polycrystalline K1+δMo6Se8. Its core findings stand: bulk superconductivity, a dominant gap of about 1.45–1.7 meV from two probes, and an extrapolated upper critical field above the weak-coupling Pauli value of 16.6 T. One headline statement needs narrowing. The value 26.7 T is one extrapolation from data ending at 14 T, chosen from the highest of three transition criteria in one of two model families; the paper's own numbers span 21.8 to 28.7 T. The hedged statement that the field is likely set by orbital pair breaking holds, because the measured fields rule out unsuppressed paramagnetic limiting; how much suppression there is, and its spin-orbit origin, are not measured.

**In plain language.** The material does superconduct, and it keeps doing so in magnetic fields higher than a simple textbook limit would predict. How high that field would be at absolute zero was not measured; it was estimated by extending a curve, and reasonable choices give answers from about 22 to 29 tesla. Why the field is so high remains an open question.

## 2. What the paper establishes

- A resistive onset at 8.9 K (A-02) and bulk superconductivity, carried mainly by a large specific-heat anomaly whose entropy balance closes (B-02, B-03).
- A dominant gap near 1.45–1.7 meV, from calorimetry and point contacts that agree reasonably (C-01, C-03, C-05). The paper correctly declines to assign the low-temperature specific-heat excess to a second gap (C-02); a second gap stays a possibility (C-06, C-07).
- Zero resistance to about 3.5 K at 14 T (D-01) and an extrapolated Hc2(0) above 16.6 T under every criterion and model tried, including our refits (D-02, D-05).
- Paramagnetic pair breaking strongly suppressed, so that orbital limiting is the likely dominant mechanism (E-09). The paper does not make the quantitative argument; in our one-band WHH check the data are incompatible with no spin-orbit scattering.
- A calculated multiband electronic structure with Mo-d weight at the Fermi level, a DOS higher than in Mo6Se8, and low Fermi velocities (E-01, E-02, E-03, E-07).
- The outlook that the compound is a useful platform for further study (E-11).

Showing three transition criteria, two models and the pellet caveat on resistivity makes the main limits visible to a reader.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: 26.7 T is one extrapolation presented as the value reached (D-03)

Data stop at 14 T and at T/Tc of about 0.45–0.57 (p. 4, Fig. 2b,c). The two-band fit gives 26.7, 23.6 and 21.8 T for the 90, 50 and 10% criteria; the GL form gives 28.3 (28.7 on Fig. 2b), 25.2 and 23.1 T; the single-band estimate is 22.45 T. Our refit of points read from Fig. 2c reproduces about 25.5–26.7 T for the two-band form at 90% and gives 24.7 T for a single band with a free slope. No fit has a spin term; our one-band WHH fits with λso = 1.5–20 give 19.6–23.9 T, with poorer agreement than the two-band curve. The body text says the value depends on model and criterion; the abstract says the field "reaches" 26.7 T and the conclusions quote it alone. Stating a range with the criterion, or measuring in higher fields, would resolve it.

## 4. Minor and cosmetic points

- A-01: δ and lattice parameters given without refinement statistics, cell angles or uncertainties.
- A-03: plotted curves reach zero resistance near 8.2–8.3 K; 8.4 K is where the 10% marker sits.
- A-04: earlier sample's zero-resistance temperature is 7.5 K in the text and 7.8 K in the Fig. 1d inset.
- B-01: whether Fig. 1c is corrected for demagnetization is not said. The Fig. 2e slope implies an uncorrected 4πχ near −1.2, and the N = 0.19 quoted assumes full screening.
- C-04: ∆(T) lies about 20% below the BCS curve at intermediate temperatures, more than "small".
- D-04: GL value 28.3 T in text, 28.7 T on Fig. 2b.
- D-06: Ref. 30 is listed with the authors of Ref. 31; the record gives K. Yadav, M. Lamba, S. Patnaik, and the title concerns SnNbSe2. The other sources in this list were not opened.
- D-07, E-08: two-band parameters unreported; η is not constrained (0.09–4.6 fit about equally in our refit).
- D-08, D-09: Hc1 threshold not stated; λ and κ inherit its uncertainty.
- E-04: "The calculations reproduce the bare DOS" conflicts with the paper's numbers, which are 11–53% below the inferred values (Mo6Se8 with SOC: 5.21 against 10.98).
- E-05: SOC moves both DOS values closer, but the K compound's 0.65 states/eV shift is inside the uncertainty of the inferred value.
- E-06: ℓ ≈ 0.15 nm has unstated inputs and is below interatomic spacing.
- E-10: a strong-scattering formula is applied at λso = 1.5.
- Cosmetic, outside the registry: the Fig. 1 caption labels panel (d) as (e); "electorn-phonon" and "crtical".

## 6. References

Gurevich's two-gap theory supports the equation used [C-003]. Petrović et al. report two gaps in the sulfide Chevrel phases [C-004]. Chen et al. support a DOS–Tc trend by calculation [C-005]. The abstracts of the two earlier works on the K and Na compounds support the Tc and Hc2 values taken from them [C-001, C-002]; their other numbers could not be checked. Fischer's 1978 review [C-007] and Lachal et al. [C-008] could not be read. One reference (Ref. 30) is listed with wrong authors [C-009].

## 7. Methods

The heat-capacity analysis is sound and self-checked by entropy balance. The Hc2 analysis shows its criterion and model dependence but lacks uncertainties, fit parameters and a paramagnetic term, so the size of any paramagnetic reduction is unknown. The demagnetization treatment is incompletely described. Point-contact fits are good, with contact number, resistance and regime not given. No data or code statement is made.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Hc2(T) in pulsed or higher steady fields to low temperature, with WHH-type fits including α and λso (I-1, E-09).
2. Fit parameters and uncertainties for the two-band model, and the origin of the −3.64 T/K slope.
3. Pellet density and dimensions, computed demagnetizing factor, raw data for Fig. 1c.
4. Spectra from several contacts with their resistances.
5. Refinement table and composition of the compacted sample.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: onset at 8.9 K | established |
| B-02: bulk superconductivity | established |
| C-05: dominant gap 1.5–1.7 meV | established |
| C-06: possible smaller second gap | established (as a possibility only) |
| D-02: Hc2 above the weak-coupling Pauli field | established |
| D-03: Hc2(0) ≈ 26.7 T | established in part |
| E-09: likely orbital dominance | established (as a hedged statement) |
| E-11: promising platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Refinement, composition and impurity level | 1 | Partially Supported | Minor | Medium |
| A-02 | Onset of the resistive transition | 1 | Supported | none | High |
| A-03 | Zero-resistance temperature | 1 | Partially Supported | Minor | Medium |
| A-04 | Comparison with the earlier sample | 1 | Partially Supported | Minor | High |
| A-05 | Parallel-resistor fit and comparison with NaMo6Se8 | 1 | Supported | none | Medium |
| B-01 | Diamagnetic shielding fraction | 1 | Partially Supported | Minor | Medium |
| B-02 | Bulk superconductivity | 1 | Supported | none | High |
| B-03 | Sommerfeld coefficient and Debye temperature | 1 | Supported | none | Medium |
| B-04 | Anomaly near 3 K at 14 T | 1 | Supported | none | Medium |
| C-01 | Single-gap α-model fit | 2 | Supported | none | High |
| C-02 | Low-temperature excess not uniquely assigned | 1 | Supported | none | High |
| C-03 | BTK description of the point-contact spectra | 2 | Supported | none | Medium |
| C-04 | ∆(T) from point contacts | 2 | Partially Supported | Minor | Medium |
| C-05 | Dominant gap of 1.5–1.7 meV | 2 | Supported | none | High |
| C-06 | Possible smaller second gap | 2 | Supported | none | Medium |
| C-07 | Two gaps in PbMo6S8 and SnMo6S8 | 1 | Supported | none | High |
| D-01 | Zero resistance to about 3.5 K at 14 T | 1 | Supported | none | High |
| D-02 | Upper critical field exceeds the weak-coupling Pauli field | 2 | Supported | none | High |
| D-03 | Value of Hc2(0) | 2 | Partially Supported | Major | Medium |
| D-04 | GL extrapolations | 2 | Partially Supported | Cosmetic | High |
| D-05 | Upward curvature near zero field | 1 | Supported | none | Medium |
| D-06 | Similar curvature in other multiband superconductors | 1 | Cannot Evaluate | Cosmetic | Medium |
| D-07 | Two-band fit | 2 | Partially Supported | Minor | Medium |
| D-08 | Lower critical field | 1 | Partially Supported | Minor | Medium |
| D-09 | ξ, λ and κ | 1 | Partially Supported | Minor | High |
| E-01 | Orbital character and K donation | 1 | Supported | none | Medium |
| E-02 | DOS enhancement and Tc | 2 | Supported | none | Medium |
| E-03 | Electron–phonon constant and bare DOS | 1 | Supported | none | High |
| E-04 | Calculations against experimental bare DOS | 2 | Contradicted | Minor | High |
| E-05 | Importance of SOC from the DOS | 2 | Partially Supported | Minor | Medium |
| E-06 | Mean free path | 1 | Partially Supported | Minor | Medium |
| E-07 | Short mean free path and low velocity explain the orbital field | 2 | Supported | none | Medium |
| E-08 | Multiband enhancement above the single-band orbital field | 2 | Partially Supported | Minor | Medium |
| E-09 | Pair-breaking mechanism | 2 | Supported | none | Medium |
| E-10 | Spin-orbit parameter needed | 2 | Partially Supported | Minor | Medium |
| E-11 | Promising platform | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shi et al., J. Am. Chem. Soc. 147, 22453 (2025), doi:10.1021/jacs.5c01401 | abstract | confirmed |
| C-002 | Shi et al., Adv. Funct. Mater. 36, e75915 (2026), doi:10.1002/adfm.75915 | abstract | confirmed |
| C-003 | Gurevich, Phys. Rev. B 67, 184515 (2003), arXiv:cond-mat/0212129 | full_text | confirmed |
| C-004 | Petrović et al., Phys. Rev. Lett. 106, 017003 (2011), arXiv:1006.5956 | full_text | confirmed |
| C-005 | Chen, Millis, Reichman, Phys. Rev. Materials 2, 114801 (2018), arXiv:1809.07000 | full_text | confirmed |
| C-006 | Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966), doi:10.1103/PhysRev.147.295 | abstract | confirmed |
| C-007 | Fischer, Appl. Phys. 16, 1 (1978), doi:10.1007/BF00931416 | metadata | unverified |
| C-008 | Lachal, Junod, Muller, J. Low Temp. Phys. 55, 195 (1984), doi:10.1007/bf00683443 | metadata | unverified |
| C-009 | Yadav, Lamba, Patnaik, Phys. Rev. B 112, 174510 (2025), doi:10.1103/v5ks-l9qs | abstract | confirmed |
| C-010 | Daghero and Gonnelli, Supercond. Sci. Technol. 23, 043001 (2010), arXiv:0912.4858 | full_text | confirmed |
| C-011 | Prozorov and Kogan, Effective demagnetization factors of diamagnetic samples of various shapes (arXiv 2017; Phys. Rev. Applied 2018), arXiv:1712.06037 | full_text | confirmed |

For the full_text entries, the arXiv version was read in the passages that bear on the point.

## Appendix C: Limits of this review

- No supplementary material exists or was referred to.
- Refs. 10 and 11 were read as abstracts only; Refs. 3 and 43 as records only; Ref. 30 as an abstract. Refs. 27–29, 31 and most background references were not opened. Refs. 5, 6 and 14–18 were not record-checked.
- Data points and curve positions were read from rendered figures; refits use those readings.
- The density used in B-01 and the mean-free-path estimate in E-06 rest on an assumed cell content.
- No source data were available.
