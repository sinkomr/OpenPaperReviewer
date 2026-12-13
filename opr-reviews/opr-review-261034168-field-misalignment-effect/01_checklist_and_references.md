# Phase 1: Checklist and reference triage

Phase 1 was done in the main agent: no sub-agent tool was available in this run.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): all data are four-probe and Corbino resistance and magnetoresistance.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): MBE FeSe films of 1–3 UC with a 10 UC FeTe capping layer; the signal is attributed to the FeSe layer.
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper reports Tc^onset and Tc^zero and relies on the anisotropy of critical fields; only items 1, 4 and 5 apply (the superconductivity of FeSe/STO itself is not a claim of the paper).
- `references/checklists/physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): only item 8 (broken rotational symmetry) applies, because the paper's framing and its "intrinsic" twofold term concern rotational symmetry breaking.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): the Fig. 4 fit carries the quantitative claims (θfield, θsample, vanishing twofold amplitude).
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): the claims rest on the orientation of the field at the sample.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): the remounting control rests on one sample remounted once; lineshapes are compared across four samples.

Considered and not selected: T-STM-STS (one topographic image in Fig. 1(a), on a different substrate, carries no claim beyond flatness), T-CRYOGENICS-THERMOMETRY (no data below 4 K carry a claim; temperature consistency between data sets is covered by P-3 and P-38), T-LOW-NOISE-ELECTRONICS (signals are not near the noise floor except in Fig. S5, covered by P-20).

Dropped items: T-TRANSPORT 3 and 4 (no Hall data or carrier densities); T-THIN-FILM-GROWTH 3 (no RHEED claim), 4, 5, 6, 8 (no composition, strain, interface or ALD claims); CL-SUPERCONDUCTIVITY 2, 3, 6 (no magnetization, heat-capacity or phase-identity claims); CL-EXOTIC-GROUND-STATES 1–7; T-MODEL-FITTING 5 and 8 (no model-comparison test or instrument-response issue); T-SAMPLE-ENVIRONMENT 1, 3, 4 (no low-field, hysteresis or strain-cell claims); T-REPRODUCIBILITY-ACROSS-SAMPLES 6, 7.

Technique without a card: angle-resolved in-plane magnetoresistance with a mechanical rotator, and the treatment of field misalignment in it. Ad hoc items AH-1 to AH-4 cover it.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement, p. 11 |
| P-2 | Is analysis code available, or the fit described well enough to redo? | C-AVAILABILITY 2 | Fig. 4 fit |
| P-3 | Does each quantity have the same value throughout? | C-CONSISTENCY 1 | Tc values of sample 1 (Fig. 1(b) vs Fig. S2); sample 1 thickness; R values in Fig. S4(a) vs S4(b) vs Fig. 4(a) |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | θ(φ) range from θfield, θsample; Eq. (1) derivation |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2(b)–(e), 4(a) "double-dip" at T ≤ 20 K |
| P-6 | Do separate measurements show different data? | C-CONSISTENCY 4 | Fig. 4(a) vs Fig. S4(b) (same sample, same temperatures) |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Remounting of sample 3; above-Tc curves |
| P-8 | Protection against expectation (choice of shown samples and curves)? | C-CONTROLS 2 | "representative" samples |
| P-9 | Is every ordinary alternative tested by measurement? | C-CONTROLS 3 | Origin of single/double dip; origin of twofold term |
| P-10 | Is evidence in proportion to the claims? | C-EVIDENCE 1 | Headline interpretation (tier 2) |
| P-11 | More than one independent kind of measurement per headline claim? | C-EVIDENCE 2 | Misalignment angles only from fit |
| P-12 | Abstract and conclusions matched to results? | C-EVIDENCE 3 | Abs-4 to Abs-6; Conclusion |
| P-13 | Values beyond established limits flagged? | C-EVIDENCE 4 | none expected |
| P-14 | Every processing step described? | C-PROCESSING 1 | R(θ) input to the fit; any background subtraction or smoothing |
| P-15 | Unprocessed data shown for headline results? | C-PROCESSING 2 | Figs. 2, 4, S4 |
| P-16 | Features robust to processing choices? | C-PROCESSING 3 | Fit assumptions (quadratic vs measured R(θ), N = 2) |
| P-17 | Number of independent samples and unit of replication stated? | C-STATISTICS 1 | Samples 1–4, remount of sample 3 |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | Twofold amplitude, misalignment angles |
| P-19 | Analysis choices (representative samples, temperatures shown) disclosed? | C-STATISTICS 3 | How many samples measured in total |
| P-20 | Scatter consistent with stated measurement? | C-STATISTICS 4 | Fig. 4(a) symbols vs fit; Fig. S5 noise |
| P-21 | Uncertainty stated and how obtained? | C-UNCERTAINTY 1 | θfield, θsample, Tc values, 33° rotation |
| P-22 | Uncertainty carried through? | C-UNCERTAINTY 2 | Fit parameters |
| P-23 | Calibration described? | C-UNCERTAINTY 3 | Rotator angle calibration; thermometry between runs |
| P-24 | Terminal configuration and ohmic contacts stated? | T-TRANSPORT 1 | Methods, Fig. 1(b) inset |
| P-25 | Conversion from R to Rs and geometry given? | T-TRANSPORT 2 | Rs in Figs. 1(b), S2, S3 |
| P-26 | Current distribution uniform; independence of contact pair? | T-TRANSPORT 5 | Current along a or b axis; field-to-current angle |
| P-27 | Excitation level and frequency, and independence from them? | T-TRANSPORT 6 | All R(φ) |
| P-28 | Growth conditions given? | T-THIN-FILM-GROWTH 1 | Methods |
| P-29 | Thickness determination on the measured films? | T-THIN-FILM-GROWTH 2 | 1–3 UC |
| P-30 | Signal from the film, not substrate or capping layer? | T-THIN-FILM-GROWTH 7 | FeTe capping as parallel channel |
| P-31 | Zero resistance within stated resolution? | CL-SUPERCONDUCTIVITY 1 | Tc^zero |
| P-32 | Definition of Tc and agreement between probes? | CL-SUPERCONDUCTIVITY 4 | Tc^onset definition, Fig. 1(b) |
| P-33 | Response to field and critical-field criterion stated? | CL-SUPERCONDUCTIVITY 5 | "strong anisotropy" of critical fields |
| P-34 | Does the anisotropy arise spontaneously, not from strain, substrate, structure, twinning or geometry? | CL-EXOTIC-GROUND-STATES 8 | Twofold term at 25–30 K |
| P-35 | Model form justified and free parameters matched to data? | T-MODEL-FITTING 1 | Eq. (1)+(2) with R(θ) |
| P-36 | Correlations between fitted parameters reported? | T-MODEL-FITTING 2 | θfield, θsample, φ0, A |
| P-37 | Objective function and weights stated? | T-MODEL-FITTING 3 | Fig. 4 |
| P-38 | Residuals shown and fit quality judged? | T-MODEL-FITTING 4 | Fig. 4(a) |
| P-39 | Fixed, tied and bounded parameters stated? | T-MODEL-FITTING 6 | Shared angles across T; N = 2 |
| P-40 | How fitted uncertainties were obtained? | T-MODEL-FITTING 7 | θfield, θsample |
| P-41 | Thermal and field history between data sets stated? | T-SAMPLE-ENVIRONMENT 2 | Mountings, cooldowns for Figs. 2, 4, S4 |
| P-42 | Atmosphere and exposure between mountings stated? | T-SAMPLE-ENVIRONMENT 5 | Remounting (ex situ, capped film) |
| P-43 | Yield and best vs typical specimen stated? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | "representative" samples |
| P-44 | Independent preparations? | T-REPRODUCIBILITY-ACROSS-SAMPLES 2 | Samples 1–4 |
| P-45 | Variation related to measured sample properties? | T-REPRODUCIBILITY-ACROSS-SAMPLES 3 | Sample 1 (3 UC) vs others (1 UC) |
| P-46 | Preparation and handling details? | T-REPRODUCIBILITY-ACROSS-SAMPLES 4 | Mounting method |
| P-47 | Ageing and sample history between measurements? | T-REPRODUCIBILITY-ACROSS-SAMPLES 5 | Sample 4 before/after remounting (Fig. S4(b),(c)) |
| AH-1 | Is the misalignment measured or bounded independently of the R(φ) fit (for example by a polar scan at several azimuths, a two-axis map, or a Hall or field sensor), so the fitted angles can be checked? | ad hoc; benchmark C-002 (two-axis mapping of the canting angle) | θfield, θsample |
| AH-2 | Is the misalignment explanation tested by a deliberate change of geometry whose predicted outcome differs from that of an intrinsic anisotropy (remounting with a known rotation, or intentional canting)? | ad hoc; benchmarks C-001 (remount with 45° in-plane rotation), C-003 (intentional 7–9° canting) | Fig. 2(d),(e) |
| AH-3 | Is the dependence on the angle between field and current separated from the dependence on the angle between field and crystal axis (several current directions, or a Corbino geometry)? | ad hoc; benchmark C-005 (anisotropy tied to a crystal axis across samples) | Twofold term; Fig. S5 |
| AH-4 | Is the model fitted to the remounting control itself, with the fitted angles changing as the remount predicts? | ad hoc; benchmark C-001 (fit with a fixed misalignment angle) | Sample 3 |

No user concerns (standard review).

AH items whose benchmark source has been opened (C-001, C-002, C-003, C-005, full text) are verified; none is unverified judgement.

## Part B: Reference triage

The record of every reference with an identifier was checked with `scripts/verify_citations.py` on DOIs found through Crossref: 30 of 30 references (all except [30], the Supplemental Material link) match their records; no correction, expression of concern or retraction was reported on any of them.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [13] Li et al., Phys. Rev. Mater. 5, 034802 (2021) | Sole citation for the statement that a previous study ascribed in-plane anisotropy in FeSe/STO to an out-of-plane field component; one of several for the misalignment problem | p. 2; p. 9 | matches | none found | high (direct precedent for the headline interpretation) |
| [14] Wan et al., Nature 619, 46 (2023) | Basis for the description of two-axis alignment and the "30 times" comparison; one of several for misalignment sensitivity | p. 2; p. 9 | matches | none found | high (comparison underlying the significance claim) |
| [15] Hamill et al., Nat. Phys. 17, 949 (2021) | Example of a study ruling out misalignment by estimating an angle; one of several for the misalignment problem | p. 2; p. 9 | matches | none found | medium |
| [24] Zhang et al., Chin. Phys. Lett. 31, 017401 (2014) | Sole citation for the strong anisotropy between out-of-plane and in-plane critical fields of FeSe/STO, the premise of the model | p. 6 | matches | none found | high (premise of the argument) |
| [11], [12] | Examples of misalignment ruled out by angle estimates | p. 2; p. 9 | matches | none found | medium |
| [16], [17] | Misalignment sensitivity in layered superconductors (one of several) | p. 2; p. 9 | matches | none found | low |
| [23], [31] | Superconductivity localized in the first UC | p. 4 | matches | none found | low (background for interpretation) |

Background, low priority, all records matching and no notices: [1]–[10], [18]–[22], [25]–[29].

[30] is the Supplemental Material (supplied, pp. 15–22 of the PDF).

### Incomplete or placeholder citations

None found. All 31 numbered references have entries.

### Relevant work not cited

- Wan et al. [14] already gives, in its Methods, an analytic expression for the angle between field and sample plane during azimuthal rotation of a canted sample, θ(φ, θ0) = arctan[tan γ · cos(φ + Φ2)] − (θ0 + Φ1) (C-002). The paper cites [14] only for the two-axis procedure; a reader would expect the paper's own geometric model (Eq. (1)) to be compared with it. This is cited work used incompletely, not uncited work.
- The FeTe capping layer: parent FeTe has antiferromagnetic order (C-006, abstract only). A reader would expect the paper to consider whether the metallic FeTe capping layer contributes a parallel channel with its own anisotropic magnetoresistance, in particular for the twofold signal above Tc^onset. No specific source on the in-plane AMR of thin FeTe was opened, so this is recorded as a question for Phase 3, not a citation gap.
