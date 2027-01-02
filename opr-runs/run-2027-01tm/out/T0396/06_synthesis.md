# Review of "In-Plane Field induced Quantized Longitudinal Conductivity in Magnetic Topological Insulators"

| | |
|---|---|
| Paper | arXiv:2511.04879, version v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a V-doped / undoped / Cr-doped telluride trilayer, rotated from the quantum anomalous Hall (QAH) state by an in-plane field, reaches σxy ≈ 0 and σxx = e2/h, calls this a quantized state at a quantum critical point, and attributes it to electron–hole puddles. The measurements of σxy going to zero and σxx reaching about e2/h, in a Hall bar and a Corbino disk, are shown. Quantization is not: σxx is still rising with field, saturates 3–4% below e2/h on cooling at 8 T, and has no demonstrated gate plateau. The puddle explanation takes the observed value as its input, is used outside the stated range of the theory it cites, and its gate-width comparison cannot test it. The single most important reason the conclusions exceed the data is that one value near e2/h in one heterostructure is treated as a universal, explained quantization.

**In plain language.** The authors' film conducts about one "quantum unit" when a strong magnetic field lies flat in its plane. The number is close to one, but it drifts with field and temperature rather than locking on. The proposed reason, a patchwork of charge puddles, has not been tested. Similar values were already seen in films of about this thickness by another route.

## 2. What the paper establishes

- A quantized zero-field QAH state after field training (A-02, D-01).
- An in-plane or rotated field drives σxy from ±e2/h to zero while σxx peaks near e2/h, and the flow follows one semicircle at high field (C-01, C-02, C-04).
- A Corbino disk shows nearly the same σxx as the Hall bar, so the conduction crosses the bulk (A-03, B-04, B-05). This is a well-chosen check.
- The in-plane field closes, or nearly closes, the exchange gap, as expected (D-05), and the film is p-type (E-01).

At base temperature and fields of about 8 T and above, σxx is within about 4% of e2/h (0.965–1.00) in both devices (the narrower form of B-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The puddle mechanism and the universality drawn from it are not shown (F-01, G-04, F-04, F-07)

No measurement probes puddles or varies disorder. Eq. 4 is solved for n*/nimp = 1/300 from the observed σxx, so the model cannot predict that value; with C anywhere in 30–300 the ratio spans 1/60 to 1/600. The theory cited for Eq. 4 says its minimum conductivity is not universal and is valid for n*/nimp ≫ 0.01 [C-004], against 0.0033 here (a condition stated for graphene). The Bi2Se3 work cited for C measured 2–5 e2/h per surface [C-005], not e2/2h. The statement that higher impurity density favours the state has no data or derivation behind it (F-07). Only one heterostructure was measured, while 10 and 13 nm Cr-doped films gave about 0.4–0.5 e2/h at in-plane orientation (60 mK, 2 T, read from offset curves) [C-001], and the value at σxy = 0 changes by orders of magnitude between 5.3 and 9.6 nm [C-003]. Thicker V-doped films do stay near h/e2 at the coercive field [C-002, C-003]; that is not the in-plane, gap-closed state the paper calls a marker.

Alternatives not excluded: two surfaces each at a Hall transition, adding to about e2/h [C-002, C-018]; a gapless disordered Dirac surface whose conductivity depends on size and temperature rather than being fixed [C-016, C-017].

**Resolution:** σxx at σxy = 0 across films of different thickness, doping and measured disorder, and a model that predicts σxx(Vg) from independent inputs.

### 3.2 Major

#### I-2: A value near e2/h is presented as a quantized state (B-01, B-02, D-02, E-02, E-03, G-03, G-01)

- Field: σxx = 0.93 (3.5 T), 0.97 (6 T), 0.98 (8 T), 0.99 (10 T), 1.00 (14 T) e2/h (±0.006, read from Fig. 1a, b). Still rising.
- Temperature: at 8 T, 90°, σxx is 0.965 below about 150 mK, 1.00 near 300 mK and 1.16 at 950 mK (Fig. 3a).
- Gate: at 14 T a smooth minimum from 1.065 (−15 V) through about 1.00 to 1.09 (20 V) (Fig. 4a). The 14 T derivative has a short near-zero shoulder of about 3 V (Fig. 4b), but no criterion is given, the 10 T trace lacks it, and the width of σxx near e2/h ranges from 11 to 27 V with the tolerance.

So the tuning framework (G-01) and reproducibility across two geometries (G-03) stand, but "quantized" and "robust plateau" do not.

**Resolution:** a flat region in field or gate that converges on e2/h as T falls, with an uncertainty budget including L/W and series resistance.

#### I-3: Quantum criticality and its link to gap closing are asserted, not measured (C-06, C-07, G-02, D-04)

σxy changes sign near 90°, so a transition between the two QAH states occurs. No temperature-independent crossing, scaling collapse or exponent is given, although temperature sweeps at many angles exist. The fitted activation energy falls from about 80 µeV to about 7 µeV, not to zero; 7 µeV is 81 mK, below most of the fit temperatures, so it is poorly constrained. In Fig. 3b the vertical scale above the axis break is about 13 times that below, which makes the two fit lines look similarly steep.

**Resolution:** scaling analysis of σxy(θ, T), and fits with stated ranges and uncertainties.

#### I-4: The energy estimates and gate comparisons do not support the picture (F-06, E-04)

- The model predicts 15.2 V against a quoted 3 V. The paper says a ±5% tolerance brings them closer; it does in ratio, but the width then is about 27 V, overshooting by 1.8 times, so the comparison follows the tolerance chosen (F-06).
- The 10–14 T conductivity minimum is at 4–5 V, 7–8 V from the marked neutrality point near 12 V, where the 0.5–1 T minima sit; the shaded window also starts below the marked gap edge (E-04).

**Resolution:** Hall measurements against gate at high field, and consistent sourced energy scales.

## 4. Minor and cosmetic points

- Host written as (Bi, Se)2Te3 and abbreviated BST; presumably (Bi,Sb)2Te3, and doping levels are missing (A-01).
- Rxx still drifts above 8 T although called saturated (B-03).
- The single semicircle is distinct from thin-film flow but known for ~9 nm films, the class this 10 QL film belongs to (C-03, C-05).
- The 80 µeV gap matches [16] but not the 0.12 meV of [26] (D-03).
- Eq. 6 with the stated inputs gives 13.3 meV, not 12.7 (C = 165 would give 12.7); with g = 1 to match a per-surface n*, 18.8 meV. The stated vF = 2.9 eV·Å was not found in the preprint of [30] (F-05).
- The paper's fluctuation energy (12.7 meV) exceeds its half gap (10 meV). Zero-field insulation is observed, but these numbers do not show that fluctuations are too small to conduct (F-03).
- The graphene value 4e2/h is not universal (F-02). The Cd3As2 source claims no quantization (F-08). Universality of h/e2 across materials is not shown (G-06).
- The Dirac-fluid outlook has no testable statement (G-05).
- Flow-diagram coordinates are listed in swapped order in the text and Fig. 2 caption (C-02).

## 6. References

Used appropriately: [11], [15], [16], [18], [21], [24], [25], [29], [13] for what they report. Supported only in part: [30] (the velocity not found in the preprint), [32] (form of the model, not its use here), [33] (range of C, not the per-surface value implied), [34] (no quantization claimed), [7] (a different transition). [26] does not support "close agreement". Most sources were read as arXiv versions. Not cited and relevant: [C-016], [C-017], [C-018]. All 36 records match (one apart from a spelling); none carried a notice in the lookup.

## 7. Methods

Sound: millikelvin transport with quantized Rxy as a built-in check; a Corbino disk beside the Hall bar; raw gate curves shown beside derivatives. Gaps: no uncertainty on the geometric factor or series resistance, both at the percent level that matters here; one heterostructure; no scaling analysis; unstated width and fit criteria; a model calibrated on its own target; no supplement or data.

## 8. What would settle the open questions

1. σxx(θ = 90°) at 10–14 T, cooled to base temperature, on several wafers and thicknesses, with uncertainty budget. (Smallest set for the Critical finding: this, plus item 2.)
2. Independent disorder measure (mobility, Hall density or tunneling) against σxx across a doping series.
3. Scaling analysis of the existing angle–temperature data.
4. Hall data against gate at 14 T.
5. Fields above 14 T to see whether σxx stops rising.
6. Supplement, device dimensions, series resistance, source data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: IPQ state with quantized σxx = e2/h | established in part |
| C-06: emerges at a quantum critical point | established in part |
| F-01: puddles dominate; disorder essential | not established |
| G-01: tunable framework with microscopic insight | established in part |
| G-02: links gap closing to quantized criticality | established in part |
| G-03: robust signature of quantum criticality | established in part |
| G-04: universal marker in MTIs | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Trilayer structure and host | 1 | Partially Supported | Minor | Medium |
| A-02 | Zero-field QAH | 1 | Supported | — | High |
| A-03 | Corbino isolates bulk | 1 | Supported | — | High |
| B-01 | Quantized σxx = e2/h (IPQ) | 3 | Partially Supported | Major | High |
| B-02 | σxx saturates at e2/h | 2 | Partially Supported | Major | High |
| B-03 | Saturation and alignment | 1 | Partially Supported | Minor | High |
| B-04 | Corbino shows the same | 2 | Supported | — | Medium |
| B-05 | Bulk, not helical edge | 2 | Supported | — | Medium |
| C-01 | σxx peak at 90° | 2 | Supported | — | High |
| C-02 | Single semicircle | 2 | Supported | — | High |
| C-03 | Distinct from two arcs | 2 | Partially Supported | Minor | High |
| C-04 | Arcs merge with field | 2 | Supported | — | Medium |
| C-05 | Only thick films before | 2 | Partially Supported | Minor | Medium |
| C-06 | Quantum critical point | 3 | Partially Supported | Major | High |
| C-07 | Evolving quantum criticality | 2 | Partially Supported | Major | High |
| D-01 | QAH insulating at low T | 1 | Supported | — | High |
| D-02 | Value held at low T | 3 | Partially Supported | Major | High |
| D-03 | 80 µeV gap agrees | 1 | Partially Supported | Minor | High |
| D-04 | Gap vanishes at 90° | 2 | Partially Supported | Major | High |
| D-05 | Field closes exchange gap | 2 | Supported | — | Medium |
| E-01 | p-type | 1 | Supported | — | Medium |
| E-02 | Gate plateau | 3 | Partially Supported | Major | High |
| E-03 | 3 V width | 2 | Partially Supported | Major | Medium |
| E-04 | Window inside QAH gap | 2 | Unsupported | Major | Medium |
| F-01 | Puddles dominate | 3 | Unsupported | Critical | High |
| F-02 | Graphene minimum | 1 | Partially Supported | Minor | High |
| F-03 | No conduction from fluctuations at 0 T | 2 | Partially Supported | Minor | Medium |
| F-04 | n*/nimp = 1/300 | 2 | Partially Supported | Major | High |
| F-05 | 12.7 meV | 2 | Contradicted | Minor | Medium |
| F-06 | ±5% improves agreement | 2 | Partially Supported | Major | Medium |
| F-07 | Disorder favours IPQ | 3 | Unsupported | Major | High |
| F-08 | Cd3As2 deviations | 1 | Partially Supported | Minor | High |
| G-01 | Tunable framework, insight | 2 | Partially Supported | Major | High |
| G-02 | Gap closing linked to criticality | 2 | Partially Supported | Major | High |
| G-03 | Robust signature | 3 | Partially Supported | Major | High |
| G-04 | Universal marker | 3 | Unsupported | Critical | High |
| G-05 | Hydrodynamics outlook | 1 | Unsupported | Minor | High |
| G-06 | Universal h/e2 at critical points | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Kawamura et al., doi:10.1103/PhysRevB.98.140404 | full_text | confirmed |
| C-002 | S. Grauer et al., doi:10.1103/PhysRevLett.118.246801 | full_text | confirmed |
| C-003 | K. M. Fijalkowski et al., doi:10.1103/PhysRevB.103.235111 | full_text | confirmed |
| C-004 | S. Adam et al., doi:10.1073/pnas.0704772104 | full_text | confirmed |
| C-005 | D. Kim et al., doi:10.1038/nphys2286 | full_text | confirmed |
| C-006 | I. Lee et al., doi:10.1073/pnas.1424322112 | full_text | confirmed |
| C-007 | B. Guo et al., doi:10.1103/PhysRevLett.131.046601 | full_text | confirmed |
| C-008 | A. Kandala et al., doi:10.1038/ncomms8434 | full_text | confirmed |
| C-009 | C.-Z. Chang et al., doi:10.1103/PhysRevLett.117.126802 | full_text | confirmed |
| C-010 | G. Qiu et al., doi:10.1103/PhysRevLett.128.217704 | full_text | confirmed |
| C-011 | L. Pan et al., doi:10.1126/sciadv.aaz3595 | full_text | confirmed |
| C-012 | P. Deng et al., doi:10.1038/s41467-023-40784-y | full_text | confirmed |
| C-013 | J. G. Checkelsky et al., doi:10.1038/nphys3053 | full_text | confirmed |
| C-014 | J. Martin et al., doi:10.1038/nphys781 | full_text | confirmed |
| C-015 | G. Giuliani, doi:10.1209/0295-5075/81/60002 | full_text | confirmed |
| C-016 | J. H. Bardarson et al., doi:10.1103/PhysRevLett.99.106801 | abstract | confirmed |
| C-017 | K. Nomura, doi:10.1103/PhysRevLett.99.146806 | abstract | confirmed |
| C-018 | K. Nomura and N. Nagaosa, doi:10.1103/PhysRevLett.106.166802 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary notes 1 and 3–5 were not available; Rxx and Rxy behind Figs. 2–4 were not seen.
- No source data; all values were read from the figures in the PDF, with the stated reading uncertainties.
- Most references were read as arXiv versions; published versions were not opened. The published version of [30] could not be retrieved (hosts refused), so the velocity value stays open.
- Values from [C-001] for thick films were read by eye from offset curves.
- Check of the record of [31], [35], [36] and other background references was bibliographic only.
