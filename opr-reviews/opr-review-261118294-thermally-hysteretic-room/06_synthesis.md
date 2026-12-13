# Review of "Thermally Hysteretic Room-Temperature Nonlinear Hall Effect in Bulk EuTe4"

| | |
|---|---|
| Paper | arXiv:2611.18294, v1 |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports second-harmonic transverse and longitudinal voltages, quadratic in current, in two bar devices cut from one bulk EuTe4 crystal, from 100 K to 400 K, with a pronounced thermal hysteresis between about 200 K and 400 K that follows the known resistivity hysteresis of the CDW state; the warming/cooling ratio of the transverse voltage is about 4.7 at 340 K. These observations stand (B-01, B-06, C-01, C-02, C-06). What does not stand as written: the exclusion of thermal artifacts (B-04), the claim that symmetry-allowed components dominate throughout the cycle (C-03, contradicted by Fig. 3), the conclusion that skew scattering dominates at high temperature (D-03, contradicted by the paper's own fit values), and parts of the novelty and comparison claims (E-06, E-08). The most important reason is that the 2ω voltage hysteresis is largely the ρ^3 factor of the linear resistivity hysteresis, and no measurement excludes a resistivity-dependent thermoelectric contribution, so the data show a hysteretic 2ω voltage more firmly than a hysteretic intrinsic nonlinear Hall conductivity.

**In plain language.** The authors pass an alternating current through a crystal of EuTe4 and detect a small sideways voltage at twice the drive frequency, a signature of a "nonlinear Hall effect". The signal is present at and above room temperature and is different on heating and on cooling, by up to a factor of about 5, because the crystal's charge-density-wave state remembers its thermal history. Much of that factor comes from the ordinary resistance changing between heating and cooling, and the paper has not ruled out that part of the signal comes from heating by the current. Its explanation of which microscopic mechanism produces the signal is not supported by its own fitted numbers.

## 2. What the paper establishes

- **A second-order transverse response to at least 400 K** in one bulk device (B-01, B-05 in its narrower form): V_abb is quadratic in current from 100 K to 400 K (Figs. 2(c), S2, S4), about -1 µV at 400 K and 5 mA, and changes sign between 180 and 220 K (B-06).
- **Thermal hysteresis of all four 2ω components** between about 200 K and 400 K (C-01, C-02), reproduced at four drive frequencies (Fig. S1), with a warming/cooling ratio of about 4.7 for V_abb and 4.9 for V_aaa at 340 K (C-06; recomputed from Fig. 3(c,d)).
- **A dependence of the extracted nonlinear conductivity on the hysteretic state** (C-04, C-07 in narrower form): χabb and χaaa are hysteretic above about 250 K (Fig. 4(a), Fig. S5). The internal consistency here is good: the V_abb ratio (4.7), the ρ_bb ratio (about 3.35 at 340 K) and the χabb ratio (about 0.11) agree with V ∝ ρ^3 χ.
- **A correct symmetry analysis** for the polar C2v structure (A-04), consistent with the polar axis along a established by SHG in [C-001]; at 300 K, with the Fig. 2 values, the allowed components exceed the forbidden ones by factors of about 4 and 10 (B-02 in its narrower form).
- **A cautious abstract interpretation** (E-01): "could be related to the inversion-symmetry-broken charge density wave state" is a fair reading of the shared hysteresis and the 300 K symmetry pattern.
- **Room-temperature responsivity of about 3.6-6.1 µm V^-1** (E-03), about three orders above the TaIrTe4 room-temperature value in the paper's Table S1 (E-05 in part), and above most room-temperature entries (E-02, E-04).
- **Low-temperature departure** from the high-temperature line in the scaling plot, with a sign change (D-07).
- **Methods reported well:** the growth profile (SI Note 3); both sweep directions for every component; the frequency series of Fig. S1; the contact-resistance check at 60-140 K (A-06, narrower); a full literature comparison table that marks how each value was obtained (Table S1).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Thermal artifacts are not excluded (B-04; affects B-05, C-04, C-05, E-06, E-09).** The paper says frequency independence "rules out artifacts such as thermal effects" (p. 3). Frequency independence below the thermal cutoff is exactly what a Joule-heating thermoelectric 2ω voltage shows, and SI Note 4 itself attributes the frequency dependence of V_aaa to "a significant 2ω thermoelectric voltage along the primary current path". The ~150 Ω contacts dissipate about 4 mW each at 5 mA (Fig. S3(d)). No out-of-phase component, control sample, lead swap or temperature-rise estimate is shown. Resolution: X/Y data, a centrosymmetric control with similar contacts, lead swapping, and a heating estimate (Topic 1).

**The hysteresis of the voltage is mostly the resistivity (C-04, C-05, E-09).** For fixed χ, V2ω ∝ ρ^3 (Eq. S12). At 340 K the ρ_bb ratio is about 3.35, so ρ^3 alone gives about 37, while the V_abb ratio is 4.7; the extracted χabb ratio (Fig. 4(a)) is about 0.11, the opposite sense. The "thermal memory effect that can modulate the signal by a factor of about 4.7" is therefore largely a memory of the linear resistance; and matching hysteresis windows (C-05) cannot show the signal is intrinsic, since any ρ-dependent artifact shares them. The χ hysteresis does show the nonlinear conductivity depends on the state, subject to A-05 and B-04.

**Symmetry relations are not preserved over the cycle (C-03, Contradicted; with B-02, B-03).** The text says "|V_abb| ≫ |V_bbb| and |V_aaa| ≫ |V_baa|" hold "throughout the entire thermal cycle". Fig. 3(c) shows V_bbb larger than V_abb at 200 K on both branches and nearly equal at 360-380 K on cooling; Fig. 3(d) shows V_baa about half of V_aaa at 300 K (warming) and 200 K (cooling). The V_baa value at 300 K on warming also differs between Fig. 2(b) (≈ -0.8 µV), Fig. 3(b) (≈ +2.8 µV) and Fig. 3(d) (≈ -3.4 µV). The misalignment explanation (B-03) is not quantified. Resolution: angle-resolved V2ω on one sample; reconciled V_baa panels.

**Skew-scattering dominance is contradicted by the paper's own fit (D-03; with D-01, D-05, D-06).** With η = -2.7 µm V^-1 and ξ = -8.2 × 10^-8 V^-1 cm^3 Ω^2 (warming), the skew term at 280-360 K (σ_bb^2 ≈ 1 × 10^3 Ω^-2 cm^-2) is about -0.8 µm V^-1, about 23% of the total; on cooling at 300 K it is about 40%. Skew scattering dominates only near 380-400 K (warming) and above about 320 K (cooling). The warming fit rests on one point at 400 K (Fig. S6), and the two-parameter form is used outside the assumptions of the cited theory [C-002], whose temperature-varied form adds a σ-linear term and puts a skew-scattering piece in the constant. The argument that the intrinsic term is negligible because there is no Fermi surface (D-05) applies a 55 K gap [C-003] to 280-400 K and would equally suppress skew scattering. Resolution: report fractional contributions; vary σ by disorder at fixed temperature.

**Novelty and comparison overstated (E-08, E-06; E-05 minor).** The abstract says a giant and tunable bulk room-temperature NLHE "remains elusive", but the paper's own Table S1 lists BaMnSb2 (170 µm V^-1) and CdGeAs2 (85 µm V^-1) at 300 K, and [C-005] reports "a strong bulk NLHE at RT" in BaMnSb2 (microscale devices from bulk crystals). The novelty that stands is the thermal-history tunability in a millimetre-scale crystal. The summary compares EuTe4's room-temperature responsivity with few-layer WTe2 values that are all at 2-10 K, some of which (15, 44, 91 µm V^-1) exceed it.

**Persistence to 400 K and device promise in narrower form (B-05, E-09).** The 2ω transverse voltage to 400 K is clearly shown, but on one device per direction from one crystal (Topic 6) and with thermal contributions open. Tunability is shown only by sweeping temperature; no device or switching at fixed temperature is demonstrated.

**Scaling "validation" (D-01).** Linearity is shown on cooling; on warming the points form two clusters and a single point. "Validating the scaling law" is not established; the low-temperature breakdown explanation by 180° polarisation flips (D-08) is untested.

## 4. Minor and cosmetic points

- A-03: the metallic domain-boundary picture of ρ(T) is asserted without evidence, and the sentence on boundaries "becoming connected" below 80 K is hard to reconcile with a rise in resistance.
- A-05: χ assumes ρa ≈ ρb; ρaa and device dimensions are not given, so χ and the responsivity cannot be recomputed.
- A-06: contacts shown ohmic only at 60-140 K and only for sample 2.
- B-07: the sign reversal attributed to polarisation reorientation is a hypothesis; sign changes also arise from competing terms [C-002].
- B-08: non-ohmic contacts explain the low-T deviation at ≤ 20 K, not at 40-80 K.
- C-06: no uncertainty on the ratios; the V_aaa ratio depends on frequency (Fig. S1(c)), and the frequency of Fig. 3 is not stated.
- C-07: χ hysteresis is opposite in sense to V2ω hysteresis; "similar" understates this.
- D-06: the ξ difference between branches is real in the fit, its cause untested.
- E-07: uniqueness of the hysteresis among room-temperature NLHE materials is asserted without a survey.
- Fig. 2 caption: the 0.2 scaling of V_aaa at 100 K appears to apply to Fig. 2(d) as well as 2(b) (Q-12).
- p. 4 text layer drops the minus sign of "-3.2(3)×10^-4"; the rendered PDF and Fig. S6 are consistent.
- "There are one possible explanation" (p. 4), "constrains" (p. 2), "tunablity" (p. 5): wording.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [36] Liu et al. 2024 [C-001], full text: supports the polar CDW and broken inversion along a at room temperature; "64 configurations" not in the main text (its SI not opened).
- [12] Du et al. 2019 [C-002], full text: supports in part; the two-parameter scaling with η as intrinsic plus side-jump is the static-disorder form, not the temperature-varied form.
- [37] Lv et al. 2022 [C-003], full text (arXiv): supports the 196(7) meV gap at 55 K and full gapping; also that the hysteresis is a minor loop within the CDW state.
- [16] Kumar et al. 2021 [C-004], full text (arXiv): supports a room-temperature NLHE in TaIrTe4; the converted responsivity value in Table S1 could not be checked.
- [30] Min et al. 2023 [C-005], full text: reports a strong bulk room-temperature NLHE in BaMnSb2, relevant to E-08.
- [39], [40], [42] [C-006, C-007, C-008]: records confirmed only; content not read (statements resting on them in B-07, D-08 are marked unverified).

## 7. Methods

- Topic 1 (second-harmonic transport and artifacts): quadratic scaling and frequency series sound; heating and thermoelectric 2ω signals not excluded; no lock-in phase information.
- Topic 2 (symmetry against components): derivation sound; two-direction test on two devices of unknown geometry is weak; V_baa panels inconsistent.
- Topic 3 (χ and responsivity): internally consistent; dimensions, ρaa and uncertainties missing.
- Topic 4 (scaling): single high-leverage point on warming; model outside its assumptions; conclusions contradicted by the fit values.
- Topic 5 (thermal history): both sweep directions shown and reproduced across frequency; protocol not stated.
- Topic 6 (samples): growth reported; one crystal, one device per direction; no composition analysis.
- Topic 7 (availability): no data or code statement.

## 8. What would settle the open questions

1. A heating control: X and Y lock-in components, a centrosymmetric reference crystal with similar contacts and resistance, current-lead swapping, and an estimate of the 2ω temperature oscillation (B-04, B-05, C-04, C-05).
2. Angle-resolved V2ω on one disc- or star-contacted crystal at 300 K on both branches, and reconciliation of the V_baa panels (B-02, B-03, C-03).
3. The fractional contributions ξσ^2 and η at each temperature, with fit residuals and window tests, and preferably σ varied by disorder at fixed temperature (D-01, D-03, D-05, D-06).
4. Device dimensions and ρaa(T), with propagated uncertainties for χ and responsivity (A-05, E-03).
5. A second crystal from an independent growth (B-05, C-02, C-06).
6. SHG or diffraction tracking of the polar state of the measured crystal along the hysteresis loop (B-07, D-08, E-01).
7. A novelty statement and comparison that name BaMnSb2 and CdGeAs2 and compare at equal temperature (E-05, E-06, E-08).

No Critical findings; items 1 and 2 are the smallest set that would decide the main Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-08: giant and tunable bulk room-temperature NLHE "remains elusive" | established in part |
| B-05: NLHE in bulk EuTe4 persists up to 400 K | established in part |
| C-02: pronounced thermal hysteresis in all 2ω components | established |
| C-06: warming/cooling ratio about 4.7 at 340 K | established |
| E-01: could be related to the inversion-broken CDW | established |
| C-04: NLHE intimately related to the CDW (tracks its hysteresis) | established in part |
| D-01: high-temperature data validate the scaling law | established in part |
| D-07: low-temperature data deviate from the scaling law, with sign change | established |
| E-06: large response to 400 K; room-temperature responsivity exceeding TaIrTe4 and few-layer WTe2 | established in part |
| E-09: promising platform for tunable room-temperature devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD: ab-plane surface, high quality | 1 | Supported | none | Medium |
| A-02 | ρ_bb hysteresis 200-400 K, CDW | 1 | Supported | none | High |
| A-03 | Metallic domain-boundary picture of ρ(T) | 2 | Unsupported | Minor | Medium |
| A-04 | C2v tensor form for a Te layer | 1 | Supported | none | High |
| A-05 | χ rigorously extracted via Ohm's law | 1 | Partially Supported | Minor | High |
| A-06 | Ohmic contacts at ≥ 100 K | 1 | Partially Supported | Minor | High |
| B-01 | Quadratic V2ω at 100 and 300 K | 1 | Supported | none | High |
| B-02 | Symmetry selection at 300 K | 2 | Partially Supported | Major | High |
| B-03 | Forbidden signals from misalignment/domains | 2 | Unsupported | Minor | Medium |
| B-04 | Frequency check rules out thermal/capacitive artifacts | 2 | Unsupported | Major | High |
| B-05 | NLHE persists up to 400 K | 2 | Partially Supported | Major | Medium |
| B-06 | V_abb sign reversal 180-220 K | 1 | Supported | none | High |
| B-07 | Sign change from polarisation reorientation | 2 | Unsupported | Minor | Medium |
| B-08 | Low-T deviation from contacts | 1 | Partially Supported | Minor | Medium |
| C-01 | Different slopes at 300 K | 1 | Supported | none | High |
| C-02 | Hysteresis loop in all components | 2 | Supported | none | High |
| C-03 | Symmetry relations preserved over the cycle | 2 | Contradicted | Major | High |
| C-04 | Hysteresis shows NLHE intimately related to CDW | 2 | Partially Supported | Major | Medium |
| C-05 | Convergence temperature confirms intrinsic signal | 2 | Unsupported | Major | High |
| C-06 | Ratios 4.7 and 4.9 at 340 K | 2 | Supported | none | Medium |
| C-07 | χ hysteresis similar to V2ω and ρ | 1 | Partially Supported | Minor | High |
| D-01 | Linear scaling validates the scaling law | 2 | Partially Supported | Major | Medium |
| D-02 | Fitted η and ξ values | 1 | Supported | none | Medium |
| D-03 | Skew scattering dominates at high T | 2 | Contradicted | Major | High |
| D-04 | Fully gapped, Eg ≈ 196 meV at 55 K [37] | 1 | Supported | none | High |
| D-05 | Negligible intrinsic term; no Fermi surface | 2 | Unsupported | Minor | Medium |
| D-06 | Different ξ means different scattering | 2 | Partially Supported | Minor | Medium |
| D-07 | Low-T deviation and sign change | 2 | Supported | none | Medium |
| D-08 | 180° polarisation flips cause the breakdown | 2 | Unsupported | Major | Medium |
| E-01 | Could be related to inversion-broken CDW | 2 | Supported | none | Medium |
| E-02 | Large responsivities elsewhere mostly low-T | 1 | Supported | none | Medium |
| E-03 | Responsivity 3-6 µm V^-1 at RT, ~15 at 400 K | 1 | Supported | none | Medium |
| E-04 | In the high-T, high-responsivity region | 1 | Supported | none | High |
| E-05 | Several orders above most RT materials | 2 | Partially Supported | Minor | High |
| E-06 | RT responsivity exceeds TaIrTe4 and few-layer WTe2 | 2 | Partially Supported | Major | High |
| E-07 | Hysteresis unlike other RT NLHE materials | 2 | Partially Supported | Minor | Medium |
| E-08 | Giant tunable bulk RT NLHE remains elusive | 2 | Partially Supported | Major | High |
| E-09 | Promising platform for tunable devices | 2 | Partially Supported | Major | Medium |

Counts: 15 Supported, 14 Partially Supported, 7 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Nat. Commun. 15, 8937 (2024) [ref. 36] | full_text | confirmed |
| C-002 | Du et al., Nat. Commun. 10, 3047 (2019) [ref. 12] | full_text | confirmed |
| C-003 | Lv et al., Phys. Rev. Lett. 128, 036401 (2022) [ref. 37] | full_text | confirmed |
| C-004 | Kumar et al., Nat. Nanotech. 16, 421 (2021) [ref. 16] | full_text | confirmed |
| C-005 | Min et al., Nat. Commun. 14, 364 (2023) [ref. 30] | full_text | confirmed |
| C-006 | Lv et al., Nat. Commun. 17, 7123 (2026) [ref. 39] | metadata | unverified |
| C-007 | Lv et al., Nat. Mater. 25, 420 (2026) [ref. 40] | metadata | unverified |
| C-008 | Dong et al., arXiv:2602.09855 (2026) [ref. 42] | metadata | unverified |

## Appendix C: Limits of this review

- No raw data, device dimensions or ρaa were available; every number recomputed here was read from the figures at 250-300 dpi, with reading errors of roughly 5-10%.
- The Supplementary Information of [C-001], [C-003] and [C-004] was not opened; the "64 configurations" statement and the TaIrTe4 conversion were not checked.
- [39], [40], [42] were confirmed as records only; the interpretations that cite them (B-07, D-08) were judged on the paper's own evidence.
- Literature values in Table S1 were not individually rechecked beyond [C-004] and [C-005].
- The whole run was done by one agent without sub-agents; Phase 7 was therefore not done in a fresh context.
