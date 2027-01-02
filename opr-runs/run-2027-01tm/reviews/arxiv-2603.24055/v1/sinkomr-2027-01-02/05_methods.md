# Phase 5: Methods

## Topic 1: XMCD-STXM imaging and field state

**What the paper does.** Element-specific imaging at Fe L3 of a transferred film, 8 µm fields, 40 nm step, at 75, 120, 165 K, nominal ZFC then a field sweep (pp. 6-7, 24).

**What standard practice requires.** A verified zero field and comparison of ZFC, remanent and field-cooled states, as in [C-003].

**Assessment.** Sound: direct, element-specific imaging of a transferred MBE film over a thickness-resolved field of view with a full reversal sweep. Gap: no residual-field value; ZFC states are strongly net-magnetised; no remanent images; one field of view, apparently one membrane and one cool-down per temperature.

**Claims affected.** B-01, B-11, B-12, C-05.

**What would close it.** Measured residual field, degaussing, repeats, 0 mT images after saturation.

## Topic 2: Segmentation and statistics

**What the paper does.** Median blur, non-local-means, per-image threshold by eye, connected components (pp. 10, 25).

**What standard practice requires.** Stated parameters, a null image and robustness to parameters (reviewer's judgement, unverified).

**Assessment.** Gap: no parameters or null test in the main text (S.I.VII-IX unavailable), no counts or densities; statistics only for n = 1-3.

**Claims affected.** B-02, B-03, B-08, B-09.

**What would close it.** Publish raw images and code; run the pipeline on saturated frames.

## Topic 3: Controls

**What the paper does.** Varies temperature and fold number of one film.

**What standard practice requires.** A sample without the claimed cause.

**Assessment.** Gap. No FGT without Bi2Te3; exfoliated-flake literature differs in many other respects and itself contains zero-field bubbles [C-001, C-002].

**Claims affected.** C-04, D-10.

**What would close it.** MBE FGT of equal thickness and composition without Bi2Te3; composition by EELS or XPS.

## Topic 4: First-principles calculations

**What the paper does.** LDA, VASP and FLEUR, 4 FGT layers on 5 QL Bi2Te3, a = 4.00 Å (p. 25).

**What standard practice requires.** A cell consistent with the measured structure, or a stated strain study [C-005].

**Assessment.** Sound: layer-resolved moments and DMI are shown. Gap: about 7 % compression of Bi2Te3 relative to [C-005]; lattice constant chosen by agreement of anisotropy; no K values; loose forces; no convergence tests.

**Claims affected.** D-03, D-05, D-12.

**What would close it.** Larger commensurate cell or strain series; K and D with and without Bi2Te3.

## Topic 5: Micromagnetic simulations

**What the paper does.** A-K map at D = 0.16 mJ/m² and field sweeps at three D (pp. 13-15).

**What standard practice requires.** Full input parameters, as in the methods of [C-003].

**Assessment.** Gap: no micromagnetic methods at all in the Methods section; no D = 0; initial state not as described; σ(Mz) follows the mean magnetisation.

**Claims affected.** D-04, D-06, D-07, D-08, D-10, D-11.

**What would close it.** Publish input files; add D = 0; classify morphology quantitatively.

## Topic 6: Data and code availability

**What the paper does.** Promises a Zenodo deposit on acceptance (p. 26).

**What standard practice requires.** An accessible identifier.

**Assessment.** Gap: nothing is available for this version, and the supplement is not in the arXiv posting.

**Claims affected.** D-05 and all claims resting on S.I.

**What would close it.** Post the supplement, data and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | independent evidence for headlines | departs | B-01, C-04 |
| P-2 | matched instrument comparisons | departs | A-03 |
| P-3 | regions correctly described | departs | A-04 |
| P-4 | zero field and history verified | departs | B-11, C-05 |
| P-5 | all claimed conditions shown | departs | B-02, B-07 |
| P-6 | counts, resolution, parameters | departs | B-08, B-09, B-12 |
| P-7 | alternatives tested | departs | B-05, C-04 |
| P-8 | prior work faithfully reported | departs | C-01 |
| P-9 | figures show what text says | departs | A-02, D-07 |
| P-10 | null test of segmentation | departs | B-08 |
| P-11 | control without Bi2Te3 | departs | C-04 |
| P-12 | realistic DFT cell | departs | D-03 |
| P-13 | reference without interface | not enough detail to tell | D-05, D-10 |
| P-14 | micromagnetic inputs and D = 0 | departs | D-07, D-10 |
| P-15 | data and code available | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
