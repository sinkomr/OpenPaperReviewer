# Review of "A superconducting quantum point contact in Ge"

| | |
|---|---|
| Paper | arXiv:2611.16705, v1 (12 November 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a gate-defined superconducting quantum point contact in a Ge/SiGe hole gas with PtSiGe contacts. The contact is embedded in a strongly asymmetric SQUID, so that its current–phase relation (CPR) can be measured. The central observation holds: in device A, the supercurrent rises in three ≈5 nA steps whose gate positions match three normal-state conductance plateaus near 1, 2 and 3 × 2e²/h, and the CPR becomes strongly forward-skewed as modes open (A-01, C-03, C-04, C-05). The quantitative layer built on this is weaker. The fitted mode transmissions, their claimed "strong gate tunability" near the first plateau (abstract), and the "independent" agreement of the fitted mode count with the conductance rest on a short-junction model with one gate-independent amplitude scale and at most three modes. With that scale fixed, the amplitude steps largely force the mode count. The model also ignores the gate-dependent gap the paper itself reports, and its short-junction condition is not checked (C-06, C-09, C-10). The measured steps are about half of what the fitted transmissions predict, and the difference is not accounted for (D-03, F-05). The microwave results show clear gate-dependent regimes and frequency-scaled Shapiro replicas (E-06). The "photon-assisted" MAR assignment and the attribution of CPR changes to excited Andreev-state occupation are qualitative, without the quantitative tests used in the cited work (E-04, E-11).

**In plain language.** The authors built a tiny, adjustable channel in germanium connecting two superconductors. As they open the channel with a gate voltage, the electrical conductance rises in steps, as for a quantum point contact. The superconducting current rises in matching steps, showing that it flows through one, two or three separate quantum channels. That part is convincing. How transparent each channel is, how strongly a gate tunes that transparency, and what happens under microwaves are inferred from model fits and visual features. Those inferences need more checks than the paper provides.

## 2. What the paper establishes

- **Few-mode SQPC in Ge/SiGe.** Device A shows three conductance plateaus near integer multiples of 2e²/h at 700 mK, half plateaus at finite bias and a superconducting zero-bias enhancement at base temperature (A-01, A-02, A-03). Similar characteristics appear in two further devices and in repeat cooldowns (F-01).
- **Induced gap and T_c from MAR.** The temperatures of three MAR orders give a consistent Δ*_0 = 76 µeV and T_c = 550 mK (B-02). Device C agrees (82 µeV, 560 mK), and so does published PtSiGe–Ge work (B-03; C-009).
- **The measurement scheme.** The reference-junction switching current exceeds the SQPC modulation by about 100 times, so the asymmetric-SQUID method applies (C-01; C-005).
- **Switching-current quantization correlated with conductance.** The CPR amplitude rises in ≈5 nA steps aligned within ≈10 mV with the conductance plateaus, and a second cooldown reproduces this (C-03, C-04). This is the paper's central, well-supported result.
- **Skewed CPRs.** Forward skewness grows as modes open, which is the standard signature of transparent, ballistic channels (C-02, C-05).
- **Arithmetic.** The comparison with eΔ/ħ ≈ 18 nA and the 55 % reduction at τ = 0.8 recompute correctly (D-01, D-02).
- **Limits stated openly.** The paper says that switching dynamics prevent a quantitative correction to the critical current, and it treats fitted transmissions as "effective" (D-06).
- **Microwave regimes.** The SQPC's microwave response changes with gate voltage. On the plateaus, low-bias resistance features sit at integer multiples of hf/2e and scale between 2.25 and 3 GHz, consistent with Shapiro replicas (E-03, E-06, E-07, E-13). Fig. 4 and Fig. S10 are distinct datasets (pixel comparison).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright; the central observation (C-03) stands.

### 3.2 Major

**M1. The fitted mode count is not an independent confirmation (C-06; also C-07).** The three-mode short-junction fit uses one gate-independent amplitude scale and caps the number of modes at three ("We consider three modes across the full gate-voltage range", p. 3). With the scale fixed, steps of ≈5, 10 and 15 nA require one, two and three modes whatever the CPR shape. The "unconstrained" fit therefore restates the amplitude steps that already match the conductance. *Resolve:* fits with a free amplitude scale at each gate voltage, or with a fourth mode allowed, showing that the shape alone selects the mode count; report uncertainties and correlations.

**M2. "Strong gate tunability of the effective transmission" near the first plateau is model-dependent (C-09, C-10, C-08).** τ_1 rises from 0 to ≈0.8 over ≈15 mV (Fig. 3(d)). This happens exactly where the signal is smallest (≤5 nA), against a switching-current spread of σ ≈ 10 nA averaged 16–128 times (Fig. S9(d)), and no uncertainties are given. The fit holds Δ fixed, yet the paper reports Δ* ≈ 55 µeV near pinch-off and 76 µeV deeper in (p. 3), so part of the fitted τ rise may be the gap. Within the plateaus, the changes in τ are at the level of the scatter. *Resolve:* fits that use Δ*(V_G) from MAR at the same gate voltages, with uncertainties on τ_1.

**M3. Amplitude and transmission do not add up (F-05, D-03, C-11).** With τ ≈ 0.8 the expected step is ≈10 nA, but ≈5 nA is measured. Thermal ABS occupation cannot account for the gap at base temperature: Fig. 3(f) is flat from 10 to 75 mK, and the thermal factor is ≈1 there (C-001). Switching dynamics remain the only offered explanation, and they are unquantified. Finite junction length (L = 400–500 nm, with a coherence length of the same order) is not considered. It would reduce the current per mode and alter the mapping from skewness to τ, so the fitted values need not be "lower bounds". *Resolve:* a finite-length estimate, an escape-rate correction from the measured switching data, and one model that reproduces both amplitude and shape.

**M4. Photon-assisted MAR is asserted from a qualitative pattern (E-04, E-12).** The V-shaped fans of Fig. 4(d,e) match the pattern of photon-assisted MAR in [76]. That paper's identification, however, rested on sideband spacings of hf/ne and their frequency scaling (C-002), which are not measured here. At hf/e ≈ 9 µV ≪ Δ*/e, a classical ac modulation of the I–V gives similar fans. Δ* for device B is not reported, so the MAR orders cannot be assigned. *Resolve:* fan-spacing analysis at 2.25 and 3 GHz compared with hf/ne.

**M5. Microwave-induced CPR changes "reflecting" excited-state occupation (E-11, E-10, E-09).** Deviations from the adiabatic model are visible, most clearly at 11.5 GHz, where theory expects non-adiabatic transitions (C-001). Several things are not shown. The drive also acts on the reference junction (p. 5; Fig. 4(a) in another cooldown), and the reference baseline at each power is not described. Electron heating is not assessed. Whether the adiabatic coupling α is fitted per trace or follows power is not stated; if it is fitted, the "reproduced" amplitude reduction is reproduced by construction. *Resolve:* the reference junction's switching under the same drive with the SQPC depleted, and α vs power compared with α ∝ 10^(P/20).

## 4. Minor and cosmetic points

- Tunnelling-gap extraction assigns the inner peaks (±55 µV) to ±Δ* for an S–QPC–S junction; outer peaks near ±120 µV are unassigned. Device C's tunnelling value (30 µeV) is not "comparable" to device A's (55 µeV) or its own MAR value (82 µeV) (B-01, B-05, F-04). The gate dependence of the gap rests on comparing two methods (B-04).
- SI S3: "transmission probabilities above 75% for each mode" is contradicted by Figs. S7(d) and S8(d) (F-03). Device B shows no clear switching-current plateaus (F-02).
- SI S4: σ of the switching distribution does not increase "approximately linearly" above 150 mK; it is flat to ≈180 mK and then jumps (D-07). The strongly damped regime is plausible but not shown (D-08).
- Fig. 3(f): mode-3 values are identical at eight temperatures (≈137–200 mK); the mode-1 point at 200 mK breaks the trend; the base value (≈13 nA) differs from Fig. 3(e) (≈15.5 nA). The data come from a second cooldown that the caption does not mention (D-04). The thermal interpretation is qualitative only (D-05).
- The step deficit discussion omits finite length and gap variation (D-03).
- The "MAR features shift beyond the measured range" claim is not shown; MAR positions are set by the gap (E-05).
- Increasing forward skew above −20 dBm and opposite skewness trends at 2 and 11.5 GHz are asserted, not quantified (E-14, E-08). The adiabatic fit's α is not described (E-09).
- Half-integer Shapiro steps as evidence of transparency: plausible, but SQUID-geometry and dynamical causes are not excluded (E-02).
- Novelty: gate-tuned transmission in few-mode SNS junctions was studied before ([18], C-003); the paper's addition is the plateau-resolved comparison (C-12).
- The cause of the finite zero-bias resistance is offered as likely, not shown (A-04).
- Cosmetic: the Fig. 2(c) colour bar reads "T (mK)" with K values; Fig. 5 offsets are unstated, and its colour bar (−50 to −10 dBm) conflicts with the stated highest power (−18 dBm); the Fig. 3(e,f) caption omits the cooldown; the typo "Low-noisemquantum" appears in ref. [38]. The asymmetric-SQUID method is used without citing the method (e.g. [23]). No series-resistance statement accompanies the conductance plateaus (A-01). There is no data-availability statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [48] Bergeret et al. (full text, arXiv): supports the adiabatic formula exactly as used, and the non-adiabatic mechanisms invoked (C-001).
- [76] Carrad et al. (full text, arXiv): supports what it is cited for. Its identification of photon-assisted MAR relied on a sideband-spacing test that this paper does not perform (C-002).
- [18] Spanton et al. (full text, arXiv): supports its background use, and qualifies the novelty statement C-12 (C-003).
- [2] Beenakker & van Houten: could not be opened (APS blocked; repository host not reachable). Eq. (1) was checked against [48] (C-004 unverified).
- Also opened: [23] Della Rocca et al. (full text; method conditions, C-005), [33] Tosato et al. (full text; PtSiGe gap and T_c, C-009), [75] Ueda et al. (arXiv abstract; half-integer steps from skewed CPR, C-008).
- Records: 77 of the paper's identifiers were checked: 76 match, and [42] differs only in year (online 2020 vs volume year 2021). Notices exist on background references [24] (erratum) and [34] (correction); neither affects a judged claim.

## 7. Methods

- Transport and tunnelling (Topic 1): sound for mode counting and the MAR gap. Gap-edge assignment in the tunnelling regime is ambiguous.
- CPR measurement and model (Topic 2): asymmetric SQUID sound. Short-junction condition unchecked; fixed amplitude scale and gap; no fit uncertainties.
- Switching vs critical current (Topic 3): the limitation is acknowledged openly; the correction is unquantified; per-point errors are not shown.
- Thermometry (Topic 4): no thermometer or electron temperature is stated; Fig. 3(f) has anomalies.
- Microwave calibration and controls (Topic 5): regimes are reproduced at a second frequency. There is no α(P) calibration, no per-power baseline and no heating check.
- Reproducibility (Topic 6): three devices and repeat cooldowns, which is good practice; the SI overstates how well they agree.
- Availability (Topic 7): no data or code.

## 8. What would settle the open questions

No Critical finding needs resolving. The Major findings, most decisive first:

1. CPR fits with a free amplitude scale at each gate voltage (and optionally four modes), using Δ*(V_G) from MAR, with uncertainties on τ_n (M1, M2).
2. A finite-length estimate (ξ in the channel vs L) and an escape-rate correction from Fig. S9 data, reconciling the ≈5 nA steps with the fitted τ (M3).
3. Fan-spacing analysis of the microwave MAR features vs hf/ne at 2.25 and 3 GHz, with Δ* for device B (M4).
4. The reference junction's switching under the same drive with the SQPC depleted, and the fitted α vs power (M5).
5. Data and analysis code for Figs. 1–5 and S1–S10.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: three conductance plateaus at integer 2e²/h | established |
| C-03: switching-current plateaus match conductance plateaus | established |
| C-04: supercurrent controlled by opening successive modes | established |
| C-05: forward skewness characteristic of highly transmitting channels | established |
| C-06: unconstrained fits independently reproduce mode occupation | established in part |
| C-09: strong gate tunability of effective transmission near the first-plateau onset | established in part |
| C-10: continuous tuning of individual channel transmissions | established in part |
| E-04: photon-assisted MAR at lower transparencies | established in part |
| E-06: Shapiro replicas in the high-transparency few-mode regime | established |
| E-11: microwave CPR changes reflect occupation of excited Andreev states | established in part |
| F-05: direct evidence of transport through a controlled number of highly transmitting channels | established in part |
| F-06: Ge/SiGe SQPCs a promising platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Plateaus at integer 2e²/h | 1 | Supported | none | High |
| A-02 | Half plateaus; ΔE = 2 meV | 1 | Supported | none | Medium |
| A-03 | Zero-bias enhancement at base T | 1 | Supported | none | High |
| A-04 | Finite zero-bias G from phase escape | 1 | Partially Supported | Minor | Medium |
| A-05 | Reference I_SW 0–1.5 µA; R_N ≈ 20 Ω | 1 | Supported | none | High |
| A-06 | 700 mK well above T_c | 1 | Supported | none | High |
| B-01 | Δ* ≈ 55 µeV from tunnelling peaks | 1 | Partially Supported | Minor | Medium |
| B-02 | Δ*_0 = 76 µeV, T_c = 550 mK from MAR | 1 | Supported | none | High |
| B-03 | Similar in two devices and literature | 1 | Supported | none | High |
| B-04 | Gap increases with transmission | 2 | Partially Supported | Minor | Medium |
| B-05 | Device C tunnelling gap comparable | 1 | Partially Supported | Minor | High |
| C-01 | Asymmetric SQUID fixes reference phase | 1 | Supported | none | Medium |
| C-02 | Skewness and amplitude fall with V_G | 1 | Supported | none | High |
| C-03 | Switching-current plateaus match conductance | 2 | Supported | none | High |
| C-04 | Supercurrent controlled by opening modes | 2 | Supported | none | High |
| C-05 | Forward skew indicates high transmission | 2 | Supported | none | Medium |
| C-06 | Fits independently reproduce mode occupation | 2 | Partially Supported | Major | Medium |
| C-07 | Fit does not constrain mode number | 1 | Partially Supported | Minor | High |
| C-08 | τ increases within each plateau | 2 | Partially Supported | Minor | Medium |
| C-09 | Strong τ tunability near first onset | 2 | Partially Supported | Major | Medium |
| C-10 | Continuous tuning of channel τ | 2 | Partially Supported | Major | Medium |
| C-11 | Fitted τ are lower bounds | 1 | Partially Supported | Minor | Medium |
| C-12 | Extends SNS studies that tuned mode number | 2 | Partially Supported | Minor | Medium |
| D-01 | ≈5 nA steps vs 18 nA ideal | 1 | Supported | none | High |
| D-02 | τ = 0.8 gives ≈55 % | 1 | Supported | none | High |
| D-03 | Steps reflect τ, thermal, switching | 2 | Partially Supported | Minor | Medium |
| D-04 | One-mode signal suppressed faster with T | 1 | Partially Supported | Minor | Medium |
| D-05 | Consistent with thermal ABS occupation | 1 | Partially Supported | Minor | Medium |
| D-06 | Switching models do not describe data | 1 | Supported | none | Medium |
| D-07 | σ rises linearly above 150 mK | 1 | Contradicted | Minor | Medium |
| D-08 | Strongly damped regime | 2 | Partially Supported | Minor | Low |
| E-01 | Half-integer Shapiro plateaus | 1 | Supported | none | Medium |
| E-02 | Half-integer steps show high transparency | 2 | Partially Supported | Minor | Medium |
| E-03 | V-shaped features at −570 mV | 1 | Supported | none | Medium |
| E-04 | Photon-assisted MAR | 2 | Partially Supported | Major | Medium |
| E-05 | MAR features shift beyond range | 1 | Unsupported | Minor | Medium |
| E-06 | Shapiro replicas at n·hf/2e | 2 | Supported | none | Medium |
| E-07 | CPR amplitude falls, shape changes with power | 2 | Supported | none | Medium |
| E-14 | Increasing forward skew above −20 dBm | 2 | Unsupported | Minor | Medium |
| E-08 | Opposite skewness trends at 2 and 11.5 GHz | 2 | Unsupported | Minor | Medium |
| E-09 | Adiabatic model: amplitude yes, shape no | 2 | Partially Supported | Minor | Medium |
| E-10 | Non-equilibrium ABS occupations important | 2 | Partially Supported | Minor | Medium |
| E-11 | CPR changes reflect excited-state occupation | 2 | Partially Supported | Major | Medium |
| E-12 | Distinct photon-assisted and phase-locking regimes | 2 | Partially Supported | Minor | Medium |
| E-13 | Same behaviour at 3 GHz | 1 | Supported | none | High |
| F-01 | Transport reproducible across devices | 1 | Supported | none | Medium |
| F-02 | Clear stepwise I_SW in other devices | 2 | Partially Supported | Minor | High |
| F-03 | τ above 75 % for each mode | 2 | Contradicted | Minor | High |
| F-04 | Consistency confirms robust induced SC | 1 | Partially Supported | Minor | Medium |
| F-05 | Direct evidence: controlled number of highly transmitting channels | 2 | Partially Supported | Major | Medium |
| F-06 | Promising platform | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bergeret et al., PRB 84, 054504 (2011) [paper ref 48] | full_text | confirmed |
| C-002 | Carrad et al., Nano Lett. 22, 6262 (2022) [76] | full_text | confirmed |
| C-003 | Spanton et al., Nat. Phys. 13, 1177 (2017) [18] | full_text | confirmed |
| C-004 | Beenakker & van Houten, PRL 66, 3056 (1991) [2] | metadata | unverified |
| C-005 | Della Rocca et al., PRL 99, 127005 (2007) [23] | full_text | confirmed |
| C-006 | Golubov, Kupriyanov, Il'ichev, Rev. Mod. Phys. 76, 411 (2004) | metadata | unverified |
| C-007 | Octavio, Tinkham, Blonder, Klapwijk, PRB 27, 6739 (1983) | metadata | unverified |
| C-008 | Ueda et al., PRR 2, 033435 (2020) [75] | abstract | confirmed |
| C-009 | Tosato et al., Commun. Mater. 4, 23 (2023) [33] | full_text | confirmed |

## Appendix C: Limits of this review

- The full text of [2] (Beenakker & van Houten 1991) could not be opened: the APS returned 403 and the open repository host is not allowed from this session. Eq. (1) was checked in [48] instead. The benchmark sources C-006 and C-007 were checked as records only.
- References [25]–[27], [29], [31], [36], [46], [47], [49], [66]–[70] were checked as records only; their content was not used as the basis of any verdict.
- No raw data or analysis code is available. Values read from figures (plateau positions, τ, σ, amplitudes) were read from PDF renderings at 100–250 dpi and are approximate.
- The supplementary information is included in the PDF and was read in full; no ancillary files exist on arXiv.
- The review was run by a single agent with no sub-agents (no sub-agent tool was available), so the Phase 7 verification was not done by a fresh reader.
- The run was interrupted once by a usage limit and resumed (see 07_verification.md).
