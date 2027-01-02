# Review of "Probing the intermediate state of type-I superconductor SnAs using Muon Spin Spectroscopy"

| | |
|---|---|
| Paper | arXiv:2512.17282v1 |
| Notices on the paper | none found on the arXiv abstract page (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ZF- and TF-µSR, magnetization, heat capacity and DFT on SnAs, and concludes that it is a type-I superconductor that preserves time-reversal symmetry, with a µSR phase diagram and HC = 165(1) Oe. Superconductivity near 3.7 K, the ZF null and the electron-phonon estimate hold. The TF data are compatible with type-I behaviour but do not show its decisive signature: at 0.05 K each distinct finite-field peak follows the applied field. The most important problem is that the critical fields do not agree with each other or with the paper's own heat capacity, whose jump implies, through an exact relation at Tc, a steeper critical-field curve and about 245–280 Oe at zero temperature.

**In plain language.** The material does superconduct, and muons see regions that expel magnetic field next to regions that do not. The paper does not yet show that the field inside the non-superconducting regions has the fixed value expected of this kind of superconductor. Its two values for the field that destroys superconductivity also conflict with what its own heat measurement implies.

## 2. What the paper establishes

- Rock-salt SnAs single crystals (A-01, A-02) with bulk superconductivity at 3.74–3.80 K (A-03, A-04, A-05).
- No spontaneous field is detected below Tc: time-reversal symmetry is preserved at the method's sensitivity (B-01, B-03).
- A Meissner fraction is directly seen by muons, and it shrinks on warming (C-02, C-07). The spectra sort into a qualitative H–T map (part of D-01).
- The TF spectra are shown densely in temperature and field, which lets a reader check the trends.
- Phonons are stable, SOC splits the Γ level, and an electron-phonon calculation is compatible with Tc and λ (A-07, E-01, E-03, E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The critical fields conflict with the paper's own heat capacity and with each other (A-06, D-02)

Calculation (block A-06). At Tc, ΔC = (Tc/µ0)(dBc/dT)². The magnetization fit, HC(0) = 187.5 Oe with a parabolic HC(T), predicts ΔC ≈ 3.0×10² J m⁻³ K⁻¹ (equivalently, the measured jump needs a slope of 13.1 mT/K at Tc, not 10.0); the paper's ΔC/γnTc = 1.48 and γn = 2.59 mJ mol⁻¹ K⁻² give 5.1×10² J m⁻³ K⁻¹. The BCS condensation energy gives Bc(0) ≈ 276 Oe. Even a jump of 1.25 γnTc, the lowest reading of the data, would need about 225 Oe. An independent SnAs study found 275–283 Oe from specific heat [C-001], while it quotes 178 Oe from an earlier work, so the discrepancy also exists in the literature. The µSR value 165(1) Oe differs from 187.5(5) Oe without comment, and points 25 Oe apart (intermediate at 150, normal at 175 Oe) cannot give ±1 Oe. What stands: TF spectra at 0.05 K become normal between 150 and 175 Oe. Which measurement is off cannot be told from the paper. Resolve with in-field C(T), integrated reversible M(H) and a field check on the same crystals.

#### I-2: The type-I signature in TF-µSR is not demonstrated (C-03, C-04, C-05, C-09, F-02)

In the intermediate state of a type-I superconductor the field in normal domains equals Bc(T) and does not depend on the applied field [C-006, C-007]. The paper says such a peak persists as the applied field is varied. In Fig. 4 it does not: the finite-field peaks at 0.05 K sit at 31, 55, 81, 106, 129, 151 and 176 Oe (±3 Oe; zero peak near 7 Oe) for labels 25–175 Oe.

![Fig. 4 of the paper: 0.05 K field distributions](figures/fig4_peaks.png)

*Follow the finite-field peak from front (25 Oe) to back: it moves with the label. The 300 Oe trace peaks near 200 Oe on the floor grid (C-08). From Fig. 4 of Srivastava et al., arXiv:2512.17282v1; cropped and downscaled.*

There is evidence in the right direction: a zero-field peak coexists with weight above the applied field, with shoulders that move with temperature (about 169, 145 and 131 Oe at 1.3, 1.5 and 1.6 K in 100 Oe, though this is two to three times faster than HC(T) should fall), and no distinct mixed-state feature appears below the applied field. No component is fitted, so the shoulder is not shown to be Bc. The third "peak" at 90 Oe and 2.1 K is a shoulder below both of the paper's own HC(2.1 K) values (102 and 128 Oe). Type-I behaviour is therefore established only in part here (it was reported before [C-001, C-004]), and "excludes any possibility" of mixed behaviour is too strong. Resolve by fitting the normal-domain field and volume fractions against H and T.

#### I-3: The phase diagram is qualitative and its boundaries are not mutually consistent (D-01)

The upper curve of Fig. 6 reaches zero field near 3.4 K and the lower near 2.7 K, while Tc is 3.74–3.80 K; (1 − N)HC(T) and HC(T) vanish at the same temperature. At 25 Oe, points at 3.2–3.4 K are marked normal although the Fig. 1(i) fit gives HC(3.2 K) = 50 Oe. No classification criterion or curve parameters are given. The three-region map stands; the boundaries do not.

#### I-4: Preserved time-reversal symmetry does not show single-valent Sn (B-04)

Valence-skipping pairing need not break time-reversal symmetry: the paper's ref. [41] reports preserved symmetry in valence-skipped AgSnSe2 [C-005]. A single Sn valence in SnAs is reported separately by earlier work [C-004, abstract only; C-001].

#### I-5: The calculations do not substantiate non-trivial topology (E-05)

No Z2 index, parity analysis or surface-state calculation appears. An earlier study reports Z2 invariants for SnAs [C-002].

## 4. Minor and cosmetic points

- Fig. 3(a), labelled 75 Oe, oscillates at about 58 Oe (period 1.31 µs against 0.98 µs in (c) and (e)) (C-01).

![Fig. 3(a–f) of the paper](figures/fig3_labels.png)

*Compare the oscillation period in (a) with (c) and (e). From Fig. 3 of Srivastava et al., arXiv:2512.17282v1; cropped and downscaled.*

- The trace labelled 300 Oe in Fig. 4 peaks near 200 Oe (C-08).
- m* and TF do not follow from the stated inputs (about 1.43 me and 4.75×10⁴ K, not 1.25 me and 53912(29) K); kF has exponent −10 for +10 (A-09).
- δΔ = 0.0007(4) µs⁻¹ gives ±0.007 Oe, not ±0.003; the inset shows δΔ near 0.0010 (B-02).
- Onset of the intermediate state is worded inconsistently with Fig. 6 (C-06).
- s-wave isotropy rests on data above about 2 K (A-08); band inversion at L is only suggested (E-02).
- The statement that such ground-state studies are missing overlooks the paper's own ref. [26] on PdTe2 (F-01).
- "Strong evidence" for phonon pairing and the topological-superconductivity outlook are stronger than the results (F-03, F-04).
- Methods notes: Eq. 5 lacks a factor 2; ref. [51] is dated 1979; no data or code statement.

## 6. References

Refs. [21], [22], [30], [35], [26] and [41] were read as arXiv versions. [35] and [26] support the µSR method and show what is missing here. [41] does not support the inference drawn from it. [21] supports type-I and s-wave but reports a much higher critical field. [22] (type-II) was later revised by its group [30]. [29] was read as an abstract only and reports the valence question resolved. [47] could not be read.

## 7. Methods

ZF-µSR, sample characterization and phonon calculations are adequate. Gaps: no TF fit results or MaxEnt settings; no reconciliation of critical fields; no crystal shapes or demagnetization factor; no q-mesh convergence or topological invariant; labels and derived numbers that do not check; no data statement.

## 8. What would settle the open questions

1. Integrated reversible M(H) and in-field C(T) on the µSR crystals, compared with the Rutgers relation (smallest set for I-1, with item 2).
2. Fitted normal-domain field and volume fraction against H and T, with field calibration (I-1, I-2, I-3).
3. A finer field scan at 0.05 K between 100 and 200 Oe.
4. Core-level or Mössbauer spectroscopy for Sn valence; Z2 or parity analysis.
5. Corrected Fig. 3(a), Fig. 4 label and Table S1; deposited µSR runs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: superconductivity below 3.74(1) K | established |
| B-03: time-reversal invariant | established |
| C-04: type-I | established in part |
| C-09: no mixed type-I/type-II behaviour | established in part |
| D-01: phase diagram with three regions | established in part |
| D-02: HC = 165(1) Oe | established in part |
| E-04: calculations agree with experiment | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal structure | 1 | Supported | none | High |
| A-02 | Single-crystal quality | 1 | Supported | none | Medium |
| A-03 | Transition temperature | 1 | Supported | none | High |
| A-04 | Heat-capacity transition | 1 | Supported | none | High |
| A-05 | Heat-capacity jump size | 1 | Supported | none | Medium |
| A-06 | Critical field from magnetization | 2 | Contradicted | Major | High |
| A-07 | Coupling constant from C(T) | 1 | Supported | none | Medium |
| A-08 | Isotropic s-wave gap | 1 | Partially Supported | Minor | Medium |
| A-09 | Fermi temperature | 1 | Contradicted | Minor | High |
| B-01 | ZF fit parameters | 1 | Supported | none | Medium |
| B-02 | Bound on the spontaneous field | 1 | Contradicted | Minor | High |
| B-03 | Time-reversal symmetry preserved | 2 | Supported | none | Medium |
| B-04 | TRS and Sn valence | 2 | Unsupported | Major | High |
| C-01 | Fig. 3 data at 75 Oe | 1 | Contradicted | Minor | High |
| C-02 | Meissner signature | 1 | Supported | none | High |
| C-03 | Three features in the intermediate state | 2 | Partially Supported | Major | Medium |
| C-04 | SnAs is type-I | 2 | Partially Supported | Major | Medium |
| C-05 | Peak at HC that persists | 2 | Contradicted | Major | Medium |
| C-06 | Boundaries at 0.05 K | 2 | Partially Supported | Minor | Medium |
| C-07 | Intensity trends with temperature | 1 | Supported | none | High |
| C-08 | Field range of Fig. 4 | 1 | Contradicted | Minor | High |
| C-09 | No mixed behaviour | 2 | Partially Supported | Major | Medium |
| D-01 | Phase diagram and G-L boundaries | 2 | Partially Supported | Major | High |
| D-02 | Critical field 165(1) Oe | 2 | Partially Supported | Major | High |
| E-01 | SOC splitting at Γ | 1 | Supported | none | High |
| E-02 | Band inversion at L | 2 | Partially Supported | Minor | Low |
| E-03 | Dynamical stability | 1 | Supported | none | High |
| E-04 | Calculations agree with experiment | 2 | Supported | none | Medium |
| E-05 | Calculations substantiate topology | 2 | Unsupported | Major | High |
| F-01 | Gap in the literature | 1 | Contradicted | Minor | High |
| F-02 | Debate resolved | 2 | Partially Supported | Major | Medium |
| F-03 | Electron-phonon mechanism | 2 | Partially Supported | Minor | Medium |
| F-04 | Topological superconductivity potential | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bezotosnyi et al. 2019, ref. [21] | full_text (arXiv) | confirmed |
| C-002 | Sharma et al. 2021, ref. [22] | full_text (arXiv) | confirmed |
| C-003 | Sharma and Awana 2022, ref. [30] | full_text (arXiv) | confirmed |
| C-004 | Wang et al. 2014, ref. [29] | abstract | corrected |
| C-005 | Kataria et al. 2023, ref. [41] | full_text (arXiv) | confirmed |
| C-006 | Karl et al. 2019, ref. [35] | full_text (arXiv) | confirmed |
| C-007 | Leng et al. 2019, ref. [26] | full_text (arXiv) | confirmed |
| C-008 | Tütüncü and Srivastava 2015, ref. [47] | metadata | unverified |

## Appendix C: Limits of this review

- Published versions of the cited papers were not opened; arXiv versions were used. Ref. [29] was read as an abstract only; ref. [47] not at all.
- The mixed-state examples in refs. [37], [39], [40] were not opened; nothing rests on them.
- Peak positions, shoulders and the Fig. 3(a) period were read from the rendered figures; no raw µSR data or fit parameters are available. Reading uncertainties are a few Oe for sharp peaks and 5–10 Oe for shoulders.
- The Rutgers and BCS estimates are this review's calculations, using textbook relations without an outside source.
- Phases 0–6 were done by one agent and Phase 7 in a fresh context; no human has checked the review.
