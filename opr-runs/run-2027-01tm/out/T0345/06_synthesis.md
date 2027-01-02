# Review of "Entangled Moiré Chern Insulator in Rhombohedral Graphene"

| | |
|---|---|
| Paper | arXiv:2512.21609, v1 |
| Notices on the paper | none found on the arXiv listing (https://arxiv.org/abs/2512.21609v1) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport on one rhombohedral octalayer graphene/hBN moiré device and claims an intrinsic C = +1 Chern insulator (quantum anomalous Hall, QAH, state) at filling ν = 2, with chirality tunable by the displacement field D, and a Hartree-Fock (HF) explanation based on mixing of flat and remote bands. The data show a hysteretic anomalous Hall signal at ν ≈ 2 that a small field turns into a C = +1 state. The main limit is that at zero field the state is far from quantized: |Rxy| ≈ 0.74 h/e² while Rxx ≈ 1.15 h/e². The C = −1 state is not established, because the visible features are several times steeper than a C = −1 Středa line. The HF shows that a total |C| = 1 state can arise in the model, but does not test that remote-band entanglement is why. No finding reaches Critical.

**In plain language.** The authors cool a stack of graphene layers and see that electric current is deflected sideways in a way that remembers the direction of a previously applied magnet. That memory effect is visible in their data. The textbook "perfect" version of the effect, with no resistance along the current, appears only once a magnetic field is applied. The proposed explanation is a computer model that has not yet been stress-tested.

## 2. What the paper establishes

- A hysteretic, near-quantized C = +1 state at ν = 1 (C-01), with hysteresis fading near 1.2 K (C-03).
- At ν = 2, a strong insulator flanked in D by regions with |Rxy| near h/e² at 0.1 T (D-01, D-03).
- At D/ε0 = 0.892 V/nm a clear Rxy hysteresis loop (D-09, D-10), near-zero Rxx and Rxy = h/e² at finite field along the chosen path (D-11), and an Rxx minimum following the C = +1 Středa slope (D-17). Spontaneous time-reversal breaking at ν ≈ 2 is shown.
- In the model as computed, gapped states at ν = 2 have total |C| = 1 over much of the (V, V1) grid (E-02), with occupied bands of C = 0 and +1 (E-06). The parameters and procedure are listed in detail (E-08).
- Methods shown with care include the measurement of both field-sweep directions, fans at several D, and an explicit "not sure" label for unresolved Chern numbers in the HF.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The ν = 2 state is not a quantized Chern insulator at zero field (D-04, D-05, A-06)

The abstract calls the state an intrinsic Chern insulator, and p. 4 says the C = +1 QAH state "dominates and persists down to zero magnetic field". The paper's own loops at D/ε0 = 0.892 V/nm give, at B = 0, |Rxy| ≈ 0.72–0.76 h/e² and Rxx ≈ 1.15 h/e² (read from Fig. 2(f), ±0.05), and |Rxy| ≈ 0.8 h/e² and Rxx ≈ 1.1 h/e² at the start of the path of Figs. 3(d), (e). A QAH state has Rxx much smaller than Rxy. Fig. 2(d) also shows high-resistance lobes at |Bz| ≈ 0.05–0.1 T next to ν = 2. Quantization with Rxx → 0 is reached only by about 0.6 T, on a path where D changes with B. For comparison, an established moiré QAH demonstration reports quantization within 0.1 % at B = 0 [C-001].

What stands: a hysteretic anomalous Hall state at zero field that a small field drives into a C = +1 Chern insulator. The paper suggests the neighbouring insulator raises Rxx (p. 4), which is plausible (domain mixture) but not tested. The claim of extending the phase diagram (A-06) stands in this narrower form, and its "multiband hybridized transport" part is a prospect. Zero-field quantization, on a second contact pair or device, would resolve this.

![Rxx and Rxy loops at five displacement fields near ν = 2](figures/fig2f_loops.png)

*Left panel: at Bz = 0 the red Rxy traces sit inside the dashed ±h/e² lines while the blue Rxx is above h/e² (left axis). The other panels have Rxy ≈ 0 at zero field. From Fig. 2(f) of Zhang et al., arXiv:2512.21609v1, CC BY-NC-SA 4.0; cropped and downscaled.*

#### I-2: The C = −1 state, and so chirality switching, is not established (D-07, D-06)

The C = −1 assignment uses |Rxy| ≈ h/e² at small field and a line cut whose D moves from 0.883 to 0.744 V/nm (Figs. 3(f), (g)). Rxy passes linearly through zero with no loop, and Fig. 2(f) shows Rxy ≈ 0 at B = 0 for D/ε0 ≤ 0.876 V/nm. No Středa line is drawn for it. Tracking the Rxy ridge in Fig. 2(e) between about 0.15 and 0.6 T gives dν/d|B| of about −0.15 to −0.35 per tesla at 0.817 and 0.833 V/nm (noisier at 0.850), where a C = −1 Středa line has −0.042. This is a reading from colour maps. The line cut is also at fixed ν = 2.03, while a C = −1 line from ν = 2 moves to lower filling. The cut does show Rxy ≈ −h/e² with small Rxx over a range of field, but that alone does not identify the state. A Landau level or hole pocket of the ν = 2 insulator is one alternative; a hole puddle traced to that insulator is reported in a heptalayer device [C-005].

What stands: the sign of the finite-field Hall resistance is controlled by D. A fan at the relevant D with a quantized Rxy and Rxx minimum along ν = 2 − 0.042 B/T, or zero-field loops of opposite sign, would settle it.

#### I-3: The remote-band entanglement mechanism is not tested (E-01)

The abstract says the HF "demonstrate[s]" that the state can originate from entanglement of flat and remote bands. The calculation (Fig. 4) gives total |C| = 1, but no weight of the occupied HF states on remote bands is shown and no calculation without them. The V1 = 0 row of Fig. 4(a) also gives gapped |C| = 1, so the moiré potential is not required in the model. Only one subtraction scheme is used, although the choice can matter [C-009]. Band-weight analysis, a narrowed projection, a second scheme, mesh convergence and the same run for R5G would resolve this.

## 4. Minor and cosmetic points

- A-02: "each moiré band carries C = ±1" is a heuristic; the paper's own HF has a C = 0 band.
- A-03: "C = 1/2 per band, spin-unpolarized" is unsupported and unlike the spin-polarized HF state.
- B-01: θ = 0.26° uses δ = 1.7 %; with the HF value δ = 0.01673 the same 14.2 nm gives about 0.31°.
- B-02: the D < 0 evidence is in the missing Fig. S1.
- C-02: Rxx at 0.15 T reads 0.02–0.04 h/e², not below 0.01 (Fig. 1(d)).
- C-04: the 0.21 meV arithmetic checks, but activation is weak and no uncertainty is given.
- C-06: no peaks at ν = 1/3 or 1/2 are visible; Fig. 1(b) is saturated there.
- D-02: C = 0 for the central insulator is inferred, not measured.
- D-08 (cosmetic): the 0.876 V/nm loop is at ν = 1.96, not 2.03.
- D-12: Rxx near 0.4 T scatters between about 0.02 and 0.12 h/e².
- D-13: Tc = 3.4 K has no stated criterion.
- D-14: the 0.11 meV fit uses temperatures mostly above Δ/k_B = 1.3 K, partly above Tc.
- D-15: "one half" compares a δRxy fit (Δ/T) with an Rxx fit (Δ/2T). The two line slopes are nearly equal; the convention is a known one [C-001] but its validity here is not checked.
- D-16: 3.4 K against 1.2 K is not "slightly higher".
- E-03: no V(D) relation links the model's sign change to experiment.
- E-04: Figs. 4(b), (c) show denser, not clearly flatter, R8G bands.
- E-05: Fig. 4(d) is V = 24 meV in the text and 20 meV in the caption.
- E-07: no HF for R5G is shown.
- F-01: symmetrization of hysteretic traces is not described.
- The Fig. 1 caption and p. 3 swap the panel letters of the loops and Landau fans.
- The arXiv listing abstract reads "topological corrected states" where the PDF reads "correlated".
- ψ = 16.65° against 16.55° in the preprint of [33]; no practical effect.

## 6. References

The three half-filling TBG references support their use [C-002, C-003, C-004]. Ref. [9] reports the cited ridges [C-005]. The preprints of Refs. [3] and [5] mention no ν = +2 QAH state in R5G, an absence of report rather than a demonstrated null [C-006, C-007]. Ref. [33] supplies the quoted parameters apart from ψ [C-008]. One record, Ref. [11], carries a published correction; it is used only as background. A Phys. Rev. Lett. paper published after this preprint reports, by its title, an odd-Chern-number QAH effect at even filling in rhombohedral heptalayer graphene [C-010, unverified beyond the record]; readers weighing novelty should consult it.

## 7. Methods

Sound: dual-gated device with calibrated n and D, both sweep directions, several D, listed HF parameters with multiple random starts. Gaps: one device and no stated contact check; paths in (B, D) chosen to lower Rxx; loop symmetrization undocumented; activation fits outside their validity range; no HF convergence or scheme tests; no data statement; supplementary figures not posted.

## 8. What would settle the open questions

There are no Critical findings; the first three items resolve the Major ones.

1. Field-trained zero-field Rxx and Rxy versus T and current at ν = 2, on a second contact pair or device (I-1).
2. Landau fans at the D values claimed as C = −1, with a Středa analysis, and fixed-D field sweeps to 1 T (I-2).
3. HF band-weight decomposition, narrowed projection, average subtraction scheme, finer mesh, and the same calculation for R5G (I-3).
4. Low-temperature Rxx and δRxy activation data for both states, with stated Tc criterion.
5. Figs. S1, S2, raw traces and the symmetrization formula.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-04: intrinsic C = 1 Chern insulator at ν = 2 | established in part |
| D-05: QAH state persists to zero field | established in part |
| E-01: origin in flat-band / remote-band entanglement (HF) | established in part |
| A-06: extends the phase diagram; platform for multiband transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | even fillings are usually trivial | 1 | Supported | none | Medium |
| A-02 | C = 1 at ν = 2 is intriguing because each band has C = ±1 | 2 | Partially Supported | Minor | Medium |
| A-03 | spin-unpolarized edge modes with C = 1/2 per band | 2 | Unsupported | Minor | Medium |
| A-04 | only anomalous Hall effects at half filling in TBG | 1 | Supported | none | Medium |
| A-05 | higher fillings largely unexplored | 1 | Supported | none | Medium |
| A-06 | extends the phase diagram and establishes a promising platform | 2 | Partially Supported | Major | Medium |
| B-01 | twist angle and moiré period | 1 | Partially Supported | Minor | Medium |
| B-02 | D < 0 resistance peaks at ν = 0–4 | 1 | Cannot Evaluate | Minor | High |
| B-03 | D > 0 peaks only at ν = 0, 1, 2 | 1 | Supported | none | Medium |
| C-01 | C = +1 QAH state at ν = 1 | 1 | Supported | none | Medium |
| C-02 | Rxx below 0.01 h/e² at 0.15 T | 1 | Contradicted | Minor | High |
| C-03 | Curie temperature 1.2 K at ν = 1 | 2 | Supported | none | Medium |
| C-04 | 0.21 meV gap at ν = 1 | 2 | Partially Supported | Minor | Medium |
| C-05 | truncation near ±0.6 T and re-emergence near ±2.6 T | 1 | Supported | none | Low |
| C-06 | prominent peaks at ν = 1/3 and 1/2 | 1 | Unsupported | Minor | High |
| D-01 | insulating behaviour with large Hall resistance at ν = 2 | 2 | Supported | none | High |
| D-02 | central C = 0 insulator | 2 | Partially Supported | Minor | Medium |
| D-03 | three Rxx dips with near-quantized Rxy | 2 | Supported | none | Medium |
| D-04 | intrinsic Chern insulator with C = 1 at ν = 2 | 3 | Partially Supported | Major | Medium |
| D-05 | the QAH state persists down to zero field | 3 | Partially Supported | Major | High |
| D-06 | chirality at ν = 2 tunable by D | 2 | Partially Supported | Major | Medium |
| D-07 | sequence ending in a C = −1 Chern insulator | 2 | Unsupported | Major | Medium |
| D-08 | Rxx hysteresis at all D, at ν = 2.03 | 2 | Partially Supported | Cosmetic | High |
| D-09 | Rxy hysteresis mainly at 0.892 V/nm | 2 | Supported | none | High |
| D-10 | Rxy near h/e² at 0.1 T with large Rxx | 2 | Supported | none | Medium |
| D-11 | near-zero Rxx at 0.6 T along the D-varying path | 2 | Supported | none | Medium |
| D-12 | C = −1 path, Rxx < 0.05 h/e² around 0.4 T | 2 | Partially Supported | Minor | Medium |
| D-13 | Curie temperature about 3.4 K | 2 | Partially Supported | Minor | Medium |
| D-14 | 0.11 meV gap at ν = 2 | 2 | Unsupported | Minor | Medium |
| D-15 | the ν = 2 gap is half the ν = 1 gap | 2 | Unsupported | Minor | Medium |
| D-16 | ν = 2 critical temperature "slightly higher" | 1 | Contradicted | Minor | High |
| D-17 | dashed Středa guides | 1 | Supported | none | Medium |
| E-01 | the state can originate from flat-band / remote-band entanglement | 2 | Partially Supported | Major | Medium |
| E-02 | gapped |C| = 1 over a broad range | 2 | Supported | none | Medium |
| E-03 | chirality reversed by V, hence by the applied field | 2 | Partially Supported | Minor | Medium |
| E-04 | R8G bands significantly flatter than R5G | 2 | Unsupported | Minor | Medium |
| E-05 | HF bands computed at V = 24 meV | 1 | Contradicted | Minor | High |
| E-06 | Berry curvature of the two bands | 2 | Supported | none | High |
| E-07 | explains absence in R5G/hBN | 2 | Unsupported | Minor | Medium |
| E-08 | model parameters from Ref. [33] | 1 | Supported | none | Medium |
| F-01 | symmetrization gives accurate Rxx and Rxy | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Serlin et al., Intrinsic quantized anomalous Hall effect in a moiré heterostructure, Science 367, 900 (2020) | full_text | confirmed |
| C-002 | J.-X. Lin et al., Spin-orbit-driven ferromagnetism at half moiré filling in magic-angle twisted bilayer graphene, Science 375, 437 (2022) | full_text | confirmed |
| C-003 | M. He et al., Strongly interacting Hofstadter states in magic-angle twisted bilayer graphene, Nature Physics (2025) | full_text | confirmed |
| C-004 | C.-C. Tseng et al., Anomalous Hall effect at half filling in twisted bilayer graphene, Nature Physics 18, 1038 (2022) | full_text | confirmed |
| C-005 | Z. Wang et al., Electrical switching of Chern insulators in moiré rhombohedral heptalayer graphene, arXiv:2503.00837 (2025) | full_text | corrected |
| C-006 | D. Waters et al., Chern insulators at integer and fractional filling in moiré pentalayer graphene, Phys. Rev. X 15, 011045 (2025) | full_text | confirmed |
| C-007 | Z. Lu et al., Fractional quantum anomalous Hall effect in multilayer graphene, Nature 626, 759 (2024) | full_text | confirmed |
| C-008 | J. Herzog-Arbeitman et al., Moiré fractional Chern insulators II, Phys. Rev. B 109, 205122 (2024) | full_text | confirmed |
| C-009 | Y. H. Kwan et al., Moiré fractional Chern insulators III, Phys. Rev. B 112, 075109 (2025) | full_text | confirmed |
| C-010 | Q. Liu et al., Odd-Chern-Number Quantum Anomalous Hall Effect at Even Filling in Moiré Rhombohedral Heptalayer Graphene, Phys. Rev. Lett. 136, 016602 (2026) | metadata | unverified |
| C-011 | H. Xiang et al., Continuously tunable anomalous Hall crystals in rhombohedral heptalayer graphene, arXiv:2502.18031 (2025) | full_text | confirmed |
| C-012 | T. Uchida, T. Kawakami, M. Koshino, Non-Abelian Chern band in rhombohedral graphene multilayers, arXiv:2508.07366 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- Figs. S1, S2 and "Extended Fig. 1" were not available (not in the PDF, no arXiv ancillary files).
- No raw data or code. Values from figures were read from the embedded figure images; colour-map readings (I-2) are the least precise.
- Published sources were read as arXiv preprints, by searching for and reading the relevant passages. [C-010] was confirmed as a record only.
- The HF calculation was not rerun.
- The intake question was not asked because the run was automated.
