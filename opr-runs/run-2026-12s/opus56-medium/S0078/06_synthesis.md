# Review of "From Processing to Functionality: Engineering Accessible Material States in Cu-Embedded SiOx Memristive Devices"

| | |
|---|---|
| Paper | arXiv:2609.30047, v1 (24 September 2026) |
| Notices on the paper | none found (arXiv page opened 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper aims to link sputtering conditions to the behaviour of Cu-embedded SiOx memristive devices. It sorts more than 50,000 measured I–V curves into seven types and assigns each type an oxygen-vacancy density with a device model. Separately, it simulates the plasma and the ion bombardment of the film to explain where those vacancies come from. The empirical part holds: the type of device depends strongly on wafer position, less on power and time, and recorded settings do not fix it. The link to defects does not hold as written. The vacancy and Cu densities attached to the seven types were chosen, not inferred. The companion paper that supplies them calls the Cu trend an "assumption" [C-001]. The two halves are also never compared position by position. When the paper's own Fig. 7 is followed through its Fig. 8a, the simulated vacancy density stays nearly flat from centre to edge, while the reconstructed one rises 5- to 8-fold. The simulated share of Si-Si bonds does rise, but the paper does not link it to the devices. The most important reason for the review's conclusion is the first: the central quantity, the "latent descriptor", is an input to the analysis.

**In plain language.** The authors measured a very large number of small memory devices and found that where a device sits on the wafer strongly affects how it behaves. They then used computer models to argue that missing oxygen atoms explain this. But the amounts of missing oxygen were picked to go with each type of device, so they cannot count as a discovery. A separate simulation in the same paper does not show the pattern it is meant to explain. Simpler causes, such as the film being thinner near the edge of the wafer, were not checked.

## 2. What the paper establishes

- **A large, consistent data set (A-01, A-02).** More than 50,000 devices on 50 wafers, with a stated preprocessing chain and hyperparameters.
- **Wafer position matters most (B-05).** Among eight recorded variables, radius changes regime yields by up to about 15 %, against about 6 % for time and power. Raw wafer maps show it directly.
- **Large spread at the same nominal settings (B-01).** Two wafers made at 125 W and 50 s look quite different (Fig. S2 a, c). Recorded settings shift the odds of each regime but do not fix it (B-02, in part).
- **Capacitive curves form a separate group on the map (A-06).** The device model can produce curves of all seven shapes.
- **One plasma simulation predicts a radial gradient (D-01).** x falls from about 1.7 to 1.27, along with ion flux and energy. The tenfold underestimate of the deposition rate is disclosed (D-03).
- **MD details are well documented (E-07).** Defect criteria are explicit and an equilibration test is reported in full, including the 19 % change in vacancy density.
- **The reconstructed map does show an earlier, stronger edge rise at 125 W (C-05).** This holds for either way of averaging.
- Weak dependence on device area is compatible with devices larger than any defect correlation length (F-06). The cited Cu transport calculation supports its sentence (C-10).

## 3. Main problems

### 3.1 Critical

#### I-1: The latent defect state is an input, not a finding (C-01, C-04, C-06, C-07, C-08, C-09)

The seven pairs of vacancy and Cu density in Fig. 6a carry the reverse chain. The paper says they were "retrieved" and that they "reveal" a correlation.

- Ref. [32] lists the same values as model inputs. It says the Cu density rises and "is then kept constant", and that this "represents the assumption" about when Cu pancakes are in place. The assumption is motivated by heat-treatment experiments, not by vacancy data. It also says the vacancy values "were chosen to represent" each type, with reference to the present paper's radial trend [C-001]. Each paper leans on the other for the scale.
- Background conductivity, the Poole–Frenkel prefactor, permittivity, barrier heights and Cu layer thickness all change between the seven sets, two of them by three to four and a half decades. The authors could reply that ref. [32] writes several of these as functions of the defect density. Those functions are assumed and tuned to the measured current levels [C-001], so they impose the ordering by vacancy density. They do not show it.
- The descriptor is said to capture structural disorder and defect topology. The model leaves out "atomistic network topology" by design (p. 25).
- No Cu profile is measured or simulated. Four of the seven types share one Cu density while the vacancy density changes 20-fold. The "self-limiting" uptake is that plateau.
- The agreement of the vacancy map with the switching types is automatic, because the map is computed from them.

What survives: the model reproduces the seven shapes with sets in which more vacancies go with more conduction. *To resolve:* a fit with all parameters free, on curves that keep absolute current, and a measured vacancy or Cu profile.

#### I-2: The forward simulations do not reproduce the landscape they are said to explain (E-05, E-06, F-01, F-02)

The two chains meet in one sentence: the vacancy ranges are "comparable" (p. 14). The paper's figures allow a stricter test. At the wafer centre (x ≈ 1.7, ion-to-Si ratio about 1) MD gives 0.60–0.73 nm⁻³. At the edge (x ≈ 1.27) it gives 0.48–0.59 if the Si flux is uniform, or 0.73–0.89 if it falls with the ion flux. That is a change by a factor of 0.8 to 1.2. The reconstruction (Fig. 6b, 55 s) rises from about 0.12 to 1.0 at 125 W and from 0.10 to 0.55 at 200 W. At the centre the two differ by a factor of about 5 to 7. Dangling bonds and non-bridging oxygen are nearly flat too.

The strongest reply is that the descriptor means more than vacancies (p. 17), and that x falls below 1.7 near 15–20 mm, where the 125 W landscape starts to rise. The Si-Si to Si-O ratio does grow about 5-fold along the path. But the paper connects the chains only through vacancies and never ties that ratio to the device model. At 200 W the rise starts near 35 mm, which nothing simulated explains. A structural origin is plausible, not shown.

The radial Si flux is not given, so the two limits above bracket it. The conclusion holds for both. Power and time were not simulated at all.

So the atomistic results are not shown to be the origin of the landscape (E-06). The framework (F-01) and the cascade (F-02) survive as a proposal: the parts exist, the connection is not demonstrated. *To resolve:* overlay the forward prediction on Fig. 6b, at both powers.

#### I-3: Averaging over subdomains reduces variability (F-03, F-04)

The abstract explains the "pronounced variability of large-area devices" by integration over many local subdomains. For independent subdomains the relative spread between devices falls as 1/√N. With 10 nm regions, a 100 µm² device has 10⁶ of them and a spread near 0.1 % of the local one. With the Cu pancakes as units (0.30 µm⁻² [C-001]), there are 30 to 750 per device, a spread of 18 % to 4 %, and small devices should vary about five times more than large ones. The paper reports strong variability and almost no area dependence. Differences between devices that are uniform within each device, or one dominant weak spot, fit better.

The ensemble picture itself is reasonable for the gradual regimes and has support in ref. [31] [C-003]. The paper also allows for localized high-defect paths that dominate a device (p. 17); that is a weak-spot picture, not integration. *To resolve:* the spread of adjacent devices against area; the existing data should already contain it.

### 3.2 Major

#### I-4: Fig. 6b is a geometric mean, which enlarges the radial rise (C-03)

The text describes a yield-weighted expectation value. Recomputing it from Figs. 5 and 6a gives 0.80 (centre) and 2.57 nm⁻³ (edge) at 125 W and 50 s. The figure shows 0.11–0.14 and 0.91–1.11, which match the geometric mean (0.12 and 1.09). With the stated average, the rise is about 3-fold at 125 W and 2-fold at 200 W, not 9-fold and 5-fold. The direction of the trends is the same. *To resolve:* state the formula and show both.

#### I-5: Other causes of the spread and of the radial trend are not tested (B-02, D-04, D-06)

Cu deposition time was varied between 1.3 and 1.9 s but is not among the analysed variables. In an evaporated version of this stack, the memory window was 12 times larger at 0.55 than at 0.7 nm Cu, with a slightly thinner oxide [C-002]. Ageing time and other variables are averaged over, so they appear as spread. The film is likely to be thinner at the wafer edge, and thicker at higher power or longer time; more thickness favours capacitive devices, as observed. The paper mentions neither thickness profile. Only one plasma condition was simulated, so the attribution of the power effect to the plasma is an inference. *To resolve:* thickness, composition and Cu content against radius, and yields compared at equal thickness.

#### I-6: The simulated composition depends on the flux that is wrong by a factor of ten (D-02)

The paper corrects the Si flux for the ion-to-Si ratio but argues that x is a "relative" quantity and barely affected. In its own surface balance, x is set by oxygen arrival against Si arrival. A tenfold higher Si flux would lower x, possibly by a lot. The surface and target would respond and soften this, but no estimate is given. *To resolve:* a run with the yield scaled to the measured rate, or one measured composition.

#### I-7: MD: a contour read as a transition, and a density trend of the wrong sign (E-01, E-02)

The Si-Si to Si-O ratio shows no break at x = 1.7. That value is where the lowest contour, 0.1, falls. Simple bond counting, (2 − x)/(2x), gives 0.1 at x = 1.67 with no transition. Below 1.7 the simulated ratio grows faster than counting predicts, vacancy density levels off, and stress stops growing with ion flux. So a gradual crossover is shown; a transition point is not. Photoemission found near-random bonding statistics [C-005].

The text says the density behaviour is "consistent with experimentally observed reductions in density" with oxygen deficiency. Fig. 8c shows density rising from about 2.21 at x = 1.7 to 2.35–2.40 g cm⁻³ at x = 1.0 at low ion flux, and the SI says the same. This was the only experimental check of the simulated density in the composition range that matters at the wafer edge. *To resolve:* plot the ratio against x, and compare with measured densities of sub-oxide films.

#### I-8: Continuity and robustness of the seven regimes are not tested (A-04, A-05)

A self-organising map makes neighbours similar by design, so smooth transitions on the map do not show a continuous state space. The seven types come from a hand-guided aggregation with no stated rules. Three other algorithms are said to have failed, with no results shown. The 16.5 % and 17.1 % deviations have no reference value. *To resolve:* a null data set, and distances from each class to every centroid.

#### I-9: Control is claimed but not demonstrated (F-07)

No device was made at a condition chosen from the framework. The yield maps are a useful empirical guide for this reactor. *To resolve:* one validation wafer with yields predicted in advance.

## 4. Minor and cosmetic points

- B-04: the capacitive share rises with time at both powers, so "inversion" overstates Fig. 5.
- B-03: the resistive share is flat near 9 % in the wafer centre and hardly changes at 200 W between 75 and 100 s.
- B-07: "the three most influential variables" is true of the eight analysed; Cu time is missing.
- B-06: the 0–1.25 % O2 range could not be checked. If it is right, films made at 5–25 % O2 should be near SiO2, which does not sit well with x = 1.25–1.7.
- C-02: with nVO,min = 0.02 as printed, Eq. (1) misses the capacitive point by 74 %; about 0.0245 nm⁻³ is needed.
- E-04: defect densities differ by factors of about 4, not 10, over most of Fig. 8a.
- F-05: smaller devices are expected to be "more deterministic". Less averaging would make single devices purer but less alike. The Conclusion does not use this.
- E-03: the largest stress, −456 MPa, is slightly outside the quoted range.
- E-08: the cited transition at x = 1.5 is electronic.
- D-05: the estimate covers electron heating, not electronic defect creation.
- A-03: the learning rate and the iteration count both sit at the edge of their search ranges.
- The captions of Figs. 8 and S7 give x ∈ [0, 1]; the axis is 1.0 to 2.0. The SI writes "neutron" for "neuron" (p. S1).
- Fig. S2 seems to be interpolated: its grid is several times finer than about 1,000 devices per wafer. This should be stated.

## 6. References

- [32] supports its use in part: it supplies the model, but describes as assumed or chosen what the paper calls retrieved.
- [30] supports the use made of it. Its results on thickness are relevant and not discussed.
- [31] (abstract) shows Cu redistribution driven by heat; the abstract does not link it to vacancy density.
- [40] (abstract) supports the open-volume trend, in films made by chemical vapour deposition; the simulation does not follow it.
- [43] (abstract) supports an electronic transition, not a structural one.
- [45] (abstract) supports the sentence it is cited for.
- [33], [34] (abstracts) support a general role of defects in other oxides.
- [38] and [58] were reached only as records, and [59] not at all.

## 7. Methods

- **Data and yields:** correcting for uneven sampling with density estimates is sound. Wafers, not devices, are the replicates for process settings, and no wafer-level uncertainty is given. Wafer centres were chosen to minimise azimuthal variance, which favours radial patterns; the effect should be shown.
- **Clustering:** preprocessing is clear. Per-curve normalisation removes absolute current, the best constraint for the inversion.
- **Device model:** no uniqueness test. This is the weakest link.
- **Plasma model:** detailed, with a disclosed rate error; not checked against film composition or thickness.
- **MD:** explicit defect criteria and a proper equilibration test; no replicate count, and one ion energy (35 eV) although the plasma run gives 17–27 eV.
- **Availability:** data on request; nothing on code.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical findings.

1. **A global fit of the device model** with all parameters free, on curves with absolute current, reporting the range of vacancy density allowed for each regime (I-1).
2. **An overlay of the forward prediction on Fig. 6b**: MD vacancy density along the simulated radius, at 125 and 200 W, with the Si flux and ion energy at each radius (I-2).
3. **Spread between adjacent devices against area**, from the existing data (I-3).
4. SiOx thickness, composition and Cu content against radius on one wafer (I-5, I-6).
5. A vacancy-sensitive measurement at the centre and edge (I-1, I-2).
6. The formula behind Fig. 6b (I-4).
7. Variance split between wafers, within wafers and between neighbours, with Cu time included (I-5).
8. One validation wafer (I-9).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: More than 50,000 devices analysed | established |
| A-04: Clustering reveals a continuous state space | established in part |
| B-02: No deterministic process-to-performance mapping | established in part |
| B-05: Wafer position is the dominant variable | established |
| C-06: Vacancy density is the latent descriptor | not established |
| C-07: Descriptor coupled to Cu redistribution | not established |
| C-08: Descriptor coupled to electrical response | established in part |
| D-04: Radial variability comes from plasma gradients | established in part |
| E-06: MD gives the origin of the defect landscape | not established |
| F-01: Framework links plasma to functionality | established in part |
| F-02: Behaviour is a probabilistic cascade | established in part |
| F-03: Behaviour is an ensemble response | established in part |
| F-04: Ensemble integration explains variability | not established |
| F-07: Framework for understanding and control | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | More than 50,000 devices analysed | 1 | Supported | none | High |
| A-02 | Map size follows the usual rule | 1 | Supported | none | High |
| A-03 | SOM training has converged | 1 | Partially Supported | Minor | Medium |
| A-04 | Clustering reveals a continuous state space | 2 | Partially Supported | Major | Medium |
| A-05 | Seven regimes are robust and interpretable | 2 | Unsupported | Major | Medium |
| A-06 | Capacitive curves are set apart | 1 | Supported | none | Medium |
| B-01 | Variability at identical settings | 1 | Supported | none | High |
| B-02 | No deterministic process-to-performance mapping | 2 | Partially Supported | Major | High |
| B-03 | Resistive fraction falls with time | 1 | Partially Supported | Minor | Medium |
| B-04 | Power induces an inversion of regimes | 2 | Partially Supported | Minor | Medium |
| B-05 | Wafer position is the dominant variable | 2 | Supported | none | Medium |
| B-06 | Composition is tuned at low O2 fraction | 1 | Cannot Evaluate | Minor | Low |
| B-07 | The three most influential variables | 2 | Partially Supported | Minor | High |
| C-01 | Cu and vacancy densities share one trajectory | 2 | Unsupported | Major | High |
| C-02 | Coefficients of Eq. (1) | 1 | Partially Supported | Minor | High |
| C-03 | Fig. 6b is an ensemble average | 2 | Partially Supported | Major | High |
| C-04 | Vacancy trend agrees with switching types | 2 | Unsupported | Major | High |
| C-05 | Earlier, steeper vacancy rise at 125 W | 1 | Supported | none | High |
| C-06 | Vacancy density is the latent descriptor | 3 | Unsupported | Critical | High |
| C-07 | Descriptor coupled to Cu redistribution | 3 | Unsupported | Critical | High |
| C-08 | Descriptor coupled to electrical response | 2 | Partially Supported | Major | Medium |
| C-09 | Self-limiting Cu uptake | 2 | Unsupported | Major | High |
| C-10 | Cu transport depends on local structure | 1 | Supported | none | Medium |
| D-01 | Simulated x falls from 1.7 to 1.25 | 2 | Supported | none | High |
| D-02 | x is insensitive to the tenfold rate error | 2 | Unsupported | Major | Medium |
| D-03 | Deposition underestimated tenfold | 1 | Supported | none | Medium |
| D-04 | Radial variability comes from plasma gradients | 2 | Partially Supported | Major | High |
| D-05 | Electrons are not the main cause | 1 | Partially Supported | Minor | Medium |
| D-06 | Power regulates the defect transition | 2 | Partially Supported | Major | High |
| E-01 | Topological transition at x ≈ 1.7 | 2 | Partially Supported | Major | Medium |
| E-02 | Density trend agrees with experiment | 2 | Contradicted | Major | High |
| E-03 | SiO2-like density and stress in range | 1 | Partially Supported | Minor | Medium |
| E-04 | Defect densities one decade apart | 1 | Partially Supported | Minor | High |
| E-05 | MD and device-model vacancies agree | 2 | Partially Supported | Major | High |
| E-06 | MD gives the origin of the defect landscape | 3 | Unsupported | Critical | Medium |
| E-07 | Structural descriptors converged | 1 | Supported | none | High |
| E-08 | Transition close to a reported one | 1 | Partially Supported | Minor | Medium |
| F-01 | Framework links plasma to functionality | 3 | Partially Supported | Major | High |
| F-02 | Behaviour is a probabilistic cascade | 3 | Partially Supported | Major | High |
| F-03 | Behaviour is an ensemble response | 2 | Partially Supported | Major | Medium |
| F-04 | Ensemble integration explains variability | 3 | Unsupported | Critical | Medium |
| F-05 | Smaller devices are more deterministic | 2 | Unsupported | Minor | Medium |
| F-06 | Devices exceed the correlation length | 1 | Supported | none | Medium |
| F-07 | Framework for understanding and control | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Yarragolla, R. Lamprecht, T. Gergs, O. Gronenberg, H. Kohlstedt, T. Mussenbrock, J. Trieschmann, On the physical origins of switching diversity in Cu-embedded SiOx memristive devices (2026) | full_text | corrected |
| C-002 | R. Lamprecht, L. Vialetto, T. Gergs, F. Zahari, R. Marquardt, H. Kohlstedt, J. Trieschmann, Thickness-Related Analog Switching in SiOx/Cu/SiOx Memristive Devices for Neuromorphic Applications, Advanced Engineering Materials 27, 2401824 (2025) | full_text | corrected |
| C-003 | R. Lamprecht et al., Mimicking Silent Synapse Recruitment: A SiOx/Cu-Pancake Memristive Device For Analog Neuromorphic Computing, Advanced Functional Materials 36, e77024 (2026) | abstract | confirmed |
| C-004 | R. S. Brusa et al., Structural evolution in Ar+ implanted Si-rich silicon oxide, Journal of Applied Physics 94, 7483 (2003) | abstract | confirmed |
| C-005 | F. G. Bell, L. Ley, Photoemission study of SiOx (0≤x≤2) alloys, Physical Review B 37, 8383 (1988) | abstract | confirmed |
| C-006 | D. M. Guzman, N. Onofrio, A. Strachan, Stability and migration of small copper clusters in amorphous dielectrics, Journal of Applied Physics 117, 195702 (2015) | abstract | confirmed |
| C-007 | C. Wu et al., Reversible and Controllable Transition Between Filamentary and Interfacial Resistive Switching in HfO2-Based Memristors, Advanced Electronic Materials 12, e00644 (2026) | abstract | confirmed |
| C-008 | F. Gul, H. Efeoglu, ZnO and ZnO1−x based thin film memristors: The effects of oxygen deficiency and thickness in resistive switching behavior, Ceramics International 43, 10770 (2017) | abstract | confirmed |
| C-009 | V. Bhatt, S. Chandra, Silicon dioxide films by RF sputtering for microelectronic and MEMS applications, Journal of Micromechanics and Microengineering 17, 1066 (2007) | abstract | confirmed |
| C-010 | L. Šimurka et al., Mechanical and optical properties of SiO2 thin films deposited on glass, Chemical Papers 72, 2143 (2018) | metadata | unverified |
| C-011 | M. Lanza et al., Recommended Methods to Study Resistive Switching Devices, Advanced Electronic Materials 5, 1800143 (2019) | abstract | confirmed |
| C-012 | E. D. van Hattum, W. M. Arnoldbik, A. Palmero, F. H. P. M. Habraken, On-line characterisation of radiofrequency magnetron sputter deposition of SiOx using elastic recoil detection, Thin Solid Films 494, 13 (2006) | metadata | unverified |
| C-013 | N. Tomozeiu, J. J. van Hapert, E. E. van Faassen, W. Arnoldbik, A. M. Vredenberg, Journal of Optoelectronics and Advanced Materials 4, 513 (2002) | none | unverified |
| C-014 | D. Z. Gao, J. Strand, M. S. Munde, A. L. Shluger, Mechanisms of Oxygen Vacancy Aggregation in SiO2 and HfO2, Frontiers in Physics 7, 43 (2019) | abstract | confirmed |
| C-015 | D. Z. Gao, A.-M. El-Sayed, A. L. Shluger, A mechanism for Frenkel defect creation in amorphous SiO2 facilitated by electron injection, Nanotechnology 27, 505207 (2016) | abstract | confirmed |

## Appendix C: Limits of this review

- Values from Figs. 4 to 9 were read from the images by colour matching. Reading errors are given where they matter. The authors' numbers would replace them.
- The forward test in I-2 depends on the ion-to-Si ratio, for which the paper gives one value and no radial profile. Two limiting cases were used.
- Six of the eight cited sources behind Critical and Major findings or their alternatives were read as abstracts. Refs. [38] and [58] were reached only as records and [59] not at all; B-06 and part of E-03 rest on them.
- Ref. [31], cited for further device details and for the area dependence, was read only as an abstract. Some of the details listed as unstated may be there.
- Several checklist benchmarks for clustering, inversion, plasma and MD practice are the reviewer's judgement, without a verified source.
- Raw data and code were not available.
