# Methods deep-dive

## Topic 1: Sample sets and characterisation coverage

**What the paper does.** Structure, EELS, room-temperature VSM and FMR on 20, 7 and Pt/7 nm; temperature-dependent VSM on 20 nm; Hall on Pt/3, 8, 15 nm (Secs. 2, 4).

**What standard practice requires.** The samples that carry a conclusion are characterised, at least in thickness and composition.

**Assessment.** Gap. No sample is in both the transport set and the structural or magnetic set; the 3, 8 and 15 nm thicknesses and Gd profiles are unmeasured. The interfacial region (3-4 nm) is as large as the whole 3 nm film.

**Claims affected.** D-02, D-05, D-06, E-06, E-11.

**What would close it.** XRR, EELS and magnetometry on the Hall samples.

## Topic 2: Magnetometry on a paramagnetic substrate

**What the paper does.** "Systematically subtracted" SGGG background (Sec. 2.2).

**What standard practice requires.** A stated subtraction, ideally with a bare substrate measured the same way (unverified judgement; C-003 states that a subtraction was made).

**Assessment.** Gap. Estimated film-equivalent substrate signal at 20 K, 20 mT is about 3.7e4 kA/m: chi = C/(T+2)/Vm with C = 23.6 emu K/mol and Vm = 146 cm3/mol gives SI chi = 0.092; M = chi H = 1.5 kA/m over an assumed 0.5 mm, times 0.5 mm / 20 nm (2.5e4) = 3.7e4 kA/m. The estimate scales with substrate thickness and Gd content (roughly a factor of 2). Loop noise in Fig. 4a is about ±20 kA/m.

**Claims affected.** C-02, D-01, D-02, D-03.

**What would close it.** Publish raw loops, bare-substrate data and the subtraction recipe.

## Topic 3: Hall data processing and extraction of the hump

**What the paper does.** Linear ordinary-Hall subtraction, single tanh AHE, residual called SH-THE, Gaussian curves through maxima (Sec. 2.4).

**What standard practice requires.** Test against multi-component AHE [C-018, C-019]; state conversion and fit parameters.

**Assessment.** Gap. Raw features are clear (sound). The conversion to resistivity is not stated; plotted values for 8 nm do not follow from the loop in Fig. S4a with the Pt thickness; the 3 nm map (Fig. 5b) disagrees with Fig. 5c at 350 K; Fig. 4f at 240 K disagrees with Fig. 4e. Methods give 10-370 K while Fig. 5c has a point near 375 K.

**Claims affected.** E-02, E-03, E-06, E-07, E-09, D-09.

**What would close it.** Tabulated raw and residual curves for all devices, formula, multi-component fits.

## Topic 4: FMR

**What the paper does.** Broadband in-plane FMR, multi-Lorentzian fits, Kittel and linewidth fits (Figs. 3, S2, S3).

**What standard practice requires.** Linear linewidth over a broad range before quoting alpha (unverified judgement).

**Assessment.** Sound for Meff and g, with fit uncertainties and an explicit upper-bound statement for 20 nm. Weak for alpha differences; no 3 nm data. Table 2 Hu uncertainties (±10.4 for Pt/7 nm) exceed what the listed Ms uncertainty (±4 kA/m, ±5 mT) implies, a minor inconsistency.

**Claims affected.** C-07, C-09, C-10, F-02.

**What would close it.** Higher-frequency FMR and a 3 nm film.

## Topic 5: Interface analysis

**What the paper does.** XRR with an added layer, HRTEM, three-point EELS (Figs. 2, S1f).

**What standard practice requires.** A quantified line profile and XRR parameters (unverified judgement).

**Assessment.** Sound for presence of Gd with Fe near the interface in two lamellae; gap for thickness, composition and Ga. The cell volume implied by Table 1 (1.032 times bulk) suggests off-stoichiometry or a different relaxed lattice, not discussed.

**Claims affected.** B-01 to B-04, A-08.

**What would close it.** Quantified EELS/EDS profiles.

## Topic 6: Controls, replication, reporting

**What the paper does.** One sample per condition; data on request.

**What standard practice requires.** Controls in which the effect should be absent.

**Assessment.** Gap: no Gd-free film, no replicate, Pt evaporation rate printed as "xx", three references printed as web-page titles, a stray "Guo PRM 2022" citation, XRD caption/text claim fringes not visible for 7 nm, RHEED caption mislabelled.

**Claims affected.** D-02, E-11, A-01, A-05.

**What would close it.** Buffer-layer or Gd-free control; repository deposit; corrected text.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and method availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 3, 5 |
| P-3 | Controls without the cause | departs | Topic 6; D-02 |
| P-4 | Alternatives tested | departs | D-02, E-11 |
| P-5 | Background and fit processing | departs | Topics 2, 3 |
| P-6 | Conclusions match results | departs | F-01, F-02, E-11 |
| P-7 | Internal consistency | departs | A-05, E-03, E-07, D-09 |
| P-8 | Sample numbers and scatter | departs | Topic 6 |
| P-9 | EELS profile quantified | departs | Topic 5 |
| P-10 | Substrate subtraction stated | departs | Topic 2 |
| P-11 | Damping fit range | not enough detail to tell | Topic 4 |
| P-12 | Hall sign change alternatives | complies | D-04 |
| P-13 | Multi-component AHE tested | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
