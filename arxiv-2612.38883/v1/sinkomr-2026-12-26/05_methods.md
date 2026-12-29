# Methods deep-dive

## Topic 1: Samples, implantation and annealing

**What the paper does.** Commercial (010) β-Ga₂O₃, 400 keV ⁵⁸Ni⁺, 1×10¹⁶ cm⁻², room temperature, 7° off normal; 30 min isochronal anneals in air over 150–1200 °C (§4).

**What standard practice requires.** Each condition used in a conclusion shown with data; sample counts stated.

**Assessment.** Sound for the preparation, which is specified well. Gap: data are shown for as-implanted, 300, 700, 800, 1100 and 1200 °C only, and the number of samples and lamellae is not stated. FIB artefacts are addressed by a comparison with Ar-ion milling, which is good practice, though no comparison images are shown in the main text.

**Claims affected.** D-01, D-05

**What would close it.** State samples and lamellae per temperature and show or list the other temperatures.

## Topic 2: (S)TEM imaging and defect analysis

**What the paper does.** Several zone axes, HRTEM FFTs, [110] HAADF, overlap models and simulations (§2.1).

**What standard practice requires.** Boundary displacement and boundary plane determined separately, for example by edge-on imaging, tilting or diffraction-contrast analysis (unverified judgement, P-12).

**Assessment.** Sound: viewing along several zone axes and modelling overlap, instead of reading each contrast as a new ordered phase, is a real strength. Gap: the {100} plane is not fixed by overlap patterns, and the (001)-absence argument conflicts with the [010]β variant. Fig. 1e prints r1 and r4 both as 1/4[110] although they produce different patterns. The β view for the face-on (100) layer is written [021] in the text and [201] in Fig. 3b.

**Claims affected.** A-03, A-05, A-07, B-06, D-02

**What would close it.** Edge-on or tomographic imaging; correct the r4 label and the direction index.

## Topic 3: Symmetry averaging and image simulation

**What the paper does.** CRISP averaging; JEMS simulations (Figs. 1e, 2e; Tables S2–S4).

**What standard practice requires.** Quantitative agreement over thickness and defocus against competing models (unverified judgement, P-13).

**Assessment.** Gap: matches are judged by eye; thickness, detector angles and fit metrics are not in the main text; averaging can impose periodicity on a small region.

**Claims affected.** A-04, B-05, B-03

**What would close it.** Report simulation parameters and a residual for each competing model, with unaveraged data.

## Topic 4: DFT energies and structure

**What the paper does.** PBE relaxation of positions in fixed rectangular cells; 18 random Ga-vacancy configurations on 8a/16d; HSE06 with 32 % exchange (§4).

**What standard practice requires.** Broad configuration sampling and a common reference: ref. 31 screened 1223 structures with four cation sites [C-002].

**Assessment.** Sound: including β and α computed in the same study gives a usable scale, and the APB cell is below all 18 sampled cells. Gap: 18 random configurations without 48f/16c is a small sample; random draws are not the low-energy ordered competitors; cell relaxation is not described although a distortion is claimed; the comparison with ref. 31 lacks a common reference; Ni is not in the model. Configurational entropy is not considered, so the finite-temperature preference is not established.

**Claims affected.** C-01, C-02, C-03, C-05, F-02

**What would close it.** Relax cells, add ref. 31 low-energy structures computed identically, and report all energies relative to β.

## Topic 5: Optical absorption

**What the paper does.** Room-temperature diffuse reflectance, Kubelka–Munk, direct Tauc (§4, Fig. 2i).

**What standard practice requires.** Reference phases in the same sample form and method, stated fit range and uncertainty; ref. 37 shows bulk and film values differ for the same phase [C-001].

**Assessment.** Gap: the β reference is a film while the samples are implanted bulk crystals; no substrate control, fit window, uncertainty or sub-gap analysis. Sound: the same accessory and analysis as the reference library, which makes the comparison with its bulk values possible.

**Claims affected.** C-06, C-07, C-08

**What would close it.** Measure the unimplanted (010) crystal and a γ film beside the implanted layers.

## Topic 6: Chemical analysis of Ni

**What the paper does.** STEM-EDS maps and line profiles (§2.5, Fig. 4).

**What standard practice requires.** Quantified composition with uncertainty for a claimed stoichiometry (unverified judgement).

**Assessment.** Sound for showing Ni enrichment (Fig. 4d). Gap: no quantification in the main text and no Ni map at 1200 °C.

**Claims affected.** E-01, E-02, E-04

**What would close it.** Quantified EDS or EELS from several grains at both temperatures.

## Topic 7: Availability, references and presentation

**What the paper does.** Data statement points to the article and supplementary materials (p. 22).

**What standard practice requires.** Supplement supplied and cross-references resolved.

**Assessment.** Gap: the supplement (Tables S1–S4, Figs. S1–S6, sections S1–S2) is not with the arXiv version; no images, structure files or DFT inputs are deposited. Two broken cross-references read "Hiba! A hivatkozási forrás nem található." (pp. 13, 15). Printed titles of refs. 5, 8, 11, 12, 15 and 27 differ from the records at their DOIs, and ref. 5 is on a different subject [C-007].

**Claims affected.** A-04, A-08, B-04, E-02

**What would close it.** Post the supplement with structure files, fix the cross-references and check the reference list.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, inputs and supplement supplied | departs | Topic 7 |
| P-2 | Same samples and values throughout | departs | Topic 1; D-05 |
| P-3 | Numbers and angles recompute | departs | B-01, D-03; C-02, B-06 |
| P-4 | Figures match the text | departs | Topic 2; B-04 |
| P-5 | Control where effect is absent | departs | Topic 5; C-07, C-08 |
| P-6 | Alternatives tested by measurement | departs | A-03, B-05, D-02 |
| P-7 | Independent support for headlines | departs | B-02, D-02, F-02 |
| P-8 | Values beyond established limits | complies | Gaps and energies lie within published ranges; C-04, C-06 |
| P-9 | Processing described, raw shown | not enough detail to tell | Topics 3, 5 |
| P-10 | Numbers of regions and grains | departs | A-06, D-01 |
| P-11 | Uncertainties on gaps and energies | departs | C-06, C-07 |
| P-12 | Boundary plane fixed separately | departs | A-05, A-07 |
| P-13 | Quantitative simulation matching | departs | Topic 3; B-05 |
| P-14 | Sampling and common energy reference | departs | C-01, C-03 |
| P-15 | Cell relaxed for distortion claim | not enough detail to tell | C-05 |
| P-16 | Matched-form optical references | departs | C-08 |

## Effect on verdicts

No verdict changed.
