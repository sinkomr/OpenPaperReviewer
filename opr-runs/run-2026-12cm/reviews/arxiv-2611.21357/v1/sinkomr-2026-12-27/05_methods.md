# Phase 5: Methods deep-dive

## Topic 1: Mounting and cryo-PFIB preparation

**What the paper does.** Folded Cu tape holds the electrode upright on a clip puck; lift-out from the edge, Si-post attachment, Cr fill-in, rectangular milling, Cr coating (Figs. 2-5, 8).

**What standard practice requires.** A documented, repeatable sequence; success rates help adoption.

**Assessment.** Sound as a demonstration: parameters (kV, currents, tilts, pattern sizes) are given in detail. Gap: number of attempts, fractures and successful runs is not reported.

**Claims affected.** A-01, A-04, A-05, D-01.

**What would close it.** A table of specimens prepared, transferred, run and fractured.

## Topic 2: Freezing and atmosphere

**What the paper does.** Freezes outside the glovebox on an LN2-cooled Cu block; mounts in N2 glovebox; vacuum cryo-transfer (Sec. 2.2, 3.1).

**What standard practice requires.** Protection from air and frost, or a measure of their effect. Ref. 4 reports frost build-up with this freezing method [C-003].

**Assessment.** Gap. Water-type ions make up about 40 % of the ionic species (Fig. S7b). Elemental counts give C:O about 0.48; the as-mixed electrolyte gives 41.8/37.0 = 1.13, and Kim et al. measured 1.07 on frozen LiPF6 carbonate electrolyte [C-001].

Calculation of the expected composition per litre (1:1 v/v, volume change ignored): EC 0.5 L x 1.32 g/cm3 / 88.06 g/mol = 7.50 mol; EMC 0.5 L x 1.006 g/cm3 / 104.1 g/mol = 4.83 mol. C = 3x7.50 + 4x4.83 = 41.8; O = 3x7.50 + 3x4.83 = 37.0; H = 4x7.50 + 8x4.83 = 68.6; Li = P = 1; F = 6 (mol). The densities and molar masses are standard handbook values from reviewer knowledge. Measured (Fig. S7a, bar readings, about 5 %): C 76,000, O 158,000, Li 50,000, P 1,009, F 12,000. So Li:P is about 50 (expected 1), F:P about 12 (expected 6), C:O about 0.48 (expected 1.13). Graphite or Cu in the volume would raise C, not lower it. Excess O and H are compatible with water; excess Li with migration or segregation. Li:F is about 4 where LiPF6 gives 0.17. Neutral losses, molecular-ion dissociation and incomplete ranging can bias APT compositions of frozen organics, so these ratios flag a problem rather than measure its size. The paper does not discuss any of this.

**Claims affected.** A-02, A-03, B-01, B-06, C-08.

**What would close it.** Freeze under Ar; a cryo blank of electrolyte; report the composition against stoichiometry.

## Topic 3: Mass-spectrum assignment

**What the paper does.** Ranges one dataset in Table S1; labels a few peaks in Fig. 9a.

**What standard practice requires.** A full range table per dataset, overlap and isotope checks, background treatment (unverified judgement).

**Assessment.** Gap. (i) 29 and 41-43 Da are electrolyte CxHyOz in Table S1 but appear in the pristine reference (Fig. S6b). (ii) 31 Da is called P+ (30.97) without excluding CH3O+ (31.02); separation needs a mass resolving power of at least 31/0.044, about 700, and none is reported. (iii) Fig. 9a labels 14 Da as Si. Si2+ isotopes are 92.2 % at 14.0, 4.7 % at 14.5 and 3.1 % at 15.0 Da (standard isotope abundances); a 14 Da height of about 100 predicts about 5 counts at 14.5 Da, where none is visible (floor 1-2). N+ (14.00) or CH2+ (14.02) fit at least as well. This is a weak test at these counts. Si would also have to come from the post, several um below the apex. (iv) Cu has no entry in Table S1. (v) Fig. 9a has peaks at 29, 31, 33, 45 Da with no assignment. The 6 Da peak in the reference is compatible with C2+ (doubly charged C).

**Claims affected.** B-01, B-08, C-04.

**What would close it.** Range files and labelled spectra for all three datasets.

## Topic 4: Reconstruction and phase identification

**What the paper does.** IVAS reconstruction; contour maps of "relative concentration"; shank-angle mode for the dendrite.

**What standard practice requires.** Stated reconstruction parameters and, for multiphase needles, a check against imaging.

**Assessment.** Gap. No parameters; "relative concentration" undefined (Fig. 9c reads about 1.0 for Li despite water ions in the spectrum), and the map scales differ (0-1 and 0-0.5). Phases are identified from the maps alone. The Cr-rich region is attributed to a fill-in far outside the analysed depth; candidates nearer the apex are the protective and coating Cr. The detector map (Fig. 6a) has a strong side-to-side gradient, so lateral positions may be distorted.

**Claims affected.** A-07, B-03, B-07, B-08, B-09, C-05.

**What would close it.** Parameters, 1D profiles with counts, and SEM or TEM of each needle before and after the run.

## Topic 5: Controls and replication

**What the paper does.** One wetted specimen, one dendrite specimen, one pristine graphite reference prepared warm in air.

**What standard practice requires.** A matched blank; more than one specimen before chemical interpretation.

**Assessment.** Gap for the chemical interpretation; adequate for feasibility of preparation.

**Claims affected.** B-02, B-01, C-07, C-08.

**What would close it.** Cryo-prepared dry electrode and bulk-electrolyte blanks; replicates.

## Topic 6: Data availability and reporting

**What the paper does.** Says the data are in the article and SI.

**What standard practice requires.** Raw APT files and range files.

**Assessment.** Gap: none deposited. No uncertainties on counts or compositions. Small slips: Fig. 1b label "Freezing in LN2" against a cold block in the text; an incomplete sentence about formation (p. 18).

**Claims affected.** none beyond the above.

**What would close it.** Deposit the raw files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Raw data available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 3, 4 |
| P-3 | Uncertainties on counts | departs | Topic 6 |
| P-4 | Calibration described | departs | Topic 4 |
| P-5 | Matched controls | departs | B-02; Topic 5 |
| P-6 | Alternatives measured | departs | B-04, C-08 |
| P-7 | Processing parameters | departs | Topic 4 |
| P-8 | Evidence proportionate | complies for preparation, departs for chemistry | D-01, C-08 |
| P-9 | More than one technique | departs | B-07, C-08 |
| P-10 | Consistency across sections | departs | A-02 |
| P-11 | Figures match text | departs | B-03, A-07 |
| P-12 | Number of specimens stated | departs | Topic 1 |
| P-13 | Frost and air protection | departs | A-02, A-03; Topic 2 |
| P-14 | Overlaps and isotopes | departs | Topic 3 |
| P-15 | Stoichiometry check | departs | Topic 2 |
| P-16 | Li migration addressed | not enough detail to tell | A-10 |
| P-17 | Origin of deposited metals | departs | B-08, B-09, C-05; Topic 4 |

## Effect on verdicts

No verdict changed.
