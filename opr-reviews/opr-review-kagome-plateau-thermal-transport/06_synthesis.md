# Review of "Anomalous Low-Energy Thermal Transport in the 1/9 Magnetization Plateau of a Kagome Antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2612.13609, v1 (8 Dec 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports in-plane thermal conductivity κxx and thermal Hall conductivity κxy of one crystal of the kagome antiferromagnet YCu3(OH)6.5Br2.5 to 0.4 K and 18 T, reaching the lower part of the 1/9 magnetization plateau (about 14-25 T). The observations hold up: κxx falls with field below 14 T, as an earlier independent study found; between 14 and 18 T it rises by 2-4% near 1 K and falls by 1-3% below about 0.6 K, so κ(18 T)/κ(14 T) peaks near 0.9 K; and there is no thermal Hall signal above about 0.03 of the conductance quantum per layer. The interpretation is supported only in a narrower form. The magnetization is not "nearly fixed" over the 14-18 T window measured (it rises by about 12%). The ~1 K scale lies within the range of plateau gaps that the paper itself estimates for those fields. And the argument that the low-temperature reversal is inconsistent with gap-based phonon scattering is qualitative and overlooks the earlier study's finding that the relevant gap stays finite to 16 T. The single most important reason the "anomalous" conclusion is only partly established is that no quantitative scattering model is tested, on a single crystal whose few-percent effects carry no uncertainty budget.

**In plain language.** The authors measured how well heat flows through a crystal of an unusual magnet in strong magnetic fields, in the field range where its magnetization stops growing for a while (a "plateau"). They found small but clear changes in heat flow with field, which peak near 1 degree above absolute zero and reverse at lower temperature. These measurements look sound and partly agree with an earlier experiment. The authors' explanation, that hidden low-energy excitations are at work, is reasonable, but they have not yet ruled out a simpler explanation based on the known energy gap of the plateau, and the result comes from one crystal.

## 2. What the paper establishes

- **The measurements below the plateau reproduce earlier work.** κxx falls roughly linearly with field to 14 T by about 10% at 0.81 K (C-03, D-03), with zero-field κxx/T ≈ 0.03 W K⁻² m⁻¹ at 0.8 K (D-02), both matching three independent crystals of Hong et al. [36]; the spin-phonon attribution follows their quantitative analysis (C-04).
- **The plateau-side behaviour of κxx on this crystal.** Between 14 and 18 T κxx rises by about 3% at 1 K and 2% at 0.81 K (C-05); κ(18 T)/κ(14 T) rises above 1 below about 2 K, peaks at about 1.04 near 0.9 K and falls to about 0.97 at 0.5 K (C-06, C-07, E-04), in dense temperature sweeps confirmed by field sweeps (A-08). The sign and temperature ordering agree with Hong et al.'s data between 14 and 16 T on other crystals with different thermometry (D-04), the strongest evidence that the effect is intrinsic.
- **A clean thermal Hall null.** |κxy^2D| ≲ 0.03 K0 below 4 K at 14 and 18 T after antisymmetrization, consistent with the Hall-angle scatter of about 1×10⁻³ in the same range (C-10); this is a quantitative constraint on any proposal predicting a quantized response of order K0, while the chiral Z3 state of [29], with zero Chern number, is correctly exempted (E-11, E-12).
- **Careful framing of what is not known.** The paper states that the microscopic origin is unresolved and that κxx cannot separate heat carrying from phonon scattering (E-10); it qualifies the 1 K maximum as a property of the ratio to the 14 T reference (E-04); it discloses that only one crystal was measured and that the calibration contribution to ΔT was not quantified.
- **Methods done well.** A quantitative lead-loss estimate (0.2% of the sample conductance; A-07); in-field calibration of every thermometer at each field with stated residuals (A-03); two independent sweep protocols compared (A-08); decreasing-field sweeps against magnet hysteresis.
- **Hedged interpretations that stand.** Some low-energy degrees of freedom in the 14-18 T range influence heat transport (E-09); the anomaly is not simply an increase in the total density of states, given the specific heat of other crystals (E-02, D-06); the nonmonotonic temperature dependence is associated with fields above the onset (E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M1. The magnetization is not "nearly fixed" over the measured window (E-07, E-08).** The abstract says the κxx evolution "occurs while the magnetization remains nearly fixed at 1/9 of the saturation value", and the discussion (p. 5) builds a "decoupling between heat transport and magnetization" on it. In Fig. 1(a), reproduced from [22], Mc rises from about 0.104 to about 0.117 µB/Cu between 14 and 18 T (about 12%), passing through the 1/9 value near 16 T, and dMc/dH at 18 T is only about half its value just below 14 T; the flattest part of the plateau is near 19-20 T, above the measured range. Over 14-18 T κxx changes by 2-4%, less than M does. What the data do show is a decoupling in temperature: M(H) is the same at 0.6 and 1.6 K while κ(18 T)/κ(14 T) changes from 0.97 to 1.04 to 1.01. *Resolves it:* restricting the claim to the temperature dependence and stating M(14 T) and M(18 T), or measuring κxx deeper in the plateau.

**M2. The ~1 K scale is not distinct from the gap expected in the measured fields (E-06).** The paper compares 1 K with the gap "near the plateau center" (∼10 K), the Zeeman energy and J (E-05, numerically correct). But by its own estimate (p. 4) the gap in the measured window rises "from zero to several kelvin": about 1.3-1.5 K at 15 T and 5-6 K at 18 T on the same linear estimate. A 1 K feature in a ratio between 14 and 18 T is therefore within the range of plateau gaps in play, and the energy-scale comparison alone does not exclude thermal activation across the field-dependent gap. *Resolves it:* measurements at intermediate fields showing whether the temperature of the ratio maximum tracks Δ(H) or stays at 1 K.

**M3. The argument against gap-based phonon scattering is qualitative and rests on an unverified premise (E-01).** The reversal is argued to be inconsistent with a "simple gap-induced reduction of spin-phonon scattering" because excitations at Hp = 14 T, where the gap vanishes, should stay populated on cooling. No scattering model is evaluated. The premise conflicts with Hong et al. [36], who found, from a relaxation-rate analysis, that the scattering gap "remains finite up to B = 16 T" (C-001); the magnetization onset is broad (Fig. 1a); bond randomness with ΔJ/J1 ≈ 0.7 is reported in the cited [11] (C-005); and the specific-heat crossover field of [40] moves with temperature (C-003). Each makes the 14 T reference a smeared or gapped point, under which the ratio of two activated scattering rates can change sign on cooling. *Resolves it:* the τp/τps analysis of [36] extended to 14, 16 and 18 T, with a small gap at the reference field and a distribution of gaps.

**M4. "Establish anomalous thermal transport" goes beyond one crystal without an uncertainty budget (F-01, F-02).** The effects are 2-4%; κxx carries no error bars; the stated ~1% repeatability is asserted, not shown (A-05); the calibration contribution to ΔT is unquantified, and the T-sweep/H-sweep agreement offered as a check shares the same per-field calibrations (Phase 5, Topic 2); and reproduction on other crystals "has yet to be tested" (p. 2). The independent agreement with [36] over 14-16 T is real support for the observation, but "anomalous" also inherits M2 and M3. *Resolves it:* a second crystal to 18 T; a differential-calibration check (both thermometers at zero heater power at 14 and 18 T across 0.4-2 K); and the analysis in M3.

## 4. Minor and cosmetic points

- A-05: the ~1% fixed-field reproducibility is not shown and is a repeatability, not a total uncertainty; Fig. 2 and Fig. 3(b) give κ(18 T)/κ(14 T) about 1% apart near 0.8 K and 0.57 K (≈1.02 vs ≈1.03; ≈0.98 vs ≈0.99).
- A-06: "no discernible cooling-protocol dependence" is stated without data or conditions (Unsupported, Minor).
- B-03: the finite slope in the plateau is attributed to DM interactions without a citation; [22] lists DM or a staggered g tensor, and bond randomness, as possible origins.
- B-05: J ∼ 80 K is at the top of the range in the cited sources, which mostly give about 60 K ([11], [14]; [22] gives 60-80 K). No conclusion changes.
- B-06 and E-05: the centre gap "∼10 K" is 7-8 K from the half-width and ∼15 K in [22]; the Zeeman energy at 18 T is 24-27 K for g = 2-2.2, not ∼20 K. Order-of-magnitude statements stand.
- C-08: the "broad maximum near 1 K" at 16 T in Fig. 3(a) is about 1%, at the level of the stated repeatability, with six temperatures per curve.
- C-07: the 0.58 K curve in Fig. 2 is not strictly monotonic (isolated dip at 10.5 T); its downward trend above 14 T is clear.
- D-06: the specific heat of [40] is from crystals of another source whose plateau sits 1-3 T higher; the paper does not mention the offset.
- F-03: the κxx constraints on theory are conditional on the features being intrinsic, which a second crystal would confirm.
- Not stated: sample dimensions, heater power and ΔT per point, thermometer excitation and settling times, the reference temperature during calibration below 1.5 K, and how the ±0.03 κxy uncertainty was estimated. No data availability statement.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [36] Hong et al. (C-001, full text): **Supports** every use: κ/T at 0.8 K, the ~12% suppression at 14 T, the 14-16 T evolution with temperature, the 1.4 K gap and the power law above 10 T. It also reports a gap still finite at 16 T, which the paper does not use and which bears on M3.
- [22] Suetsugu et al. (C-002, full text): **Supports in part**. Plateau window, temperature robustness and the 19 T minimum are as cited; the DM attribution is narrower than the source; the source gives a ~15 K gap and J of 60-80 K; its own data show M rising through 14-18 T (M1).
- [40] Zheng et al. (C-003, full text): **Supports in part**. Near 1 K Cp falls with field from about 15 T to the 22 T valley, as cited, but in crystals whose plateau sits 1-3 T higher.
- [29] He, Yu, Li (C-004, full text): **Supports**. The chiral Z3 QSL has zero total Chern number.
- [11] Liu et al. (C-005, full text): **Supports in part**. d = 0.60 nm and no Cu/Y mixing as cited; J ∼ 60 K, not 80 K; strong bond randomness (ΔJ/J1 ≈ 0.7) not discussed by the paper.
- [23], [24], [14] (C-006, C-007, C-008): abstracts read; they support the uses made of them.
- [41] (C-009): not opened beyond its record; the lead-loss estimate that uses it is insensitive to it (A-07).

All 40 references with an identifier matched their records; no notices were found.

## 7. Methods

- **Steady-state κxx and κxy (Topic 1): sound.** Lead loss quantified; antisymmetrized κxy with a stated uncertainty consistent with the Hall-angle bound. Geometry, heater power and ΔT per point not given.
- **In-field thermometer calibration (Topic 2): gap.** Few-percent ratio effects without an uncertainty budget; the calibration contribution to ΔT is unquantified; the cross-check offered shares the calibrations; the reference below 1.5 K is not described. Independent agreement with [36] over 14-16 T mitigates it.
- **Samples and reproducibility (Topic 3): gap, disclosed.** One crystal; magnetization and specific heat from other crystals; plateau fields differ between sources by 1-3 T.
- **Processing (Topic 4): mostly sound.** Simple normalizations, stated; ratio depends on the 14 T reference (acknowledged); sparse temperatures in Fig. 3(a).
- **Magnetization premise (Topic 5): gap.** M1 and M2.
- **Testing the interpretation (Topic 6): gap.** M3.
- **Availability (Topic 7): gap.** No data statement.

## 8. What would settle the open questions

1. **A quantitative scattering analysis** (τp/τps as in [36]) at 14, 16 and 18 T, allowing a small gap at the reference field and a distribution of gaps (resolves M3, part of M4).
2. **κxx(T) at several fields between 14 and 18 T** (and deeper into the plateau, 19-22 T), to see whether the ratio maximum tracks the expected gap Δ(H) or stays near 1 K, and where dM/dH is smallest (resolves M2 and M1).
3. **A second crystal measured to 18 T**, with an uncertainty budget for κ(18 T)/κ(14 T) including a direct differential-calibration check at zero heater power (resolves M4).
4. **Magnetization or specific heat on the transport crystal** to fix its own plateau onset (strengthens M1-M3).
5. **Disclosures:** M(14 T) and M(18 T) from [22]; the repeated fixed-field curves; the cooling-protocol comparison; sample geometry; the κxy uncertainty method; data deposition.

No finding is Critical, so there is no smallest set for Critical findings; items 1-3 address all the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: κxx decreases nearly linearly with field below Hp = 14 T | established |
| C-04: the suppression is due to enhanced spin-phonon scattering | established |
| C-05: within the plateau κxx increases from 14 to 18 T at intermediate temperatures | established |
| C-06: the enhancement appears below ~2 K, peaks near 1 K, is suppressed at lower T | established |
| C-07: dκxx/dH reverses sign below ~0.7 K | established |
| E-04: the anomaly defines a characteristic temperature near 1 K | established |
| E-05: 1 K is well below the Zeeman, centre-gap and exchange scales | established |
| E-07: the magnetization remains nearly fixed at 1/9 while κxx evolves | established in part |
| E-09: low-energy degrees of freedom within the plateau influence thermal transport (suggested) | established |
| C-10: no discernible thermal Hall signal; κxy^2D far below K0 | established |
| E-11: a quantitative constraint on chiral proposals predicting a response of order K0 | established |
| F-01: these results establish anomalous thermal transport within the measured portion of the plateau | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Magnetization from the same growth batch | 1 | Supported | none | Medium |
| A-02 | Free of Cu/Y antisite disorder | 1 | Supported | none | High |
| A-03 | Calibration residuals | 1 | Supported | none | Medium |
| A-04 | ΔT/T versus residuals | 1 | Supported | none | High |
| A-05 | About 1% reproducibility characterizes the measurement | 2 | Partially Supported | Minor | Medium |
| A-06 | No cooling-protocol dependence | 1 | Unsupported | Minor | Medium |
| A-07 | Lead heat leak 0.2% | 1 | Supported | none | Medium |
| A-08 | Field sweeps agree with temperature sweeps | 1 | Supported | none | High |
| A-09 | d = 0.60 nm from [11] | 1 | Supported | none | High |
| B-01 | First experimental realization of the 1/9 plateau | 2 | Supported | none | Medium |
| B-02 | Plateau 14-25 T, unchanged below 2 K | 2 | Supported | none | High |
| B-03 | Finite slope attributed to DM interactions | 1 | Partially Supported | Minor | High |
| B-04 | dMc/dH minimum near 19 T; 18 T close to centre | 1 | Supported | none | High |
| B-05 | J ∼ 80 K | 1 | Partially Supported | Minor | High |
| B-06 | Gap from zero at Hp to ∼10 K at the centre; several kelvin at 18 T | 1 | Supported | none | Medium |
| C-01 | κxx/T maximum near 4 K | 1 | Supported | none | High |
| C-02 | Phonon-dominated heat transport | 1 | Supported | none | Medium |
| C-03 | κxx decreases nearly linearly with field up to 14 T (headline) | 1 | Supported | none | High |
| C-04 | Suppression from spin-phonon scattering (headline) | 1 | Supported | none | Medium |
| C-05 | κxx increases from 14 to 18 T at intermediate temperatures (headline) | 2 | Supported | none | Medium |
| C-06 | Enhancement appears below ~2 K, peaks near 1 K, suppressed at lower T (headline) | 2 | Supported | none | Medium |
| C-07 | Sign reversal of dκxx/dH below ~0.7 K (headline) | 2 | Supported | none | Medium |
| C-08 | Monotonic at 10 and 12 T; maximum near 1 K at 16 and 18 T | 2 | Partially Supported | Minor | Medium |
| C-09 | Weak temperature dependence above 2.5 K | 1 | Supported | none | High |
| C-10 | No discernible thermal Hall signal; κxy^2D far below K0 (headline) | 2 | Supported | none | High |
| D-01 | Extends Hong et al. beyond 16 T and adds a κxy bound | 1 | Supported | none | High |
| D-02 | Consistent with Hong et al.; κxx/T ≈ 0.03 W K⁻² m⁻¹ at 0.8 K | 1 | Supported | none | High |
| D-03 | 10% here, 12% in Hong et al., at 14 T | 1 | Supported | none | High |
| D-04 | Hong et al.'s 14-16 T evolution matches the reversal | 2 | Supported | none | Medium |
| D-05 | Hong et al.'s 1.4 K gap and power law above 10 T | 1 | Supported | none | High |
| D-06 | Specific heat peaks near the plateau onset near 1 K and decreases to 18 T | 2 | Supported | none | Medium |
| E-01 | The low-temperature reversal is inconsistent with a simple gap-induced reduction of spin-phonon scattering | 2 | Partially Supported | Major | Medium |
| E-02 | Not simply an increase in the total density of low-energy states | 1 | Supported | none | Medium |
| E-03 | The nonmonotonic temperature dependence is associated with the plateau state | 2 | Supported | none | Medium |
| E-04 | A characteristic temperature near 1 K (headline) | 2 | Supported | none | Medium |
| E-05 | 1 K is substantially smaller than the Zeeman, centre-gap and exchange scales (headline) | 1 | Supported | none | High |
| E-06 | The distinct low-energy scale means the anomaly is not simple thermal activation across the plateau gap | 2 | Partially Supported | Major | Medium |
| E-07 | Magnetization nearly fixed at 1/9 while κxx evolves (headline) | 2 | Partially Supported | Major | High |
| E-08 | Decoupling of heat transport and magnetization implies additional low-energy degrees of freedom | 2 | Partially Supported | Major | Medium |
| E-09 | Low-energy degrees of freedom within the plateau influence thermal transport (headline) | 2 | Supported | none | Medium |
| E-10 | Origin unresolved; cannot tell heat carrying from scattering | 1 | Supported | none | High |
| E-11 | Quantitative constraint on chiral proposals predicting a response of order K0 (headline) | 2 | Supported | none | Medium |
| E-12 | Chiral Z3 QSL with vanishing Chern number [29] | 1 | Supported | none | High |
| F-01 | These results establish anomalous thermal transport within the measured portion of the 1/9 plateau (headline) | 2 | Partially Supported | Major | Medium |
| F-02 | An unexpected dynamical aspect and new constraints | 2 | Partially Supported | Major | Medium |
| F-03 | The constraints any viable theory must satisfy | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hong et al., Phys. Rev. B 106, L220406 (2022) [36] | full text | confirmed |
| C-002 | Suetsugu et al., Phys. Rev. Lett. 132, 226701 (2024) [22] | full text | confirmed |
| C-003 | Zheng et al., Phys. Rev. X 15, 021076 (2025) [40] | full text | confirmed |
| C-004 | He, Yu, Li, Phys. Rev. Lett. 133, 096501 (2024) [29] | full text | confirmed |
| C-005 | Liu et al., Phys. Rev. B 105, 024418 (2022) [11] | full text | confirmed |
| C-006 | Jeon et al., Nat. Phys. 20, 435 (2024) [23] | abstract | confirmed |
| C-007 | Zheng et al., Proc. Natl. Acad. Sci. USA 122, e2421390122 (2025) [24] | abstract | confirmed |
| C-008 | Chen, Liao, Li, J. Phys.: Condens. Matter 37, 233002 (2025) [14] | abstract | confirmed |
| C-009 | Peroni et al., Nucl. Phys. B Proc. Suppl. 78, 573 (1999) [41] | metadata | unverified |

## Appendix C: Limits of this review

- **Citation verification: partial.** One source the review mentions, [41] (C-009, manganin thermal conductivity), was not opened beyond its bibliographic record; the only statement resting on it (the lead-loss estimate, A-07) is insensitive to its value. Three sources (C-006 to C-008) were read at abstract level only.
- **No supplementary material exists**, and none is missing; the arXiv page lists no ancillary files. No raw data, calibration curves or repeated runs were available, so the stated ~1% repeatability, the cooling-protocol null and the calibration residuals could not be checked against data.
- **Values read from figures.** Magnetization values (Fig. 1a), κ ratios (Figs. 2, 3) and the curves of [36] and [40] were read from rendered figures (250-400 dpi) and are good to about ±0.003 µB/Cu and ±0.3% respectively.
- **Not checked:** whether any specific cited theory (e.g. the chiral spin-density wave of [30]) predicts a quantized κxy under the measured conditions (E-11 is conditional and worded accordingly); the growth details of the crystals.
- **Single-agent run.** The tool available had no way to start sub-agents, so every phase, including Phase 7 verification, was done in one context (see `07_verification.md`).
- This is an AI-assisted draft; no person has checked it.
