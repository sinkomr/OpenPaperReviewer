# Review of "A Soft Mechanochromic Hydrogel Sensor for Space- and Time-Resolved Pressure Measurements"

| | |
|---|---|
| Paper | arXiv:2612.33627, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents a soft pressure-imaging sensor: a structurally coloured hydrogel under a black PDMS membrane, read by a camera, with a plate-on-foundation model and four demonstrations. The sensing works as a visualisation of contact, and one linear relation between mean hue and applied pressure under a flat 15 mm punch is supported by the deposited data. The quantitative claims go further than the evidence. The file headers of the authors' data deposit [C-001] show that the pressure and force traces in Secs. 4.4–5 were converted from hue with relations other than the stated calibration. Some stay close to it (Fig. 8); others are offset, rescaled to a set range or given a different slope (Figs. 10–12), and the paper states none of this. They also show that the model comparison used a rescaled experimental profile and a modulus fitted to the force data of the same experiment. The claim that the device is established as a metrological tool therefore holds only in a narrower form: a calibrated sensor for one contact geometry that otherwise images contact and relative pressure. Recalculating the figures with one stated calibration could restore much of the rest.

**In plain language.** The device changes colour where it is pressed, and the pictures show where and roughly how hard. The paper gives numbers for "how hard" in its demonstrations, but several of those numbers were adjusted separately for each experiment. So the demonstrations show where contact happens and how it changes more securely than what the actual pressure is.

## 2. What the paper establishes

- The device is built as described (A-01), and the gel mechanism follows earlier work (A-04).
- The plotted data are openly deposited with file headers that record scalings and shifts (A-05). This is good practice and made the checks below possible.
- Hue varies linearly with peak reflected wavelength across the sensor, with visible scatter, checked against a hyperspectral camera (B-01, in narrowed form).
- For one loading run with a flat punch, mean hue and mean applied pressure are linear over about 1–7.4 kPa (D-02).
- Contact position and shape changes can be followed in time: finger path (E-14), relaxation of a squeezed formulation, confirmed by the rheometer force (E-03, E-06).
- FEM supports the model's scaling over a useful range of parameters (C-03, C-04, C-09, with the limits noted).
- The optical signal follows a 100 Hz periodic contact (D-09, in narrowed form).

## 3. Main problems

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.1 Major

#### I-1: Application pressures and forces come from unstated, per-experiment conversions (F-01, E-05, E-09, E-16)

The deposit headers [C-001] give the relation used for each panel. In kPa per hue unit: 0.073 (Fig. 7a, the stated calibration), 0.078 (Fig. 8a, scaled so the maximum is 8.1 kPa), 0.075 (Fig. 8c–d, same target), 0.059 (Fig. 10c, with added offsets), 0.213 (Fig. 11k) and 0.123 (Fig. 12g, scaled to run from 0 to 8 kPa). The paper states only the first. The slopes alone overstate the difference for Fig. 8, whose values stay within about 0.3 kPa of the Fig. 7a relation at the same hue. The other panels depart more:

- **Finger (E-16).** At the same hue, Fig. 7a would give 8.2 kPa at the maximum, close to the plotted 8, but 3.4 kPa where the trace shows zero.
- **Sphere (E-09).** A constant of −304.9 mN was subtracted so the sensor's mean equals the rheometer's; before that the means are 579 and 274 mN. The rheometer trace was shifted by 0.8 s. The oscillation amplitudes then agree (standard deviation 84 and 91 mN); the absolute force is not an independent check.
- **Squeeze flow (E-05).** The spatial and time pattern stands. The kPa values read up to about 1 kPa below Fig. 7a, and the header says the rheometer time axis was aligned on the pressure peak and stretched by 1.601, so the matching timing in Fig. 10c is imposed.

The final claim of the abstract (F-01) rests on these results. What survives is a calibrated reading under a flat 15 mm punch (Sec. 4.3, Fig. 7a) and images of contact and relative pressure elsewhere. A reply could be that each contact geometry needs its own calibration, which Sec. 4.3 says; that does not cover a set maximum or an offset to the reference instrument. **To resolve:** apply one documented calibration per geometry without adjustment and compare each application with an independent force.

#### I-2: The model validation is less independent than described (C-01, C-02, C-05, C-07, D-07)

- The modulus Eeff = 19.9 kPa comes from a line forced through the origin; the data curve away at low load, and a free fit gives 16.9 kPa plus 147 mN (C-02, C-01).
- The "optical force" of Fig. 5b is that modulus times strain integrals it was fitted with, and the measured force is not plotted there. The comparison with the model does test the strain integral, but not the force (C-07).
- The experimental profile of Fig. 5a was rescaled to the same depth as the model, so only the shape is compared (C-05).

The model remains a reasonable design guide supported by FEM (D-07), with only one device built. **To resolve:** an unscaled profile, a free-intercept fit and the rheometer force as the comparison.

#### I-3: The pressure range and its limits (D-01, B-05)

The 1–8 kPa range is the mean applied pressure for one 15 mm punch; in the gel under it, the model puts this near 0.6–4.5 kPa, and Eq. 10 makes the range depend on contact size (D-01). The 50–300 µm displacement limits behind the predicted range and dynamic range are asserted without noise or saturation data (B-05).

#### I-4: Spatial resolution and shape recovery (D-08, E-01)

No resolution test is reported. In Fig. 9e two 5 mm posts with a 5 mm gap give one merged contour, while posts farther apart separate (D-08). For isolated shapes the corrected contour follows the drawn overlays within about 1–2 mm, but the drawn overlays do not match the caption sizes (the cylinder is about 8 mm across for a stated 10 mm radius; rectangle 8 × 15 mm for 10 × 17), so captions or overlays need correction before size recovery can be judged (E-01).

#### I-5: Bandwidth shown only as a saturated on–off signal (D-09)

Fig. 8b counts black pixels, normalised to its own extremes, under a deep 100 Hz drive. It shows that the colour switches at that rate, not that pressure is measured at 100 Hz. A frequency sweep with calibrated amplitude and phase would settle it.

#### I-6: The colour calibration is narrower than described (B-01)

The hue–wavelength scatter is about 19 nm rms (about 39 µm of gel displacement per point), the conversion to compression is assumed, and no held-out or known-displacement test is shown. Earlier work supports the colour–compression relation for free gel discs [C-002].

#### I-7: Friction coefficient and local friction (E-11, E-13)

The tangential force is 0.6 × torque/radius [C-001]; the factor is not mentioned or explained. With it, the plotted forces give a ratio of means of 1.61, consistent with the stated 1.5 ± 0.2; without it the ratio would be 2.7. The shear signal is the rheometer's single torque, so no local friction is measured.

## 4. Minor and cosmetic points

- **Gap in squeeze flow (E-04).** Fig. 10b plots gap − |δ|, which reaches −0.2 mm. A substrate that deforms downward widens the gap, as the text of Sec. 5.2 says; the curve should be gap + |δ| and the caption, which calls it δ, corrected.

![Fig. 10b: the black curve goes below zero](figures/fig10b_gap.png)

*The black curve (gap − |δ|) falls below zero while the plate stops at about 0.11 mm. From Fig. 10b of Milani et al., arXiv:2612.33627v1; CC BY 4.0; cropped.*

- The Fig. 7 caption says the plotted pressure is ϕFn/A0; the data are Fn/A0, as Sec. 4.3 says (D-03).
- The upper experimental limit, 7.8 kPa, is the largest load applied, so it does not test the predicted 8.2 kPa (D-05).
- The FEM headers give gel E = 5.58 kPa and h = 1.2 mm, against 5 kPa and 1.3 mm in the text; the quoted 4.8 N/mm needs 1.3 mm, and the plotted line is 5.17 N/mm (C-06).
- ℓeff = 1.77 mm is computed, not measured; the plotted symbol is 1.72 mm. The measured profile shape is consistent with it (C-08).
- The contours of Fig. 9 were shifted by about 2–2.6 mm with a curvature-dependent model rule, not by 1.77 mm as described (E-02).
- In Fig. 8c–d, 97 % of loaded pressure samples equal the scaling target, so loaded-pressure drift cannot be seen; area and unloaded reading (about 4 kPa) do repeat (D-12).
- The gel modulus is given without data (A-02); the membrane modulus rests on a source that could not be opened (A-03).
- Fig. 2d plots 400 points, not 800; R² is 0.87 on the points and 0.95 binned, not 0.92 (B-02). Text mentions 8 spectra; 7 are shown.
- Agreement with the earlier hue calibration is not shown quantitatively (B-03).
- N = h/λ0 is not the number of layers under Bragg's law; Eq. 3 is unaffected (B-04).
- ℓ departs from Eq. 4 at large values; ξ also depends on membrane modulus; Eq. 9 is approximate (C-03, C-04, C-09).
- Detection limit criterion is given without the noise data (D-04); the dynamic range of 6 holds only within the linear model (D-06); the 20 s test is not shown (D-13); 1 Hz traces never unload and were rescaled (D-11); the 100 Hz value and its uncertainty differ between text, caption and deposit (D-10).
- "Yield-stress fluid" is not supported by any yield measurement (E-07).
- Trajectory positions are shown for one revolution and have no reference (E-08); the extra fluctuations are not traced to a cause (E-10); the friction benchmark could not be checked (E-12).
- Fig. 12 contour: 118 µm in the caption, 5 kPa in the text (E-15).
- The 0.2–1.5 MPa range attributed to ref. 39 was not found in its text [C-003] (F-02); compatibility with wet interfaces is untested over time (F-03).
- Text cites Fig. 9d where 9e is meant; "with any adjustable parameter" should read "without"; "the the".

## 6. References

Ref. 40 supports the gel mechanism and method; its hue–wavelength inset is a guide for the eye, too qualitative for the stated consistency [C-002]. Ref. 39 supports a mechanochromic full-field sensor in the MPa range, described as an elastomer; the quoted span was not found in the text read [C-003]. Refs. 41, 42 and 47 were read as abstracts only [C-004, C-005, C-007]. Ref. 43 supports the Hertz exponent [C-006]. Ref. 44, the source of the membrane modulus, could not be opened [C-008].

## 7. Methods

Sound: a spectral reference for the colour calibration; a simple model tested by FEM across wide parameters; an open, annotated data deposit. Gaps: conversions in Secs. 4.4–5 are not stated; offsets, filtering, rescaling and time alignment appear only in the deposit; simulation inputs differ from the text; one device and single runs; resolution and bandwidth are not tested as specifications; images, hue maps, FEM inputs and code are not deposited.

## 8. What would settle the open questions

The first three form the smallest set that addresses the largest findings.

1. Recompute Figs. 8, 10, 11 and 12 from hue with one stated calibration, no per-panel scale, offset or time fit.
2. Compare those pressures, integrated over area, with the rheometer force using an independent synchronisation.
3. Repeat the calibration on a second punch size and a second device, up to saturation.
4. Show Fig. 5 with the measured force, an unscaled profile and one parameter set.
5. Two-point resolution test and a frequency sweep with amplitude and phase.
6. Replot Fig. 10b, correct the Fig. 7 and Fig. 9 captions, and derive the 0.6 torque factor.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: A cross-validated calibration combining RGB imaging and hyperspectral microscopy maps the colour… | established in part |
| C-02: we plot Fn as a function of ∫︁ A ε dA and… | established in part |
| C-07: the indentation stiffness predicted by Eq. (9), Fn /δ ≃ 4.8 N/mm,… | established in part |
| D-01: It has an active area of 5 × 5 cm2 , a… | established in part |
| D-07: A simple elastic model rationalises the response of the device and provides… | established in part |
| D-08: a millimetric lateral resolution, and a temporal bandwidth of at least 100… | established in part |
| D-09: demonstrating that the optical response of the sensor can resolve loading oscillations… | established in part |
| E-01: Remarkably, we find that this perimeter closely matches the indenter shape, represented… | established in part |
| E-05: in Fig. 10c we compare the force measured by the rheometer and… | established in part |
| E-16: the sensor simultaneously resolves contact position, contact geometry, and normal pressure in… | established in part |
| F-01: These results establish the sensor as a metrological tool at the intersection… | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The hydrogel layer has lateral dimensions of 5 ×… | 1 | Supported | none | High |
| A-02 | These measurements yielded a Young’s modulus of approximately 5… | 1 | Unsupported | Minor | Medium |
| A-03 | This protocol yields a PDMS membrane with Young modulus… | 1 | Cannot Evaluate | Minor | Low |
| A-04 | the overall mechanical response is dominated by the soft,… | 1 | Supported | none | Medium |
| A-05 | The data plotted in the figures of this article… | 1 | Supported | none | High |
| B-01 | A cross-validated calibration combining RGB imaging and hyperspectral microscopy… | 2 | Partially Supported | Major | High |
| B-02 | Linear fitting (R2 = 0.92) of the 800 point… | 1 | Contradicted | Minor | High |
| B-03 | This calibration curve is consistent with the one obtained… | 1 | Partially Supported | Minor | High |
| B-04 | with N = h/λ0 being the number of reflective… | 1 | Contradicted | Minor | High |
| B-05 | The optical response of the gel limits the range… | 1 | Unsupported | Major | Medium |
| C-01 | the normal force can be directly related to the… | 1 | Partially Supported | Major | High |
| C-02 | we plot Fn as a function of ∫︁ A… | 2 | Partially Supported | Major | High |
| C-03 | ℓ follows the predicted scaling, Eq. (4), with any… | 1 | Partially Supported | Minor | High |
| C-04 | Similarly, ξ follows the predicted scaling ξ = ηth… | 1 | Partially Supported | Minor | High |
| C-05 | The analytical profile, obtained without any further adjustable parameters,… | 1 | Partially Supported | Major | High |
| C-06 | The simulations are performed with the parameters of our… | 1 | Contradicted | Minor | High |
| C-07 | the indentation stiffness predicted by Eq. (9), Fn /δ… | 2 | Partially Supported | Major | High |
| C-08 | For our device, the measured effective length is ℓeff… | 1 | Contradicted | Minor | High |
| C-09 | The resulting normal force is equivalent to that obtained… | 1 | Partially Supported | Minor | Medium |
| D-01 | It has an active area of 5 × 5… | 2 | Partially Supported | Major | High |
| D-02 | The two quantities are linearly related over the range… | 1 | Supported | none | Medium |
| D-03 | Pressure carried by the gel under the indenter, P… | 1 | Contradicted | Minor | High |
| D-04 | the mean hue under the indenter exceeds its unloaded… | 1 | Partially Supported | Minor | Medium |
| D-05 | These experimentally determined pressure limits are consistent with the… | 1 | Unsupported | Minor | High |
| D-06 | The dynamic range PM /Pmin = δM /δm ≈… | 1 | Partially Supported | Minor | Medium |
| D-07 | A simple elastic model rationalises the response of the… | 2 | Partially Supported | Major | High |
| D-08 | a millimetric lateral resolution, and a temporal bandwidth of… | 2 | Partially Supported | Major | High |
| D-09 | demonstrating that the optical response of the sensor can… | 2 | Partially Supported | Major | High |
| D-10 | A sinusoidal fit returns a frequency of 100.1 ±… | 1 | Partially Supported | Cosmetic | Medium |
| D-11 | both signals remain stationary over many cycles, confirming that… | 1 | Partially Supported | Minor | High |
| D-12 | Both quantities reproduce identically across all cycles, with no… | 1 | Partially Supported | Minor | High |
| D-13 | The same behavior is observed when the contact duration… | 1 | Unsupported | Minor | High |
| E-01 | Remarkably, we find that this perimeter closely matches the… | 2 | Partially Supported | Major | High |
| E-02 | we therefore shift this contour inwards by a distance… | 1 | Contradicted | Minor | High |
| E-03 | by t = 29.8 s, corresponding to the end… | 1 | Supported | none | Medium |
| E-04 | In Fig. 10b we show the comparison between the… | 1 | Contradicted | Minor | High |
| E-05 | in Fig. 10c we compare the force measured by… | 2 | Partially Supported | Major | High |
| E-06 | we observe that the curves display a qualitatively self-similar… | 1 | Supported | none | Medium |
| E-07 | squeeze flow of a yield-stress fluid… | 1 | Unsupported | Minor | High |
| E-08 | the sphere returns to the same position after each… | 1 | Partially Supported | Minor | Medium |
| E-09 | we obtain the normal force as a function of… | 1 | Partially Supported | Major | High |
| E-10 | with the pressure sensor we observe more pronounced fluctuations… | 1 | Unsupported | Minor | Medium |
| E-11 | the torque measured by the rheometer can be converted… | 1 | Unsupported | Major | High |
| E-12 | This value lies within the range reported for dry… | 1 | Cannot Evaluate | Minor | Low |
| E-13 | providing local friction information that is inaccessible to conventional… | 1 | Unsupported | Major | High |
| E-14 | the trajectory of the finger is irregular and non-periodic,… | 1 | Supported | none | Medium |
| E-15 | the contact region, defined by the isopressure contour at… | 1 | Contradicted | Minor | High |
| E-16 | the sensor simultaneously resolves contact position, contact geometry, and… | 2 | Partially Supported | Major | High |
| F-01 | These results establish the sensor as a metrological tool… | 2 | Partially Supported | Major | High |
| F-02 | A recent full-field sensor based on a stretch-sensitive mechanochromic… | 1 | Partially Supported | Minor | Medium |
| F-03 | The absence of embedded electronics and the purely optical… | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Milani, Data of the figures of "A Soft Mechanochromic Hydrogel Sensor for Space- and Time-Resolved Pressure Measurements", Zenodo (2026) | full_text | confirmed |
| C-002 | L. Ducloué et al., Color-switching hydrogels as integrated microfluidic pressure sensors, Sci. Rep. 14, 6333 (2024) | full_text | confirmed |
| C-003 | G. Sasso et al., High-resolution real-time mechanochromic tactile sensors, Sci. Adv. 12, eaee5236 (2026) | full_text | confirmed |
| C-004 | Y. Yue et al., Mechano-actuated ultrafast full-colour switching in layered photonic hydrogels, Nat. Commun. 5, 4659 (2014) | abstract | confirmed |
| C-005 | M. A. Haque et al., Unidirectional alignment of lamellar bilayer in hydrogel, Adv. Mater. 22, 5110 (2010) | abstract | confirmed |
| C-006 | C. T. McKee et al., Indentation versus tensile measurements of Young's modulus for soft biological tissues, Tissue Eng. B 17, 155 (2011) | full_text | confirmed |
| C-007 | K. A. Grosch, The relation between the friction and visco-elastic properties of rubber, Proc. R. Soc. A 274, 21 (1963) | abstract | confirmed |
| C-008 | F. Schneider et al., Process and material properties of PDMS for optical MEMS, Sens. Actuators A 151, 95 (2009) | metadata | unverified |

## Appendix C: Limits of this review

- Sizes and hue-based comparisons with Fig. 7a are indicative: the Fig. 7a calibration uses a disk-mean hue, and the application relations may use other hue estimators.
- The findings on processing rest on the headers and values of the authors' deposit [C-001], not on the analysis notebooks, raw images or code, which are not available. A header may describe the plotting script imperfectly; the authors can settle this.
- Ref. 44 was not reached; refs. 41, 42 and 47 only as abstracts; ref. 40 as a preprint; ref. 39 without figures.
- The "SI" mentioned for the model coefficients was not found, so Eq. 7 was not checked term by term.
- Values read from figures carry the reading uncertainty of the rendered image.
- No new experiment or FEM run was made.

