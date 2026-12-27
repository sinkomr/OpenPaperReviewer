# Review of "Structure and Thermal Conductivity of Epoxy–Graphene Oxide Composites from 4.5 to 300 K"

| | |
|---|---|
| Paper | arXiv:2611.24391v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports XRD, Raman and 4.5–300 K thermal conductivity κ for epoxy filled with 0.2–6.1 wt.% graphene oxide (GO). The clearest result holds: the composites with 4.4 and 6.1 wt.% keep falling on cooling to 4.5 K, while those with 0.2 and 2.3 wt.% flatten into a plateau. The interpretation built on it is much weaker. No κ is given for the unfilled epoxy made in the study, so effects of GO on the matrix are not measured, and the curing-agent ratio changes with loading. The energy scales from the multi-term Arrhenius fit are not unique: the reviewer's refit of the digitized curves finds that fewer terms or other forms fit about as well. The claimed correlation between structure and transport contributions is therefore not established.

**In plain language.** The authors added graphene oxide to an epoxy glue and measured how well it conducts heat when very cold and at room temperature. The samples with the most additive behave differently when cold, and that is seen directly. But the same epoxy without additive was not measured for heat conduction. The numbers used to explain the behaviour come from a curve fit that other, different numbers satisfy just as well.

## 2. What the paper establishes

- Formulations and mass fractions are internally consistent (A-01).
- The patterns are dominated by broad scattering (A-02, narrower form), and the tabulated halo positions recompute from Bragg's law (A-05).
- Raman shows the carbon D and G features growing with loading (B-01, B-02, B-03).
- κ of the composites lies in the range of literature epoxies and rises with temperature (C-02).
- The low-temperature plateau of GO-0.25 and GO-3 is not seen in GO-6 and GO-10 down to 4.5 K (C-03). Digitized slopes d ln κ/d ln T over 4.3–10 K are 0.03, 0.11, 0.33 and 0.34. A geometric scale error cannot change a slope, and GO-3 and GO-6 share the 30 % curing-agent ratio.
- The plateau-plus-Arrhenius form represents the data to 1.4–2 % rms (D-01, D-03, D-05), and the paper states correctly that setting the plateau to zero does not show its absence (D-04).
- The GO-6/GO-10 comparison (C-06), the lack of a κ change matching the GO-10 structural change (E-03), the cited cryogenic composite behaviour (E-04) and the hardener confound the paper itself raises (E-05) hold.

## 3. Main problems

### 3.1 Critical

#### I-1: No demonstrated link between structure and transport contributions (E-02)

The abstract states that the results "establish a correlation between structural organization and the redistribution of effective thermal-transport contributions". No structural quantity is plotted or compared quantitatively against a transport quantity. The XRD halo shifts fully already at 0.2 wt.% (Table 2); the Raman carbon index rises steadily while κ is not ordered by loading; at the GO-3/GO-6 step where the plateau is lost the halo barely moves (18.2° to 18.4°); and Sec. 4.3 itself says the large structural change in GO-10 is not accompanied by a corresponding change in κ. The "contributions" are fit parameters that the data do not fix (I-2). What would resolve it: a structural measure and a fit-independent transport measure that vary together over replicated samples at one curing-agent ratio.

### 3.2 Major

#### I-2: The number and energies of the Arrhenius terms are not determined by the data (D-02, D-06, D-08)

Table 4 gives up to seven parameters per curve without uncertainties. The reviewer digitized Figs. 6 and 7 and refitted (a calculation on digitized points, not the raw data):

- GO-3: plateau plus **two** terms (0.096; 0.147 exp(−32/T); 0.423 exp(−410/T)) fits 4.5–300 K with rms 2.1 % and largest residual 4.1 %, against 2.0 % and 4.4 % for the three-term Table 4 set. Re-optimizing three terms improves this only to about 1.6–1.7 %. So the statement that a third channel is required does not hold, and the "appearance" of a third high-energy channel from GO-0.25 to GO-3 is not shown.
- GO-6: 0.045 T^0.335 + 0.053 exp(−310/T), four parameters, gives about 1.0–1.2 % rms (under 0.9 % with E = 270 K) against 1.4 % for Table 4.
- GO-10: a nonzero plateau of 0.049 with three terms (E = 5, 44, 494 K) gives about 0.9–1.0 % against 1.8–1.9 %.
- Table 4 is not the best fit of its own form: re-fitted with κpl = 0 and three terms, GO-6 and GO-10 reach about 0.9 %, with a largest E of 245 K and 460 K instead of 365 K and 675 K. The other forms above therefore fit as well as the paper's form, not clearly better.
- Among fits of comparable quality the largest characteristic energy ranges over about 100–2000 K (upper limit of the search; "comparable" means rms within 1.25 times the best or within 2 %).

![Two fits of similar quality to the digitized GO-3 and GO-6 data](figures/refit_go3_go6.png)

*Blue: the paper's Table 4 parameters; red: an alternative with fewer terms. Data digitized by the reviewer from Figs. 6 and 7 of Jeżowski et al., arXiv:2611.24391v1; redrawn, with residuals added.*

The table is one usable parametrization. It does not show distinct physical temperature scales or their redistribution. What would resolve it: residuals, parameter covariance and model comparison on the raw data.

#### I-3: No unfilled-epoxy κ, and hardener ratio varies with loading (C-07, C-08)

pure20 and pure70 were made and measured by XRD and Raman, but no κ is reported for them. Fig. 5 compares only with other resins from the literature, which differ among themselves by about a factor of two. No conductivity "enhancement" is therefore measured, and "GO incorporation modifies the temperature dependence" is shown only between composites. The non-monotonic step (GO-6 below GO-3 by 14–20 % at 5–7 K and 6–10 % near 300 K) is comparable to or inside the stated 15 % uncertainty. The GO-3 to GO-6 change of shape at a fixed 30 % ratio does stand (C-03). The curing-agent ratio is 20, 30 and 54 % across the series. What would resolve it: κ(T) of neat epoxy at each ratio, with replicates.

#### I-4: Suppressed GO stacking lacks its references (A-04)

No pattern of the starting GO and no detection limit support the reading of the missing (001) reflection, so what is shown is non-detection at 10–13°. A broad maximum near 2θ = 7° (d ≈ 12.6 Å), strong in pure20, GO-6 and GO-10, is removed as "parasitic" without a background measurement (A-03). The paper itself says absence does not establish exfoliation. What would resolve it: GO-powder and empty-holder patterns and a GO/epoxy mechanical mixture.

#### I-5: "No pronounced changes" in epoxy bands is shown only in part (B-04)

Only 800–1900 cm⁻¹ is plotted; the C–H region discussed is not. In GO-6 only weak traces of the epoxy bands remain above the carbon signal, and in GO-10 they are barely visible. Secs. 3.2 and 4.1 limit the statement to GO-6; the abstract and conclusions do not. What would resolve it: full-range spectra and fitted band positions and widths.

## 4. Minor and cosmetic points

- A-02: small narrow XRD peaks near 29.9° and 31.6° are not mentioned.
- A-03: the low-angle maximum is called parasitic without a background scan; no conclusion is drawn from it.
- A-06: the lower-angle halo is seen, but its link to GO (worded "potentially") rests on a step with no dose trend against one neat specimen.
- A-07: restacking in GO-10 is not separated from the 54 % curing-agent ratio (flagged as tentative in the paper).
- A-08: the 43.3° reflection is not shown.
- B-05: the signal loss in GO-10 cannot be checked from normalized spectra.
- C-01: the 15 % budget is not itemized; radiation loss, which grows roughly as T³, is not estimated, and it matters for the upturn above 200 K.
- C-04: GO-0.5 and GO-1 κ are not shown.
- C-05: the 12 % and 21 % ratios match the plots but are comparable to the uncertainty.
- D-07: the E1 ≈ 2–3 K term lies below 4.5 K and is a parametrization choice.
- E-01: interfacial resistance is neither required nor excluded; the cited works concern graphene, not this GO.
- Equations are numbered from (3); resin and hardener chemistry and cure schedule are not stated.

## 6. References

[23] supports its use (read as arXiv preprint), and it includes the pristine-epoxy control this paper lacks. [41] supports the use of the multi-term form; its reported energy ratios for carbons are not compared with the composite values. [7] (preprint) and [8] (abstract only) support the interface-resistance statement in part. [38] could not be read. All 43 references with an identifier matched their records; The record for [15] lists a correction notice (content not read); [15] is background here.

## 7. Methods

The temperature range, the steady-state method and the low scatter of the κ data are sound, and the Raman index is disclosed as semi-quantitative. The gaps are the missing neat-epoxy κ, one specimen per composition as far as stated, no itemized uncertainty, no fit diagnostics, XRD background and starting-material references, and data only on request.

## 8. What would settle the open questions

Smallest set for the Critical finding: items 1 and 2.

1. κ(T) of neat epoxy at 20 and 30 % curing agent, and replicate composites at one ratio.
2. Model comparison with parameter uncertainties on the raw κ(T), then a comparison of a fit-independent transport measure (slope or κ at fixed T) with a structural measure.
3. XRD of empty holder, starting GO and a GO/epoxy mixture.
4. Full-range Raman spectra.
5. Deposit of the κ(T) tables, including GO-0.5 and GO-1.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: no GO(001), suppressed stacking | established in part |
| B-03: increasing carbon contribution | established |
| B-04: epoxy bands unchanged | established in part |
| C-03: plateau not resolved in GO-6, GO-10 | established |
| C-07: modest non-monotonic enhancement | established in part |
| C-08: temperature dependence modified by GO | established in part |
| D-05: plateau plus Arrhenius terms describe the data | established |
| D-06: distinct characteristic temperature scales | established in part |
| E-02: structure–transport correlation | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The final GO content was calculated relative to the total ma… | 1 | Supported | none | High |
| A-02 | All epoxy-based samples exhibit a broad amorphous halo near … | 1 | Partially Supported | Minor | High |
| A-03 | The increase in scattering intensity below 2θ ≈ 8–10°, obser… | 1 | Unsupported | Minor | Medium |
| A-04 | X-ray diffraction reveals predominantly amorphous scattering… | 1 | Partially Supported | Major | Medium |
| A-05 | For nominal GO contents up to 6 wt.% relative to the epoxy r… | 1 | Supported | none | Medium |
| A-06 | These changes are consistent with a modest increase in the c… | 2 | Partially Supported | Minor | Medium |
| A-07 | the structural changes at the highest loading (GO-10) are co… | 2 | Unsupported | Minor | High |
| A-08 | The full-range XRD data also reveal a broad in-plane (100)/(… | 1 | Cannot Evaluate | Minor | High |
| B-01 | The intensity ratio ID/IG is approximately 0.87 when calcula… | 1 | Supported | none | High |
| B-02 | The D-band prominence relative to the epoxy band at 1608 cm⁻… | 1 | Supported | none | High |
| B-03 | Raman spectroscopy confirms the increasing contribution of t… | 1 | Supported | none | High |
| B-04 | while revealing no pronounced changes in the characteristic … | 1 | Partially Supported | Major | Medium |
| B-05 | For GO-10, the overall Raman signal is substantially weaker,… | 1 | Cannot Evaluate | Minor | High |
| C-01 | The total measurement uncertainty did not exceed 15%, includ… | 1 | Cannot Evaluate | Minor | Medium |
| C-02 | The thermal conductivity of all composites remains within th… | 1 | Supported | none | High |
| C-03 | The low-temperature conductivity plateau observed at lower G… | 2 | Supported | none | High |
| C-04 | Data for the intermediate compositions (GO-0.5 and GO-1) clo… | 1 | Cannot Evaluate | Minor | High |
| C-05 | Over the entire measured temperature range, the thermal cond… | 1 | Partially Supported | Minor | High |
| C-06 | the two compositions differ by only approximately 7% at 7 K,… | 1 | Supported | none | High |
| C-07 | The modest, non-monotonic conductivity enhancement indicates… | 2 | Partially Supported | Major | High |
| C-08 | GO incorporation modifies the temperature dependence of heat… | 2 | Partially Supported | Major | Medium |
| D-01 | a single Arrhenius term is insufficient to describe the meas… | 1 | Supported | none | High |
| D-02 | Including a second channel extends the description to 300 K … | 1 | Contradicted | Major | High |
| D-03 | three channels reproduce the measured temperature dependence… | 1 | Supported | none | High |
| D-04 | This fitting choice does not establish the physical absence … | 1 | Supported | none | High |
| D-05 | The experimental data are described by a phenomenological mu… | 1 | Supported | none | High |
| D-06 | characterized by distinct temperature scales ranging from a … | 2 | Partially Supported | Major | High |
| D-07 | For GO-6 and GO-10, the low-temperature plateau is no longer… | 2 | Partially Supported | Minor | High |
| D-08 | the moderate increase in κ from GO-0.25 to GO-3 (12–21%) is … | 2 | Unsupported | Major | High |
| E-01 | The modest magnitude of this increase is consistent with the… | 2 | Unsupported | Minor | Medium |
| E-02 | These results establish a correlation between structural org… | 2 | Unsupported | Critical | High |
| E-03 | the structural differences at the highest GO loading are not… | 1 | Supported | none | High |
| E-04 | graphene-based composites exhibiting enhanced thermal conduc… | 1 | Supported | none | High |
| E-05 | the curing-agent-to-resin ratio varies among the investigate… | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nataj et al., Nat. Commun. 2023 [23] | full_text | confirmed |
| C-002 | Jeżowski et al., arXiv:2611.14165 [41] | full_text | confirmed |
| C-003 | Danayat et al., MethodsX 2023 [7] | full_text | confirmed |
| C-004 | Wang et al., ACS AMI 2016 [8] | abstract | confirmed |
| C-005 | Korolyuk et al., Low Temp. Phys. 2025 [38] | metadata | unverified |

## Appendix C: Limits of this review

- Raw data were not available; all refits use points digitized from the raster figures (overlapping markers, parts hidden under fit lines).
- [23] and [7] were read as preprints; [8] as abstract; [38] not read.
- Glass-plateau background sources [31], [32] and the apparatus paper [26] were not opened; no finding rests on them.
- Ad hoc checklist items have no verified external benchmark and are the reviewer's judgement.
- Claims about data not shown (43° reflection, C–H region, absolute Raman intensity, GO-0.5/1 κ) could not be checked.
