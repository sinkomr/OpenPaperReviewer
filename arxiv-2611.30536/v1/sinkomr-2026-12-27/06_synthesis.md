# Review of "Metal-Dielectric Bilayer Supported Nanoporous Silver Substrates for Ultrasensitive Surface-Enhanced Raman Scattering"

| | |
|---|---|
| Paper | arXiv:2611.30536v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper places a 13 nm porous silver film on an alumina spacer and silver mirror and reports stronger SERS than from porous silver without the mirror, tuned by spacer thickness, down to zeptomolar incubation and single molecules. The optical resonance and a several-fold to tens-fold signal gain at 1 µM are shown. The zeptomolar, few-molecule and single-molecule claims are not: at 1 zM the whole 2 mL incubation volume holds about one molecule, so a laser spot holds less than a millionth of a molecule on average, yet analyte-like bands appear in several of the spots shown. SI Table 1, which places the experiment in the single-molecule regime, skips the picomolar row and overstates the low-dose counts by hundreds to thousands of times. No blank measurement is shown.

**In plain language.** The new layered surface does make the Raman signal of test dyes much stronger. But the most striking claim, detecting a few molecules, cannot be right as stated, because at the quoted dilution there are essentially no molecules to detect. Something else, such as contamination or leftover material, has not been ruled out.

## 2. What the paper establishes

- The porous film has the described morphology (A-01), and adding the spacer and mirror creates two reflectance minima, the broad one moving from about 506 to 638 nm between 60 and 80 nm of alumina, close to the two laser lines (A-02 to A-05).
- In the simulations, built from a measured SEM morphology, the cavities give several times more integrated field in the metal layer than the bare film at the laser wavelengths (B-02, B-05, B-06).
- At 1 µM the cavity substrates give far stronger signals than porous silver in all four analyte and laser combinations (C-01, C-03).
- The paper's own cautions are borne out: DMAB may form from p-ATP (D-09), spot-to-spot behaviour differs between cavities (D-11), and Cavity 2 is unreliable for single molecules with R6G (D-12).
- The fabrication uses no lithography (part of F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The molecule numbers are wrong by orders of magnitude, and low-dose signals cannot come from the dose (D-01, D-02, D-03, D-05, D-06)

1 zM in 2 mL is 1.2 molecules. Spread over the 8 x 8 mm chip that is about 4e-7 per 20 µm^2 spot. Using the SI's own 300 mm^3 volume gives 0.002 molecules per mm^2, not 10, so "few molecules present on a mm2" does not hold. Table 1 has no pM row; the value labelled fM is the pM value, the aM value follows from it, and the zM value per mm^2 is a further ten times above the table's own per-spot entry. The SI's qualitative statement that spot occupancy is below one at aM and zM is correct (D-03). The described "1 mL into 10 mL" steps dilute 1:11, which would lower the doses further.

Nevertheless all six p-ATP spots shown for each cavity have bands at 1 zM (Fig. 5c, d), and two of six R6G spots show R6G lines (Fig. 4b). The paper says only a few regions gave signal at zM (p. 10), so these are presumably selected spots, but one molecule cannot supply several of them. The same holds at aM: all six spots in Fig. S3a show R6G lines, where a spot holds at most about 0.0004 molecules on average. The representative R6G zM trace in Fig. 4a has no R6G lines. Peak areas fall only 7-25 times while concentration falls up to a factor of a billion (Fig. 6). These signals need another source: carry-over, contamination, residue, photoproducts or a dose different from the label. No blank is shown, so the data cannot distinguish them. Blank and solvent-only chips, a corrected loading table and a measured surface coverage would resolve it.

![R6G spectra from six spots at nominal 1 zM](figures/fig4b_zM_spots.png)

*What to look at: spots 4 and 5 show sharp R6G lines; at this dose a spot holds far less than one molecule. From Fig. 4b of Naseer et al., arXiv:2611.30536v1; cropped.*

#### I-2: Single-molecule detection is not demonstrated (D-08)

The evidence is that peak widths and intensities vary between spots. Such fluctuations also occur with many molecules and with carbon residues [C-001]; the paper cites the two-analyte test of that work and does not apply it. Together with I-1 and the missing blanks, no narrower single-molecule statement survives. A two-analyte or isotopologue experiment with statistics over many spots would test it.

### 3.2 Major

#### I-3: DMAB bands at attomolar and zeptomolar levels contradict a few-molecule reading (D-10)

DMAB forms from two neighbouring p-ATP molecules [C-002]. Its bands may show that p-ATP is there, but not that it came from the stated dose. The paper states that its appearance does not affect the sensitivity evidence, yet three of the four peaks used to quantify "p-ATP" in Fig. 6 are DMAB-set bands, and they are present at aM and zM. That implies many adsorbed molecules, or another source.

#### I-4: Tuning of the SERS band rests on two thicknesses and single spectra (C-02)

The reflectance tunes clearly. The SERS ordering of the two cavities swaps between laser lines, by 1.7-3 times at 633 nm but only 1.2-1.5 times in the printed factors at 514 nm, without any scatter estimate. The matched cavity does lead in all four panels. The simulation gives Cavity 2 less pump field than Cavity 1 at 633 nm; enhancement at the Stokes wavelengths near 680-700 nm could explain this, but the paper does not analyse it.

#### I-5: Scalability and "ultrasensitive" are not shown for the platform (F-01)

Only 8 mm chips are reported, with no uniformity or batch data, and the ultralow sensitivity falls with I-1. A lithography-free, resonance-tunable substrate with strong enhancement at 1 µM remains.

## 4. Minor and cosmetic points

- B-01: no figure shows a bare-film resonance near 400 nm; Fig. S1 has no 400 nm map.
- B-03: Fig. 2 shows stronger field throughout the film, not a change from surface to bulk localisation.
- B-04: hybrid modes are inferred, not analysed.
- C-04, C-05: no peak is named for the EFs; the Fig. 3b traces with their 20x label give typically about twice the printed 25 and 15.
- D-04, D-07: hit rates lack counts; the orientation explanation is untested.
- E-01 to E-03: four points do not define a sigmoid; coverage is too low for Langmuir saturation; all four responses are sub-linear, not only Cavity 2.
- F-02, F-03: homogeneity is not measured; biocompatibility of bilayers could not be checked.
- Laser power and time differ between captions (Figs. 4, S2, S3); "Figure 2e" should be Figure 1e; Fig. 2 labels the bare-film substrate "glass" while Methods give Si; the SI gives a spot "radius" that matches a diameter; the Fig. 6 caption omits Fig. 5; template text remains in the author contributions.

## 6. References

All records checked match. The bi-analyte method [11] and DMAB conversion [38, abstract only] are cited correctly, as is the dry-etching method [23, preprint read]. Ref. [40] reports Langmuir-type saturation at µM levels, not a sigmoid; ref. [39] could not be judged from its abstract; ref. [25] (preprint) supports stability but showed no biocompatibility result. Ref. [40] carries a publisher correction that was not opened.

## 7. Methods

Sound: a porous-silver reference prepared with the same top-film steps, matched acquisition within each panel of Fig. 3, and simulations built from measured morphology. Missing: blanks, replicates, uncertainties, processing description, consistent acquisition conditions, correct dilution and loading arithmetic, DMAB control, FEM parameters and data availability.

## 8. What would settle the open questions

1. **Blank and solvent-only chips** of each type, processed and measured identically, many spots (smallest set for the Critical findings, with items 2 and 3).
2. **Corrected loading table** with the true dilution factor, and a measured or bounded surface coverage.
3. **Two-analyte or isotopologue statistics** at the lowest doses that give signal above blank.
4. Low-power or defocused p-ATP series.
5. Replicate chips and spot maps at 1 µM for EF and tuning, with more spacer thicknesses.
6. Model parameters, convergence and simulated reflectance; |E|^4 at pump and Stokes wavelengths.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: stronger simulated near field in the cavity structure | established |
| C-01: bilayer enhances the SERS signal | established |
| C-02: spacer thickness tunes the sensitive band | established in part |
| D-01: detection at zeptomolar incubation | contradicted |
| D-02: few molecules per mm^2 at zM | contradicted |
| D-08: single-molecule capability | not established |
| F-01: tunable, scalable, lithography-free, ultrasensitive platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SEM morphology | 1 | Supported | none | High |
| A-02 | Two reflectance minima | 1 | Supported | none | High |
| A-03 | Broad minimum tunes with thickness | 1 | Supported | none | High |
| A-04 | UV minimum red-shifts for thinner spacer | 1 | Supported | none | Medium |
| A-05 | Resonances near the laser lines | 1 | Supported | none | High |
| B-01 | Bare-film near field near 400 nm | 1 | Unsupported | Minor | High |
| B-02 | Stronger simulated near field in the cavity | 2 | Supported | none | Medium |
| B-03 | Bare film surface-localised, cavity penetrating | 2 | Partially Supported | Minor | High |
| B-04 | Hybrid plasmonic-cavity modes | 2 | Partially Supported | Minor | Medium |
| B-05 | Resonance at the two laser lines | 2 | Supported | none | Medium |
| B-06 | Red shift from thicker spacer | 1 | Supported | none | Medium |
| C-01 | Bilayer enhances the SERS signal at 1 µM | 2 | Supported | none | Medium |
| C-02 | Band of enhanced sensitivity set by spacer thickness | 2 | Partially Supported | Major | Medium |
| C-03 | Strongest conditions for each analyte | 1 | Supported | none | High |
| C-04 | Printed enhancement factors (panels a, c, d) | 2 | Partially Supported | Minor | Medium |
| C-05 | Printed enhancement factors, R6G at 633 nm | 2 | Contradicted | Minor | Medium |
| D-01 | Detection at zeptomolar incubation | 3 | Contradicted | Critical | High |
| D-02 | A few molecules per mm^2 at zM | 1 | Contradicted | Critical | High |
| D-03 | Molecule counts in SI Table 1 | 2 | Partially Supported | Major | High |
| D-04 | Hit rates at aM and zM | 2 | Unsupported | Minor | Medium |
| D-05 | R6G resolved down to aM and zM | 3 | Partially Supported | Major | High |
| D-06 | p-ATP signatures down to aM and zM | 3 | Partially Supported | Major | High |
| D-07 | Spot differences due to molecular orientation | 2 | Unsupported | Minor | High |
| D-08 | Single-molecule detection capability | 3 | Unsupported | Critical | High |
| D-09 | DMAB assignment | 1 | Supported | none | Medium |
| D-10 | DMAB does not affect the sensitivity evidence | 3 | Unsupported | Major | High |
| D-11 | Reproducibility differs between cavities at zM | 1 | Supported | none | High |
| D-12 | Cavity 2 not reliable for single molecules with R6G | 1 | Supported | none | High |
| E-01 | Sigmoidal response for Cavity 1 | 2 | Unsupported | Minor | High |
| E-02 | Langmuir-like coverage | 2 | Unsupported | Minor | Medium |
| E-03 | Sub-linear rise for Cavity 2 linked to weaker near field | 2 | Partially Supported | Minor | High |
| F-01 | Tunable, scalable, lithography-free platform for ultrasensitive SERS | 2 | Partially Supported | Major | High |
| F-02 | Accessible and homogeneous surface | 2 | Unsupported | Minor | High |
| F-03 | Au/Ag bilayers for stability and biocompatibility | 2 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Le Ru et al. 2006 | full_text | confirmed |
| C-002 | Huang et al. 2010 | abstract | confirmed |
| C-003 | Kwon et al. 2023 | full_text | confirmed |
| C-004 | Bell et al. 2020 | full_text | confirmed |
| C-005 | Chirumamilla et al. 2026 | abstract | confirmed |
| C-006 | Liu et al. 2024 | full_text | confirmed |
| C-007 | Yaseen et al. 2019 | abstract | unverified |
| C-008 | Zou et al. 2026 | full_text | confirmed |
| C-009 | Kaja and Nag 2021 | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. [9], [10], [38] and [39] were read as abstracts only; [23], [25] and [11] as preprints; ref. [40] as the accepted manuscript. Refs. [27] and [29]-[36] were not opened.
- Ref. [39] is the one source left unverified: its abstract says nothing about a sigmoidal response, and no open full text was found.
- Raw spectra and model files are not available. Peak ratios and plot values were read from figure images.
- The loading argument takes the stated concentrations, volumes and chip size at face value.
