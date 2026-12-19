# Review of "Entropy spectroscopy of a tunable two-site Hubbard molecule"

| | |
|---|---|
| Paper | arXiv:2609.17818, v1 (15 Sep 2026), cond-mat.mes-hall; supplementary material included in the PDF |
| Notices on the paper | none found (arXiv listing opened 2026-12-19; no correction, expression of concern or retraction) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures, with a charge sensor and electron heating, the entropy of a GaAs double quantum dot as the interdot tunnel coupling t_c is tuned from about 6 µeV (two independent dots) through 210 µeV (hybridised molecule) to the merged-dot limit. It reports that moving both dot levels together at fixed detuning (the δ-axis) lets a single sensor give the correct entropy, and that the data agree quantitatively with a two-site Hubbard model. What holds: the entropy of the double dot was measured and shows the expected degeneracy counts (ln 3, 6, 4 for independent dots; ln 5 and 8 at the triple points; ln 2 for the one-electron bonding pair at t_c = 210 µeV; ln 3, 2, 1 for the merged dot) to about 0.1 k_B, the one-electron entropy falls from ln 4 to ln 2 as 2t_c passes k_B T, and the two-electron entropy changes by 0.2–0.4 k_B in the expected direction. What does not hold as written: the abstract's unconditional statement that one sensor probes the entropy "correctly" is shown numerically only for equal sensor sensitivity, while the paper states that its sensor is asymmetric (a calculation here gives errors of 0.1–0.5 k_B in ε-resolved cuts); and "quantitative agreement" with the model is not shown, because the temperatures, charging energies and lever arms behind the theory curves are not stated, the stated thermal energy (40 µeV) does not follow from the paper's own temperatures (30 µeV), and no uncertainty is given on any entropy value. The single most important reason is the missing parameter and uncertainty information behind the quantitative comparison.

**In plain language.** The team measured how many thermally active states a pair of coupled quantum dots has, using a charge sensor to read out small changes when the electrons are heated. As the dots are coupled more strongly the count of active states falls, as theory says it should, and the measured counts match whole numbers of states such as 2, 3, 4, 5 and 8. The claims that the method works with one sensor in every case and that the numbers agree with theory in detail need more information than the paper gives.

## 2. What the paper establishes

- The device and calibration are sound where tested: t_c is tunable from at most about 20 µeV to about 390 µeV (A-01), the unheated electron temperature is about 188 mK by two thermometers (A-02), reservoir coupling is far below the thermal energy (A-07), and the heating method does not move the dot levels when the two currents are balanced (A-04).
- The δ-axis Maxwell relation in terms of total occupation is a correct derivation, and the lever-arm algebra in Table S1 reproduces (B-01); a simulation with equal sensor sensitivity reproduces the Gibbs entropy, which the review confirmed independently (B-03).
- The measured entropy of two nearly independent dots follows the known degeneracy sequence (C-01), and the weak-tunnelling, intermediate-tunnelling and merged-dot data show ln 4, ln 2 and the single-dot ln 3, 2, 1 pattern (D-01, D-02, D-04), so the atomic-to-molecular-to-merged evolution is measured (D-05, B-05).
- The one-electron entropy decreases as the bonding–antibonding splitting exceeds the thermal energy; the two-electron entropy also decreases in the expected direction (D-06, E-03, E-05). The weak-tunnelling peak near ε = 0 approaches ln 4 (E-01), and 10 nA and 20 nA heating give the same plateau values on the one trace shown (E-04).
- Method done well: the known-degeneracy benchmarks (Fig. 3, Fig. 4(c), (i)) fix the entropy scale; far-detuned transitions are normalised by their own step heights; raw and averaged traces are shown (Fig. S5); balanced and unbalanced heating are compared (Fig. S4).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The single-sensor claim is demonstrated only for equal sensor sensitivities (B-02)

The abstract says that by shifting both dot levels together at fixed detuning "the entropy is correctly probed with only a single charge sensor". The argument on p. 6 (the relative charge distribution at fixed detuning is unchanged "for a given N_tot and T_e") holds at fixed temperature, but the Maxwell relation needs the temperature derivative, and at fixed N_tot and detuning the left–right charge distribution still varies with T_e when |ε| is within a few k_B T_e. The numerical test in Fig. 2 (Methods p. 13) uses g_L = g_R, the one case in which this does not matter, and Supplementary Note 3 (p. 28) says the sensor has "a slightly different sensitivity" to the two dots. A calculation with the paper's Hamiltonian and parameters (T_e = 230 and 480 mK, t_c = 6.9 µeV) reproduces the Gibbs entropy for equal sensitivity (Ω = 2.400 against 2.405 at ε = 100 µeV) and gives errors of −0.18 k_B (g_L/g_R = 1.2, ε = 50 µeV) to −0.46 k_B (g_L/g_R = 1.5) in the N_tot = 1 entropy; the effect vanishes at ε = 0 with symmetric normalisation. The data in Figs. 3 and 4 (traces at ε = 0 or far from the triple points, each transition normalised by its own step height) are not affected; the ε-resolved cuts of Fig. 5 are exposed, at a size comparable to the features interpreted there. Ref. 23 names unequal detector sensitivity as an ingredient of its spurious signal [C-001]. The paper gives no ratio; a Phase 7 reading of the two single-electron steps in Fig. S5(a) (the Fig. 3 setting) gives about 0.011 and 0.015 e²/h, a ratio near 1.35, inside the range assumed above (the Fig. 5 settings are not shown). E-03 and E-05 also use cuts of this kind; they stay Supported (Medium) because they rest on the sign of the change and on the difference between two t_c settings taken with one sensor, not on an absolute value; the size of the effect for the two-electron cuts was not computed. The claim stands in the narrower form: correct for equal sensitivity and along symmetric or far-detuned traces. What would resolve it: the measured sensor-amplitude ratio for each gate setting and the Fig. 2 simulation and Fig. 5 extraction repeated with it.

#### I-2: "Quantitative agreement" with the Hubbard model is not demonstrated (F-01; related minor items A-06, D-03, E-02)

Where the entropy is fixed by state counting, data and model agree to about 0.05–0.1 in ln Ω. Where the comparison depends on temperature, t_c and charging energies, the paper does not give what is needed to call it quantitative. The theory parameters are listed (Methods p. 13) only for the Fig. 2 simulation; those for the curves in Figs. 4 and 5 are not. The stated k_B T̄_e ≈ 40 µeV is not reproduced by the paper's own temperatures (T_e,0 ≈ 200 mK and ΔT_e ≈ 300 mK give 350 mK = 30 µeV; Fig. 1(c) gives 0.35 K), and at 30 µeV the model plateau for J = 58 µeV is Ω = 2.5–2.6 against 3.4 measured (0.3 k_B; 3.1 and 0.09 k_B at 40 µeV; the measured entropy is also the average over the temperature interval, which lowers the model value by about 4 %) (D-03). No ΔS value carries an uncertainty; the t_c values of Fig. 5 have none (6.5 ± 8.2 µeV is the only one stated at that scale); in Fig. 5(a) the data peak is displaced by about −0.07 meV and lies 0.17 k_B below the model at ε = 0 and 0.15–0.3 k_B above it for −0.35 < ε < −0.1 meV; some points in Fig. 5(c) lie below ln 1. The qualitative agreement is clear and the counts agree; "quantitative" needs the parameters, the temperatures and error bars. What would resolve it: a table of every theory parameter with its source, T_e,0 and T_e,1 per data set, error bars on ΔS, and a fit residual.

## 4. Minor and cosmetic points

- A-03: "about 10 mK" holds near 10 nA; Fig. 1(c) shows about 0.1 K between the two reservoirs at 20 nA, the current used for Fig. 5(a).
- A-06: k_B T̄_e ≈ 40 µeV against 30 µeV from the stated temperatures (see I-2).
- A-08: the excited-state energy (300 µeV) is measured for the Fig. 4(a–c) setting only; the bias range searched elsewhere is not stated, and the (0,2) singlet–triplet splitting is taken from other devices.
- A-07: the bound on the reservoir coupling in Supplementary Note 2 is "several tens of neV"; recomputing from its own formula and noise floor gives 100–300 neV, still below 1 % of k_B T_e.
- D-03: the (1,1) plateau at t_c = 210 µeV is at ln 3.4 (the text says "∼ ln 3"); J = 58 µeV is computed from E_C − E_Cm, which is not given for this device.
- E-01: the model peak in Fig. 5(a) is at ln 4.65 because the plotted value is the minimum between overlapping triple-point peaks; the text says "approaching ΔS(ε) = k_B ln 4".
- E-02: the larger t_c lowers the entropy near ε = 0 by 0.4–0.5 k_B; the broadening is read from the theory curves, and the data (feature amplitude 0.15–0.4 k_B, scatter ±0.2) cannot resolve a width.
- B-04, G-01: ref. 23 attributes its spurious features to Pauli-blockade non-equilibrium with a single heated lead and reports a ln 4 bonding/antibonding feature, so the sentences on p. 3 describe it only in part.
- F-02: interactions (E_C, E_Cm) are not varied, so what the data show is the dependence on tunnelling.
- G-02: the claim of a practical route to larger arrays is not tested on more than two dots (Unsupported, as an outlook sentence).
- The arXiv comment says seven supplementary figures; the PDF has eight (S1–S8). The axes of Fig. 2 are in a.u. with voltages that differ from the offsets in Methods. The Fig. 3 lever arm is missing from Table S1. There is no data or code availability statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Four references were read: ref. 23 (Kealhofer et al.) in full, refs. 8 (Child et al., Entropy) and 4 (Hartman et al.) in the sections used here, and ref. 36 (Sheekey et al.) at abstract level [C-001, C-002, C-003, C-004]. Ref. 4 and ref. 8 support the use made of them; their temperature steps are a few tens of mK (ref. 4: δT ≈ 50 mK; ref. 8: ΔT below a few tens of mK near 100 mK), smaller than the 250–300 mK used here. Ref. 23 supports the paper's statement in part: the discrepancies exist, but ref. 23 attributes them to non-equilibrium relaxation plus unequal detector sensitivity, and it removes them by heating both leads, as this paper does; ref. 23 also reports the ln 4 one-electron bonding/antibonding degeneracy that p. 3 says was not yet resolved. Ref. 36 supports its use at abstract level. The records of all 44 main-text references match in Crossref or arXiv; the only notice found is a correction on the record of ref. 42 (not opened, background use). Refs. 22, 24, 28, 32, 41 and 42 are named in the review for standard results (J ∝ t_c², the 2√2 t_c splitting, the singlet–triplet scale, the t_c fit) and were not opened; they are listed as unverified [C-005 to C-010], so citation verification is partial.

## 7. Methods

Eight topics (05_methods.md). Sound: the derivation and its lever-arm algebra, balanced heating, per-transition normalisation, known-degeneracy benchmarks, raw and processed traces, reservoir coupling far below k_B T_e. Gaps: no test of the protocol for unequal sensor sensitivities (Topic 1); temperature accounting and a thermometry check only at base temperature for a single-dot lever arm (Topic 2); no uncertainties on lever arms, t_c for Fig. 5 or entropy values (Topics 3–5); theory parameters not stated (Topic 6); no bias range for excited states (Topic 7); no data or code statement, one device (Topic 8).

## 8. What would settle the open questions

1. The measured sensor-amplitude ratio g_L/g_R for each gate setting, and the Fig. 2 simulation and the Fig. 5 extraction repeated with it (settles I-1; the smallest set for the Major finding).
2. A table of all parameters of each theory curve (T_e,0, T_e,1, E_C, E_Cm, α, t_c) with their sources, error bars on ΔS from repeated sweeps and a fit residual (settles I-2).
3. T_e,L and T_e,R at 10 and 20 nA and one independent thermometer check in the DQD configuration at 0.4–0.5 K.
4. A temperature-step series at the Fig. 4(f) setting, and a measured J.
5. Uncertainties on t_c for Fig. 5 and on Table S1, and the bias range searched for excited states.
6. A data and code availability statement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: measures the total entropy of a tunable two-site Hubbard molecule in a GaAs double dot | established |
| B-02: shifting both levels at fixed detuning probes the entropy correctly with a single sensor | established in part |
| D-05: evolution from atomic-like dots through molecular states to a merged dot | established |
| D-06: entropy decreases as the splitting exceeds the thermal energy | established |
| E-05: resolves the diminishing antibonding contribution and the changing singlet/triplet contributions | established |
| F-01: in quantitative agreement with a two-site Hubbard model | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | t_c tunable from below 20 to beyond 300 µeV | 1 | Supported | none | High |
| A-02 | unheated T_e ≈ 200 mK, consistent with Coulomb blockade | 1 | Supported | none | High |
| A-03 | reservoir temperatures differ by about 10 mK | 1 | Partially Supported | Minor | Medium |
| A-04 | heating induces no bias | 1 | Supported | none | Medium |
| A-05 | temperature rise ≈ 300 mK | 1 | Supported | none | Medium |
| A-06 | k_B T̄_e ~ 40 µeV | 1 | Partially Supported | Minor | Medium |
| A-07 | reservoir coupling much below k_B T | 1 | Supported | none | High |
| A-08 | bias spectroscopy: excited state far above k_B T | 2 | Partially Supported | Minor | Medium |
| B-01 | Maxwell relation in terms of total occupation | 2 | Supported | none | High |
| B-02 | single sensor probes the entropy correctly | 2 | Partially Supported | Major | Medium |
| B-03 | numerical validation of the δ-axis protocol | 2 | Supported | none | High |
| B-04 | ref. 23 shows discrepancies from a variable mismatch | 1 | Partially Supported | Minor | High |
| B-05 | measures the total entropy of the DQD | 2 | Supported | none | Medium |
| C-01 | far-detuned entropy follows independent-dot degeneracies | 1 | Supported | none | High |
| D-01 | weak tunnelling: all states accessible | 1 | Supported | none | High |
| D-02 | intermediate tunnelling: only two bonding states | 2 | Supported | none | High |
| D-03 | triplet contribution reduced at t_c = 210 µeV | 2 | Partially Supported | Minor | Medium |
| D-04 | merged dot follows sequential SQD filling | 1 | Supported | none | High |
| D-05 | atomic → molecular → merged evolution | 1 | Supported | none | High |
| D-06 | entropy decreases as splitting exceeds thermal energy | 2 | Supported | none | Medium |
| E-01 | weak-tunnelling peak approaches ln 4 | 1 | Supported | none | Medium |
| E-02 | larger t_c broadens and lowers the feature | 2 | Partially Supported | Minor | Medium |
| E-03 | larger t_c removes the antibonding-singlet contribution | 2 | Supported | none | Medium |
| E-04 | 10 and 20 nA give the same entropy | 1 | Supported | none | Medium |
| E-05 | antibonding and singlet/triplet contributions resolved | 2 | Supported | none | Medium |
| F-01 | quantitative agreement with the Hubbard model | 2 | Partially Supported | Major | Medium |
| F-02 | entropy reveals how tunnelling and interactions set the states | 2 | Partially Supported | Minor | Medium |
| G-01 | evolving degeneracies not yet resolved | 1 | Partially Supported | Minor | Medium |
| G-02 | practical route to larger simulators | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kealhofer et al., Entropy of a double quantum dot, Phys. Rev. Lett. 135, 206303 (2025); arXiv:2508.09481 | full_text | corrected |
| C-002 | Child et al., A robust protocol for entropy measurement in mesoscopic circuits, Entropy 24, 417 (2022); arXiv:2110.14172 | full_text | corrected |
| C-003 | Hartman et al., Direct entropy measurement in a mesoscopic quantum system, Nat. Phys. 14, 1083 (2018); arXiv:1905.12388 | full_text | confirmed |
| C-004 | Sheekey et al., Remote entropy measurement in coupled quantum dots, arXiv:2605.03876 (2026) | abstract | confirmed |
| C-005 | Hanson et al., Spins in few-electron quantum dots, Rev. Mod. Phys. 79, 1217 (2007) (paper's ref. 22) | metadata | unverified |
| C-006 | Burkard, Loss, DiVincenzo, Coupled quantum dots as quantum gates, Phys. Rev. B 59, 2070 (1999) (ref. 24) | metadata | unverified |
| C-007 | Petta et al., Coherent manipulation of coupled electron spins in semiconductor quantum dots, Science 309, 2180 (2005) (ref. 28) | metadata | unverified |
| C-008 | DiCarlo et al., Differential charge sensing and charge delocalization in a tunable double quantum dot, Phys. Rev. Lett. 92, 226801 (2004) (ref. 32) | metadata | unverified |
| C-009 | Austing et al., Ellipsoidal deformation of vertical quantum dots, Phys. Rev. B 60, 11514 (1999) (ref. 41) | metadata | unverified |
| C-010 | Burkard et al., Semiconductor spin qubits, Rev. Mod. Phys. 95, 025003 (2023) (ref. 42); a correction is listed on its record | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material of ref. 23 and the full text of ref. 36 were not read; refs. 21, 22, 24, 28, 32, 33, 41, 42 and the other references of the paper were checked at record level only, so statements about standard results (for example J ∝ t_c² and the 2√2 t_c splitting) rest on the paper's own derivation and general knowledge, not on a source opened here.
- The values read from figures carry the reading uncertainty stated in 00_extraction.md (typically ±0.05 in ln Ω); points in Fig. 5 were read by eye from crops.
- The calculation in B-02 uses assumed sensitivity ratios (1.2 and 1.5) and the paper's Methods parameters for E_C and E_Cm; the real ratio and the E_C, E_Cm of the measured device are not known, so the size of the effect on the published data is not determined.
- No raw data were available, so nothing could be recomputed from the data.
- Ref. 42 carries a correction notice on its record that was not opened.
