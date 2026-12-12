# Review of "Alloy Engineering of Chiral-Anomaly Transport Signatures into a Group-IV Semiconductor"

| | |
|---|---|
| Paper | arXiv:2612.16474, version v1 (10 Dec 2026); related journal version doi:10.1002/adma.75727 (not compared) |
| Notices on the paper | none found (arXiv landing page and Crossref record of the journal DOI, checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that ~300 nm GeSn films alloyed with 0.06–0.18 % carbon show, at 5 K, a negative longitudinal magnetoresistance (≈ −0.35 to −1.5 % at 9 T) after a weak-antilocalization cusp, together with a planar Hall signal larger than the anisotropic magnetoresistance, while a carbon-free film shows large positive magnetoresistance; it argues that the field, angle, temperature and composition dependences follow chiral-anomaly phenomenology and presents dilute carbon alloying as a CMOS-compatible route to such transport. The observations themselves hold: the carbon films do show in-plane NLMR, reproduced in several devices and laboratories (B-01, B-08), and carbon changes the films' magnetotransport regime (G-01). The chiral-anomaly interpretation is not established. The single most important reason is in the paper's own in-plane angular data: for C12 at 9 T the resistivity with the field perpendicular to the current falls almost as much (≈ −1.2 %) as with the field parallel (≈ −1.4 %), so most of the NLMR does not depend on the angle between B and E, whereas the anomaly predicts a cos²ϕ dependence (D-07). In addition, the planar-Hall and AMR amplitudes, which the paper's own model requires to be equal, differ by a factor 2.7–5 (D-02), the parallel-channel analysis is reconstructed from the PHE amplitude and disagrees with the directly measured data (D-07, D-10), and every carbon trend is confounded with a more than tenfold change in hole density (A-06, B-06).

**In plain language.** The authors added a tiny amount of carbon to a germanium–tin semiconductor and found that a magnetic field along the current slightly lowers its resistance at very low temperature, something often seen in exotic "topological" materials. The effect is real, but the paper's own measurements show that a magnetic field across the current lowers the resistance almost as much, which is not what the exotic explanation predicts. The carbon also changes how many charge carriers the material has, so it is not clear whether carbon itself or simply heavier doping causes the change. The result is an interesting observation, not yet evidence of chiral-anomaly physics.

## 2. What the paper establishes

- **The films and their electrical character.** Composition is measured on the films (RBS, XRD, calibrated SIMS) with a single growth variable (A-01, A-02, A-03); carbon makes the films strongly p-type and metallic, while the carbon-free film is thermally activated (A-04, A-05); HR-TEM shows a coherent lattice for C12 (A-07).
- **The NLMR observation.** All carbon films show NLMR for in-plane B ∥ I at 5 K after a WAL cusp, and the carbon-free film does not (B-01); the NLMR is reproduced in five more devices measured in two other laboratories, reaching −5 to −10 % at 1.5 K and 13.5 T (B-08). Out-of-plane MR is positive and follows mobility (B-02).
- **Careful fitting.** The magnetoconductance is fitted with two localization models, which agree on the B² coefficient C_W (B-04; Fig. S3b); the WAL coherence length is independent of field direction (C-02); tilting the field out of plane changes NLMR to positive MR (C-01).
- **A planar Hall response.** C12 shows an even-in-field planar Hall signal larger than its AMR, and C0 the reverse (D-01); the PHE/AMR ratio of C12 falls with temperature (E-02).
- **Sound exclusions.** The films are far from the quantum limit (B0 ≈ 80–100 T) and their mobility (≤ 500 cm²/Vs) rules out current jetting, the most common artefact in NLMR studies (F-01, F-02). The handling of odd-in-field misalignment Hall terms in the angular fits is described (Methods Eqs. 10–11).
- **Carbon changes the regime.** Dilute carbon alloying takes these GeSn films into a distinct magnetotransport regime (G-01).

## 3. Main problems

### 3.1 Critical

None. The headline claims that do not stand as written each leave a narrower statement that does (Section 9).

### 3.2 Major

**(a) Most of the in-plane NLMR does not depend on the angle between B and E (C-04, D-07, D-09, G-02, G-06).** The chiral anomaly gives a conductivity enhancement ∝ cos²ϕ with the perpendicular channel unchanged [C-001, C-002], and in established materials no NLMR appears with B ⊥ I [C-006] or ρ⊥ rises [C-003]. In the paper's own C12 data at 9 T (Fig. 3a), ρxx is ≈ 1759 µΩ cm at ϕ = 0 and ≈ 1762 µΩ cm at ϕ = 90°, against ρ0 ≈ 1784 µΩ cm (Fig. 3f): both channels fall by 1.2–1.4 %, and the cos²ϕ part is ≈ 0.17 %. The paper presents the falling orthogonal channel as a new Berry-curvature effect, on the premise that the orthogonal channel should equal ρ0 "because the Lorentz force within the plane vanishes" (D-08). For 300 nm three-dimensional films (mean free path ≈ 9 nm by the paper's SI-4.5) that premise is wrong: an in-plane field across the current is a transverse geometry with ordinary orbital MR, which is +5 to +15 % at 9 T in these films for the out-of-plane transverse field (Fig. 2c) [C-003]. The θ-rotation data (Fig. 2e,f) do not isolate the B–E angle, because tilting out of plane also switches on orbital MR (C-03). *Would resolve it:* ρxx(ϕ) at several fields and temperatures, separated into cos²ϕ and ϕ-independent parts, with an estimate of the expected in-plane transverse orbital MR.

**(b) The PHE and AMR amplitudes are unequal, and the inequality is read as an anomaly signature (D-02, E-04, F-07).** For any in-plane resistivity tensor rotated in the plane — the paper's Eq. 12 and SI-3 derivation — Δρxy = Δρxx. The paper reports Δρxy/Δρxx = 2.7 in C12 at 5 K (≈ 5 if Δρxy is taken as the peak-to-peak ρxy as Eq. 2 implies, Fig. 3a; D-01) and 0.45 at 200 K. The anomaly theories cited give equal amplitudes [C-001, C-002], and the source of the parametric-plot method reports roughly circular contours in the anomaly regime [C-003]; neither expects "vertical ellipses". The source also states that AMR angular patterns do not identify their microscopic origin [C-003], and the paper's own SI-3 says the same, contrary to the main text's "more stringent test" (F-07). Unequal amplitudes point to something outside the uniform-tensor model — conversion factors, contact misalignment, depth-graded current (Fig. S1c), or crystalline anisotropy — that is not examined. *Would resolve it:* the conversion factors and amplitude convention, and the angular measurement repeated on a second contact pair and a second current direction.

**(c) The parallel/orthogonal decomposition disagrees with the directly measured data (D-07, D-10, G-06).** The plotted parallel channel is built from the PHE amplitude, not from ρxx at ϕ = 0 (Methods p. 17). For C0 it shows the two channels coinciding at ≈ 68 mΩ cm (Fig. 3g), whereas the measured ρxx at 9 T is ≈ 64.7 mΩ cm at ϕ = 0 and ≈ 68.2 mΩ cm at ϕ = 90° (Fig. 3b), with Δρxx ≈ 3.4 mΩ cm (Fig. 3d): "negligible separation" is contradicted by the paper's own panels. For C12 the reconstructed ρϕ=0 (1754) lies below the measured value (1759); for C6 the reconstructed −0.97 % compares with a directly measured −0.35 % at θ = 0 (Fig. 2a). *Would resolve it:* plot the measured ρxx(ϕ = 0) and ρxx(ϕ = 90°) against B for every film.

**(d) Carbon is confounded with doping, mobility and the control's conduction regime (A-06, B-06, G-04).** From C6 to C18 the hole density rises twelvefold and the mobility falls fourfold (Table 2); Sn content also changes (Table 1). The carbon-free control is frozen out at 5 K with a large, mostly isotropic positive MR (≈ +22 % for B ∥ I, Fig. 2a) under which a −1 % term would be invisible (B-01). The statement that the Fermi-level shift has a weak effect is not supported by any analysis (A-06), and the paper's own out-of-plane MR changes threefold with mobility (Fig. 2c). C_W rises to C12 and then saturates. NLMR attributed to the chiral anomaly has been reported in carbon-free GeSn [C-004], which the paper cites only for spin properties (G-07). *Would resolve it:* carbon-free films doped to the same hole densities, measured identically.

**(e) The temperature argument rests on a shared trend, not a shared feature (E-03, E-06).** Both the NLMR and the PHE/AMR ratio weaken on warming; the ratio passes through unity near 25 K without a break and continues to 0.45 at 200 K (Fig. 4b), and the 25–40 K NLMR crossover cannot be read from the unlabelled curves of Fig. 4a (E-01). Since the PHE is a minority of the NLMR in C12 (point a), the two cannot be the same channel in full. *Would resolve it:* characteristic temperatures with uncertainties for the ϕ-independent and cos²ϕ parts of ρxx separately.

**(f) Significance claims outrun the evidence (G-03, G-04, G-05).** "Beyond current theoretical descriptions" is not tested against conventional magnetotransport of degenerate strained p-GeSn; "a powerful route to realizing chiral-anomaly transport signatures" and "establish CGeSn as a CMOS-compatible platform" depend on the anomaly interpretation (G-02), which holds only in a narrower form. The effect is ≈ 1.5 % at 9 T and vanishes below ≈ 40 K.

## 4. Minor and cosmetic points

- The comparison of C_W with topological semimetals gives no numbers; the TaAs reference (preprint) contains no C_W value (B-07; [C-006]).
- The PHE is said to exceed ferromagnetic values "by several orders of magnitude" citing [54]; the AMR ratios in [54] (≈ 0.1–7 %) are of the same order as the CGeSn anisotropy (≈ 0.2–0.5 %) (D-05; [C-005]). The magnetic-impurity exclusion rests on growth chemistry, without an impurity analysis (D-06, F-04).
- The C6 PHE does not "clearly" approach saturation (D-03, D-04); the strong-field fit is labelled "B⁻¹".
- Sn content is not monotonic in carbon (C6 > C12) (A-01); the Br in CBr4 is not separated from C as the cause of Sn promotion (A-02).
- WAL is generic to strong spin–orbit hole systems and does not by itself indicate a π Berry phase (B-03; [C-007]).
- lφ differs by ≈ 2× between the two localization models, although the text calls them consistent (B-05).
- The θ sign-change angle tracks the balance of in-plane NLMR and out-of-plane orbital MR, not an E ∥ B channel alone (C-03).
- The NLMR crossover temperature cannot be read from Fig. 4a (E-01); the "structural analysis" of isotropic disorder is not shown (E-05).
- The percolation, impurity-conduction and magnetic exclusions lean on an angular dependence that the in-plane data do not show (F-03, F-04, F-06).
- SI-4.1 gives n3D "≈ 4∗10¹⁸ cm²/Vs" (wrong units; Table 2 gives 3.2 × 10¹⁸ cm⁻³) (F-01); SI-4.5's LT ≈ 16.5 nm omits the factor 2 of its own definition (≈ 23 nm) (F-05). Conclusions unaffected.
- The abstract's "essentially unexplored in conventional CMOS-compatible semiconductors" overlooks [14] (G-07; [C-004]).
- Editorial: stray "redThe results presented…" (p. 2); Table 1 cited as "Table 2"; device size 140 × 250 µm (Methods) vs "≈ 200 µm" (SI-5); C0's in-plane MR at 9 T is ≈ +22 % in Fig. 2a but ≈ +14.5 % for ρxx(ϕ = 0) in Fig. 3b relative to ρ0 in Fig. 3g; reference-list form errors ([21], [29], [68], [76], [86]; see `01_checklist_and_references.md`).
- No text addressed to reviewers or AI systems was found.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [6] Burkov 2017 (C-001) and [7] Nandy et al. 2017 (C-002), full text: support the Eq. 2 form and the parallel-channel location of the anomaly; both give a single amplitude for AMR and PHE, so they support the paper's use only in part.
- [48] Liang et al. 2018 (C-003), full text: supports the jetting criterion; contradicts the paper's reading of PHE-dominated ellipses and of PHE/AMR angular patterns as a specific test.
- [14] Shu et al. 2021 (C-004), abstract only: reports chiral-anomaly-like NLMR in carbon-free GeSn; the paper cites it only for spin properties (citation verdict: could not access for that use).
- [54] Kokado et al. 2012 (C-005), full text: contradicts the "several orders of magnitude" comparison.
- [40] Huang et al. 2015 (C-006), preprint full text: contains no C_W value; published version not opened.
- [64] Lu and Shen 2015 (C-007), full text: supports the fitting form; WAL form generic.
- Uncited benchmark: Ong and Liang 2021 (C-008), full text.
- Not read in this run: [8] (orthogonal-channel enhancement theory, closed access), [20] (growth), [13], [31], [32] (earlier GeSn magnetotransport), [35], [36], [41], [69], [85]–[87].

## 7. Methods

- Samples and control (Topic 1): growth and composition well documented; carbon confounded with doping, mobility and the control's frozen-out regime; buffer conduction not discussed.
- Resistivity conversion and PHE/AMR amplitudes (Topic 2): the amplitude inequality, which the model forbids, is not explained; conversion factors and contact configuration not given.
- Channel reconstruction (Topic 3): reconstructed from the PHE amplitude, disagreeing with the direct ρxx data.
- Fitting (Topic 4): two models cross-checked, C_W robust between them; no residuals or uncertainties; C_W does not identify its mechanism.
- Alternatives (Topic 5): quantum-limit and jetting exclusions sound; isotropic in-plane NLMR mechanisms not addressed.
- Replication and reporting (Topic 6): NLMR replicated across laboratories; angular/PHE data from single devices without uncertainties; several cross-section inconsistencies.
- Data (Topic 7): repository named without identifier.

## 8. What would settle the open questions

1. **ρxx(ϕ) and ρxy(ϕ) at several fields and temperatures for each film, with the directly measured ρxx at ϕ = 0 and 90° plotted against B and separated into cos²ϕ and ϕ-independent parts** — decides whether any of the NLMR has the anomaly's angular form (points a, c, e).
2. **Carbon-free GeSn films doped to the hole densities of C6–C18, measured identically** — decides whether carbon or doping produces the effect (point d).
3. **The resistivity conversion factors, amplitude convention, and a repeat of the angular measurement on a second contact pair and a second current direction** — decides whether Δρxy ≠ Δρxx is physical (point b).
4. An estimate of the expected in-plane transverse orbital MR for these films (point a).
5. Band-structure calculations or spectroscopy placing any band crossing relative to the Fermi level (G-02, G-03).
6. Uncertainties on C_W, Δρ amplitudes and crossover temperatures, and a DOI for the data.

No finding is Critical, so no minimal set for Critical findings is marked; items 1 and 2 would resolve most Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: CGeSn shows NLMR; C0 positive MR | established |
| B-06: C_W rises monotonically with carbon, linking NLMR to composition | established in part |
| D-01: PHE-dominated CGeSn vs AMR-dominated C0 | established |
| G-01: carbon alloying drives GeSn into a distinct magnetotransport regime | established |
| G-02: field, angle, temperature, composition dependences follow chiral-anomaly phenomenology | established in part |
| G-03: an unexpected regime beyond current theory of GeSn alloys | established in part |
| G-04: dilute alloy engineering is a powerful route to chiral-anomaly signatures | established in part |
| G-05: CGeSn established as a CMOS-compatible chiral-transport platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sn rises with carbon, 14 → 17 % | 1 | Partially Supported | Minor | High |
| A-02 | Only CBr4 varied, so Sn promotion is a lattice effect | 1 | Partially Supported | Minor | Medium |
| A-03 | Sn far below topological threshold | 1 | Supported | none | High |
| A-04 | Carrier density rises with C; p-type | 1 | Supported | none | High |
| A-05 | C0 activated, C films nearly T-independent | 1 | Supported | none | High |
| A-06 | Fermi-level effect expected weak | 2 | Unsupported | Major | High |
| A-07 | High crystalline quality (C12 TEM) | 1 | Supported | none | Medium |
| B-01 | NLMR in CGeSn, positive MR in C0 | 2 | Supported | none | High |
| B-02 | Positive quadratic out-of-plane MR | 1 | Supported | none | High |
| B-03 | WAL-to-NLMR crossover resembles topological semimetals | 2 | Partially Supported | Minor | Medium |
| B-04 | Eq. 1 fits all CGeSn data | 1 | Supported | none | Medium |
| B-05 | Lu–Shen and 3D models consistent | 1 | Partially Supported | Minor | High |
| B-06 | C_W rises monotonically with carbon | 2 | Partially Supported | Major | High |
| B-07 | C_W comparable to topological semimetals | 2 | Unsupported | Minor | Medium |
| B-08 | Reproduced across devices and labs | 1 | Supported | none | Medium |
| C-01 | Crossover to positive MR on tilting | 1 | Supported | none | High |
| C-02 | lφ ≈ 15 nm, angle-independent | 1 | Supported | none | High |
| C-03 | C_W sign-change angle rises with carbon | 2 | Partially Supported | Minor | Medium |
| C-04 | Field and angle dependence characteristic of anomaly | 2 | Unsupported | Major | Medium |
| D-01 | PHE-dominated CGeSn vs AMR-dominated C0 | 2 | Supported | none | Medium |
| D-02 | PHE dominance shows unconventional transport | 2 | Partially Supported | Major | High |
| D-03 | PHE B² → B → saturation | 2 | Partially Supported | Minor | High |
| D-04 | C6 clearly approaches saturation | 2 | Unsupported | Minor | Medium |
| D-05 | PHE comparable to semimetals, orders above ferromagnets | 2 | Contradicted | Minor | High |
| D-06 | Magnetic mechanisms ruled out | 2 | Partially Supported | Minor | Medium |
| D-07 | Parallel channel below ρ0 directly demonstrates anomaly | 3 | Partially Supported | Major | High |
| D-08 | Orthogonal channel should equal ρ0 | 1 | Contradicted | Major | High |
| D-09 | Both channels enhanced; first report | 3 | Unsupported | Major | Medium |
| D-10 | C0 channels negligibly separated | 1 | Contradicted | Major | High |
| E-01 | NLMR disappears at 25–40 K | 1 | Partially Supported | Minor | Medium |
| E-02 | PHE/AMR ratio falls toward unity; C0 below unity | 1 | Supported | none | High |
| E-03 | Coincident suppression indicates one mechanism | 2 | Unsupported | Major | Medium |
| E-04 | Vertical ellipses expected from anomaly | 2 | Contradicted | Major | Medium |
| E-05 | High-T scattering isotropic alloy disorder | 1 | Unsupported | Minor | Medium |
| E-06 | NLMR and PHE share one channel | 2 | Unsupported | Major | Medium |
| F-01 | Quantum limit excluded, B0 ≈ 96 T | 1 | Partially Supported | Cosmetic | High |
| F-02 | Current jetting not relevant | 1 | Supported | none | High |
| F-03 | Inhomogeneity/percolation excluded | 2 | Partially Supported | Minor | Medium |
| F-04 | Magnetic impurities excluded | 1 | Partially Supported | Minor | Medium |
| F-05 | Thin-film WL excluded | 1 | Partially Supported | Cosmetic | High |
| F-06 | Impurity conduction excluded | 2 | Unsupported | Minor | Low |
| F-07 | PHE/AMR dependence excludes conventional origins | 2 | Contradicted | Major | High |
| G-01 | Carbon drives a distinct magnetotransport regime | 2 | Supported | none | High |
| G-02 | Dependences follow chiral-anomaly phenomenology | 3 | Partially Supported | Major | Medium |
| G-03 | Unexpected regime beyond current theory | 3 | Partially Supported | Major | Medium |
| G-04 | Dilute alloying a powerful route to anomaly signatures | 3 | Partially Supported | Major | Medium |
| G-05 | CGeSn established as chiral-transport platform | 3 | Partially Supported | Major | Medium |
| G-06 | Decomposition reveals prominent parallel enhancement | 2 | Partially Supported | Major | High |
| G-07 | Anomaly phenomenology almost exclusively in semimetals | 1 | Partially Supported | Minor | Medium |

Counts: 14 Supported, 21 Partially Supported, 9 Unsupported, 5 Contradicted, 0 Cannot Evaluate (49 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Burkov, PRB 96, 041110(R) (2017) | full_text | confirmed |
| C-002 | Nandy et al., PRL 119, 176804 (2017) | full_text | confirmed |
| C-003 | Liang et al., PRX 8, 031002 (2018) | full_text | confirmed |
| C-004 | Shu et al., ACS AMI 13, 29960 (2021) | abstract | confirmed |
| C-005 | Kokado et al., JPSJ 81, 024705 (2012) | full_text | confirmed |
| C-006 | Huang et al., PRX 5, 031023 (2015) | full_text | confirmed |
| C-007 | Lu and Shen, PRB 92, 035203 (2015) | full_text | confirmed |
| C-008 | Ong and Liang, Nat. Rev. Phys. 3, 394 (2021) | full_text | confirmed |
| C-009 | Crossref record of the journal version, doi:10.1002/adma.75727 | metadata | unverified |

## Appendix C: Limits of this review

- No sub-agent tool was available; all phases, including Phase 7 verification, were run by one agent that had seen the reasoning (see `07_verification.md`).
- Supplementary Information was appended to the PDF and read; not available were the raw XRD/RBS/SIMS data, C0 Hall parameters, angular/PHE data for C6 and C18 and for the SI-5 devices, and raw data (no repository identifier).
- Figure values were read from rendered pages (110–220 dpi); readings are accurate to about ±0.5 µΩ cm for C12 and ±1 µΩ cm for C6 in Fig. 3. The factor-two PHE amplitude convention (D-01) and the C6 cross-figure discrepancy (D-07) depend on such readings and are given Medium confidence.
- [14] was read only as an abstract; [40] only as its arXiv preprint (published version blocked); [8], [13], [20], [31], [32], [35], [36], [41], [69], [85]–[87] were not read. Statements resting on them are marked as such.
- The journal version (Adv. Mater.) was not compared with arXiv v1. C-009 (its Crossref record) is the only source left unverified.
