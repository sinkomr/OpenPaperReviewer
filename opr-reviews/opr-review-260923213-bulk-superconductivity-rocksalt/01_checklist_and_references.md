# 01 Checklist and reference triage

Phase 1 was done in the main agent (the paper is short; no card-selection sub-agent was used).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper claims bulk superconductivity from resistance, shielding, heat capacity and Hc2.
- `physics/condensed-matter/specific-heat.md` (T-SPECIFIC-HEAT): the bulk claim and γ, β rest on PPMS heat capacity.
- `physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): VSM ZFC/FC shielding fraction.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): ρ(T), Hc2 from resistance.
- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): floating-zone melt synthesis, phase purity, stoichiometry.
- `physics/condensed-matter/xrd.md` (T-XRD): synchrotron phase identification and refinement.
- `physics/condensed-matter/neutron-scattering.md` (T-NEUTRON-SCATTERING): neutron powder refinement of N occupancy.
- `physics/condensed-matter/composition-analysis.md` (T-COMPOSITION-ANALYSIS): the paper states a stoichiometry (from diffraction only).
- `physics/methods/first-principles-evidence.md` (T-FIRST-PRINCIPLES-EVIDENCE): DFT bands and phonons support the vacancy-stabilisation interpretation.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): Cp fit, GL Hc2 fit, Rietveld fits.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): claims rest on few samples with differing histories.

Techniques used without a card: Rietveld refinement of site occupancies by neutron powder diffraction is covered only partly (the neutron card is oriented to magnetic structures; items 1–3, 6–8 dropped). Ad hoc items for occupancy refinement are added below.

### Items

| ID | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the figures available? | C-AVAILABILITY 1 | All figures; no statement |
| P-2 | Is the analysis (refinement, fits) described well enough to repeat? | C-AVAILABILITY 2 | Rietveld, Cp fit, GL fit, DFT |
| P-3 | Does each headline quantity (N occupancy, Tc, γ, β, Hc2, volume fraction) carry an uncertainty with its basis? | C-UNCERTAINTY 1–2 | Table I; §III; Fig. 5 |
| P-4 | Are calibrations described (thermometry, field at sample, moment)? | C-UNCERTAINTY 3 | §II.B |
| P-5 | Is there a control in which the effect should be absent (e.g. Ar-melted La, addenda, holder)? | C-CONTROLS 1 | §II.A; §IV |
| P-6 | Was any step taken against expectation bias? | C-CONTROLS 2 | whole paper |
| P-7 | Is each ordinary alternative (FCC-La inclusions, hexagonal La, surface La, oxide/hydroxide, LaO-type phases) tested by a measurement? | C-CONTROLS 3 | §III; §IV |
| P-8 | Is every processing step described (backgrounds, normalisation, fit ranges)? | C-PROCESSING 1 | Figs. 2, 4, 5 |
| P-9 | Do features survive reasonable changes of processing choices (Cp fit range, Tc criterion)? | C-PROCESSING 3 | Fig. 4b; Fig. 5 |
| P-10 | Is the evidence proportionate; are there independent lines for each headline? | C-EVIDENCE 1–2 | H-6, H-7 |
| P-11 | Do the abstract and conclusions match the body's results in scope? | C-EVIDENCE 3 | Abstract; §V |
| P-12 | Does any value lie beyond an established limit (e.g. shielding fraction > 100%)? | C-EVIDENCE 4 | Fig. 4c |
| P-13 | Does each quantity have one value across the paper (Tc, χ²)? | C-CONSISTENCY 1 | Fig. 2, Table I, Fig. 4, Fig. 5 |
| P-14 | Can derived numbers be recomputed (12% power ratio, x from SQS, ΔC/γTc, θD)? | C-CONSISTENCY 2 | §II.A; §III |
| P-15 | Do figures show what the text says (Meissner state, bulk Cp)? | C-CONSISTENCY 3 | Fig. 4 captions |
| P-16 | How many independent samples/melts underlie each result? | C-STATISTICS 1; T-REPRO 1–2 | whole paper |
| P-17 | Is the choice of the representative sample disclosed? | C-STATISTICS 3 | Cp "multiple samples", PME exposure dependence |
| P-18 | Does resistance fall to zero with four terminals and stated floor? | CL-SC 1 | Fig. 4a, 5a |
| P-19 | Is the ZFC shielding a corrected volume fraction, and is FC interpreted with pinning in mind? | CL-SC 2; T-MAG 5–6 | Fig. 4c |
| P-20 | Is there a thermodynamic signature at Tc consistent in size with the claimed volume fraction? | CL-SC 3; T-SH 8 | Fig. 4b |
| P-21 | Is each Tc criterion stated and do probes agree on the same sample? | CL-SC 4 | Figs. 4–5 |
| P-22 | Does the transition respond to field; is the Hc2 criterion stated and compared with a bulk probe? | CL-SC 5 | Fig. 5 |
| P-23 | Is it shown that LaN, not an impurity (La polymorphs, contacts, silver paint, oxides), carries the SC, with detection limits? | CL-SC 6; T-XRD 2 | §III; §IV |
| P-24 | Sample mass, addenda and grease subtraction for Cp? | T-SH 1–2 | §II.B |
| P-25 | Lattice background and fit range for γ and β; robustness? | T-SH 7; T-FIT 1, 6 | Fig. 4b |
| P-26 | Entropy balance and ΔC/γTc vs 1.43? | T-SH 8 | Fig. 4b |
| P-27 | Sample dimensions, mass/volume normalisation and demagnetising factor for χ? | T-MAG 1, 5, 6 | Fig. 4c |
| P-28 | Contact configuration, geometric factor, excitation-dependence in transport? | T-TRANSPORT 1, 2, 6 | §II.B; Fig. 4a |
| P-29 | Growth route, phase relations and completeness of reaction reported? | T-CG 1–3 | §II.A |
| P-30 | Was composition (N content, O impurity) measured by a method suited to light elements, on the measured samples? | T-CG 5; T-COMP 1, 5, 7 | Table I; §III |
| P-31 | Which sample/batch was each measurement made on? | T-CG 8; T-REPRO 3 | all |
| P-32 | Homogeneity within the melt? | T-CG 6 | §II.A; distribution of Tc noted in §III |
| P-33 | Ageing/air exposure between synthesis and each measurement? | T-REPRO 5 | §II.B; §III |
| P-34 | Every peak assigned and purity limits stated for XRD? | T-XRD 1–2, 7 | Fig. 2a |
| P-35 | Rietveld fit quality judged beyond indices; model plausibility? | T-XRD 6; T-FIT 4 | Fig. 2 |
| P-36 | Neutron absorption and sample composition considered? | T-NEUTRON 4 | Fig. 2b |
| P-37 | Is the functional justified and convergence shown for the quantity claimed (phonon instability)? | T-FPE 1–2 | §II.D; Fig. 3 |
| P-38 | Does the structural model match the sample (vacancy content, ordering), and was the stoichiometric control run with the same supercell? | T-FPE 3, 7 | Fig. 3c–d |
| P-39 | Comparison of DFT band character with experiment (semimetal) accounts for functional error? | T-FPE 6 | §III; §I |
| P-40 | Are correlations among refined parameters (N occupancy, scale, U, absorption) reported, and is occupancy determined on its own? | T-FIT 2; ad hoc | Table I |
| P-41 | Is the GL Hc2 extrapolation model justified, with uncertainty on Hc2(0)? | T-FIT 1, 7 | Fig. 5b |
| P-42 | Ad hoc: was the N occupancy refined against data whose odd/even reflection contrast actually constrains it, and was a model with FCC-La admixture tested? Benchmark: neutron scattering lengths of La and N (NIST neutron scattering lengths table, Sears 1992). | ad hoc | Fig. 2b; Table I |
| P-43 | Ad hoc: for the polar-mode instability, is the non-analytic (Born charge) correction meaningful for a (semi)metal? Benchmark: phonopy documentation/Togo 2023 [paper ref 33]. | ad hoc | §II.D |

Dropped card items: T-NEUTRON 1–3, 5–8 (magnetic and inelastic topics; spurious-scattering item 5 is partly relevant but no feature claim rests on a weak peak); T-XRD 3–5, 8 (no claim on preferred orientation, size/strain or films); T-SH 3–6 (no first-order transition, no ac or DSC); T-MAG 2–4, 7 (no thin-film background, no ferromagnetic claim, no Curie-Weiss analysis); T-TRANSPORT 3–5 (no Hall data); T-COMP 2–4, 6 (no ICP/EPMA/SIMS used); T-FPE 4–5 (La 4f empty, nonmagnetic; SOC could matter for bands but no claim rests on it); T-FIT 3, 5, 8; T-REPRO 6–7; C-STATISTICS 2, 4; C-CONSISTENCY 4; C-PROCESSING 2.

User concerns: none (standard review).

## Part B: Reference triage

Record checks were done by Crossref bibliographic lookup followed by `scripts/verify_citations.py` on 42 references (output kept in the run's scratch directory). No correction, expression of concern or retraction was reported for any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [21] Veyssié et al., Phys. Lett. 14, 261 (1965) | Prior result: partial SC in LaN below ~1.3 K; comparison for the "first bulk" claim and rocksalt structure | §I; §IV | matches (doi:10.1016/0031-9163(65)90188-5) | none | high |
| [36] Johnson & Finnemore, Phys. Rev. 158, 376 (1967) | Source of FCC La critical field (Hc ≈ 0.11 T, "type-I") used to exclude FCC-La inclusions | §III; §IV | matches (doi:10.1103/PhysRev.158.376) | none | high |
| [22] Ziegler, Young & Floyd, JACS 75, 1215 (1953) | Hexagonal La Tc 4.8 K; La/LaN d-spacing coincidence | §I; §IV | matches (doi:10.1021/ja01101a060) | none | medium |
| [37] Smith & Luo, J. Phys. Chem. Solids 28, 569 (1967) | Hexagonal La Tc; possibly FCC La Tc 5.5–5.8 K | §IV | matches (doi:10.1016/0022-3697(67)90087-x) | none | medium |
| [38] Somenkov, Glazkov & Blanter, Phys. Met. Metallogr. 101, 159 (2006) | Anharmonicity and Debye temperatures of α/β La; basis of pairing hypothesis | §IV | matches (doi:10.1134/s0031918x06020098) | none | medium |
| [39] Kaminaga et al., JACS 140, 6754 (2018) | LaO SC (Tc quoted ≈ 6 K) comparison | §IV | matches (doi:10.1021/jacs.8b03009) | none | medium |
| [40] Wang et al., JACS 148, 13309 (2026) | Bulk LaO SC comparison | §IV | matches (doi:10.1021/jacs.6c00519) | none | medium |
| [41] Bucher et al., PRB 11, 500 (1975) | La monochalcogenide Tc 0.8–1.5 K | §IV | matches (doi:10.1103/PhysRevB.11.500) | none | low |
| [42] Young & Ziegler, JACS 74, 5251 (1952) | Earlier work "failed to detect superconductivity in LaN" | §IV | matches (doi:10.1021/ja01141a004); title compared by hand: agrees | none | medium |
| [44] Chen et al., Comput. Mater. Sci. 200, 110779 (2021) | Theory supporting instability of stoichiometric rocksalt LaN | §IV | matches (doi:10.1016/j.commatsci.2021.110779) | none | medium |
| [45] Vaitheeswaran et al., Solid State Commun. 124, 97 (2002) | Theory predicting sub-1 K SC in LaN | §IV | matches (doi:10.1016/s0038-1098(02)00481-7) | none | low |
| [34] Li, Phys. Rep. 376, 133 (2003); [35] Kostić et al., PRB 53, 791 (1996) | Paramagnetic Meissner effect from flux trapping in inhomogeneous SC | §III | both match | none | medium |
| [27] Schmehr et al., RSI 90 (2019); [28] Gomez Alvarado et al., RSI 95 (2024) | Basis of the HPLFZ method | §I; §II.A | both match | none | low |
| [15]–[20] DFT and electronic-structure studies of LaN | Background to semiconductor/semimetal debate | §I | all match (16 checked by hand: doi:10.1016/j.matchemphys.2007.09.012) | none | low |
| [29]–[33] VASP, PAW, PBE, phonopy | Basis of computational method | §II.D | all match | none | low |
| [1] Wachter (2015) | Bulk LnN metallic transport; vacancy dependence | §I; §IV | matches | none | low |

Background, low priority, record checked and matching unless named: [2]–[13], [23], [24], [26], [43]. [5] was reported as a first-author mismatch by the script, but the record's author field is "Dönni" with an encoding artefact; by hand it matches. [14] (Toth, book, "Elsevier, 2014"; the work is the 1971 Academic Press monograph) and [25] (Young, MS thesis, Georgia Tech 1950) have no identifier: not checked.

### Incomplete or placeholder citations

- The FCC-La Tc range "≈ 5.5 to 5.8 K" (§IV) carries no citation of its own.
- The statement that "Numerous nonmagnetic rocksalt transition metal nitrides are known to superconduct [14]" relies on a book with an inconsistent edition/year (2014 vs 1971 original).
- The section lettering of Methods is broken (no "C."; diffraction methods appear after "D. Computational Methods").

### Relevant work not cited

- A demagnetisation-correction reference (e.g. R. Prozorov and V. G. Kogan, Phys. Rev. Applied 10, 014030 (2018), doi:10.1103/PhysRevApplied.10.014030) would be expected given the reported 4πχ ≈ −1.15; listed in the CL-SUPERCONDUCTIVITY card's sources.
