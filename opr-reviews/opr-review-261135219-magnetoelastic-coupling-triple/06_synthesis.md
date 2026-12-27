# Review of "Magnetoelastic coupling in Triple-layer Ferromagnetic Sr4Ru3O10"

| | |
|---|---|
| Paper | arXiv:2611.35219, version v1 (25 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines X-ray and neutron diffraction on powders and single crystals with magnetization and resistivity to describe the crystal and magnetic structure of Sr4Ru3O10 through its two magnetic anomalies (TC ≈ 105 K, T* ≈ 58 K). Its structural foundations hold: the space group Bbem is established by a direct search for Pbam-only reflections, and the inner and outer RuO6 octahedra clearly differ in rotation and shape. The low-temperature ferromagnetic order along c is confirmed, and the published antiferromagnetic model for the intermediate phase is excluded on three independent grounds. Two parts of the headline do not hold as written. The "additional deformation" of the inner octahedron in the intermediate phase rests on powder-neutron refinements that the paper's own single-crystal X-ray data at 90 K do not reproduce, and it is largest at 35 K, below T*. The choice of an inner-only 16(5)° canting over a uniform small canting rests on ΔRwp = 0.7% with no significance test and on a (0,0,2) intensity gain that persists below T*. The most important single reason the magnetoelastic picture is only partly established is this disagreement between the paper's two structural probes on the key distortion (C-10).

**In plain language.** The authors measured how atoms and magnetic moments are arranged in a layered ruthenium oxide magnet at different temperatures. They convincingly show the crystal's symmetry, that the oxygen cages around the ruthenium atoms in the middle layer differ in shape from those in the outer layers, and that the magnetism points perpendicular to the layers at low temperature. Their more novel claims, that the middle-layer cages distort further in a narrow temperature window and that only the middle-layer magnets tilt slightly there, are plausible but not firmly shown: one of their own measurement methods does not see the distortion, and the tilt model fits only slightly better than an alternative.

## 2. What the paper establishes

- **Sample quality** (A-01, A-02, A-03): floating-zone crystals free of SrRuO3 and of other Ruddlesden-Popper phases above ~2%, RRR 25; growth parameters are reported in full.
- **Space group Bbem** (B-01, B-02, B-03): the high-dynamic-range single-crystal X-ray maps of Fig. 5 show none of the (even,even,odd) or (odd,odd,even) reflections that Pbam would produce; superstructure indexing and twin fractions exclude tetragonal symmetry. This is a clean, direct test and the strongest structural result of the paper.
- **Site-resolved octahedral geometry** (C-07, C-08): the inner octahedron rotates by ~10.5–11° almost independently of temperature, the outer one from ~5° to ~7° on cooling; outer octahedra are elongated (~1.03) and inner ones slightly flattened (~0.99), consistently in SCX and PND and in line with the rotation angles of [47] (C-003).
- **Lattice anomalies** (C-01, C-02, C-04): c expands on cooling from room temperature, and the volume rises again below T* (invar-like), significant at the quoted uncertainties.
- **Magnetization** (D-01, D-02, D-04, D-06): the split metamagnetic transition at 2 K is intrinsic, shown cleanly by its persistence for fields along [110], where twinning cannot split it; c is the easy axis at all temperatures; no field-induced transition out of a partially antiferromagnetic state is seen.
- **Magnetic structure** (E-01, E-02, E-03, E-05, E-10): ferromagnetic order along c at low temperature with a larger inner moment; no strong (0,0,2) intensity change between 110 and 60 K on the paper's crystals; the antiferromagnetic outer-layer model of [62] is excluded by single-crystal refinement (Rwp 78% vs 9%), by powder data and by the size of the magnetization; total moment ~1 µB/Ru at 60 K matches magnetization.
- **Methods done well:** representation analysis of all k = 0 magnetic models (Table II); competing models refined against the same data; the magnetic refinement repeated with and without the structural correction; several crystals and four instruments for the key intensities; data and codes deposited (Zenodo [109]).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Inner-octahedron distortion in the intermediate phase not reproduced by the paper's own SCX data (C-10, C-11; affects F-01).** The "additional deformation" is a splitting of the in-plane Ru1–O1 bonds. Recomputed from Table I, PND gives 0.048(11) Å at 60 K and 0.019(11) Å at 1.5 K, but SCX at 90 K, inside the intermediate phase and with about three times smaller coordinate uncertainties, gives −0.002(4) Å (x + y of O1 = 0.4998). The two probes differ by ~4σ and the paper does not discuss it. Fig. 7(b) also puts the largest splitting at 35 K, below T*, where the paper's model has no in-plane moment, so the distortion is not confined to the intermediate phase. The enhancement at 60 K over 1.5 K is ~1.8σ. Resolution: single-crystal refinements on one crystal above TC, between T* and TC, and near 30 K.

**Inner-only canting not distinguished from uniform canting (E-09, F-08; affects F-02).** At 60 K the single-crystal refinements give Rwp 9.0% (no canting), 7.8% (uniform tilt 9(3)°) and 7.1% (inner-only tilt 16(5)°). The number of reflections and parameters is not stated and no significance test is applied, so the preference for inner-only canting is not demonstrated; the uniform small tilt is essentially the model of Zhu et al. (C-001), who gave no angle, whereas the paper tests 45° "similar to [61]" (E-06). The in-plane component is seen mainly through the (0,0,2) gain, but Fig. 11(b) shows that gain continuing below T* to 2 K, where the proposed Γ3 structure contributes nothing at (0,0,2), and the expected (0,0,4) signal of an in-plane FM component is not shown, although Capogna et al. (C-002) used its absence against in-plane FM order. Resolution: the full intensity list with a Hamilton-type test, and (0,0,l) intensities from 2 to 110 K on the same crystal.

**Magnetoelastic mechanism only partly supported (F-01).** The static site difference in octahedral shape is established and points the right way for the orbital argument, but the temperature-dependent links (inner flattening decreasing below T*, C-09, a ~1.9σ change on two points; the intermediate-phase distortion, C-10; inner-only canting, E-09) are not established, orbital occupations are not measured, and the inner octahedron is flattened at all temperatures although its moment lies along c below T*.

## 4. Minor and cosmetic points

- Room-temperature PXRD lattice parameters in the text (V ≈ 864.5 Å^3; b − a = +0.006 Å) disagree with Fig. 6 and Table I (V ≈ 868 Å^3 near room temperature; a ≳ b) by far more than their uncertainties (B-05).
- ΔV/V(295 K) ~ 12·10^-4 cannot be reproduced; Table I (SCX, 250→90 K) gives 32·10^-4 and Fig. 6(e) ~37·10^-4, which reverses the comparison with Sr2RuO4 and Sr3Ru2O7 (C-06).
- The derivative curves in Fig. 6 are smooth with no stated procedure; the T* "anomaly" is a zero crossing, not a kink (C-03).
- "Stronger localization" below T* (C-05), "loss of coherence" for ρc (A-05), band-structure singularities as the origin of the split metamagnetism (D-03), extinction as the origin of others' 17% intensity increase (E-04), stronger exchange in the outer planes (F-03), and the inner-octahedron origin of the c-axis anomaly (F-07) are asserted or argued by analogy without a test.
- The low-field M(T) "jump" at TC does not by itself show a discontinuous transition (demagnetisation; no hysteresis shown) (A-06, F-06).
- The intermediate-to-low-T transition "cannot be realized by a continuous phase transition" contradicts the group–subgroup relation the paper itself gives and the established result that spin reorientation can proceed by two second-order transitions (F-04, C-008); calling the same change a "crossover" conflicts with the change of magnetic space group (F-05).
- SCN moments at 60 K (1.30(10) µB on Ru1) are ~2.7σ above PND at 60 K, not in "good agreement" (E-07).
- A quadratic (Fermi-liquid) ρab(T) is asserted without a fit (A-04); kink fields are given without hysteresis tests (D-05).
- Table I: SCN rotation angles quoted to 0.01–0.02° although the SCN coordinates imply ~1–2°; SCX α exceeds PND α by ~1°; U11 = U22 imposed without statement; c(250 K) uncertainty (3·10^-5 Å) inconsistent with 90 K; Sr z given in different origin choices for SCX and PND; near-zero PND Sr2 Uiso.
- Footnote [82] gives 80 K as the lowest SCX temperature while data are at 90 K; the low-temperature PXRD set-up is not described; "poor mosaic spread, which suppresses extinction" presumably means a large mosaic spread.
- Reference list: [33] title "Sr3RuO7" (Sr3Ru2O7); [42], [46] article numbers lack the leading zero; [75] lacks pages.
- Relevant uncited work: Bao et al., arXiv:cond-mat/0607428 (neutron study reporting a single FM phase, C-009); Horner and Varma (C-008) on continuous spin-reorientation transitions.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [61] Zhu et al. (full text, C-001): supports in part. It proposes FM moments canted from c in the intermediate phase, as the paper says, but gives no 45° angle; it reports the (0 0 L) magnetic intensity peaking at T* and falling below.
- [62] Capogna et al. (arXiv full text, C-002): supports. It proposes the AFM outer-layer model the paper excludes, and argues from the absence of 004 intensity against in-plane FM order, an argument the paper does not address.
- [47] Crawford et al. (abstract, C-003): supports in part; Pbam and rotation angles 11.0°/5.6° confirmed; lattice parameters not in the abstract.
- [34] Shaked et al. (abstract, C-007): supports in part; c and rotation angle increase on cooling in Sr3Ru2O7.
- [52] Ye et al. (C-004), [55] Schottenhamel et al. (C-005), [100] Chmaissem et al. (C-006): abstracts read; they do not contain the specific points cited (B-centred cell; c-axis anomalies; ΔV/V), and the full texts were not reachable.
- All 31 reference records checked with `verify_citations.py` matched; no notices.

## 7. Methods

- Growth and characterization (Topic 1): sound for phase purity; composition and specimen provenance not reported.
- Structure refinements (Topic 2): Bbem test sound; SCX and PND disagree on α and on the O1 coordinates that carry C-10; undisclosed constraints and implausibly small SCN angle uncertainties.
- Lattice parameters and thermal expansion (Topic 3): sign of the anomalies robust; room-temperature values, derivative procedure and ΔV/V not reproducible.
- Magnetic structure (Topic 4): symmetry-based model space and decisive exclusion of [62]; data count, parameter count and significance test missing for the preferred model; (0,0,2) behaviour below T* unexplained.
- Magnetization and transport (Topic 5): easy-axis and intrinsic-splitting results robust; demagnetisation and hysteresis not addressed.
- Symmetry arguments (Topic 6): PM → intermediate argument sound; intermediate → low-T argument wrong in its conclusion.
- Availability (Topic 7): data and codes deposited; not reachable from this review.

## 8. What would settle the open questions

1. **Single-crystal structure refinements on one crystal at ~110 K, ~70–85 K and ~30 K**, reporting O1 coordinates and Ru1–O1 bonds with uncertainties, and a discussion of the SCX/PND difference (settles C-10, C-11, C-09; Major).
2. **The 60 K and 110 K magnetic intensity lists with parameter counts and a Hamilton-type test** between Γ3, uniform tilt and inner-only tilt (settles E-09, F-08, F-02; Major).
3. **(0,0,2), (0,0,4), (0,0,6) intensities from 2 to 110 K on one crystal**, ideally at two wavelengths, to separate magnetic, structural and extinction contributions (E-09, E-04).
4. The ΔV/V calculation, the derivative procedure and a calibrated room-temperature PXRD refinement (C-06, C-03, B-05).
5. M(H) isotherms through TC and hysteresis tests at 60–85 K (A-06, F-06, D-05).
6. A corrected statement on the order of the T* change, and a measurement of it (F-04, F-05).

No Critical finding was made; items 1 and 2 are the smallest set that would resolve the Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: low-temperature FM order along c | established |
| E-09: intermediate phase differs only by a small FM canting of the inner moments | established in part |
| E-05: AFM outer-layer model of [62] excluded | established |
| B-02: space group Bbem | established |
| C-07: rotation angles differ between sites and vary with T | established |
| C-08: outer octahedra elongated, inner slightly flattened | established |
| C-10: inner octahedron's additional deformation enhanced in the intermediate phase | established in part |
| D-06: no field-induced transition from a partially AFM state | established |
| F-01: consistent magnetoelastic picture via orbital occupation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase-pure floating-zone crystals | 1 | Supported | none | Medium |
| A-02 | RP impurities below ~2% | 1 | Supported | none | Medium |
| A-03 | RRR 25 | 1 | Supported | none | High |
| A-04 | ρab quadratic, kinks at transitions | 1 | Partially Supported | Minor | Medium |
| A-05 | ρc anomaly from loss of coherence | 2 | Unsupported | Minor | Medium |
| A-06 | M jump at TC, not continuous | 2 | Unsupported | Minor | Medium |
| B-01 | Tetragonal excluded | 1 | Supported | none | High |
| B-02 | Space group Bbem | 2 | Supported | none | High |
| B-03 | No doubling of c | 1 | Supported | none | High |
| B-04 | No enhanced ADPs | 1 | Supported | none | Medium |
| B-05 | RT PXRD lattice parameters | 1 | Contradicted | Minor | Medium |
| C-01 | Negative c thermal expansion | 1 | Supported | none | High |
| C-02 | c expansion from rotation | 2 | Supported | none | Medium |
| C-03 | Derivative anomalies at TC, T* | 2 | Partially Supported | Minor | Medium |
| C-04 | Negative volume expansion below T* | 2 | Supported | none | Medium |
| C-05 | Stronger localization below T* | 2 | Unsupported | Minor | Medium |
| C-06 | ΔV/V ~12·10^-4 | 1 | Contradicted | Minor | High |
| C-07 | Rotation angles α, β vs T | 2 | Supported | none | High |
| C-08 | Outer elongated, inner flattened | 2 | Supported | none | High |
| C-09 | Inner flattening decreases below T* | 2 | Unsupported | Minor | Medium |
| C-10 | Inner deformation enhanced in intermediate phase | 2 | Partially Supported | Major | Medium |
| C-11 | Splitting culminates near T*, suppressed at low T | 2 | Partially Supported | Minor | Medium |
| D-01 | Split metamagnetic transition at 2 K | 1 | Supported | none | High |
| D-02 | Splitting intrinsic, not twinning | 2 | Supported | none | High |
| D-03 | Splitting from band singularities | 2 | Unsupported | Minor | Medium |
| D-04 | c easy axis in intermediate phase | 1 | Supported | none | High |
| D-05 | Kinks are crossover, not first order | 2 | Partially Supported | Minor | Medium |
| D-06 | No field-induced transition from AFM state | 2 | Supported | none | Medium |
| E-01 | Low-T FM along c | 1 | Supported | none | High |
| E-02 | Inner moment larger | 2 | Supported | none | Medium |
| E-03 | No strong effect 110→60 K | 2 | Supported | none | Medium |
| E-04 | Earlier 17% increase from extinction | 2 | Unsupported | Minor | Medium |
| E-05 | AFM outer model excluded | 2 | Supported | none | High |
| E-06 | 45° tilt "similar to [61]" excluded | 2 | Partially Supported | Minor | High |
| E-07 | SCN and PND moments agree | 1 | Partially Supported | Minor | Medium |
| E-08 | Inner-only tilt best fit, 16(5)° | 2 | Supported | none | Medium |
| E-09 | Intermediate phase = inner-only small canting | 2 | Partially Supported | Major | Medium |
| E-10 | Total moment ~1 µB/Ru matches M | 1 | Supported | none | High |
| E-11 | No detectable monoclinic distortion | 1 | Supported | none | Medium |
| F-01 | Consistent magnetoelastic picture | 2 | Partially Supported | Major | Medium |
| F-02 | Flat inner site "perfectly agrees" with tilt | 2 | Partially Supported | Minor | Medium |
| F-03 | Outer planes stronger FM interaction | 2 | Unsupported | Minor | Medium |
| F-04 | Intermediate→low-T cannot be continuous | 2 | Contradicted | Minor | Medium |
| F-05 | T* is a crossover | 2 | Contradicted | Minor | Medium |
| F-06 | PM→intermediate cannot be continuous | 2 | Partially Supported | Minor | Medium |
| F-07 | c anomaly from inner-octahedron elongation | 2 | Unsupported | Minor | Medium |
| F-08 | Controversy clarified | 2 | Partially Supported | Major | Medium |

Totals: 23 Supported, 12 Partially Supported, 8 Unsupported, 4 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhu et al., Sci. Rep. 8, 3914 (2018) [61] | full_text | confirmed |
| C-002 | Capogna et al., JMMM 493, 165698 (2020) [62], arXiv:1811.11065v3 | full_text | confirmed |
| C-003 | Crawford et al., PRB 65, 214412 (2002) [47] | abstract | confirmed |
| C-004 | Ye et al., PRB 108, L241109 (2023) [52] | abstract | confirmed |
| C-005 | Schottenhamel et al., PRB 94, 155154 (2016) [55] | abstract | confirmed |
| C-006 | Chmaissem et al., PRB 57, 5067 (1998) [100] | abstract | confirmed |
| C-007 | Shaked et al., PRB 62, 8725 (2000) [34] | abstract | confirmed |
| C-008 | Horner and Varma, PRL 20, 845 (1968) | abstract | confirmed |
| C-009 | Bao et al., arXiv:cond-mat/0607428 (2006) | abstract | confirmed |
| C-010 | Hamilton, Acta Cryst. 18, 502 (1965) | metadata | unverified |

## Appendix C: Limits of this review

- The Zenodo data and code deposit [109] could not be reached (host not reachable from this run), so the magnetic intensity lists and refinement files were not inspected; the significance of the 60 K model comparison could therefore not be recomputed.
- APS full texts were blocked by a browser challenge; [47], [52], [55], [100], [34] and Horner and Varma were read as abstracts only. The specific numbers cited from [100] and [34] (ΔV/V, 7.2→8.0°) and the B-centred cell of [52] were not checked.
- The published JMMM version of [62] was not opened; the arXiv v3 was.
- Values read from figures (Fig. 6 volumes, Fig. 7 bond lengths at 35 and 85 K, Fig. 12 moments at 60 K) carry reading uncertainties of a few per cent of the axis span; the key numbers were cross-checked against Table I where possible.
- The Hamilton test reference (C-010) was found only as a bibliographic record and is cited as a pointer, not as support.
- No sub-agent tool was available; all phases, including verification, were run in a single context (see `07_verification.md`).
