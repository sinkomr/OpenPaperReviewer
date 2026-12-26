# Review of "Angular dependence of the low-temperature skyrmion state in Cu2OSeO3"

| | |
|---|---|
| Paper | arXiv:2611.19993, v1 (submitted 15 Nov 2026) |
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

The paper maps, on one Cu2OSeO3 cuboid at 5 K, how the low-temperature skyrmion state (LTS) and the tilted conical state evolve as the field is rotated from ⟨100⟩ via ⟨111⟩ to ⟨110⟩, using magnetization, AC susceptibility and broadband microwave spectroscopy. Its observational headline claims hold: LTS signatures weaken with angle and are seen only within about 20° of ⟨100⟩ in both techniques (E-02, E-03, E-15); the unwinding fields stay put (E-04); tilted-conical signatures persist to about 40°, beyond which the conventional sequence returns (E-05); and the CCW gyration mode is a sound, qualitative indicator of the LTS (E-16, E-17). The one headline claim that holds only in a narrower form is the inference that the tilted conical state is "not sufficient" for LTS formation (E-08): the absence of the LTS at 25°–40° was tested only with one sweep (magnetometry) and with 100 field cycles (microwave), while the cited work shows LTS nucleation along ⟨100⟩ continues to grow up to about 4000 cycles, so a kinetic limit that more cycling could overcome is not excluded, as the paper's own two-scenario discussion allows.

**In plain language.** In this magnetic crystal, tiny magnetic whirls called skyrmions can form at low temperature, but only when the magnetic field points close to a particular crystal axis. The authors tilted the field step by step and found that the skyrmions appear only within about 20° of that axis, while a related "tilted" magnetic pattern survives up to about 40°. Two different measurements agree on this. Their further conclusion, that the tilted pattern alone is not enough to make skyrmions, is shown only for the specific ways they tried to create skyrmions; trying much harder might still produce them at larger angles.

## 2. What the paper establishes

- **The angular range of LTS signatures (E-02, C-01, C-02, D-06–D-08).** Under the protocols used, LTS signatures are present for |α| ≤ 20° and absent beyond, with a 5° magnetometry grid and a 2–3° zero offset (A-07). Magnetometry (the H_s1^d maximum, Fig. 1) and microwave spectroscopy (the CCW mode after cycling, Figs. 4, 5) agree (E-15).
- **The weakening of LTS signatures (E-03, C-04, D-09, D-10).** The H_s1^d maximum shrinks and the CCW dip falls from about 4% to 1% between 0° and 20°, consistent with less LTS being nucleated.
- **Unchanged unwinding fields (E-04, C-03, E-12).** |H_s1^d| ≈ 14 mT and H_s2^u ≈ 83 mT within 1 mT; the paper correctly shows that the 1/cos α test is below resolution for H_s1^d and only weakly informative for H_s2^u, and draws no mechanistic conclusion.
- **The tilted-conical range and the return of the conventional sequence (E-05, C-05–C-07, D-11).** Dissipative Im χ maxima and Kittel-mode kinks to 40°, gone at 45°; H_c1, H_c2 only from 45° to 90°, with H_c2 largest near ⟨111⟩ as for the high-symmetry directions in [16] (C-002; claim C-09).
- **Co-occurrence (E-07).** LTS signatures appear only where tilted-conical signatures do, consistent with the established intermediate-state role ([14], [16], [27]).
- **Mode identification (D-05, E-16, E-17).** The low-frequency mode after cycling matches the CCW gyration mode of [27] in frequency, field dependence and cycling dependence.
- **Methods done well.** The same sample is used in both techniques with the same rotation geometry (A-03, A-08), removing sample variation from the comparison. The cycled versus uncycled spectra at a fixed angle are a clean within-sample control (D-03, D-04). Both real and imaginary AC susceptibility are shown alongside dM/dH (B-02, B-07). Negative angles are measured and used to estimate the angular offset (A-07). The paper separates the formation range from the existence range of skyrmions (E-09, E-10) and states that its limits may depend on sample shape and history.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### E-08: "not sufficient" is shown only for the nucleation protocols tried

- **Claims involved:** E-08 (headline; Abs-8, Sec. IV.A, Sec. V). Related: E-13, D-08, C-05.
- **What is wrong:** The conclusion that the tilted conical state "is not sufficient for the formation of the LTS" rests on the absence of LTS signatures at 25°–40° after one high-field-cooled sweep with 0.5 mT AC excitation (magnetometry) and after 100 cycles of ±4 mT at a single Hcyc (microwave; only 30° shown). At 20° the same 100-cycle protocol already gives only a weak CCW mode (D-07), so nucleation efficiency falls steeply with angle. The paper itself names kinetic inhibition as one of two scenarios it cannot distinguish (Sec. IV.A). Under that scenario a stronger protocol could nucleate the LTS at 25°–40°, and the tilted conical state would then be sufficient given enough cycling.
- **Evidence:** paper Sec. II.B (100 cycles), Fig. 4(d), Sec. IV.A; [29] (C-004): LTS mode amplitudes along ⟨100⟩ "steeply increase with cycle number up to around 4000 number of cycles and then start to saturate"; [14] (C-001): an LTS formed along ⟨100⟩ remains at least metastable to 40°, so stability does not forbid an LTS at these angles.
- **What stands:** under the protocols used, tilted-conical signatures at 25°–40° did not lead to detectable LTS signatures.
- **What would resolve it:** microwave spectra at 25°–35° after several thousand cycles in the tilted conical state, compared with the same number at 0°.

## 4. Minor and cosmetic points

- A-07: the 2–3° angular uncertainty covers the zero offset but not the 5° sampling step (magnetometry) or the 10° step of the cycled spectra shown; the limits are uncertain by at least the step.
- A-09: the 15 mT Kittel-mode offset at 90° is attributed to remanent fields and offsets of the vector magnet without a field calibration; it does not affect the LTS claims.
- A-05: agreement of the initial ZFC sweep with the HFC data is stated but not shown.
- B-05: the explanation of the missing H_c1^d signature in [16] by sample shape is untested (one sample).
- E-11: robustness of the angular hierarchy to sample shape is an expectation; one sample was measured. [16] shows LTS signatures in other shapes weaken, which if anything supports the hierarchy.
- E-13: the AC excitation (0.5 mT) is proposed to act as field cycling; no sweep with the AC field off is reported, and the cycling amplitudes in [14], [29] (10 and 20 mT) are 20 to 40 times larger.
- F-01: "the LTS has not been studied for oblique fields" is too broad; [14], cited two sentences later, followed the LTS under rotation up to 40°. The formation range had not been studied.
- Not shown or not stated (no verdict change): cycled spectra at 5°, 15°, 25° (D-08); Hcyc values and thermal history between angles in the microwave set-up; VNA power and averaging; how dM/dH was computed; no data availability statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Seven references were read in full (arXiv versions or open-access publisher pages) and all support their use: [14] Chacon et al. (C-001; persistence of the LTS under rotation to 40°, field-oscillation enhancement, absence along ⟨111⟩); [16] Halder et al. (C-002; criteria for H_t1, H_t2, H_s1, H_s2, absence along ⟨110⟩, ⟨111⟩, H_c2 anisotropy, shape sensitivity); [27] Aqeel et al. (C-003; CCW-mode identification, Kittel kink at H_t2); [29] Lee et al. (C-004; growth of LTS modes to ~4000 cycles); [17] Bannenberg et al. (C-007; skyrmions for all three high-symmetry directions after fast cooling). Two support in part: [24] Moody et al. (C-005; Zn-substituted crystal, continuous rotation; the deviations begin near ⟨111⟩, wider than 40°, so "qualitatively consistent" is fair) and [21] Prasai et al. (C-006; direct for ⟨110⟩, ⟨111⟩ via cited SANS). Only the abstract of [32] Schwarze et al. (C-008) was reached; it is used as a benchmark for ad hoc checklist items only and remains unverified. All 54 reference records matched Crossref with no notices.

## 7. Methods

- Topic 1, magnetometry: transition criteria follow [16] and are sound; the angular cut-offs rest on visual judgement of weak features on a 5° grid, with no stated detection criterion or differentiation method.
- Topic 2, microwave spectroscopy: mode identification and the cycled/uncycled control are sound; microwave power, Hcyc values, thermal history and several cycled spectra are not given; 100 cycles is low against [29].
- Topic 3, calibration: angular offset estimated internally from ±α symmetry (good use of data); field calibration of the vector magnet absent, without consequence for α ≤ 30°.
- Topic 4, sample: one cuboid; using it in both techniques is a strength for the comparison, but numerical limits are specific to this shape.
- Topic 5, consistency between techniques: sound; field scales agree for α ≲ 40°.
- Topic 6, availability: no data statement; 8 of 19 microwave angles shown.

## 8. What would settle the open questions

1. Microwave spectra at 25°–35° after several thousand field cycles in the tilted conical state, with the same number at 0° as reference (settles E-08; the smallest set for the only Major finding).
2. The already-measured cycled spectrum at 25°, and magnetometry at 1°–2° steps between 15° and 30° (sharpens E-02, A-07).
3. A dM/dH sweep at 0° with the AC excitation off (tests E-13).
4. The same angular study on a sample of different shape (tests E-11, B-05).
5. Field calibration of the vector magnet at large α (tests A-09).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-02: LTS signatures only within ~20° of ⟨100⟩ (both techniques) | established |
| E-03: LTS signatures decrease in strength under rotation | established |
| E-04: unwinding fields essentially unchanged | established |
| E-05: tilted conical to ~40°, conventional sequence beyond | established |
| E-07: LTS only with the tilted conical state (prerequisite under field sweeps) | established |
| E-08: tilted conical state not sufficient for LTS formation | established in part |
| E-15: both techniques identify the same angular range | established |
| E-16: CCW gyration mode directly indicates skyrmions | established |
| E-17: spectral-weight redistribution a qualitative volume-fraction measure | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | LTS and tilted conical only along ⟨100⟩ | 1 | Supported | — | High |
| A-02 | Sample dimensions and orientation | 1 | Supported | — | High |
| A-03 | Rotation geometry | 1 | Supported | — | High |
| A-04 | Second sweep equivalent to high-field cooling | 1 | Supported | — | Medium |
| A-05 | Initial ZFC sweep reproduces the increasing-field signatures | 1 | Unsupported | Minor | Medium |
| A-06 | In-plane excitation perpendicular to the static field | 1 | Supported | — | High |
| A-07 | Angular uncertainty of 2–3° | 1 | Partially Supported | Minor | High |
| A-08 | Demagnetization cannot explain the Kittel-mode shift | 1 | Supported | — | Medium |
| A-09 | Remanent fields and offsets of the vector magnet | 1 | Unsupported | Minor | Medium |
| B-01 | ⟨100⟩ data consistent with previous reports | 1 | Supported | — | High |
| B-02 | Re χ below dM/dH and broad Im χ maximum in the tilted conical state | 1 | Supported | — | High |
| B-03 | H_t1, H_t2 from inflection points of Im χ | 1 | Supported | — | High |
| B-04 | H_c1^d not resolved in [16] | 1 | Supported | — | High |
| B-05 | Shape sensitivity of domain populations as the reason | 1 | Unsupported | Minor | Medium |
| B-06 | Skyrmions persist down to H_s1^d and unwind into helical domains | 2 | Supported | — | Medium |
| B-07 | dM/dH maximum at H_s1^d not in Re χ or Im χ | 1 | Supported | — | High |
| B-08 | Four signatures under increasing field | 1 | Supported | — | Medium |
| C-01 | For α ≲ 20° both tilted conical state and LTS | 2 | Supported | — | High |
| C-02 | H_s2^u resolved to 15°, H_s1^d to 20°, none from 25° | 2 | Supported | — | Medium |
| C-03 | Unwinding fields unchanged (|H_s1^d| = 14 mT, H_s2^u = 83 mT) | 2 | Supported | — | Medium |
| C-04 | Skyrmion signatures less pronounced with α | 1 | Supported | — | High |
| C-05 | Tilted conical without LTS for 25° ≲ α ≲ 40° | 2 | Supported | — | High |
| C-06 | Tilted-conical maxima vanish between 40° and 45° | 2 | Supported | — | High |
| C-07 | Conventional FP–conical–helical sequence for α ≳ 45° | 1 | Supported | — | High |
| C-08 | H_t2^d from 76 to 109 mT; width 20–25 mT unchanged | 1 | Supported | — | Medium |
| C-09 | H_c2 maximum 123 mT near ⟨111⟩, 112 mT at ⟨110⟩ | 1 | Supported | — | Medium |
| C-10 | H_c1 shifts from 44 to 36 mT up to 35°, then constant | 1 | Supported | — | Medium |
| C-11 | Pronounced hysteresis of the LTS | 1 | Supported | — | High |
| D-01 | Kittel-mode change of slope at H_t2^d | 1 | Supported | — | High |
| D-02 | ±Q modes below H_t2^d | 1 | Supported | — | High |
| D-03 | No skyrmion modes without cycling | 1 | Supported | — | High |
| D-04 | Cycling redistributes spectral weight to a low-frequency mode | 1 | Supported | — | High |
| D-05 | The low-frequency mode is the CCW gyration mode of the LTS | 2 | Supported | — | High |
| D-06 | CCW mode clearly observed at 10° | 2 | Supported | — | High |
| D-07 | CCW mode weak but resolved at 20° | 2 | Supported | — | Medium |
| D-08 | No skyrmion modes at 30° despite cycling | 2 | Supported | — | High |
| D-09 | Gyration-mode spectral weight decreases with α | 1 | Supported | — | High |
| D-10 | Less LTS is nucleated at larger α | 2 | Supported | — | Medium |
| D-11 | Kittel-mode kinks coincide with magnetometry for α ≲ 40° | 1 | Supported | — | Medium |
| D-12 | Kittel minimum shifted by about 15 mT at 90° | 1 | Supported | — | Medium |
| E-01 | Finite angular range, consistent with absence along ⟨110⟩, ⟨111⟩ | 2 | Supported | — | High |
| E-02 | LTS signatures only within ~20° of ⟨100⟩, by both techniques | 2 | Supported | — | Medium |
| E-03 | LTS signatures decrease in strength under rotation | 2 | Supported | — | High |
| E-04 | Unwinding fields essentially unchanged within the range | 2 | Supported | — | Medium |
| E-05 | Tilted conical persists to ~40°, conventional sequence beyond | 2 | Supported | — | Medium |
| E-06 | Consistent with SANS on Zn-substituted Cu2OSeO3 | 1 | Supported | — | Medium |
| E-07 | Skyrmions only together with the tilted conical state (prerequisite) | 2 | Supported | — | Medium |
| E-08 | Tilted conical state not sufficient for LTS formation | 2 | Partially Supported | Major | Medium |
| E-09 | An LTS nucleated along ⟨100⟩ persists under rotation to 40° | 1 | Supported | — | High |
| E-10 | The range characterizes formation, not existence | 1 | Supported | — | High |
| E-11 | Qualitative hierarchy expected to be robust | 1 | Unsupported | Minor | Medium |
| E-12 | 1/cos α estimates for H_s1^d and H_s2^u | 1 | Supported | — | High |
| E-13 | AC excitation acts as low-amplitude field cycling | 1 | Unsupported | Minor | Medium |
| E-14 | Intensity grows with cycles up to several thousand [29] | 1 | Supported | — | High |
| E-15 | Both techniques identify the same angular range | 2 | Supported | — | Medium |
| E-16 | Gyration mode directly confirms skyrmionic character | 2 | Supported | — | High |
| E-17 | Spectral-weight redistribution as a qualitative volume-fraction measure | 2 | Supported | — | Medium |
| F-01 | LTS not studied for oblique fields | 1 | Partially Supported | Cosmetic | High |

Counts: 50 Supported, 3 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate (58 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [14] Chacon et al., Nat. Phys. 14, 936 (2018) | full_text | confirmed |
| C-002 | [16] Halder et al., PRB 98, 144429 (2018) | full_text | confirmed |
| C-003 | [27] Aqeel et al., PRL 126, 017202 (2021) | full_text | confirmed |
| C-004 | [29] Lee et al., JPCM 34, 095801 (2022) | full_text | confirmed |
| C-005 | [24] Moody et al., PRR 3, 043149 (2021) | full_text | confirmed |
| C-006 | [21] Prasai et al., PRB 99, 020403(R) (2019) | full_text | confirmed |
| C-007 | [17] Bannenberg et al., npj Quantum Mater. 4, 11 (2019) | full_text | confirmed |
| C-008 | [32] Schwarze et al., Nat. Mater. 14, 478 (2015) | abstract | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; not all measured spectra are shown (cycled 5°, 15°, 25°; uncycled 11 of 19 angles), and raw data are not available, so threshold features could only be read from the published figures.
- Values were read from figures rendered at 100–250 dpi; read values carry about ±2 mT uncertainty.
- References were read in their arXiv versions ([14], [16], [21], [24], [27], [29]); differences from the published versions were not checked. [32] was reached only as an abstract; [22], [26], [37], [38], [42] and other background references were not opened, and no verdict rests on them.
- The whole review was run in a single agent (no sub-agent tool), so Phase 7 was not done in a fresh context.
