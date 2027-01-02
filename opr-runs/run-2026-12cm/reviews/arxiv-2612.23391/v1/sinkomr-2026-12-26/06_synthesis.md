# Review of "A Spontaneous Cavitation Instability Reveals Rate-Dependent Mechanics of Soft Viscoelastic Solids"

| | |
|---|---|
| Paper | arXiv:2612.23391v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper embeds water droplets in four Sylgard 184 formulations, lets them shrink at 80 °C until the water cavitates, films both stages, fits a generalized Maxwell model to the fast transient, and joins the result to shear rheometry to give broadband moduli. The slow-to-fast switch of seven to eight orders in strain rate is well shown, and the oscillatory 10:1 transient is reproduced by the stated model. The broadband, unified description is not: integrating the paper's own combined five-branch model gives a cavity radius that misses the 10:1 data it is partly based on (10:1: peak 673 against 725 µm, final 627 against 668 µm). For the compliant formulations the stated closure and elasticity imply GPa-scale stresses at nucleation, the fitted branches relax far faster than the camera can resolve, and very different branch moduli can fit the same motion. A 2019 study had already recorded this two-timescale experiment in the same elastomer.

**In plain language.** A water droplet trapped in rubber slowly dries out until it suddenly bursts into a bubble, and filming this works nicely. Using the burst to measure how the rubber behaves when deformed very fast is promising but not yet demonstrated here. The combined material curves in particular should not be used as material data.

## 2. What the paper establishes

- The same specimen is loaded over hours and then moves over microseconds (A-01), with peak boundary strain rates separated by at least seven orders of magnitude (A-02).
- Shrinkage follows the diffusion-limited law (B-01); the branches are relaxed during it (A-04); creasing sets in near a stretch of 0.76, in line with earlier work (B-05).
- Compliant formulations reach smaller, much more scattered effective stretches before cavitating (B-04).
- The stated model can follow the overdamped 17.5:1 event, though not with the Table 2 means (D-02).
- Spontaneous cavitation gives a loading pathway unlike forced cavitation, and can probe transient response (F-01, F-02).
- For one event shown, a two-branch Maxwell model follows the oscillations better than Kelvin-Voigt (D-05); damping cannot be read off one property (D-06).
- Over 1-100 rad/s the specimens are predominantly elastic (E-01); the model's high-frequency algebra (E-07) and the gap beyond the master curves (E-08) are correctly stated.
- Sound practice: raw radius histories with their scatter are plotted, both stages are filmed, interpolated points are declared not independent, and several limits of the pressure and broadband results are stated.

## 3. Main problems

### 3.1 Critical

#### I-1: The combined model does not describe the data (E-05)

Branches 3-5 (relaxation times of 9 ms or more) were fitted to rheometry and branches 1-2 to the transients with 3-5 absent. Over a 100 µs event the slow branches act as extra springs (0.225 MPa for 10:1, about half of G). The reviewer integrated SI Eqs. 29-42 with the Table 2 means, initial radius 515 µm and equilibrium radius 668 µm (read from Fig. 1F).

![Integrated two-branch and five-branch models against the Fig. 1F landmarks](figures/combined_model_10to1.png)

*What to look at: the dashed five-branch curve settles about 40 µm below the measured final radius. Redrawn by the reviewer from the equations and Table 2 of Kim et al., arXiv:2612.23391v1; data points read from Fig. 1F.*

The two-branch model gives a peak of 715 µm (data 725) and ends at 668; the five-branch model gives 673 and 627. The result is unchanged for initial radii of 505 to 525 µm and fast-branch values scaled by 0.5 to 1.5. No fast-branch values can restore the final radius: it follows from a static balance, and the low-speed camera confirms 668 µm after the slow branches have relaxed (Fig. 1E). Per-event parameters are not published, so this uses the means. The Discussion says combination does not automatically reproduce the trajectories; the abstract's conclusion drops that limit. Resolution: refit the transients with branches 3-5 held fixed and show one model against both data sets.

### 3.2 Major

#### I-2: Compliant-formulation transients and parameters (D-03, D-04, E-06; D-01)

The closure pb R³ = const (Eqs. 40-42) puts about 1 GPa of gas in the Fig. 2 cavity at nucleation (radius 27 µm, final 577 µm), and the neo-Hookean term adds about 10 GPa. The stated model can follow that event, but not with the Table 2 means, and per-event values are not published (D-02). In the reviewer's quick refits to points read from Fig. 2F, one branch modulus of 100 MPa or of 1 kPa, with the other values readjusted, fits almost equally well; a vapour-pressure closure lowers the fitted viscosities by about 45%. The fitted relaxation times of 0.3 µs (17.5:1) are about 30 times shorter than the 10 µs frame interval, and the scatter is comparable with or larger than the values. The predicted stiffening of the compliant formulations to about 20 MPa therefore is not established. No fit is shown for 12:1 or 25:1 (D-01). Resolution: a justified closure, identifiability intervals, all 12 fits and the code.

#### I-3: Broadband spectra and rheometry consistency (E-02, E-03, E-04)

The master curves of SI Fig. 9 and the sweeps of Fig. 4B are both given at 80 °C and differ: by about tenfold in 10:1 loss modulus at 1 rad/s and twofold in 17.5:1 storage modulus. The fitted rheometry branches give loss moduli 2 to 9 times above Fig. 4B, matching instead the mean symbols of Fig. 4D. Between 100 rad/s and the EIC range the master curves are the only data, and at 10^3 to 10^4 rad/s the 10:1 model loss modulus lies 4 to 7 times below them and falls where they rise at 10^3. Resolution: one overlay of all three, and a joint fit.

#### I-4: Cavitation pressures of the compliant formulations (C-02, C-03)

Table 1's statistics imply that each mean near -120 MPa comes from one event of about 300 to 360 MPa (λc near 0.11) and two of 0.6 to 40 MPa; geometric means are about 8 and 28 MPa. The Fig. 2 specimen itself gives about 290 MPa. That is twice the largest water tension in the sources read, 140 MPa [C-005], far above 17 MPa measured acoustically at 80 °C [C-006], and beyond the spinodal drawn in the paper's Fig. 3B. The spherical formula is being used on creased cavities. Resolution: per-event values and a shape-aware stress analysis.

## 4. Minor and cosmetic points

- A-03: the abstract's slow range 10^-4 to 10^-3 s^-1 omits SI Table 2 values up to 8×10^-3.
- B-06: the two cameras' critical radii differ "slightly" only for 10:1; for the 17.5:1 example they are about 72 and 27 µm (Fig. 2C, 2D).
- F-01: Bruning et al., the paper's Ref. 40, had reported evaporation-driven cavitation in 10:1 Sylgard 184 with slow and high-speed cameras, creasing, the underdamped to overdamped change and a viscoelastic Rayleigh-Plesset analysis [C-001]; spontaneous cavitation under evaporative tension in hydrogels was also filmed earlier [C-007]. The introduction should say what is new: the four-formulation series and the Maxwell-branch inversion.
- B-02: Req^s is called the initial radius in the text and the post-cavitation radius in Table 1; the figures use the latter.
- B-03: only Sf·Dw is measured; Dw is 6 to 40 times the sorption values of Harley et al. [C-003].
- C-01: Eq. S37 with tabulated values gives about 1.3 MPa for 10:1, not 0.98.
- C-04: the two-order spread depends on the formula used past creasing.
- F-03: the initial state is well defined only for spherical cavities.
- Two SI references read "Fig. ??".

## 6. References

Bruning et al. supports its use and contains much of the experiment [C-001]. Harley et al. supports in part [C-003]. Magaletti, Zheng and Herbert support the plotted curves and data [C-009, C-005, C-006]. Milner et al. could not be read beyond the abstract [C-002]; Estrada et al. could not be read [C-011]. Vincent et al. [C-007] and Wheeler and Stroock [C-010] are relevant and not cited.

## 7. Methods

Imaging and raw histories are sound for spherical cavities. The gaps are: no spatial calibration or radius uncertainty; EIC specimens probably cure further during hours at 80 °C while rheometry specimens do not (a hypothesis, testable by a time sweep) [C-008]; a pressure formula and closure used far outside their range [C-012]; four-parameter fits without residuals or identifiability tests; arithmetic means of strongly skewed values; data and code not yet available.

## 8. What would settle the open questions

1. **(Resolves I-1.)** Refit R(t) with branches 3-5 fixed, or fit one spectrum jointly; show it against both data sets.
2. Release code, the 12 histories and per-event parameters (I-2).
3. Test other pressure closures and report intervals on G1, G2, µ1, µ2.
4. Overlay frequency sweeps, master curves and model for each formulation.
5. Report per-event λc and pressures with a shape-aware analysis.
6. Time sweep at 80 °C to measure continued cure.
7. Validate the inversion on a material with known high-rate response.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: intrinsic rate switch | established |
| A-02: seven to eight orders in rate | established |
| D-01: model captures dynamics in four formulations | established in part |
| E-04: broadband moduli reconstructed | established in part |
| E-05: unified constitutive description | contradicted |
| F-01: a different loading pathway | established (not new: Ref. 40) |
| F-02: a probe of transient mechanics | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | rate switch observed | 1 | Supported | none | High |
| A-02 | seven to eight orders | 2 | Supported | none | High |
| A-03 | quoted rate ranges | 1 | Partially Supported | Minor | High |
| A-04 | equilibrium response during evaporation | 1 | Supported | none | High |
| B-01 | diffusion-controlled shrinkage | 1 | Supported | none | High |
| B-02 | definition of Req^s | 1 | Contradicted | Minor | High |
| B-03 | diffusivity | 2 | Partially Supported | Minor | Medium |
| B-04 | critical stretch | 2 | Supported | none | Medium |
| B-05 | creasing stretch | 1 | Supported | none | Medium |
| B-06 | two cameras differ slightly | 1 | Contradicted | Minor | High |
| C-01 | pressures for 10:1 and 12:1 | 2 | Partially Supported | Minor | Medium |
| C-02 | mean pressures of compliant formulations | 3 | Partially Supported | Major | Medium |
| C-03 | comparison with deeply metastable water | 3 | Unsupported | Major | High |
| C-04 | two orders of magnitude | 2 | Partially Supported | Minor | Medium |
| D-01 | model captures dynamics in four formulations | 2 | Partially Supported | Major | Medium |
| D-02 | 17.5:1 fit | 2 | Supported | none | Medium |
| D-03 | pressure closure | 2 | Unsupported | Major | Medium |
| D-04 | identification of two fast branches | 2 | Unsupported | Major | High |
| D-05 | generalized Maxwell against Kelvin-Voigt | 1 | Supported | none | Medium |
| D-06 | damping not from one property | 1 | Supported | none | High |
| E-01 | storage modulus exceeds loss modulus | 1 | Supported | none | High |
| E-02 | master curves | 2 | Partially Supported | Major | High |
| E-03 | rheometry model agrees with measurements | 2 | Partially Supported | Major | Medium |
| E-04 | broadband reconstruction | 2 | Partially Supported | Major | High |
| E-05 | unified constitutive description | 2 | Contradicted | Critical | High |
| E-06 | stiffening of compliant formulations | 2 | Unsupported | Major | High |
| E-07 | viscosity tail | 1 | Supported | none | High |
| E-08 | fast times beyond master curves | 1 | Supported | none | High |
| F-01 | a different loading pathway | 2 | Supported | none | Medium |
| F-02 | a means of probing transient mechanics | 2 | Supported | none | Medium |
| F-03 | initial state from quasi-static deformation | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bruning, Costalonga, Snoeijer, Marin, Turning drops into bubbles: cavitation by vapor diffusion through elastic networks, Phys. Rev. Lett. 123, 214501 (2019) | full_text | confirmed |
| C-002 | Milner, Jin, Hutchens, Creasing in evaporation-driven cavity collapse, Soft Matter 13, 6894 (2017) | abstract | confirmed |
| C-003 | Harley, Glascoe, Maxwell, Thermodynamic study on dynamic water vapor sorption in Sylgard-184, J. Phys. Chem. B 116, 14183 (2012) | abstract | confirmed |
| C-005 | Zheng, Durben, Wolf, Angell, Liquids at large negative pressures: water at the homogeneous nucleation limit, Science 254, 829 (1991) | abstract | confirmed |
| C-006 | Herbert, Balibar, Caupin, Cavitation pressure in water, Phys. Rev. E 74, 041603 (2006) | abstract | confirmed |
| C-007 | Vincent, Marmottant, Quinto-Su, Ohl, Birth and growth of cavitation bubbles within water under tension confined in a simple synthetic tree, Phys. Rev. Lett. 108, 184502 (2012) | full_text | confirmed |
| C-008 | Varner, Cohen, Explaining the spread in measurement of PDMS elastic properties: influence of test method and curing protocol, Soft Matter 20, 9174 (2024) | full_text | confirmed |
| C-009 | Magaletti, Gallo, Casciola, Water cavitation from ambient to high temperatures, Sci. Rep. 11, 20801 (2021) | full_text | confirmed |
| C-010 | Wheeler, Stroock, The transpiration of water at negative pressures in a synthetic tree, Nature 455, 208 (2008) | abstract | confirmed |
| C-011 | Estrada, Barajas, Henann, Johnsen, Franck, High strain-rate soft material characterization via inertial cavitation, J. Mech. Phys. Solids 112, 291 (2018) | metadata | unverified |
| C-012 | Mancia et al., Acoustic cavitation rheometry, Soft Matter 17, 2931 (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- Publisher pages for Milner, Harley, Zheng, Herbert (abstracts only) and Estrada (not read) were refused or had no open copy.
- The forward integration and the pressure reconstruction are the reviewer's own calculations from the published equations, Table 1 and 2 values and radii read from figures. Per-event parameters, raw data and code were not available. The interfacial tension (0.06 N/m) was assumed and has negligible effect.
- The refits of Fig. 2F use 12 points read from the figure (about ±30 µm) and a short optimisation; they show what the model can do, not the authors' values.
- The three-event λc sets in I-4 are inferred from summary statistics, not reported values.
- Values read from plots carry the stated reading uncertainties.
- No person has checked this review.
