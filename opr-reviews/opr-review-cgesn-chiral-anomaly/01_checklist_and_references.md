# Phase 1: Checklist and reference triage

No sub-agent tool was available in this session, so Part A was written by the main agent (see `07_verification.md`).

## Part A: Checklist

### Cards selected

- Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.
- `references/checklists/physics/condensed-matter/topological-semimetals.md` (CL-TOPOLOGICAL-SEMIMETALS): the paper reports NLMR and PHE attributed to the chiral anomaly.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): resistivity, Hall, magnetoresistance.
- `references/checklists/physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): WAL fits (items 4 only; items 1–3 and 5–7 on plateaus, interference, nonlocal, Coulomb blockade and shot noise dropped as not applicable).
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): CVD-grown films; items 1, 4, 5, 7 kept; items 2 (thickness given in Table 1, method not stated, kept as minor), 3 (no in situ monitoring claims), 6 (no claims resting on interface sharpness) and 8 (no ALD) dropped except 2.
- `references/checklists/physics/condensed-matter/composition-analysis.md` (T-COMPOSITION-ANALYSIS): RBS, SIMS for Sn and C; items 1, 4, 5 kept; items 2, 3 (solution/plasma methods) and 6–7 partly (6 kept) dropped.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Lu–Shen, 3D HLN and angular fits; items 1, 2, 4, 6, 7 kept; items 3, 5, 8 dropped (no weighting claims; no model-preference claim beyond "consistent"; no instrument resolution issue).
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one film per composition, extra devices in SI-5; items 1, 2, 3 kept; 4–7 dropped (no ageing claims, no interlaboratory comparison of values, no round robin), except that SI-5's "independently verified in three laboratories" is covered by item 2.

Techniques used without a card: electrochemical capacitance–voltage profiling (ECV); HR-TEM is covered only by the electron-microscopy card, which was not selected because the paper rests nothing beyond "high crystalline quality" on one image (recorded as P-29 below, ad hoc, no benchmark needed). Angular PHE/AMR analysis is covered by the topological-semimetals and transport cards.

Not selected: T-XRD (XRD used only for Sn content, covered by composition), T-CRYOGENICS (no measurement below 4 K in the main text; 1.5 K in SI-5 only, qualitative).

### Checklist

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available with an identifier? | C-AVAILABILITY 1 | Data statement p. 17 |
| P-2 | Is the analysis (fits, angular decomposition) described well enough to redo? | C-AVAILABILITY 2; C-PROCESSING 1 | Methods pp. 15–17; Fig. 3e–g |
| P-3 | Do C_W, Δρ amplitudes, ratios and crossover angles/temperatures carry uncertainties? | C-UNCERTAINTY 1–2 | Figs. 2d, 2f, 3c, 4b |
| P-4 | Is the field/angle calibration (misalignment) described and propagated? | C-UNCERTAINTY 3 | Methods p. 16 |
| P-5 | Is there a control where the effect should be absent, and is it a like-for-like control? | C-CONTROLS 1 | C0 throughout |
| P-6 | Is each ordinary alternative to the chiral anomaly tested by a measurement, not only argued? | C-CONTROLS 3; CL-TOPOLOGICAL-SEMIMETALS 3 | SI-4 |
| P-7 | Is the evidence for the tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H3, H5, H6, H9 |
| P-8 | Is there an independent kind of measurement (spectroscopy, band structure) for the topological interpretation? | C-EVIDENCE 2 | Throughout |
| P-9 | Are abstract and conclusions stated no more strongly than the results? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-10 | Does each quantity have the same value wherever it appears (Sn content, n3D, dimensions, lφ)? | C-CONSISTENCY 1 | Table 1, Table 2, SI-4, SI-5 |
| P-11 | Can derived numbers (B0, Bcyc, ratios) be recomputed? | C-CONSISTENCY 2 | SI-4.1, SI-4.2, Fig. 3, 4 |
| P-12 | Do the figures show what the text says (channel decomposition, saturation, 25–40 K)? | C-CONSISTENCY 3 | Figs. 3, 4 |
| P-13 | Is the number of devices per result stated and is the unit of replication clear? | C-STATISTICS 1; T-REPRODUCIBILITY 1–2 | One film per composition; SI-5 |
| P-14 | Are fit-range choices and representative-device choices disclosed? | C-STATISTICS 3; T-MODEL-FITTING 6 | SI-2 p. 21 |
| P-15 | Does the paper show where Dirac/Weyl nodes lie relative to the Fermi level, and any trivial pockets? | CL-TOPOLOGICAL-SEMIMETALS 1 | Fig. 1a (schematic), p. 4 |
| P-16 | Are current jetting and other NLMR origins excluded, and does the effect follow the expected field, angle (cos²) and Fermi-level dependence? | CL-TOPOLOGICAL-SEMIMETALS 3 | SI-4, Figs. 2, 3 |
| P-17 | Which contacts were used, are contacts ohmic, which excitation was used? | T-TRANSPORT 1, 6 | Methods p. 15 |
| P-18 | How was R converted to ρ (geometric factor, thickness of conducting layer), and does that apply to both ρxx and ρxy? | T-TRANSPORT 2 | Methods; Fig. 3 |
| P-19 | How was the Hall signal separated from offsets and misalignment, and is raw data shown? | T-TRANSPORT 3 | Eqs. 3, 10–11 |
| P-20 | Is the single-carrier Hall model tested and is the sample uniform in depth? | T-TRANSPORT 4 | SI-1, Fig. S1c |
| P-21 | Is current uniformity shown, and do results hold for different contact pairs? | T-TRANSPORT 5 | SI-4.2 |
| P-22 | Is the WAL formula's regime (3D, diffusive) shown to apply, which parameters were free, and do alternative readings of the prefactor exist? | T-QUANTUM-TRANSPORT 4; T-MODEL-FITTING 1–2 | Eq. 1, Eq. 7, Fig. S3 |
| P-23 | Are the fitted parameters C_W and lφ individually determined (correlations), with residuals shown? | T-MODEL-FITTING 2, 4, 7 | Figs. 2, S3 |
| P-24 | Are growth conditions sufficient to repeat? | T-THIN-FILM-GROWTH 1 | Methods p. 14 |
| P-25 | Was the composition measured on the films measured, with suitable standards (SIMS for C)? | T-COMPOSITION-ANALYSIS 1, 4, 5 | Table 1 |
| P-26 | Is strain measured for the films on which strain-related statements rest? | T-THIN-FILM-GROWTH 5 | p. 4 |
| P-27 | Is the measured signal shown to come from the film and not the Ge buffer/substrate? | T-THIN-FILM-GROWTH 7 | All transport |
| P-28 | Are the carrier-density depth profiles consistent with a uniform film (ECV vs Hall)? | T-COMPOSITION-ANALYSIS 6; T-TRANSPORT 4 | Fig. S1c, Table 2 |
| P-29 | Does one HR-TEM image of C12 support "high crystalline quality" for C6 too? | ad hoc (no benchmark needed: a matter of sampling logic) | Fig. 1b |
| P-30 | Is the composition dependence separated from co-varying doping and Sn content? | T-REPRODUCIBILITY 3; C-CONTROLS 1 | Fig. 2d, Table 1, Table 2 |
| P-31 | Do replicate devices come from independent growths, and do they reproduce PHE/angle data or only NLMR? | T-REPRODUCIBILITY 2 | SI-5 |
| P-32 | Are the AMR and PHE amplitudes equal as Eq. 2 requires, and if not, is the discrepancy explained? | ad hoc; benchmark Burkov 2017 [6] and Nandy et al. 2017 [7], both deep-dived in Phase 4 | Fig. 3, Fig. 4b |
| P-33 | Are the comparisons with other materials (C_W, PHE magnitude, angular persistence) quantitative? | T-REPRODUCIBILITY 6 | pp. 7, 10 |

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` was run once on all 87 references, with DOIs found by Crossref bibliographic search (the paper prints no DOIs). Result: 84 match, 3 mismatch; no correction, expression of concern or retraction was reported on any record. Further form errors found by hand are listed below.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] Burkov, PRB 96, 041110(R) (2017) | Theoretical basis of Eq. 2, PHE field dependence, parallel-channel argument | pp. 1, 10, 16 | matches (doi:10.1103/PhysRevB.96.041110) | none | high |
| [7] Nandy et al., PRL 119, 176804 (2017) | Theoretical basis of PHE as chiral-anomaly signature | pp. 1, 10 | matches (doi:10.1103/PhysRevLett.119.176804) | none | high |
| [8] Ma et al., PRB 99, 115121 (2019) | Orthogonal-channel enhancement from Berry curvature | pp. 1, 10, 11 | matches (doi:10.1103/PhysRevB.99.115121) | none | medium |
| [48] Liang et al., PRX 8, 031002 (2018) | Current jetting tests; parametric-plot method adapted for Fig. 4d,e; AMR contamination | pp. 9, 13, 16; SI-4.2 | matches (doi:10.1103/PhysRevX.8.031002) | none | high |
| [64] Lu & Shen, PRB 92, 035203 (2015) | Basis of the fitting model Eq. 1 | Methods p. 15; SI-2 | matches (doi:10.1103/PhysRevB.92.035203) | none | medium |
| [66] Lu & Shen, Chin. Phys. B 25, 117202 (2016) | Basis of the fitting model | Methods; SI-2 | matches | none | medium |
| [39] Nakamura et al., Nat. Commun. 11, 1161 (2020) | 3D WAL model (Eq. 7) | pp. 7, 9, 15; SI-2 | matches (doi:10.1038/s41467-020-14900-1) | none | medium |
| [14] Shu et al., ACS AMI 13, 29960 (2021) | Cited only for spin coherence in GeSn, but titled "Negative magnetoresistance in the GeSn strip": bears on "absent in the reference GeSn" | p. 2 | matches (doi:10.1021/acsami.1c06904) | none | high (possible counter-evidence to a headline) |
| [54] Kokado et al., JPSJ 81, 024705 (2012) | Sole support for "exceeding by several orders of magnitude the values expected from spin dependent scattering in ferromagnetic systems" | p. 10; SI-4.4 | matches (doi:10.1143/JPSJ.81.024705) | none | high (sole support for a claim used to exclude magnetism) |
| [35], [36], [40], [41] | C_W "comparable to that reported for established topological semimetals" | p. 7 | all match | none | medium; [40] Huang et al., PRX 5, 031023 (2015) chosen for deep-dive as the canonical one |
| [33], [44] | Angular persistence comparable to Cd3As2, Na3Bi | p. 9 | match | none | medium |
| [46] Andreev & Spivak, PRL 120, 026601 (2018) | NLMR has non-topological origins | p. 9; SI-4 | matches | none | medium |
| [47] Yoshida, JAP 51, 4226 (1980) | Current jetting | p. 9; SI-4.2 | matches (doi:10.1063/1.328236) | none | low |
| [69] Goswami et al., PRB 92, 075205 (2015) | Quantum-limit NLMR alternative (Eq. S15) | SI-4.1 | matches | none | medium |
| [85]–[87] | Impurity-conduction NLMR alternative | SI-4.6 | [85] matches; [86] mismatch: first author printed "Serneelius" (record: Sernelius); [87] matches | none | medium |
| [15], [16], [17], [22] | Predicted topological phases in GeSn (motivation) | pp. 2, 3, 4 | match ([16] doi:10.1063/1.5037121; [22] doi:10.1016/j.mattod.2025.03.017) | none | medium |
| [20] Concepción et al., Adv. Mater. 37, 2506919 (2025) | Growth, strain, C substitutionality, Sn promotion | pp. 3, 4, 14 | matches (doi:10.1002/adma.202506919) | none | medium |
| [23]–[26], [30] | Band-anticrossing picture for C in Ge | pp. 3–4 | match | none | low (motivation; Fig. 1a is a schematic) |
| [13], [31], [32] | Previous GeSn magnetotransport shows positive MR | p. 7 | match ([13] doi:10.1002/aelm.202400565) | none | medium |
| [55]–[60] | Residual orbital PHE in non-ideal measurements | p. 11 | match | none | low |

### Background (low priority)

[1]–[5], [9]–[12], [18], [19], [21], [27]–[29], [34], [37], [38], [42], [43], [45], [49]–[53], [56]–[63], [65], [67], [68], [70]–[84]: records match except [29] (mismatch: year printed 2024, record 2025), [76] (mismatch: first author printed "Bater", record Baxter). Form errors found by hand on matching records: [21] gives "389:6767" (6767 is the issue; pages 1342–1346); [68] gives "7:12" (issue 12; pages 1879–1885); [11] misprints an author name ("Concepciń", "Grẗzmacher"); [37] year printed 2014, record 2015 (online 2014).

### Incomplete or placeholder citations

None as "[ref]". Internal cross-references are inconsistent: the Methods cite "Table 2" for compositions that appear in Table 1; SI-1.1 cites "Table 2" correctly. SI-4.1 cites Table 2 for "n > 10¹⁸ cm⁻³" with wrong units in the following sentence.

### Relevant uncited work

- N. P. Ong and S. Liang, "Experimental signatures of the chiral anomaly in Dirac–Weyl semimetals", Nat. Rev. Phys. 3, 394 (2021), doi:10.1038/s42254-021-00310-9 (preprint arXiv:2010.08564). A review of exactly the experimental criteria (current jetting, need for field-steering/voltage-pair tests, Fermi-level dependence) that the paper says it meets; a reader would expect it. It is the benchmark of card CL-TOPOLOGICAL-SEMIMETALS item 3 and is read in Phase 4.

## Reading list (fixed in Phase 2)

High: [6], [7], [48], [14], [54]. Added in Phase 2 as main outside support for a headline claim: [40] (C_W comparison), [64] (fit model behind C_W). Uncited benchmark: Ong & Liang 2021.
