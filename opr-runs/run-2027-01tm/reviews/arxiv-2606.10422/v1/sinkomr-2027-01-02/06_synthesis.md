# Review of "Supermoiré Chern mosaic in helical trilayer WSe2"

| | |
|---|---|
| Paper | arXiv:2606.10422v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport in one helical trilayer WSe2 device with θ ≈ 3.9°. The measurements show a hysteretic, resistive state at ν = −1 and D = 0 with an anomalous Hall resistance of about 3.5–4 kΩ that persists in field, and a field-induced resistive feature that follows a Středa line with C = +1 from ν = −2/3. Both hold up. The interpretation that gives the paper its title, a supermoiré Chern mosaic, is a model consistent with the data but not tested by them: no domain, area ratio or wall mode is measured, and no calculation connects them to the Hall value. The "Chern insulator" label for the field-induced state lacks quantization or vanishing Rxx. The main reason for caution is that the evidence is global transport, which ordinary uniform or disordered states could also produce.

**In plain language.** The researchers stacked three atom-thin layers with small twists and measured how electricity flows through them. They found unusual magnetic and field-induced electrical states. Their explanation is a patchwork of regions with opposite "twist" of electron motion. That patchwork is predicted by theory, but these measurements cannot see it.

## 2. What the paper establishes

- A hysteretic, field-robust resistive state at ν = −1, D = 0 with a non-quantized anomalous Hall signal (C-02, D-01), and a contrasting finite-D insulator that field destroys (D-04).
- A field-induced feature with C = +1 extrapolating to ν = −2/3, checked independently here (E-01), with a metal–insulator crossover near 4 T (E-02), distinct from the ν = −1 feature (E-05).
- A layer-occupation map with six regions and a trilayer-hybridized sector (B-02, B-07), K-valley carriers (B-04), and closely matched twist angles (A-02, B-06).
- Calculated domain bands with opposite Chern numbers and a trivial αα band (A-01, A-04, A-07), as theory results.
- Methods done well: dual-gated device with contact gates, field-tilt test, two-direction field sweeps, separate twist estimates for the two interfaces.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives at least in a narrower form.

### 3.2 Major

#### I-1: The Chern mosaic is not demonstrated (D-05, D-06, A-06, F-02)

No measurement resolves space. Unequal αβ/βα areas are asserted from relaxation calculations that are not shown (Fig. 1d is a schematic; force field "in a separate work"); later work sharing authors [C-003] supports the direction of the asymmetry but gives no area ratio I found. The statement that the area imbalance yields "a few kΩ" has no calculation, and area-weighted averaging is not in general how Hall response combines in a two-dimensional network; for ideal equilibrated chiral walls connectivity and junction scattering would matter (reviewer's estimate). Network theory finds values that depend on geometry and scattering [C-002]. A uniform valley-polarized state with overlapping bands, or a disordered partly filled Chern band, would also give a non-quantized anomalous Hall effect. "Consistent with" is supported; "we observe a mosaic" and "spatially organized" are not. Resolution: local magnetometry or compressibility imaging, nonlocal transport, and a network model predicting both Rxx and Rxy.

#### I-2: "Chern insulating state" at ν = −2/3 (E-04)

The Středa slope is sound. Rxy is not quantized and rises with field; Rxx diverges; no symmetry breaking is measured. The quantized Hall insulator invoked has quantized Rxy [C-009, C-011]. Resolution: a plateau, an incompressible gap, or lower-bias data.

#### I-3: "Absent in the twisted bilayers" (F-01)

Twisted bilayer WSe2 shows ferromagnetism and Chern states at smaller angles [C-004, C-006]; at 3.65° Stoner ferromagnetism is reported absent [C-005]. The statement holds only for comparable twist angles, and no bilayer control was measured.

## 4. Minor and cosmetic points

- C-01, C-05: ferromagnetism is shown at four points of the triangle and weakly at (−1.7, 0.3 V/nm), but not at (−1.9, 0.4 V/nm), where the sweeps coincide (Fig. 2g,h). The extended ferromagnetic metal needs remanence maps.
- D-08: the ν = −2 helical mosaic rests on a resistance peak alone; no edge or wall transport is probed. It should read as a possibility.
- A-03: "factor of two" narrower than the bilayer: no bilayer calculation shown.
- A-05: −2 and −1 below 1.7° give less contrast (same sign, difference 1), not more (ED Fig. 1a,b).
- B-01: no data for ohmic contacts. B-03: no I1 mass measurement. B-05: antiferromagnetism inferred from field suppression; the preprint of ref. 9 does not state it.
- C-03: NMR is 38–52% in the traces shown; "nearly 70%" is a maximum. C-04: supermoiré origin of the multidomain NMR untested.
- C-06, C-07: no Δ–D conversion; calculated vHS cross at ν ≈ −1.2, not −1.
- D-02: gap values come from narrow windows that move with field. D-03: no remanence at 7 K despite Tc ≈ 9 K.
- E-03: peak values are not on the Středa line and show no plateau. E-06: vHS lines drawn from data. E-07: CDW untested. E-08: finite Rxy is generic to Hall insulators.
- E-10: ED Fig. 9 gives positive Rxy at ν = −1 while Figs. 2–3 give negative; no sign convention is stated.
- No data or code statement; Methods cite Fig. 1c for the relaxed structure (it is Fig. 1d); typos ("to stable a global C = +1", "widths is").

## 6. References

Refs. 29, 30, 45, 47, 48, 15, 38, 37, 21 support their use (38, 29, 30, 45, 15 read as preprints). Ref. 35 supports in part: generic mosaics, not this Hall value. Later work on helical trilayer graphene [C-013] relays earlier unquantized-AHE observations as consistent with a network; its own new result is quantized. Ref. 36 supports finite, not quantized, Hall resistivity. Ref. 9 could not be confirmed for antiferromagnetism from its preprint. The Commun. Mater. record of ref. 29 was not located; its preprint was.

## 7. Methods

Transport protocol is conventional and sweeps are shown in both directions. Gaps: single device; geometry, contacts, Hall sign convention and current dependence unstated; activation and Arrott analyses have limited range; relaxation calculation not shown; no transport model; no data statement.

## 8. What would settle the open questions

1. Spatial imaging of magnetization or compressibility at ν = −1 (smallest set, with item 2, for the mosaic).
2. A network model from the relaxed geometry predicting Rxx and Rxy, plus nonlocal transport.
3. A second device and other contact pairs.
4. Remanence maps along the fishtail; current-dependence and I–V data.
5. Rxy plateau or compressibility along the C = +1 line.
6. The relaxed structure with energies and area fraction; a stated Hall sign convention; data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: inequivalent topological domains (theory) | established |
| A-06: unequal domain areas | established in part |
| C-02: ferromagnetic insulator with non-quantized AHE | established |
| D-01: robust against field | established |
| D-05: supermoiré Chern mosaic observed | established in part |
| E-01: C = +1 trajectory from ν = −2/3 | established |
| E-04: symmetry-broken Chern insulator | established in part |
| F-01: states absent in bilayers | established in part |
| F-02: platform for spatially organized magnetism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Inequivalent topological domains | 2 | Supported | none | Medium |
| A-02 | Moiré and supermoiré periods | 1 | Supported | none | High |
| A-03 | Bandwidth halved vs bilayer | 1 | Unsupported | Minor | Medium |
| A-04 | Domain bandwidths and Chern numbers | 1 | Supported | none | High |
| A-05 | Stronger contrast below 1.7° | 1 | Contradicted | Minor | High |
| A-06 | Unequal domain areas | 2 | Partially Supported | Major | Medium |
| A-07 | αα band trivial | 1 | Supported | none | High |
| B-01 | Ohmic contacts | 1 | Cannot Evaluate | Minor | High |
| B-02 | Six layer-occupation regions | 2 | Supported | none | Medium |
| B-03 | Effective masses | 1 | Partially Supported | Minor | High |
| B-04 | K-valley origin | 1 | Supported | none | High |
| B-05 | Antiferromagnetic bilayer-region insulators | 2 | Partially Supported | Minor | High |
| B-06 | Twist-angle match | 1 | Supported | none | Medium |
| B-07 | Trilayer-hybridized region | 2 | Supported | none | Medium |
| C-01 | Ferromagnetism across the triangle and fishtail | 2 | Partially Supported | Minor | Medium |
| C-02 | Ferromagnetic insulator with non-quantized AHE | 2 | Supported | none | High |
| C-03 | Negative MR of nearly 70% | 1 | Partially Supported | Minor | Medium |
| C-04 | Multidomain origin of NMR | 2 | Unsupported | Minor | Medium |
| C-05 | Itinerant ferromagnetic metal | 2 | Partially Supported | Minor | Medium |
| C-06 | Calculated DOS captures phase diagram | 2 | Partially Supported | Minor | Medium |
| C-07 | vHS cross at ν near −1 | 1 | Contradicted | Minor | High |
| C-08 | NMR region has weak AHE | 1 | Supported | none | High |
| D-01 | Insulator robust against field | 2 | Supported | none | High |
| D-02 | Gap rises 1 to 4 meV | 2 | Partially Supported | Minor | High |
| D-03 | Curie temperature about 9 K | 2 | Partially Supported | Minor | Medium |
| D-04 | Finite-D insulator suppressed | 1 | Supported | none | High |
| D-05 | Observation of a supermoiré Chern mosaic | 3 | Partially Supported | Major | Medium |
| D-06 | Area imbalance gives the Hall value | 3 | Unsupported | Major | Medium |
| D-07 | No TRS breaking at ν = −2 | 1 | Supported | none | Medium |
| D-08 | Helical topological mosaic at ν = −2 | 3 | Unsupported | Minor | Medium |
| E-01 | Středa C = +1 from ν = −2/3 | 2 | Supported | none | High |
| E-02 | Field-driven metal-insulator transition | 1 | Supported | none | High |
| E-03 | Resistances at lowest temperature | 1 | Partially Supported | Minor | High |
| E-04 | Symmetry-broken Chern insulator | 3 | Partially Supported | Major | Medium |
| E-05 | Distinct from ν = −1 state | 2 | Supported | none | Medium |
| E-06 | vHS moves to ν = −2/3 | 2 | Partially Supported | Minor | Medium |
| E-07 | Charge-density-wave origin | 3 | Unsupported | Minor | High |
| E-08 | Quantum-Hall-insulator analogy | 2 | Partially Supported | Minor | Medium |
| E-09 | Differs from earlier SBCIs | 1 | Supported | none | Medium |
| E-10 | Negative AHE at ν = −1 | 1 | Partially Supported | Minor | High |
| F-01 | States absent in bilayers | 2 | Partially Supported | Major | High |
| F-02 | Platform for spatially organized magnetism | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nakatsuji, Kawakami, Tateishi, Kato & Koshino, Moiré band engineering in twisted trilayer WSe2, arXiv:2504.20449 (2025) | full_text | confirmed |
| C-002 | Bhattacharjee, May-Mann, Kwan, Devakul & Sharpe, Mesoscopic transport in a Chern mosaic, arXiv:2604.08654 (2026) | full_text | confirmed |
| C-003 | Meng, Xu & Wu, Supermoiré reconstruction and topological mosaics in twisted trilayer WSe2 and MoTe2, arXiv:2608.30813 (2026) | full_text | confirmed |
| C-004 | Knüppel et al., Correlated states controlled by a tunable van Hove singularity in moiré WSe2 bilayers, Nat. Commun. 16, 1959 (2025) | full_text | confirmed |
| C-005 | Han et al., Quantum oscillations between excitonic and quantum spin Hall insulators in moiré WSe2, arXiv:2509.19287 (2025) | full_text | confirmed |
| C-006 | Foutty et al., Mapping twist-tuned multiband topology in bilayer WSe2, Science 384, 343 (2024) | full_text | confirmed |
| C-007 | Wang et al., Correlated electronic phases in twisted bilayer transition metal dichalcogenides, Nat. Mater. 19, 861 (2020) | full_text | confirmed |
| C-008 | Ghiotto et al., Stoner instabilities and Ising excitonic states in twisted transition metal dichalcogenides, arXiv:2405.17316 (2024) | full_text | confirmed |
| C-009 | Hilke et al., Experimental evidence for a two-dimensional quantized Hall insulator, Nature 395, 675 (1998) | full_text | confirmed |
| C-010 | Zhang, Kivelson & Lee, Zero-temperature Hall coefficient of an insulator, Phys. Rev. Lett. 69, 1252 (1992) | abstract | confirmed |
| C-011 | Shimshoni & Auerbach, Quantized Hall insulator: Transverse and longitudinal transport, Phys. Rev. B 55, 9817 (1997) | abstract | confirmed |
| C-012 | Choi et al., Higher Chern bands in helical homotrilayer transition metal dichalcogenides, arXiv:2507.17819 (2025) | full_text | confirmed |
| C-013 | Xia et al., Quantized transport through a supermoiré Chern mosaic, arXiv:2608.26252 (2026) | full_text | corrected |
| C-014 | Xia et al., Topological bands and correlated states in helical trilayer graphene, Nat. Phys. 21, 239 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

Values read from figures carry the stated reading errors. The relaxation method cited as separate work was not available. Refs. 36 and 37 were read as abstracts only; refs. 9, 15, 21, 38, 45 as preprints; long sources were read in the relevant passages. Refs. 16–19 and 50–54 were not opened. No raw data are available. arXiv:2608.30813 and 2608.26252 postdate the paper.
