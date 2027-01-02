# Review of "Simultaneous optical and homogeneous mechanical interrogation of multi-scale structure in complex fluids"

| | |
|---|---|
| Paper | arXiv:2612.41319v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents a rheo-optical instrument that images a sample through a transparent cone while a separated motor-transducer rheometer records torque and normal force. The instrument records such images and forces, and the images show flow-induced two-fold patterns. The quantitative results built on it do not stand. The calibration curve, as labelled, implies a stress-optic coefficient thousands of times the measured value for polyisobutylene, is not linear in stress, and uses a stress range about 1,000 times below that of the paper’s own rheometry; the projection said to remove rate dependence leaves the spread between rates essentially unchanged; and the particle accumulation in parallel plates is attributed to a shear-gradient mechanism that is far too slow at this concentration, with inertia and buoyancy untested. The most important single reason is that the image-to-birefringence conversion is absent and its output fails basic consistency checks.

**In plain language.** The authors built a way to watch a liquid through the part that shears it, while measuring the forces. The device produces pictures that change as the liquid is stretched. The main graph built from the pictures does not agree with the paper’s own force readings or with known values, and the explanation given for particles collecting in the middle of one geometry is probably not the correct one.

## 2. What the paper establishes

- Images and forces can be recorded together through a transparent conical surface (A-01).
- In one run each, a dense central cluster of beads formed between parallel plates (B-01) and no comparably strong one in cone-and-plate (B-03, in part).
- A coherent leakage field turns the four-fold Maltese cross into a two-fold pattern (C-03); the Jones-matrix treatment is a useful, checkable analysis.
- In parallel plates the modulation grows with radius (C-02); cone-and-plate force data represent the local material response under the usual conditions (D-03).
- The solution becomes optically anisotropic in exponential shear (D-04).
- The plotted signals of the five rates agree at high stress (E-03), and the tensor-rotation algebra is correct (E-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The calibration curve is not usable as plotted (E-01, E-02)

The stress axis of Fig. 6 ends near 70 Pa, while Fig. 5c reaches N1 ≈ 8e4 Pa at α = 5 in cone-and-plate. Digitising Fig. 6b, as labelled, gives |Δn| ≈ 1.3e-4 at 10 Pa (about 1.3e-5 Pa⁻¹) and about 5.5e-6 Pa⁻¹ at 60 Pa. For 0.30 wt% PIB (in polybutene) a Couette measurement gives (1.48 ± 0.18)e-9 Pa⁻¹ [C-003], lower by a factor of 3,700 to 9,000. The log-log slope from 3 to 60 Pa is 0.54, where Eq. 1 and the work the paper cites [C-007] give 1. The strongest answer for the authors is that the axis is in kPa: that matches Fig. 5c and reduces the coefficient gap to about 4 to 9 times. It does not restore proportionality (though the paper notes departures in strong flows, p.3), and the curve would still not be validated. The Fig. 6 caption points to extraction details "in methodology" that are not there. To resolve: state the units, publish the conversion, calibrate with known retarders, and recover C. No conformational (coil-stretch) quantity is derived from the curve.

![Left: Fig. 6b divided by stress, against a measured PIB coefficient. Right: spread between rates before and after projection](figures/fig6_redrawn.png)

*What to look at. Left, the gap between the curves and the red line, three to seven orders of magnitude with the axis as labelled (Pa); it would be about 1,000 times smaller if the axis were kPa. Right, the two spread curves lie on each other. Redrawn by digitising Fig. 6 of Ganugapati et al., arXiv:2612.41319v1 (CC BY-NC-ND 4.0 as linked on arXiv); ratios computed by this review.*

#### I-2: The projection does not remove the rate dependence (E-04)

The ratio of the largest to the smallest value across α at 0.2-1 Pa is 2.7-3.9 before projection and 1.8-3.8 after, point by point similar; above 10 Pa it is 1.1-1.3 both before and after (right panel above). The narrower vertical appearance of Fig. 6b comes with a wider axis range. To resolve: report a spread measure before and after.

#### I-3: The migration mechanism is not supported and ordinary alternatives are open (B-02, B-04, B-03, B-06)

B-02 attributes the inward accumulation to the radial shear-rate gradient. The paper's ref. 68 found no detectable radial migration between parallel plates even at volume fraction 0.5 [C-001]; ref. 69 found outward migration [C-002]. An order-of-magnitude estimate at φ ≈ 0.006 gives a few µm of shear-gradient drift in 182 s, against millimetres observed. Hypothesis: inertial secondary flow, inward along the stationary plate, acting on beads that float up in the denser glycerol-water, would collect them at the centre; its expected scale exceeds the needed speed by orders of magnitude. It would be falsified if a density-matched suspension showed the same accumulation at the same rate, or if the drift did not scale with Ω². The CP comparison uses a different gap and volume, is one run each, and has a small central group by the end (B-03). "Avoiding sample mutation" is therefore shown only as less central clustering in one run (B-04). Fig. 3b, offered as the quantification, has an unlabelled axis, no described estimator, and a PP trace that would integrate to tens of µm if the axis is seconds (B-06).

### 3.2 Major

#### I-4: The cone-and-plate optical pattern is not radially uniform (D-02)

The gap in cone-and-plate grows with radius, so retardance does too, as p.8 itself writes. The measured CP frames (Fig. 5d) are nearly blank at the centre and strong at the rim. Azimuthal sectors do reach the centre without the sharp front seen in PP. The simulation in Fig. 4g addresses a height-normalised quantity, not the raw frames. To resolve: convert to Δn using local height before comparing geometries.

#### I-5: Calibration and capability claims go further than shown (A-05, A-06)

That calibration needs "no fitting parameters" cannot be checked: the leakage amplitude and phase of Eq. 30 are not reported, the inversion is not given, and N2/N1 is assumed. Precision "in arbitrarily complex flow histories" rests on two histories without any optical uncertainty or retardance standard.

## 4. Minor and cosmetic points

- Refraction: the deviation is (n1/n2 − 1)θ per pass, not (n2/n1)θ as printed (A-03).
- Fig. 4g is labelled total intensity over height, but only the modulation over height can collapse; state the normalisation (C-01).
- The sub-pascal feature in Fig. 6b is not evidence of tumbling: it differs 3.8-fold between rates and lacks a Newtonian start-up control. The paper words this only as a possibility (E-05).
- "Aberrations … nearly unobservable" rests on simulation only (A-04).
- The CP velocity averages about 1.5 µm/s as stated, but peaks near 3 and is outward, which is not discussed (B-05).
- Fig. 5b time stamps run 1.10, 1.25, 1.19 s; frames extend past the rheometry traces; the sharp central disc is unexplained (D-01).
- N2/N1 = −2/7 is for entangled polymers; this fluid is treated elsewhere with N2 = 0 [C-004], [C-009] (E-08).
- Priority statements could not be settled (A-02, D-05).
- "1/2 ≳ Wi ≳ 5" has the first inequality reversed. "eq (16)", "Fig. 2i", "figure 4 4", "observe( 2.1" are broken; Fig. 7 caption ends "need to fill out the description"; Fig. 6b axis reads Δσxy.
- References 1/55, 53/65 and 44/81 are duplicates.

## 6. References

Refs. 73, 23, 53 and 78 support their use. Refs. 68, 69, 74 and 88 support it in part; 68 reports a null and 69 the opposite drift direction for radial migration. Genieser et al. [C-003], not cited by the paper, supplies the coefficient used above. Refs. 23, 53, 68, 69, 78 and 84 [C-011] were read as abstracts only. Refs. 60, 71 and 87 [C-010, C-012, C-013] were not read and are unverified; no verdict rests on them.

## 7. Methods

Sound: a separated motor-transducer rheometer for transient high-rate forces, instrument limits drawn on the data, a transparent cone with a telecentricity correction, and an explicit interference model. Gaps: stress range of Fig. 6 inconsistent with Fig. 5c; no intensity-to-birefringence procedure, calibration, blank or retarder; no uncertainties, repeat counts, data or code; migration runs unmatched and not density matched; start-up data screening not described.

## 8. What would settle the open questions

1. **Smallest set for the Critical findings:** (a) the stress units of Fig. 6, the image-to-Δn code and a known-retarder calibration; (b) Δn vs Δσ for a steady-shear run recovering C; (c) a density-matched PP and CP migration series with matched rim gap and several rates.
2. A spread measure for Fig. 6 before and after projection, with repeats.
3. Δn(r, φ) maps using local height.
4. Newtonian start-up at matched normal force (also tests the sub-pascal feature).
5. Labelled axis and radial number-density profiles for Fig. 3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: imaging through a transparent cone with simultaneous forces | established |
| B-02: inward migration caused by the rate gradient | contradicted |
| B-03: less redistribution in cone-and-plate | established in part |
| B-04: instrument avoids sample mutation | established in part |
| B-06: quantification of structural evolution | established in part |
| D-02: homogeneous optical pattern in cone-and-plate | established in part |
| E-01: quantifying coil-stretch from optics | not established |
| E-02: stress-optic calibration curve | contradicted |
| E-04: projection removes rate dependence | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | the method | 2 | Supported | none | Medium |
| A-02 | priority | 2 | Cannot Evaluate | Minor | Low |
| A-03 | refraction angle | 1 | Contradicted | Minor | High |
| A-04 | aberrations | 2 | Partially Supported | Minor | Medium |
| A-05 | precision in arbitrary histories | 2 | Partially Supported | Major | Medium |
| A-06 | no fitting parameters | 2 | Unsupported | Major | Medium |
| B-01 | inward motion in PP | 1 | Supported | none | High |
| B-02 | cause of migration | 2 | Contradicted | Critical | Medium |
| B-03 | less redistribution in CP | 2 | Partially Supported | Major | Medium |
| B-04 | avoiding sample mutation | 2 | Partially Supported | Major | Medium |
| B-05 | velocity values | 2 | Supported | none | Medium |
| B-06 | quantification | 2 | Partially Supported | Major | Medium |
| C-01 | CP radial uniformity | 1 | Partially Supported | Minor | Medium |
| C-02 | PP amplitude | 1 | Supported | none | Medium |
| C-03 | two-fold pattern origin | 2 | Supported | none | Medium |
| D-01 | PP rim onset | 1 | Partially Supported | Minor | Medium |
| D-02 | CP homogeneity | 2 | Partially Supported | Major | High |
| D-03 | representative stresses | 1 | Supported | none | Medium |
| D-04 | orientation and stretching | 2 | Supported | none | Medium |
| D-05 | first optical evidence | 2 | Cannot Evaluate | Minor | Low |
| D-06 | Weissenberg range | 1 | Supported | none | High |
| E-01 | quantifying coil-stretch | 2 | Unsupported | Critical | High |
| E-02 | calibration curve | 2 | Contradicted | Critical | High |
| E-03 | collapse at large strain | 1 | Supported | none | High |
| E-04 | projection removes rate dependence | 2 | Contradicted | Critical | High |
| E-05 | non-monotonic feature and tumbling | 3 | Unsupported | Minor | Medium |
| E-06 | early-time noise | 1 | Supported | none | High |
| E-07 | projection algebra | 1 | Supported | none | High |
| E-08 | N2/N1 assumption | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chow A. W., Sinton S. W., Iwamiya J. H., Stephens T. S., Shear-induced particle migration in Couette and parallel-plate viscometers: NMR imaging and stress measurements, Physics of Fluids 6, 2561 (1994) | abstract | confirmed |
| C-002 | Merhi D., Lemaire E., Bossis G., Moukalled F., Particle migration in a concentrated suspension flowing between rotating parallel plates: Investigation of diffusion flux coefficients, Journal of Rheology 49, 1429 (2005) | abstract | confirmed |
| C-003 | Genieser L. H., Gopinath A., Armstrong R. C., Brown R. A., Viscoelastic flow transitions in abrupt planar contractions, arXiv:1102.1955 (2011) | full_text | confirmed |
| C-004 | Peng Z., Middleton C., Ganugapati S. S. K., Watson S., Emrick T., Kroo L., Modified-Exponential Optimal Waveforms (MEOWs), arXiv:2612.36138 (2026) | full_text | confirmed |
| C-005 | Peng Z., Warwaruk L., Livesay T., Yavitt B. M., Ewoldt R. H., McKinley G. H., Kroo L., PocketCaBER and PocketDoS, arXiv:2608.16943 (2026) | full_text | confirmed |
| C-006 | Kwan T. C. B., Woo N. J., Shaqfeh E. S. G., An experimental and simulation study of dilute polymer solutions in exponential shear flow, Journal of Rheology 45, 321 (2001) | abstract | confirmed |
| C-007 | Philippoff W., Flow birefringence and stress, Journal of Applied Physics 27, 984 (1956) | abstract | confirmed |
| C-008 | Mykhaylyk O. O., Warren N. J., Parnell A. J., Pfeifer G., Laeuger J., Applications of SIPLI for mechano-optical rheology, J. Polym. Sci. B 54, 2151 (2016) | abstract | confirmed |
| C-009 | Kroo L. A., Nicholson R. A., Boehm M. W., Baier S. K., McKinley G. H., A unifying perspective on measuring transient planar extensional viscosity from exponential shear, arXiv:2506.16667 (2025) | full_text | confirmed |
| C-010 | Oba N., Inoue T., An apparatus for birefringence and extinction angle distributions measurements in cone and plate geometry by polarization imaging method, Rheologica Acta 55, 699 (2016) | metadata | unverified |
| C-011 | Schroeder C. M., Teixeira R. E., Shaqfeh E. S. G., Chu S., Characteristic periodic motion of polymers in shear flow, Physical Review Letters 95, 018301 (2005) | abstract | confirmed |
| C-012 | Chen Z., Yao Y., Zhu Y., Ma H., Removing the dichroism and retardance artifacts in a collinear backscattering Mueller matrix imaging system, Optics Express 26, 28288 (2018) | none | unverified |
| C-013 | Doi M., Edwards S. F., The Theory of Polymer Dynamics, Oxford University Press (1988) | none | unverified |
| C-014 | Oba N., Inoue T., Effect of non-ideality of wave plate in polarization imaging method for rheo-optical studies on CTAB/NaSal aqueous solution, Nihon Reoroji Gakkaishi 46, 93 (2018) | none | unverified |

## Appendix C: Limits of this review

- Refs. 23, 53, 68, 69, 78 and 84 were read only as abstracts; refs. 60, 71 and 87 were not read for content.
- The units of the Fig. 6 stress axis cannot be settled from the paper.
- The Thorlabs part page and a J-STAGE copy of ref. 54 [C-014] were not reachable from the review environment.
- Values from Figs. 3b, 4e, 5d and 6 were measured from the figure images by script or by eye; Fig. 5d grey levels are on a nonlinear colour scale.
- Fluid and particle densities, viscosity, silica stress-optic coefficient and wavelength used in estimates are recalled handbook values or assumptions, not verified.
- No raw data or code were available. No supplementary material is referred to.
