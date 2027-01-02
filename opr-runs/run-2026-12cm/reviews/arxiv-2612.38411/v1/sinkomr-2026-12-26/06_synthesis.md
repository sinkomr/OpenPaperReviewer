# Review of "Preparation and sintering behavior of ultra-low temperature sinterable Ag nanoparticles"

| | |
|---|---|
| Paper | arXiv:2612.38411v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reduces silver hexanoate, octanoate and decanoate with three alkanolamines, obtains carboxylate-capped silver particles from eight of the nine combinations, and prints pastes from three of them. The synthesis, the FCC silver phase, the carboxylate coating and the qualitative sintering sequence are supported. The quantitative electrical results are the main problem: the reported resistivities and thicknesses imply more silver than the stated 50 µm wet film contains (about 1.65 to 2 times more for A2 at 180–200 °C). The headline 7.14 µΩ·cm at 140 °C is therefore not established as a number, although the films clearly become conductive. The stated size range omits the A2 mean plotted in Fig. 8, and several readings of the thermal analysis do not follow from the curves shown.

**In plain language.** The authors made very small silver particles and used them in a printable paste that turns conductive at low oven temperatures. That it conducts is well shown. How well it conducts is uncertain, because the reported values need more silver than the described printing step would deposit.

## 2. What the paper establishes

- Lamellar silver carboxylate precursors with bridging carboxylate (A-02, A-03).
- Amine reduction gives FCC silver with a carboxylate coating (B-01, B-08, C-01); many particles are twinned (B-09).
- The mean-size ordering MEA > DEA > TEA, except A1, in this set of syntheses (B-04), and a clear fall with chain length for DEA and TEA (B-03).
- A2 and B2 print well and C2 does not (D-01); A2 necks at a lower temperature (D-07); films pass from particles to necks to a porous coarsened network (D-06).
- Film resistance falls by orders of magnitude on heating, ranked A2 < B2 < C2.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Resistivity and deposited silver do not fit together (E-01, E-02)

**Calculation.** A film with volume resistivity ρ and thickness t has the sheet conductance of a dense silver layer of thickness t × (1.59 µΩ·cm)/ρ, which no film can reach with less silver. This equals 1.59 µΩ·cm × l/(R·w), so it does not depend on the thickness reading.

| Point (Fig. 18) | t (µm) | ρ (µΩ·cm) | Dense Ag needed (µm) | Dense Ag available (µm) | Shortfall |
|---|---|---|---|---|---|
| A2, 140 °C | 39.7 | 7.14 | 8.8 | 9.6 | none (needs 92 % of bulk conductivity) |
| A2, 160 °C | 34.0 | 3.8 | 14.2 | 9.6 | 1.5× |
| A2, 180 °C | 31.0 | 2.5 | 19.7 | 9.6 | 2.0× |
| A2, 200 °C | 29.3 | 2.93 | 15.9 | 9.6 | 1.65× |
| B2, 180 °C | 26.0 | 3.15 | 13.1 | 10.1 | 1.3× |

The available silver assumes a 50 µm wet film (p. 5; the 60 °C films measure 47–49 µm) and takes the TG residue at 300 °C (73.5 % for A2) as the Ag mass fraction, with densities 10.49 and 0.90 g/cm³. The recipe gives the same fraction (75–78 %) within a few percent. A 29 µm film holding 9.6 µm of silver would be about two-thirds pores, against 9.75 % surface porosity in Fig. 17.

**Sensitivity.** The 200 °C A2 value becomes possible only with at least 85 wt% Ag or a wet film of at least 83 µm (88 wt% or 103 µm at 180 °C), and a porous film would need more.

**The likeliest reply.** The 50 µm is the applicator side used on a track bounded by spacer tapes of unstated thickness (p. 5), not a measured wet thickness. If the real gap was about twice as large, the resistivities could be right as computed, and the 47–49 µm read at 60 °C would be a partly dried film. Otherwise resistance or track geometry differ from those stated. The paper's data cannot say which.

**What stands.** A2 films become far more conductive on heating and are highly conductive by 140 °C. The absolute values, including 7.14 µΩ·cm, are not established. Deposited silver mass per area or the measured wet gap, with four-terminal resistance and cross-section thickness on several films, would settle it.

#### I-2: The stated size range omits the largest sample (B-02)

Fig. 8 puts A2, the sample behind the headline resistivity, at about 61 nm (±0.5 nm reading), above the 56.70 nm upper bound in the abstract and conclusion. Seven of the eight means fit the range. Table S3, which would show which number is right, was not supplied.

#### I-3: The chain-length trend is weak for one amine and has no spread (B-03)

With DEA and TEA the mean size falls clearly with chain length. With MEA it goes 56.7, 55.7, 54.1 nm. The main text gives no particle counts, standard deviations or repeat syntheses; Table S3, said to hold the statistics, was not supplied. Replicate syntheses with size histograms would settle it.

#### I-4: The thermal analysis does not show the sintering used to explain the ranking (D-04, E-09)

**Read from Fig. 15.** The "100 °C exothermic peak" is the dip between two endothermic maxima that match the two evaporation peaks of the A2 paste; heat release from sintering is not needed to produce it. The residue percentages quoted beside it are also too low (D-03, section 4). **Consequence.** Higher residue in B2 and C2, agglomeration in C2 and earlier necking of A2 in SEM remain plausible contributors, but no factor is isolated, and the calorimetric support in reason 2 of the conclusion falls away. Solvent-only and dried-powder STA runs in a stated atmosphere would settle it.

#### I-5: The benchmark is narrower than the wording (E-05)

Against the three plotted studies A2 is lowest near 140–175 °C and about tied at 200 °C. Ref 34, cited in the introduction but not plotted, reports 3.83 µΩ·cm at 160 °C (about tied with A2) and 2.17 µΩ·cm at 200 °C (lower) after 75 min [C-002]; ref 60 reports a minimum of 2.34 µΩ·cm (abstract) [C-005]. Bake times differ (15 min here), and A2's own values are subject to I-1.

#### I-6: The stated log-linear law does not hold for two of three samples (E-06)

Per 20 °C step above 120 °C, log10 ρ changes by −0.89, −0.27, −0.18, +0.07 (A2) and −1.88, −1.39, −0.35, +0.15 (B2). Only C2 (about −1 to −1.45 per step) is roughly linear.

#### I-7: The microstructure–property correlation is qualitative (E-10)

SEM shows necking and coarsening over the range where thickness and resistivity fall. No descriptor is quantified, and the mass and heat-flow data come from a 10 °C/min ramp, not the 15 min bakes used for SEM and resistance.

## 4. Minor and cosmetic points

- A-01 (Cannot Evaluate): No yield data or photograph is available.
- A-04 (Unsupported): The 6 eV doublet and 2:3 area ratio are spin-orbit properties of any Ag 3d signal.
- A-05 (Cannot Evaluate): Only AgC6 is shown; AgC8 and AgC10 are in the missing figure.
- B-05 (Unsupported): No coordination measurement; the accessible abstracts of the cited works do not report this for alkanolamines.
- B-06 (Unsupported): Ion concentration, supersaturation, ligand desorption and ripening are not measured.
- B-07 (Unsupported): Figure 7i shows particles among platelets; the cause is not tested.
- B-09 (Partially Supported): Twinned and five-fold particles are visible; the fraction is not counted.
- B-10 (Unsupported): Twins can also arise kinetically; no size-resolved or time-resolved test.
- B-11 (Unsupported): A strongest (111) ring is what randomly oriented FCC silver gives.
- B-12 (Unsupported): The feature near 5.9 nm⁻¹ is not an FCC Ag reflection and the assignment is not derived.
- B-13 (Partially Supported): Dispersion is good for several samples; purity is not quantified and A1 XPS shows oxide-labelled and carbonate components.
- C-02 (Partially Supported): Coordinated carboxylate is shown; absence of all free acid is not.
- C-03 (Unsupported): The O 1s peak called silver oxide (530.80 eV, Fig. 11) is the largest one and sits where the precursor peak (531.00 eV, Fig. 6) is called carboxylate oxygen.
- C-04 (Cannot Evaluate): Widths and split shapes are only in the missing figure.
- D-03 (Contradicted): Fig. 15 loses about 0.8, 1.6 and 2.5 % (A2, B2, C2) between 150 and 300 °C, not < 0.2 % and 0.5–1 %; the order is unchanged.
- D-05 (Partially Supported): An exotherm near 185 °C is clear; it coincides with mass loss, so sintering is not isolated.
- D-06 (Partially Supported): Necking, networks and coarsening are visible; pore isolation cannot be read from top views.
- D-08 (Partially Supported): Less mass is lost above 150 °C from A2, but removal at 80 °C is not measured.
- D-09 (Partially Supported): These are surface area fractions from one thresholded image each, without method or uncertainty.
- D-10 (Unsupported): A2, B2 and C2 differ in ligand, mean size, paste solids and printing quality as well.
- D-11 (Partially Supported): The percentages follow from the plotted readings; the gauge and number of readings are not documented.
- E-03 (Unsupported): The three values are 1.8, 2.8 and 6.7 times bulk, and the silver balance behind them does not close.
- E-04 (Unsupported): No cracks are imaged and the A2 rise (about 17 %) has no error bar.
- E-07 (Contradicted): A2 is about 170 times bulk at 100 °C and about 900 times at 80 °C.
- E-08 (Unsupported): The ranking is measured; proportionality is not, and size is confounded with ligand and printing quality.
- E-11 (Partially Supported): PVP removal above 300 °C is supported by ref 36; the low-temperature results of ref 34 qualify "limited".
- Wording and labels, with no claim attached: "viscous flow" is listed as a densification path for crystalline silver (p. 2), and is normally a mechanism of amorphous solids (unverified judgement; refs 37–39 not opened); the thickness-change rates are attributed to Fig. 18(b) instead of 18(a) (p. 18); "≤120˚C" on p. 22 should read ≥; p. 11 says A1 is smaller than A2 and A3, but Fig. 8 plots A3 below A1; "eolume" in the Fig. 19 caption.

## 6. References

All 59 references with a DOI resolve and none carries a notice; reference 53's DOI leads to a journal item and not the book as cited. Refs 26 and 46 support the coordination and structure statements. Refs 34 and 36 support the dispersant statement in part (PVP only). Ref 58 matches the plotted 150 °C (50 nm) and 200 °C values [C-001]; its values quoted in Ω·m (50 nm at 100 °C, 10 nm at 150 °C) plot about 100,000 times lower than that unit implies. Refs 59 and 60 were read as abstracts only. Whether refs 24 and 25 support the amine-coordination explanation could not be judged from their abstracts.

## 7. Methods

Sound: XRD phase identification, FTIR assignments, the temperature series of SEM images. Gaps: thickness and resistivity metrology (no uncertainty on ρ, mass balance does not close against the stated wet film); no counts or spread for sizes; XPS constraints not stated; STA atmosphere and baselines missing; porosity from single surface images; no replicates or one-factor controls; supplement and data not supplied.

## 8. What would settle the open questions

1. Silver mass per area or the measured wet gap, with four-terminal resistance and cross-section thickness on at least three flat films per condition, and the raw R values. (Smallest set for I-1.)
2. Table S3 with particle counts and SD, and repeat syntheses (I-2, I-3).
3. STA of solvent alone and of dried particles in a stated atmosphere (I-4).
4. O 1s reference spectra and fit constraints (C-03).
5. A benchmark with bake time, atmosphere and thickness, including ref 34 (I-5).
6. One ligand at several particle sizes and equal paste solids.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: carboxylate-encapsulated Ag particles by amine reduction | established |
| B-02: mean size 34.25–56.70 nm | established in part |
| B-03: longer chain, smaller particles | established in part |
| C-01: carboxylate coating present | established |
| E-01: 7.14 µΩ·cm at 140 °C | established in part (conductive; value not established) |
| E-10: microstructure correlates with properties | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | precursor synthesis | 1 | Cannot Evaluate | Minor | High |
| A-02 | lamellar precursors | 1 | Supported | none | High |
| A-03 | bidentate precursor | 1 | Supported | none | Medium |
| A-04 | Ag 3d and single coordination state | 2 | Unsupported | Minor | High |
| A-05 | carboxyl carbon fraction | 1 | Cannot Evaluate | Minor | High |
| B-01 | synthesis route | 1 | Supported | none | High |
| B-02 | size range | 1 | Partially Supported | Major | High |
| B-03 | chain length lowers size | 2 | Partially Supported | Major | Medium |
| B-04 | amine branching | 2 | Supported | none | Medium |
| B-05 | mechanism of amine effect | 2 | Unsupported | Minor | Medium |
| B-06 | chain-length mechanism | 2 | Unsupported | Minor | High |
| B-07 | C3 failure | 2 | Unsupported | Minor | High |
| B-08 | FCC silver | 1 | Supported | none | High |
| B-09 | five-fold twins | 1 | Partially Supported | Minor | Medium |
| B-10 | twinning shows surface-energy control | 2 | Unsupported | Minor | Medium |
| B-11 | {111} texture | 2 | Unsupported | Minor | High |
| B-12 | stacking-fault peak | 2 | Unsupported | Minor | Medium |
| B-13 | high purity and dispersion | 2 | Partially Supported | Minor | Medium |
| C-01 | carboxylate coating present | 1 | Supported | none | High |
| C-02 | bidentate, no free acid | 2 | Partially Supported | Minor | Medium |
| C-03 | surface oxide is trace | 2 | Unsupported | Minor | High |
| C-04 | Ag 3d width follows chain length | 2 | Cannot Evaluate | Minor | High |
| D-01 | printing quality and detachment | 1 | Supported | none | Medium |
| D-02 | solvent and ethanol losses | 1 | Supported | none | High |
| D-03 | residual organic amounts | 2 | Contradicted | Minor | High |
| D-04 | 100 °C sintering exotherm | 2 | Unsupported | Major | High |
| D-05 | 180 °C sintering exotherm | 2 | Partially Supported | Minor | Medium |
| D-06 | five-stage sequence | 1 | Partially Supported | Minor | Medium |
| D-07 | A2 necks earlier | 2 | Supported | none | Medium |
| D-08 | cleaner removal of hexanoate | 2 | Partially Supported | Minor | Medium |
| D-09 | porosity values | 2 | Partially Supported | Minor | Medium |
| D-10 | bimodal size improves density | 2 | Unsupported | Minor | High |
| D-11 | thickness falls and shrinkage rates | 2 | Partially Supported | Minor | Medium |
| E-01 | 7.14 µΩ·cm at 140 °C | 2 | Partially Supported | Major | Medium |
| E-02 | low resistivities at 200 °C | 2 | Unsupported | Major | Medium |
| E-03 | comparable to pure silver | 2 | Unsupported | Minor | High |
| E-04 | rise at 200 °C from cracking | 2 | Unsupported | Minor | Medium |
| E-05 | best against literature | 2 | Partially Supported | Major | Medium |
| E-06 | log-linear resistivity | 2 | Contradicted | Major | High |
| E-07 | >1000 times bulk before 120 °C | 2 | Contradicted | Minor | High |
| E-08 | ranking and particle size | 2 | Unsupported | Minor | High |
| E-09 | four causes of the ranking | 2 | Partially Supported | Major | Medium |
| E-10 | microstructure–property correlation | 1 | Partially Supported | Major | High |
| E-11 | dispersants limit low-temperature sintering | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H.-J. Park et al. | full_text | confirmed |
| C-002 | J. Ding et al. | full_text | confirmed |
| C-003 | P. Uznanski et al. | full_text | confirmed |
| C-004 | F. Feng et al. | full_text | confirmed |
| C-005 | T. Kirscht et al. | abstract | confirmed |
| C-006 | F. Wang et al. | abstract | confirmed |
| C-007 | P. N. Nelson and H. A. Ellis | abstract | confirmed |
| C-008 | M. Yamamoto et al. | abstract | confirmed |
| C-009 | L. Piao et al. | abstract | confirmed |
| C-010 | Mitutoyo dial thickness gauge series | none | removed |

## Appendix C: Limits of this review

- Figures S1–S4 and Tables S1–S7 were not supplied; A-01, A-05 and C-04 cannot be judged, and Table S3, S6 and S7 could change the size and resistivity findings.
- Refs 46, 24, 25, 59 and 60 were read as abstracts only. Publisher and repository hosts were partly blocked or refused.
- The thickness gauge's accuracy was not checked; the silver balance does not depend on it. A source for it [C-010] was dropped unopened.
- Values read from plots carry the stated reading uncertainty. Densities used (Ag 10.49, organics 0.90 g/cm³) are standard values not taken from a source opened here.
- No raw data were available.
