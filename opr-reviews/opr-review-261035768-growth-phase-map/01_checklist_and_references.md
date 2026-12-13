# Phase 1: Checklist and reference triage

No sub-agent tool was available in this session, so Part A and Part B were both written by the main agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- T-XRD: `references/checklists/physics/condensed-matter/xrd.md` (phases, texture, size/strain, quasi-phase fractions from XRD).
- T-THIN-FILM-GROWTH: `references/checklists/physics/condensed-matter/thin-film-growth.md` (sputtered films).
- T-SCANNING-PROBE: `references/checklists/physics/condensed-matter/scanning-probe-microscopy.md` (AFM grain sizes).
- T-MODEL-FITTING: `references/checklists/physics/methods/model-fitting.md` (Voigt fits, Arrhenius fit).
- T-IMAGE-ANALYSIS: `references/checklists/physics/methods/image-analysis.md` (Gwyddion segmentation, ellipse fits).
- T-VACUUM-SURFACES: `references/checklists/physics/methods/vacuum-surfaces.md` (UHV, controlled O₂ dosing, RGA).
- T-REPRODUCIBILITY-ACROSS-SAMPLES: `references/checklists/physics/methods/reproducibility-across-samples.md` (one film per condition).

Considered and not selected: T-COMPOSITION-ANALYSIS (no composition measurement is reported; the absence of one is covered by T-THIN-FILM-GROWTH 4), CL-PHASE-TRANSITIONS (the paper maps kinetic growth outcomes, not a thermodynamic transition), CL-SUPERCONDUCTIVITY (no superconducting measurements).

Techniques without a card: none that carry the headline. The kinetic flux-ratio calculation is covered by T-VACUUM-SURFACES 8; the Harris-type texture-coefficient method is covered by T-XRD 3, 7, 8. No ad hoc items were needed.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 4–8 (integrated intensities, coefficients, widths) available? | C-AVAILABILITY 1 | Data statement "available upon request"; no table of coefficients |
| P-2 | Is the analysis described well enough to recompute the coefficients and ternary weights? | C-AVAILABILITY 2 | II.B.2, III.C |
| P-3 | Does each quantity have the same value everywhere (text, figures, captions)? | C-CONSISTENCY 1 | Fig. 4 vs III.C/III.E/Fig. 6/Fig. 8; β-Ta lattice parameter Fig. 1 vs text |
| P-4 | Can the derived numbers (flux ratios, ΔE, doses, diffusion lengths, moduli) be recomputed? | C-CONSISTENCY 2 | Table I, III.E, IV.A, IV.B |
| P-5 | Do figures show what the text says, with correct axes and labels? | C-CONSISTENCY 3 | Figs. 5–7 top axis; Fig. 6 tile labels; Fig. 9 panel letters; broken cross-references |
| P-6 | Is there a control in which the effect should be absent (no added O₂; bare substrate through the same heating/O₂)? | C-CONTROLS 1 | II.A, III.A |
| P-7 | Were growth order or chamber history randomized or reported? | C-CONTROLS 2 | II.A (not stated) |
| P-8 | Are ordinary alternatives to the oxygen-diffusion interpretation of ΔE tested (temperature calibration, other activated processes, mosaic changes)? | C-CONTROLS 3 | III.E, IV.B |
| P-9 | Does more than one independent measurement support each headline (e.g., pole figures, TEM, composition)? | C-EVIDENCE 2 | All headlines rest on symmetric θ–2θ alone |
| P-10 | Do the abstract and conclusions state the results no more strongly than the body? | C-EVIDENCE 3 | Abstract "establish"; V "supports", "reproducible" |
| P-11 | Does any value lie beyond established limits? | C-EVIDENCE 4 | ε = 93 × 10⁻³ (III.D) |
| P-12 | Is each processing step between raw data and coefficients described? | C-PROCESSING 1 | Background subtraction, detection threshold, Fityk constraints |
| P-13 | Is unprocessed data shown alongside processed results? | C-PROCESSING 2 | Fig. 2 (log-scale, offset) |
| P-14 | Do the features survive reasonable processing changes (reference weighting, family averaging, detection-limit substitution)? | C-PROCESSING 3 | II.B.2, III.E |
| P-15 | How many independent films per condition? | C-STATISTICS 1 / T-REPRODUCIBILITY 1–2 | One film per condition; nonmonotonic reversals |
| P-16 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | 98–99%, ΔE ± 0.16 |
| P-17 | Are which films/regions were shown as representative disclosed (AFM)? | C-STATISTICS 3 | III.F |
| P-18 | Is the scatter consistent with stated uncertainties (Cα220/Cα110 check)? | C-STATISTICS 4 | II.B.2 vs Fig. 4 |
| P-19 | Does each quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | ±25%, ±20 nm, ±0.75 × 10⁻³ assigned |
| P-20 | Are uncertainties carried into ΔE, including temperature calibration and pressure calibration? | C-UNCERTAINTY 2 | III.E |
| P-21 | Is calibration described (thermocouple, RGA, deposition rate)? | C-UNCERTAINTY 3 / T-THIN-FILM-GROWTH 1 | II.A |
| P-22 | Is every peak assigned and the absence of phases quantified (detection limit)? | T-XRD 1, 2 | III.A ("only β", "no β at 900 °C") |
| P-23 | Where conclusions rest on relative intensities, were preferred orientation and mosaic controlled (rocking curves)? | T-XRD 3, 7 | Ternary weights; paper notes rocking curves needed |
| P-24 | Were size/strain separated defensibly (single-line method; instrumental removal)? | T-XRD 5 | II.B.3, III.D |
| P-25 | Are phase "fractions" accuracy-assessed (multiplicity, microabsorption, reference choice)? | T-XRD 7 | III.C ternary weights; "β dominates at 500 °C" |
| P-26 | Is the texture/epitaxy claim supported by more than a symmetric scan (pole figures, φ scans)? | T-XRD 8 | Orientation map; in-plane variants claim from AFM |
| P-27 | Are growth conditions complete: substrate temperature measurement, gas during growth, target distance, cooling? | T-THIN-FILM-GROWTH 1 | II.A |
| P-28 | Was thickness measured on the reported films? | T-THIN-FILM-GROWTH 2 | Rate from lift-off calibration only |
| P-29 | Was film oxygen content measured? | T-THIN-FILM-GROWTH 4 | Not measured (stated) |
| P-30 | Is the substrate's contribution separated (bare substrate through same treatment)? | T-THIN-FILM-GROWTH 7 | Fig. 2 includes a substrate trace |
| P-31 | Tip radius and tip correction for lateral sizes? | T-SCANNING-PROBE 1 | III.F |
| P-32 | Peak-fit model, constraints and parameter correlations (Voigt G/L covariance) reported? | T-MODEL-FITTING 1, 2, 6, 7 | II.B.1, III.D |
| P-33 | Is the Arrhenius fit adequate given two points and one-sided bounds? | T-MODEL-FITTING 4, 5, 7 | III.E, Fig. 8 |
| P-34 | Is fitted width well above instrument resolution? | T-MODEL-FITTING 8 | Large D values approaching film thickness |
| P-35 | Scanned-image artefacts (drift, scan direction, tip shape) excluded for angle distributions? | T-IMAGE-ANALYSIS 4 | Fig. 9 major-axis angles |
| P-36 | Segmentation rule and check described? | T-IMAGE-ANALYSIS 6 | III.F |
| P-37 | How were fields of view chosen; how many fields and grains? | T-IMAGE-ANALYSIS 7 | III.F |
| P-38 | Pressure during deposition (not only before Ar admission) and gauge used? | T-VACUUM-SURFACES 1 | II.A |
| P-39 | Is RGA calibration stated, readings quantitative? | T-VACUUM-SURFACES 2 | II.A; 2.23 × 10⁻⁴ Torr beyond stated RGA range |
| P-40 | Ar purity checked at relevant pressure? | T-VACUUM-SURFACES 8 | Check at 1 × 10⁻⁵ Torr vs 3.2 × 10⁻² Torr working |
| P-41 | Air/glovebox exposure before XRD/AFM stated? | T-VACUUM-SURFACES 5 | AFM in N₂ glovebox; XRD in air presumably |
| P-42 | Replicates are independent growth runs? | T-REPRODUCIBILITY 2 | None reported |
| P-43 | Comparison with other laboratories considers differing conditions? | T-REPRODUCIBILITY 6 | IV.D (residual-gas explanation for literature variation) |

Dropped as not applicable: T-XRD 4 (no claim rests on small shifts; d-spacings are reported as unchanged), T-XRD 6 (no refinement), T-THIN-FILM-GROWTH 3, 5, 6, 8 (no RHEED, no strain claims from in-plane parameters, no interface-abruptness claims, no ALD), T-SCANNING-PROBE 2–8 (no thin-layer heights, MFM, KPFM, PFM or C-AFM), T-IMAGE-ANALYSIS 1, 2, 5, 8 (no intensity measurements from images, no learned pipeline), T-VACUUM-SURFACES 3, 4, 6, 7 (bake-out and surface cleanliness checks not central; partly covered by P-27), T-REPRODUCIBILITY 3, 5, 7 (no ageing or round-robin), T-MODEL-FITTING 3 (weighting not reported but covered by P-32).

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 32 references whose DOI or arXiv identifier could be found (from URLs in the reference list, or from Crossref bibliographic search). The script reported 23 matches and 9 "mismatch"; all nine mismatches are entries the paper gives as a title plus URL with no authors or year ([8], [9], [10], [15], [18], [26], [27], [28 no year], [36]). For each, the title in the record agrees with the title in the paper, so the record exists as cited; the entry is incomplete rather than wrong.

### Triage of references the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [47] de Almeida et al., Mater. Res. 8, 239 (2005), doi:10.1590/s1516-14392005000300003 | Source of the 1.10 eV O-diffusion enthalpy and D₀ that the headline comparison (H6) and diffusion-length argument use | Intro p. 4; IV.B; V | matches | none | high |
| [12] Majer et al., APL Mater. 12, 091108 (2024), doi:10.1063/5.0218021 | Support for three in-plane variants of α-Ta(110) on c-sapphire (AFM interpretation); prior (110)/(111) observations; also the 1150 °C (110) films | Intro p. 3 (as [1]); III.F; IV.A | matches | none | high |
| [33] Knepper, Stevens, Baker, J. Appl. Phys. 100, 123508 (2006), doi:10.1063/1.2388742 | Oxygen inhibits β→α transformation; supports the oxygen-retention mechanism | Intro p. 3; IV.B; IV.C | matches | none | medium |
| [34]/[68] Colin et al., Acta Mater. 126, 481 (2017), doi:10.1016/j.actamat.2016.12.030 | β-Ta can form without oxygen when favoured by the interface; used to limit the oxygen claim | Intro p. 3; III.A; IV; IV.B | matches (listed twice, as [34] and [68]) | none | medium |
| [6] Alegria et al., J. Appl. Phys. 137, 044402 (2025), doi:10.1063/5.0245710 | Prior (111)-oriented sputtered films on c-sapphire; context for novelty claim (H9) | Intro p. 3; IV.A; IV.D | matches | none | medium (raised to reading list: main outside context for the novelty claim) |
| [10] Price et al. (per record), AVS Quantum Sci. 8, 036802 (2026), doi:10.1116/5.0332825 | Prior α-Ta(111) on c-sapphire; Tc values; lattice parameter | Intro p. 2–3; III.A; IV.A; IV.D | title matches; paper's entry lacks authors and year | none | medium |
| [5] Alegria et al., Appl. Phys. Lett. 123, 062601 (2023), doi:10.1063/5.0157654 | TLS loss vs (110) defect density; motivation; (110) at 500 °C | Intro p. 2–4 | matches; duplicated as [78] | none | low |
| [72] Featherston & Neighbours, Phys. Rev. 130, 1324 (1963), doi:10.1103/physrev.130.1324 | Source of elastic constants used for the elastic-energy argument | IV.A | matches | none | medium |
| [46] Arblaster, J. Phase Equilib. Diffus. 39, 255 (2018), doi:10.1007/s11669-018-0627-2 | Source of Tₘ = 3290 K | Intro; II.A | matches | none | low |
| [43] Anders, Thin Solid Films 518, 4087 (2010), doi:10.1016/j.tsf.2009.10.145 | Framework for the map axes | Intro; III.C | matches | erratum on record (doi:10.1016/j.tsf.2024.140574) | low |
| [44] Barna & Adamik (1998); [45] Petrov et al. (2003) | Structure-zone framework, grain-boundary mobility | Intro; III.C; IV | match | none | low |
| [70] Vitos et al., Surf. Sci. 411, 186 (1998) | (110) lowest surface energy in bcc | III.C | matches | none | low |
| [61] de Keijser et al. (1982) | Basis of single-line Voigt method | II.B.3 | matches | none | medium (method) |
| [23] Arakcheeva et al. (2002) | β-Ta lattice parameters for reference pattern | II.B.2 | matches | none | low |
| [58] NIST XCOM / Seltzer (1995) | μ/ρ for absorption correction | II.B.2 | not checked (no DOI) | — | low |
| [50] PowderCell; [49] Fityk | Software | II.B | not checked | — | low |

Background, low priority (record checked where an identifier was found): [1], [3], [4], [7], [8], [9], [14], [15], [18], [25], [26], [27], [28], [29], [35], [36], [42] match on title; [8], [9], [15], [18], [26], [27], [36] have no authors/year in the paper's entry; [28] has no year. [2], [11], [13], [16], [17], [19]–[22], [24], [30]–[32], [37]–[41], [48], [51]–[57], [59], [60], [62]–[67], [69], [71], [73]–[77] not checked (no identifier given, background).

### Incomplete or placeholder citations

- Every figure reference in Sec. III is "Error! Reference source not found." (broken cross-references; 12 instances).
- Eq. (2) is cited to "[8,14,17–19]" (qubit, oxide and Ta-film papers, none about Scherrer/strain relations); microstrain units to "[9,18,19]"; single-line size uncertainty to "[20]" (a 1972 paper on RF-sputtered Ta films). These appear to be stale numbers from another reference list.
- Intro p. 3 cites "[1]" (Abadias et al., elastic properties) for α-Ta(110) films grown at 1150 °C; Sec. IV.A cites [12] for the same films. [12] is the correct source (opened in this run).
- Sec. IV.A cites "[36]" (ion-energy effects in sputtered Ta, 1997) for "(110)-oriented films grown at 500 °C"; the intro cites [5] for this.
- Intro p. 3 cites [29] (MBE on a-plane sapphire) for growth "on Al₂O₃(0001) by molecular beam epitaxy below 20 K"; the title of [29] says a-plane sapphire, and [11] is likewise a-plane. Not opened; flagged as a likely mismatch.
- Duplicates: [34] = [68]; [5] = [78].
- [63] and [64] are listed but never cited in the text.
- Many entries are URLs with session tokens ("casa_token") and no authors or year: [8]–[11], [14], [15], [18], [19], [26], [27], [30], [36], [52], [57], [63], [69], [71], [75].

### Relevant work not cited

- S. Gnanarajan, S. K. H. Lam, A. Bendavid, "Coexistence of epitaxial Ta(111) and Ta(110) oriented magnetron sputtered thin film on c-cut sapphire," J. Vac. Sci. Technol. A 28, 175 (2010), doi:10.1116/1.3276801. Its abstract (opened in this run via OpenAlex) reports that base pressure selected between (111) and (110) orientation of sputtered Ta on c-sapphire. A reader would expect it to be discussed alongside the claim that no growth variable had been shown to switch the orientation, and alongside the residual-gas explanation for literature variation. (Cited by [6] and [12], both opened in this run.)

### Reading list for Phase 4 (provisional; fixed in Phase 2)

[47], [12], [6], [33], [68].
