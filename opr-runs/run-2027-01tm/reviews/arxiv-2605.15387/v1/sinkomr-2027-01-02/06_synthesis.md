# Review of "Reversible nanoscale patterning of WTe2 with a scanning tunneling microscope"

| | |
|---|---|
| Paper | arXiv:2605.15387v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that STM bias sweeps at high current write nanometre patterns on bulk WTe2 that can be moved and erased, and reads them as local lattice shifts tied to ferroelectric switching. The writing, erasing and the change in the tunnelling spectrum are shown. The structural and ferroelectric reading is not: the "displacements" are phases from a lock-in analysis of constant-current images, no polarization is measured, the shifts reverse sign across about 2 nm, and writing is reported as independent of bias polarity. The field threshold and the carrier-density argument for the mechanism also do not hold as written.

**In plain language.** A sharp metal tip can draw tiny, removable marks on the surface of this crystal, and the marks change how electrons tunnel into it. The paper suggests atoms have shifted in a way that flips an electric polarity. The images do not show that; marks of this kind could also arise from changes in the electrons or from local damage or charge.

## 2. What the paper establishes

- High-bias, high-current sweeps produce patterns with a repeated four-lobed motif that coalesce into patches elongated along the W-chain direction (B-01, B-02, F-08), with a stochastic success rate (B-06).
- One base pattern was shifted by about half a nanometre and then removed, with fixed contaminants as position markers (E-01).
- The patterns change the tunnelling spectrum strongly: a depletion near -0.43 eV and loss of the 0.6 eV peak (C-07, C-03).
- Their Te-row corrugation in constant-current images is about 25 pm against 6 pm on the clean surface (D-04), on atomically resolved images that match published ones (A-02).
- The paper states that absolute field values are estimates and that its energy resolution cannot settle changes near the Weyl energy.

## 3. Main problems

### 3.1 Critical

#### I-1: No evidence of ferroelectric switching (F-01, F-02)

The abstract says the in-plane displacements are indicative of ferroelectric switching and suggest a handle on ferroelectric properties. The only support is that about 50 pm is comparable to a predicted 72 pm interlayer slide (that value could not be checked, C-002).

- (From the paper) Along the cut in Fig. 3g the shift runs from -50 to +52 pm over about 2 nm and returns to zero. A switched domain would be a region displaced one way, not a bipolar ripple. (Calculation) 100 pm over 1.2 nm along b would be about 8 % strain.
- (From the paper) No polarization, surface potential or hysteresis is measured; the Conclusion itself calls the switching "suspected" and proposes Kelvin probe.
- (Literature) Field switching selects a state by the sign of the field (Fei et al., C-001; Sharma et al., C-012), but writing here is reported as independent of polarity (data not shown, B-08). The paper proposes a carrier-driven route, which need not follow the sign, but does not test it. Fei et al. also see no bistability in their thicker crystals, while Sharma et al. switch a 15 nm flake of bulk-grown WTe2, so switching in thick WTe2 is not excluded.

![Line cuts of height, a and b displacement and corrugation](figures/fig3_linecuts.png)

*Panel (g): the b shift changes sign across the pattern, and varies by about 10 pm before it (0 to 4 nm). From Fig. 3(e)-(h) of Hauser et al., arXiv:2605.15387v1; cropped.*

Resolving it: measure potential or dI/dz contrast over written areas, write with both polarities and show a reversed state.

### 3.2 Major

#### I-2: Lock-in phase shifts are not shown to be atomic motion (D-01, F-03, F-04)

Fig. 3 shows real changes in the phase of the first-order Bragg components. (Speculation, with arithmetic in D-01) Along b the cell holds two Te rows, so adding contrast off the lattice maxima rotates the phase without any atom moving: a 19 pm component offset by about 70 pm on a 6 pm baseline gives the reported 50 pm. The result depends on the offset; it vanishes only if the added contrast has the same Fourier phase as the clean lattice, which uneven brightening of the two Te rows would generally not. No noise floor, drift correction (done by Lawler et al., C-009) or simulated test is given, and the unpatterned part of the cut already varies by about 10 pm. The readings "top layer displaced against the bulk" and "comparable to ferroelectric and Weyl-phase shifts" inherit this.

#### I-3: The field threshold (B-03, B-04)

(From the paper) Both bias and current matter. But at fixed bias the plotted field varies by only about 20 %, together with the current. (Calculation) An I·|V| threshold near 9 nW sorts the trials of Fig. 5 as well, within about 10 %; so might a bias-energy threshold. The plotted fields imply z = 0.74 to 1.19 nm against the stated z0 = 0.50 nm, and cannot be reproduced from Eqs. B1-B3 since the setpoints are not listed; z = 1.0 nm at fixed 500 mV would need a setpoint of about 10 fA. Eq. B3 as printed has the wrong sign.

#### I-4: Topographic corrugation is not shown to be a structural distortion (C-05, D-06)

The structural assignment rests on not seeing a matching modulation in one oblique spectroscopy line taken at a 1 V setpoint. Unit-cell dI/dV modulation exists on clean WTe2 (Li et al., C-007). A redistribution of density of states between the two Te rows would also raise the apparent corrugation; (calculation) it needs a factor of about 1.5 to 1.7 in the 0 to 300 meV integrated density, a few pS at most, hard to see on the 20 pS colour scale. Bias-dependent topography would separate the two.

#### I-5: Suppression of the Weyl phase (F-05)

The 2.2 pm figure is a density-functional value for a signed, uniform interlayer shear (Sie et al., C-003); moderate negative shear strengthens the Weyl points in that calculation. It does not apply to a 2 nm, sign-alternating distortion, and the paper's own far-field variation exceeds it.

## 4. Minor and cosmetic points

- The proposed excited-carrier mechanism is not established (F-06, F-07). (Calculation) N = Iτ/e = 0.6 carriers are present at 10 nA and 10 ps, one electron every 16 ps; the 10^20 cm^-3 comes from the assumed 2 nm^3, and a 10 nm hemisphere gives 3×10^17 cm^-3, below the comparison value. A trickle of single electrons is not a pump-probe impulse. The paper words the mechanism as a possibility and neither the Abstract nor the Conclusion uses it.
- The relative field positions are not all reliable (B-10): the extreme-point ratio runs from 3.7 to 5.6 for z0 from 0.2 to 1.0 nm, although the order of the bias groups holds and Fig. 5 gives the raw-bias map.
- The Te-flux control is named but not shown (A-01). Size against current and polarity independence are stated without data (B-07, B-08). The "unexplored regime" statement rests on four studies (B-09).
- The trend "stronger fields lower the required current" rests on two clusters (B-05).
- Spectra: peak nearer 600 than 550 meV, kinks not visible (C-01); ~1 pS enhancements are within a possible setpoint effect (C-02); electronic origin of the halo is plausible, not proven (C-04); unit-cell LDOS statement is narrow (C-06).
- Lock-in values carry no uncertainty (D-02, D-03); the collar reads 4.3 pm on the line cut, not 3 pm (D-05).
- The polarity argument for why pulses cannot erase does not follow (E-02); the erase mechanism is an assumption, labelled as such (E-03).
- Citations: Ref. 31 gives 3.24×10^18 cm^-3 as a working density, not an onset (F-10); Ref. 3 measures no sliding (F-11); 2.2 pm is calculated (F-12).
- Consistency: "Fig. 2(f)" does not exist; "Fig. 3(b)" is cited for b-axis shifts (it is 3(c)); the Fig. 3 caption's "Fig. 1(c)" should be 1(b); Fig. 2(b) height bar reads nm for pm; Fig. 2 caption says -400 meV, Appendix D 400 meV; Appendix A gives a = 6.277 Å and b = 3.497 Å, swapped relative to the main text. Appendix E prints 2.5×10^20 cm^-3 where its stated J gives 3.1×10^20.
- No retention time or temperature range is given for "persistent".

## 6. References

Supports: Zhang et al. (spectra), Soluyanov et al. (Weyl energy), Sharma et al. (bulk switching). Supports in part: Fei et al. (switching, not sliding), Sie et al. (calculated threshold), Dai et al. (density, no onset), Kim et al. (doping and stacking, theory), Li et al. (spectra window). Could not access: Yang et al. (72 pm) and Lin et al. All 38 references resolve to real records; the rest were not read.

## 7. Methods

Sound: atomic resolution, fixed markers for manipulation, reported lock-in and filter settings, explicit statement that fields are estimates. Gaps: field calibration (sign, z0 dependence), lock-in analysis without noise floor, drift correction or artefact test, spectroscopy without setpoint control, no pre-write image, no trial table, control data absent, data only on request.

## 8. What would settle the open questions

Smallest set for the Critical issue (first two):

1. Surface-potential or dI/dz mapping of written against clean areas.
2. Writing and reading with both polarities, showing two distinguishable states.
3. Bias-dependent topographs in two scan directions, with drift-corrected lock-in and a pristine noise floor.
4. The same lock-in on simulated images with intensity-only changes.
5. A table of all sweeps with setpoint, bias sign, current and outcome; field and bias varied independently with calibrated z.
6. Deposit of raw images, I-V sweeps and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Pulses write and erase patterns | established |
| C-07: LDOS changes | established |
| D-01: Patterns are displacements | established in part |
| D-06: Peierls-like distortion | established in part |
| E-01: Reposition and erase | established |
| F-01: Ferroelectric switching | not established |
| F-02: Handle on ferroelectricity | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Te-flux control | 1 | Cannot Evaluate | Minor | High |
| A-02 | Pristine surface | 1 | Supported | none | High |
| B-01 | Pulses write and erase patterns | 2 | Supported | none | Medium |
| B-02 | Base patterns and patches | 1 | Supported | none | High |
| B-03 | Current plus field | 2 | Partially Supported | Major | Medium |
| B-04 | Field threshold | 2 | Unsupported | Major | Medium |
| B-05 | Current against field | 2 | Partially Supported | Minor | Medium |
| B-06 | Stochasticity | 1 | Supported | none | High |
| B-07 | Size against current | 1 | Cannot Evaluate | Minor | High |
| B-08 | Polarity independence | 2 | Cannot Evaluate | Minor | High |
| B-09 | Unexplored regime | 1 | Cannot Evaluate | Minor | Low |
| B-10 | Relative field positions | 1 | Contradicted | Minor | High |
| C-01 | Pristine spectrum | 1 | Partially Supported | Minor | Medium |
| C-02 | Depletion and enhancement | 2 | Partially Supported | Minor | Medium |
| C-03 | Segments | 1 | Supported | none | Medium |
| C-04 | Broad halo is electronic | 2 | Partially Supported | Minor | Medium |
| C-05 | Corrugation is structural | 2 | Unsupported | Major | Medium |
| C-06 | Unit-cell LDOS | 1 | Partially Supported | Minor | Medium |
| C-07 | LDOS changes | 1 | Supported | none | High |
| D-01 | Patterns are displacements | 2 | Partially Supported | Major | Medium |
| D-02 | a-axis magnitude | 2 | Partially Supported | Minor | Medium |
| D-03 | b-axis magnitude | 2 | Partially Supported | Minor | Medium |
| D-04 | Corrugation amplitude | 1 | Supported | none | High |
| D-05 | Reduced-corrugation collar | 1 | Partially Supported | Minor | Medium |
| D-06 | Peierls-like distortion | 2 | Partially Supported | Major | Medium |
| E-01 | Reposition and erase | 2 | Supported | none | Medium |
| E-02 | Pulses cannot erase | 1 | Unsupported | Minor | High |
| E-03 | Erase mechanism | 2 | Unsupported | Minor | High |
| F-01 | Ferroelectric switching | 3 | Unsupported | Critical | Medium |
| F-02 | Handle on ferroelectricity | 3 | Unsupported | Critical | Medium |
| F-03 | Top layer slides | 2 | Unsupported | Major | Medium |
| F-04 | Comparable magnitude | 2 | Partially Supported | Major | Medium |
| F-05 | Weyl phase suppressed | 3 | Unsupported | Major | High |
| F-06 | Carrier density | 2 | Unsupported | Minor | Medium |
| F-07 | Mechanism | 3 | Unsupported | Minor | Medium |
| F-08 | Patch anisotropy | 1 | Supported | none | High |
| F-09 | Novelty | 2 | Supported | none | Low |
| F-10 | Onset density | 1 | Partially Supported | Minor | High |
| F-11 | Earlier sliding | 1 | Partially Supported | Minor | Medium |
| F-12 | 2.2 pm threshold | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fei et al., Ferroelectric switching of a two-dimensional metal, Nature 560, 336 (2018) | full_text | confirmed |
| C-002 | Yang, Wu, Li, Origin of two-dimensional vertical ferroelectricity in WTe2 bilayer and multilayer, J. Phys. Chem. Lett. 9, 7160 (2018) | none | unverified |
| C-003 | Sie et al., An ultrafast symmetry switch in a Weyl semimetal, Nature 565, 61 (2019) | full_text | confirmed |
| C-004 | Dai et al., Ultrafast carrier dynamics in the large magnetoresistance material WTe2, Phys. Rev. B 92, 161104 (2015) | full_text | confirmed |
| C-005 | Kim et al., Origins of the structural phase transitions in MoTe2 and WTe2, Phys. Rev. B 95, 180101 (2017) | full_text | confirmed |
| C-006 | Soluyanov et al., Type-II Weyl semimetals, Nature 527, 495 (2015) | full_text | confirmed |
| C-007 | Li et al., Interference evidence for Rashba-type spin splitting on a semimetallic WTe2 surface, Phys. Rev. B 94, 115419 (2016) | full_text | confirmed |
| C-008 | Zhang et al., Quasiparticle interference of surface states in the type-II Weyl semimetal WTe2, Phys. Rev. B 96, 165125 (2017) | full_text | confirmed |
| C-009 | Lawler et al., Intra-unit-cell electronic nematicity of the high-Tc copper-oxide pseudogap states, Nature 466, 347 (2010) | full_text | confirmed |
| C-010 | Kohsaka et al., An intrinsic bond-centered electronic glass with unidirectional domains in underdoped cuprates, Science 315, 1380 (2007) | full_text | confirmed |
| C-011 | Lin et al., Visualizing type-II Weyl points in tungsten ditelluride by quasiparticle interference, ACS Nano 11, 11459 (2017) | metadata | unverified |
| C-012 | Sharma et al., A room-temperature ferroelectric semimetal, Science Advances 5, eaax5080 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- Yang et al. and Lin et al. could not be read. Sources on arXiv or OSTI were read as preprints or accepted manuscripts; published versions were not compared.
- Ref. 24 (phase-analysis method) and the other background references were not opened.
- Figure values were read from the PDF (about ±3 pm on line cuts, ±10 % on currents); no raw data are available.
- The lock-in artefact and power-threshold arguments are this review's own estimates, not tests on the data.
- The novelty check (F-09) was two web searches.
- A web search surfaced a third-party summary of this paper; it was not opened (see prompt.md).
