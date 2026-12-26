# Phase 0: Extraction

## 1. Bibliographic header
- Title: Flux-tunable global and local superconductivity in a topological insulator nano-SQUID
- Authors as printed: Ella Nikodem, Jakob Schluck, Michał Papaj, Max Geier, Mahasweta Bagchi, Liang Fu, Henry F. Legg, Yoichi Ando
- Server: arXiv, cond-mat.mes-hall; identifier arXiv:2608.17404v1 (submitted 18 Aug 2026); publicly available.
- Listing comment: "Main text: 8 pages, 4 figures. SM: 7 pages, 5 figures". 16-page PDF. No correction or withdrawal notice on the abstract page (https://arxiv.org/abs/2608.17404v1), fetched in this run. No ancillary files listed.

## 2. Abstract (verbatim, from the PDF; the listing matches apart from dash rendering)
"Topological systems are defined by global properties that enforce the existence of local boundary modes. Three-dimensional topological insulators (TIs) were among the earliest proposed systems for hosting topological superconductivity, but experimental focus subsequently shifted to other platforms. Here, we revisit bulk-insulating TIs using a columnar nano-superconducting quantum interference device (nano-SQUID) architecture. This geometry optimises the proximity effect on the TI surface and enables simultaneous probing of global superconducting properties — via the critical current through the nano-SQUID — alongside the local states at the ends of the nano-SQUID via tunnel junctions. We observe several global superconducting features that appear to show a flux-driven global phase transition consistent with entering the topological regime, including periodic critical current oscillations and a sign reversal in the superconducting diode effect. Simultaneously, tunnelling spectroscopy reveals spectral jumps in local and nonlocal conductance that align with these global features. However, zero-bias peaks (ZBPs) in local conductance are present both within the predicted topological range of magnetic fields and in theoretically trivial regimes, including at zero magnetic field. Ultimately, the lack of correlation between local ZBP signatures and global signatures emphasises that conclusively identifying Majorana bound states (MBSs) will necessitate a combined approach, integrating the establishment of global topological properties with the use of local and other, more advanced, probes."

## 3. Figures, tables, equations (values read from 300-600 dpi crops)
- Fig. 1 (p.2): device A SEM, schematics, Ic±/η vs field, G(Vb,Bx) map (VG = 10 V), line cuts. Ic(0) ≈ 3.1 µA, Ic(±1 Φ0) ≈ 2.7 µA (±0.1); η extrema ≈ ±0.21 (±0.01) next to Φ = ±Φ0/2; boundaries (dashed, panel f) at Bx ≈ ±1.15, ±3.45, ±5.8 T (±0.1), i.e. ΔB per Φ0 ≈ 2.31 T. Panel f colour scale 0 to 1.2 e²/h.
- Fig. 2 (p.3): theory (Kwant): ground-state phase, Ic and η, DOS vs flux.
- Fig. 3 (p.3): device B. a: Ic± ≈ 320 nA at 0, ≈ 270 nA at ±1 Φ0, ≈ 200 nA at ±2 Φ0; η up to ≈ 0.27; ΔB per Φ0 ≈ 1.00 T. b: GLL 0 to 0.5 e²/h. c: GRR 0 to 0.2 e²/h; zero-bias conductance minimum in the zeroth lobe. d,e: GLR (±0.004 e²/h), GRL (±0.003 e²/h); features confined to |Bx| ≲ 2.5 T. VG not stated.
- Fig. 4 (p.4): device B. a-i: GLL, GRR vs VG at 0, 1, 2 T and scatter of ∂²G/∂Vb² at zero bias (axes ×10⁻³ e²/(hV²)). j: Ic 180 to 1050 nA, RN ≈ 300 to 650 Ω. k: GLL 0.39-0.47, GRR 0.128-0.142 e²/h; minimum near VG ≈ -10 V. l: (correlated peaks, dips, none) in % (±3): 0 T (13, 36, 51); 0.25 T (3, 55, 42); 1 T (57, 5, 37); 2 T (59, 4, 36); 3.5 T (65, 3, 32); 4 T (47, 8, 44).
- Table S1 (SM p.1): d, W, L: A 21 nm, 70 nm, 1.9 µm; B 36, 70, 1.3; C 16, 80, 2.5. W is the junction length.
- Fig. S1 (SM p.2): device A, G(2 mV) vs VG 0.65-1.3 e²/h, minimum near VG ≈ 5-10 V; maps at VG = -10, 0, 20 V.
- Fig. S2 (SM p.3): device C: Ic up to ≈ 4 µA; GLL 0.8-1.7 e²/h; GRR 0.1-0.9 e²/h; boundaries at ≈ ±1.2, ±3.6 T.
- Fig. S3 (SM p.4): device C gate maps at 0, 2.5, 4 T, scatter, Ic 3.0-4.5 µA, RN "4.8-4.9 (kΩ)", GLL 1.3-2.1 and GRR 0.8-1.0 e²/h; l: (peaks, dips, none): 0 T (8, 37, 55); 2.5 T (33, 12, 55); 4 T (45, 10, 45); peaks never above ≈ 50.
- Fig. S4 (SM p.5): ΔIc and |η| vs VG (-80 to 40 V) and Bx. Device B: clear alternating ΔIc only for VG ≳ 0; device C: clear for VG ≳ -60 V.
- Fig. S5 (SM p.6): GLR, GRL vs VG; bias axes labelled "µV", range ±1.0.
- Equations (1)-(8), Methods: model Hamiltonians, phase profile, Peierls phase, potential, total energy, Ic±, η.

## 4. Methods
- BiSbTeSe2 flakes (Bridgman), "thickness d ∼ 20 nm" (p.5); Ar-etched nanowires W < 100 nm, L a couple of µm; 45 nm sputtered Nb (Tc ∼ 7 K, Hc2 in-plane ≳ 6 T); Al2O3 barrier ≤ 1 nm; Pt/Au tunnel electrodes; SiO2 (290 nm) back gate.
- "The resulting tunnel contacts typically exhibit resistances exceeding 100 kΩ" (p.5); yield of functional junctions below 50 %.
- Dilution refrigerator, base ≈ 30 mK, RC and copper-powder filters; dV/dI quasi-four-terminal or two-terminal with filter resistance subtracted; tunnel spectroscopy two-terminal lock-in; DC offset corrected numerically; nonlocal by two frequencies with circuit correction (SM S1.C); 6/1/1 T vector magnet; alignment by Fraunhofer maximum (SM S1.B).
- Samples: abstract gives no count; main text: device A (one tunnel probe), "a series of devices with two functioning tunnel contacts", device B, "an additional device C"; "all examined devices"; SM Table S1: A, B, C. Figures show A (Figs 1, S1), B (Figs 3, 4, S4, S5), C (Figs S2-S5).
- Simulation: cross-section WTI = 18, H = 18, WSC = 6, L = 150 (nm), lattice 1 nm, parameters listed p.8.
- Not stated: number of devices examined; how ZBPs are identified or counted; number of gate points; lock-in amplitudes and frequencies; electron temperature; VG for Fig. 3 and S2; bias/field for Figs 4k; Ic switching criterion, repetitions; field-sweep direction of spectra; line resistance values.

## 5. Supplementary material
Supplied in the same PDF (pp. 11-16 by file order: notes S1.A-G, Table S1, Figs S1-S5). No supplementary item referred to is missing.

## 6. Data and code availability
"The data ... are available on Zenodo ... with the identifier 10.5281/zenodo.21988906 and Supplementary Information." No code statement.

## 7. Headline claims
1. Geometry optimises proximity effect and enables simultaneous global and local probing (abstract) - tier 1.
2. Global features appear to show a flux-driven phase transition consistent with entering the topological regime (abstract) - tier 2.
3. h/2e critical-current oscillations (abstract, p.2) - tier 1.
4. Diode-effect sign reversals at half-integer flux (abstract, p.2) - tier 2.
5. Local and nonlocal spectral jumps align with the global features (abstract, p.5) - tier 2.
6. ZBPs present in topological and trivial regimes, including zero field (abstract, p.5) - tier 2.
7. Lack of correlation between ZBPs and global signatures (abstract) - tier 2.
8. Robust topological superconducting phase realised (pp.5-6) - tier 3. The registry (E-01) treats this discussion sentence as not headline: the abstract carries only the hedged form (B-05).
9. No clear end-to-end correlation difference between regimes (p.5) - tier 2.

## 8. Open questions
- Q-1: Do Φ0-periodic Ic and diode sign reversal at half-integer flux separate a topological from a trivial junction? (pp.2-5)
- Q-2: Is the fraction of "correlated peaks" different from what two independent ends give? (Fig. 4c,f,i,l)
- Q-3: Do the tunnel resistances exceed 100 kΩ as stated? (p.5 vs Figs 1f, 3b, S1-S3)
- Q-4: Are correlated peaks the majority in trivial regions, including zero field? (p.5 vs Figs 4l, S3l)
- Q-5: Is RN of device C in kΩ (Fig. S3j), given Ic of several µA?
- Q-6: Are the units of ∂²G/∂V² in Figs 4 and S3 right?
- Q-7: Is the diode effect robust to gate voltage in device B? (Fig. S4a)
- Q-8: Is the MBS localisation length of "a few 100 nm" supported by a stated gap and velocity? (p.5)
- Q-9: Where are the sweep-direction data behind the vortex explanation? (p.4)
- Q-10: Does the Zenodo record exist and hold the data? (p.8)
- Q-11: Are S5 bias axes in mV rather than µV?
