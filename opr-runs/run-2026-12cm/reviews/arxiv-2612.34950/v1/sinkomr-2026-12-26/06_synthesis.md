# Review of "Sub-200 nm Resolution Magneto-Optic Microscopy Using a Solid Immersion Lens"

| | |
|---|---|
| Paper | arXiv:2612.34950v1 (with supplement) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all (four of six sources read as abstracts only) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper places a glass hemisphere (n ≈ 2.07) on a Pt/Co/MgO multilayer to narrow the focal spot of a Kerr microscope, in scanning, wide-field and 210 K setups. The central instrumental result holds: on a test target the reflectivity edge narrows about twofold, to roughly 180-190 nm, and domains are imaged through the lens in all three setups. The magneto-optic resolution is less well shown. The 200 nm domain-wall figure comes from one line profile, the supplement's repeated profiles average about 243 nm at the lens centre, and no magnetic width it reports is below 200 nm. The 50× with/without images offered as a visible improvement do not show one at matched sampling, though the full-sampling image does. The comparison with "conventional" optics is with a dry NA 0.8 objective only, and the cryogenic data do not establish a resolution gain, as the supplement itself says.

**In plain language.** A small glass half-ball on the sample makes the microscope's light spot about half as wide, and the paper shows this convincingly on a printed test pattern. For the magnetic patterns themselves the gain is indicated but not well measured. The claim of beating all ordinary optical microscopes of this kind goes too far, because oil-immersion microscopes are reported to reach a similar range and the paper does not compare with one.

## 2. What the paper establishes

- A SIL raises the NA and magnification as optics predicts (A-01, A-02, A-03, A-06). The Gaussian-pupil coefficient and the balanced-detection Jones algebra recompute.
- Reflectivity edge widths of about 180-190 nm with the lens, about half those without it, in scanning and wide-field illumination (B-01, B-02, B-06). Refits from the plotted vector data give 188 ± 12 and 177 ± 21 nm.
- A measured field of view: magnetic edge widths stay roughly constant out to about 37 µm from the lens centre (B-07).
- Domain contrast through the lens at room temperature, and the same field evolution in both modes (C-04, C-08, C-09).
- Domain imaging through a grease-retained SIL at 210 K, with a no-SIL series under the same conditions (D-01).
- The calculated fall of the cross-polarized amplitude with air gap (E-02) and the practicality of the arrangement (F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The magneto-optic resolution is not shown to be 200 nm or below (C-01, C-02)

Figure 4 gives 390 nm without and 200 nm with the lens from one hand-placed line each (refits: 408 and 205 nm). The only repeated magnetic measurement, Fig. S5b, has a mean of 243 nm at the lens centre and 225-286 nm within 37 µm, with standard deviations of roughly 45-70 nm near the centre. So 200 nm is at the sharp end and 390/243 is about 1.6. The sub-200 nm values in the title and conclusion come from reflectivity on a chrome test target, not from magnetic contrast, and no magnetic resolution is given for wide field. Wall width or motion could make walls look broader than the optics (hypothesis), but then the magneto-optic resolution is still undemonstrated. **To resolve:** edge-width distributions over many walls, chosen by one rule, with and without the lens, or a magnetic test structure.

#### I-2: A resolution "beyond that achievable with conventional far-field" microscopy is tested only against a dry objective (F-02)

The baseline is a 100×/0.8 air objective. A review the paper cites states that high-NA objectives reach lateral resolutions as low as 150 nm, with oil-immersion Kerr imaging at NA 1.3 [C-001]. The definitions differ (two-point Sparrow there, edge FWHM here) and the SIL's nominal NA of 1.66 is higher than an oil objective's, so an advantage is plausible; but the paper measures no such comparison, and the claim as written is not shown. The narrower statement holds: better than the same setup with a dry objective, and useful where oil cannot be used, such as behind a cryostat window.

#### I-3: The cryogenic data do not show that the resolution gain is retained (D-05)

The Discussion says the long-working-distance objective "retains the SIL's resolution enhancement". Supplementary Note 8 reports widths of 2.52 ± 0.70 and 1.34 ± 0.37 µm, far above the diffraction estimates, from one wall each, and says they "do not independently establish the optical spatial resolution". The difference is about 1.5 standard errors. **To resolve:** a reflectivity target in the cryostat with and without the lens.

## 4. Minor and cosmetic points

- **360 nm (B-03, B-04).** The conventional width in Fig. 2c is 350-370 nm if only the centre of the edge is fitted, 410 nm over all plotted points, and the blue line drawn there is a 505 nm edge. State the window and levels. The twofold ratio survives (2.0-2.4). The theory comparison also takes M² at its upper bound.

![Conventional edge of Fig. 2c refitted](figures/fig2c_conventional_edge.png)

*Compare the drawn line with the data and the two other curves. Redrawn from the vector data of Fig. 2c of Chang et al., arXiv:2612.34950v1; marker centres extracted, fits added by this review.*

- **Matched 50× comparison (C-03).** Figures 3a and 3b are both dominated by pixel noise. In the embedded images (56×56 and 60×60 data pixels) the nearest-neighbour correlation is 0.44 and 0.45, and both spectra show a domain ring at a period near 0.9 µm, so the matched panels show no clear gain. The full-sampling SIL image (Fig. S3a) is clearly better, with four times the pixels at the same galvo step, so the SIL does help in practice but the optics are not isolated. At 100×, Fig. 4a (no SIL) looks cleaner than Fig. 4b. Bin to equal sampling on one area and report contrast-to-noise.
- **Defocus (B-05).** At +1.5 µm the SIL curve reads 391 nm, above the 358-360 nm conventional optimum of the same panel; there are no points at -1.5 µm. The statement holds to about ±1.25 µm.
- **Scales (C-05).** Pixel counts and scale bars of Figs. 3 and S3 give 108-243 nm pixels against stated 92-184 nm, and the identical image in Figs. 3b and S3b implies 13.3 and 12.35 µm widths.
- **Kerr amplitude (C-06, C-07).** ±1.5 mrad has no data behind it; Fig. S8 gives about 0.085 mrad at normal incidence. A possible cause (hypothesis): g = 0.020+0.015i is the size of a Voigt parameter and was used as the off-diagonal permittivity.
- **Unsupported numbers (C-10, C-11, F-03).** No data for 10⁻⁶ rad, for scan speed, or for real-time use; the wide-field images average 21 s or more.
- **Air gap (A-05, E-01).** NA 1.66 needs a gap far below the wavelength, which is not measured. Fig. S9 falls to near zero at about 3 nm, against the statement that the rotation stays comparable to its zero-gap value up to 30 nm. Figs. S8 and S9 also differ by about 1.4-1.5 at NA 1.6.
- **210 K (D-02, D-03, D-04).** The sample was demagnetized from 100 mT although saturation at 210 K is near 120 mT, and no 300 K cryostat image is shown, so larger domains cannot be put down to temperature. Panels at 0 and 60 mT look the same.
- **Cryogenic ratio (D-06).** 1.9 ± 0.7.
- **Prior work (A-04, F-01).** Ref. 20 did magneto-optic imaging with a SIL in 1997, at about 200 nm according to the introduction of a later paper [C-003, C-004]; ref. 16 wrote and read 350 nm domains [C-005]. Ref. 25 is theory [C-006].
- **Edge direction.** A linearly polarized spot at this NA is elongated; give the edge direction relative to the polarization.

## 6. References

Refs. 15 [C-002], 16 [C-005] and 20 [C-003] support their uses (abstracts only). Ref. 25 supports in part (abstract) [C-006]. Ref. 4, read in full, supports its introductory use and bears against the claim of going beyond conventional far-field microscopy [C-001]. An uncited paper on near-field Kerr microscopy, whose introduction surveys SIL work, was added [C-004]. Books and background references were not read.

## 7. Methods

Sound: balanced lock-in detection, saturated-state background subtraction, a no-SIL control for most comparisons, focus scans with repeats, a lateral-uniformity scan, and a statement of what the cryogenic widths cannot show. Gaps: single hand-chosen edges with unstated fit windows; inconsistent lateral scales; no Kerr calibration or noise data; unmeasured gap; unstated background-filter width; decimation where binning would keep signal; data only on request.

## 8. What would settle the open questions

1. Many-wall edge-width distributions with and without the lens on one area (I-1 and the 50× comparison). This and item 2 cover most of the Major findings.
2. A restated comparison, or an oil-immersion measurement on the same target (I-2).
3. A test target in the cryostat (I-3).
4. Profile data, fit windows and a calibration table per panel.
5. Calibrated Kerr traces, a noise floor and a gap measurement.
6. 210 K and 300 K images after demagnetizing from above saturation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: about 180 nm with the SIL (reflectivity edge) | established |
| B-02: twofold over the same setup without the SIL | established |
| C-01: magnetic resolution 390 to 200 nm | established in part |
| C-02: MOKE microscope with sub-200 nm resolution | established in part |
| C-09: consistent field evolution in both modes | established |
| D-01: SIL imaging under cryogenic (210 K) conditions | established |
| F-02: beyond conventional far-field MOKE | established in part |
| F-04: practical tabletop platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SIL raises the effective NA | 1 | Supported | none | High |
| A-02 | Gaussian-pupil spot size | 1 | Supported | none | High |
| A-03 | Balanced signal is linear in Kerr rotation | 1 | Supported | none | High |
| A-04 | SIL compatible with polarized light | 1 | Partially Supported | Minor | Medium |
| A-05 | NA increases by n | 2 | Partially Supported | Minor | High |
| A-06 | Finer sampling and magnification | 1 | Supported | none | High |
| B-01 | About 180 nm resolution with the SIL | 2 | Supported | none | Medium |
| B-02 | Twofold improvement | 2 | Supported | none | Medium |
| B-03 | 360 nm conventional resolution | 2 | Partially Supported | Minor | High |
| B-04 | Agreement with theory | 2 | Partially Supported | Minor | High |
| B-05 | Defocus tolerance | 2 | Contradicted | Minor | High |
| B-06 | Wide-field enhancement | 2 | Supported | none | Medium |
| B-07 | Uniformity across the field | 2 | Supported | none | Medium |
| C-01 | Magnetic resolution 390 to 200 nm | 2 | Partially Supported | Major | High |
| C-02 | Sub-200 nm MOKE microscope | 2 | Partially Supported | Major | High |
| C-03 | 50× images: SIL reveals clearer domains | 2 | Unsupported | Minor | Medium |
| C-04 | 100× SIL sharply resolves domains | 1 | Supported | none | High |
| C-05 | Matched sampling | 1 | Contradicted | Minor | High |
| C-06 | Kerr amplitude ±1.5 mrad | 2 | Unsupported | Minor | Medium |
| C-07 | Resolution gain preserves the MO signal | 2 | Partially Supported | Minor | Medium |
| C-08 | Wide-field resolves domains | 1 | Supported | none | High |
| C-09 | Consistent field evolution | 1 | Supported | none | High |
| C-10 | Sensitivity of 10⁻⁶ rad | 2 | Unsupported | Minor | High |
| C-11 | Real-time compatibility | 2 | Unsupported | Minor | High |
| D-01 | Cryogenic SIL imaging demonstrated | 2 | Supported | none | High |
| D-02 | Potential for low-temperature magnets | 2 | Partially Supported | Minor | Medium |
| D-03 | Field evolution at 210 K | 1 | Partially Supported | Minor | Medium |
| D-04 | Larger domains from temperature | 2 | Unsupported | Minor | High |
| D-05 | Enhancement retained in cryostat | 2 | Unsupported | Major | High |
| D-06 | 1.9-fold sharper edges at 210 K | 2 | Partially Supported | Minor | High |
| E-01 | Kerr rotation tolerant to 30 nm gap | 2 | Contradicted | Minor | High |
| E-02 | Cross-polarized amplitude against gap | 1 | Supported | none | High |
| F-01 | Domain imaging with SIL MOKE unexplored | 2 | Partially Supported | Minor | Medium |
| F-02 | Beyond conventional far-field MOKE | 3 | Partially Supported | Major | Medium |
| F-03 | Faster than stage scanning | 1 | Unsupported | Minor | Medium |
| F-04 | Practical tabletop platform | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | McCord, J. Phys. D 48, 333001 (2015) | full_text | confirmed |
| C-002 | Mansfield and Kino, Appl. Phys. Lett. 57, 2615 (1990) | abstract | corrected |
| C-003 | Stotz and Freeman, Rev. Sci. Instrum. 68, 4468 (1997) | abstract | confirmed |
| C-004 | Keatley et al., arXiv:1707.09412 | full_text | corrected |
| C-005 | Terris et al., Appl. Phys. Lett. 65, 388 (1994) | abstract | confirmed |
| C-006 | Lim et al., J. Opt. Soc. Am. A 28, 903 (2011) | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. 15, 16, 20 and 25 were read as abstracts only; open-copy searches (OpenAlex, arXiv title) found no readable full text.
- Ref. 23 (book) and most background references were not read; refs. 41 and 42 were not record-checked by DOI.
- Plot values come from vector drawings in the PDF; axis calibration is good to about 3%.
- Image statistics use the embedded, possibly rescaled, images and not raw data.
- No raw data or code were available. The transfer-matrix calculation was not repeated.
- The literature search on earlier SIL Kerr imaging was not exhaustive.
