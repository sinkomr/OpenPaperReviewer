# Review of "The qRIXS instrument at the Linac Coherent Light Source"

| | |
|---|---|
| Paper | arXiv:2611.36999v1 |
| Notices on the paper | none found (abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes qRIXS, a soft X-ray RIXS endstation for the high-repetition-rate LCLS-II, and reports commissioning data. The instrument description is detailed, and the benchmark spectra (NiO, La2CuO4) and the first pump-probe result on La2−xBaxCuO4 show that it works. No finding overturns a headline claim. Two points are Major: the "achieved" flux in Table I has no measurement behind it (B-03), and synchronized excitation with X-rays is shown only at 1030 nm (G-02). The resolving power above 10,000 is supported by carbon-tape lines, but their settings and uncertainty are not given (E-05). The most important gap is the absence of the settings and numbers a prospective user needs to plan an experiment.

**In plain language.** This paper introduces a new machine for studying how materials respond to a flash of laser light, using X-rays. The test measurements show that it works. A user cannot yet tell from the paper how many X-ray photons reach the sample, and the combined laser and X-ray timing is shown for only one laser colour.

## 2. What the paper establishes

- A design aimed at high-repetition-rate operation, with usable spectra in 270 s (La2CuO4) and 10 s per delay (LBCO); the size of the gain over 120 Hz is not quantified (A-01).
- Carbon-tape elastic lines with E/ΔE of about 11,000–13,000 at 400–930 eV (Fig. 11; E-05), under settings only partly stated.
- Agreement with the three design goals the summary names: resolving power, 33 kHz and pump range (G-01). Table I shows narrower energy and pump ranges than designed.
- NiO O K and La2CuO4 Cu L3 spectra with the expected excitations (E-06, E-08). The La2CuO4 momentum transfer agrees with the stated photon energy and arm angle, and the error bars agree with Poisson counting over 270 s.
- A burst-mode pump-probe scheme with interleaved unpumped frames, and a 27% drop of the LBCO quasielastic peak at +2 ps against about 7% residual before time zero (F-05, A-02, C-04).
- An arrival-time monitor that resolved a timing jump and repaired the scan; jitter of 148 fs FWHM (D-07, E-03 for the zero-order beam).
- Pump fluences in Table IV that follow from the tabulated energies and spot sizes (D-03).
- Ref 21 does give calculated resolving power and pulse stretching for the monochromator (B-01); order coverage is as shown in Fig. 6 (C-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The achieved flux has no measurement behind it (B-03)

No flux at the sample, detection efficiency or counts per incident photon is measured. Table I lists 10^15 ph s⁻¹ eV⁻¹ as achieved and points to ref 21, which is a design study that says "There are no experimental data presented in this article" [C-001]; no flux value was found in it. The order of magnitude is not implausible: the chemRIXS paper on the same beamline quotes up to 2×10^15 ph/s (not per eV) at its interaction point [C-006]. The unit is a spectral flux, not a brightness. **Resolve by:** a measured flux curve with grating, slit and repetition rate, and a count rate per incident photon.

#### I-2: Synchronized excitation is demonstrated only at 1030 nm (G-02)

The summary says commissioning measurements demonstrate synchronized optical excitation from ultraviolet to mid-infrared. The X-ray timing data are at 1030 nm (Figs. 9, 10); Fig. 7(b) characterises a 15 µm pulse against the optical probe. No ultraviolet time-zero trace is shown. The methods for 257 nm and mid-infrared are described. **Resolve by:** one cross-correlation per pump class.

## 4. Minor and cosmetic points

- **Resolving-power documentation (E-05, judged Supported).** The text names the 1500 l/mm spectrometer grating and Table I says commissioning was at 33 kHz, but the monochromator grating, exit slit, spectrometer order, count time, energy calibration and uncertainty of Fig. 11 are not given. Sample peaks at Cu L read 0.14–0.17 eV wide from the images (F-04); they include phonons, so they neither confirm nor contradict the number. A Cu L3 elastic line under science conditions would settle it.
- **E-04 (Contradicted).** The elastic lines are said to be Gaussian; the markers and plotted fits have longer tails, and a pseudo-Voigt fits better at all four energies and reproduces the quoted resolving powers more closely.

![Fig. 11(a) of the paper](figures/fig11a.png)

*What to look at. From Fig. 11(a) of Shen et al., arXiv:2611.36999v1; cropped. The tails fall off much more slowly than a Gaussian of the same width.*

- **E-03.** 0.146 ps was measured with the undispersed beam. From ref 21's calculated stretching for the 450 l/mm grating, the reviewer estimates about 0.25 ps FWHM at Cu L and 0.44 ps near O K for monochromatic operation (±15% on the stretching read; assumes ref 21's slit and illumination).
- **D-06.** The ≈2 fs ATM accuracy is not derived. The paper adds that noise and drift contribute further; by the reviewer's estimate, the noise in Fig. 9(a) alone allows about 10 fs per exposure at best.
- **B-02 (Contradicted).** Ref 21 gives no transmitted pulse energy.
- **E-01 (Contradicted).** FIM performance is announced and not presented.
- **E-02 (Contradicted, cosmetic).** The raw-scan anomaly is near −0.2 ps in Fig. 10(a), not −0.1 ps.
- **D-02.** 30 fs at the interaction point is an estimate; through an assumed 6 mm of glass an uncompensated 30 fs pulse at 257 nm would be about 120 fs.
- **F-06.** The LBCO drop (27% at 0.3 mJ/cm²) is much smaller than ref 28's 75% at 0.1 mJ/cm²; the quantities and conditions differ and the difference is not discussed. The Ba content is not given.
- **F-02.** A bipolar residual of about 7% remains at −2 ps; no error bars.
- **A-03, B-04, B-05, C-01, C-03, D-01, D-04, D-05, D-08, E-07, F-01, F-04:** features stated without data shown (REXS, spot size, motion specifications, grating optimisation, binning, pulse-compression quality, full mid-IR range, THz field, drift rate, the 0.5 eV comparison, referencing benefit, LBCO resolution).
- Outside the registry: Table II names the 700 l/mm grating HRG while p. 13 and ref 21 call it HEG; Table III defines α as a grazing angle "measured from the grating normal"; refs 63 and 69 are the same paper.

## 6. References

Refs 72 and 74 support their use. Ref 28 supports the statement it is cited for, with the size difference noted above. Ref 70's abstract lists the NiO features; its 0.5 eV resolution could not be checked. Ref 21 supports calculated resolving power and stretching, not pulse energy or any achieved flux.

## 7. Methods

Sound: an appropriate elastic scatterer for resolution; benchmark materials; interleaved referencing and a negative delay; shot-resolved arrival-time monitoring. Gaps: unstated spectrometer and monochromator settings, no flux or efficiency, no uncertainties on resolving power or difference spectra, fit functions not stated or misnamed, data only on request.

## 8. What would settle the open questions

No Critical finding exists. In order of value:

1. Measured flux at the sample and counts per incident photon.
2. Time-zero traces with an ultraviolet and a mid-infrared pump, and with monochromatic beam.
3. Settings, calibration and uncertainty for Fig. 11, plus a Cu L3 elastic line under science conditions.
4. Error bars, a delay trace and a momentum scan for LBCO.
5. A Phase 1 goal table with measured values.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: designed to overcome RIXS count-rate limits | established (gain not quantified) |
| A-02: enables high-resolution nonequilibrium studies | established |
| E-05: resolving power above 10,000, O K to Cu L, 33 kHz | established (settings and uncertainty not given) |
| E-06: NiO features reproduced | established |
| E-08: La2CuO4 spectrum reproduced | established |
| F-05: LBCO quasielastic line suppressed after time zero | established |
| G-01: agreement with Phase 1 design goals | established for the named items |
| G-02: commissioning demonstrates RIXS, UV–mid-IR synchronization, burst mode | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | overcoming low count rates | 2 | Supported |  | Medium |
| A-02 | nonequilibrium high-resolution studies | 2 | Supported |  | Medium |
| A-03 | XAS and REXS capabilities | 1 | Partially Supported | Minor | Medium |
| B-01 | ref 21 gives resolving power and stretching | 1 | Supported |  | High |
| B-02 | ref 21 gives transmitted pulse energy | 1 | Contradicted | Minor | High |
| B-03 | achieved flux of 10^15 ph/s/eV | 2 | Unsupported | Major | High |
| B-04 | achieved spot size | 1 | Unsupported | Minor | High |
| B-05 | diffractometer motion specifications | 1 | Cannot Evaluate | Minor | High |
| B-06 | cryostat base temperature | 1 | Supported |  | Medium |
| C-01 | 3600 l/mm as the most efficient high-resolution solution | 1 | Cannot Evaluate | Minor | High |
| C-02 | order coverage | 1 | Supported |  | High |
| C-03 | binning without loss of resolution | 1 | Unsupported | Minor | Medium |
| C-04 | frame period and readout time | 1 | Supported |  | High |
| D-01 | multi-pass cell quality and stability | 1 | Unsupported | Minor | High |
| D-02 | pulse duration at the interaction point | 1 | Unsupported | Minor | Medium |
| D-03 | peak fluences | 1 | Supported |  | High |
| D-04 | mid-infrared range 1.3–15 µm achieved | 1 | Partially Supported | Minor | High |
| D-05 | expected THz field | 1 | Cannot Evaluate | Minor | High |
| D-06 | ATM edge accuracy of about 2 fs | 2 | Unsupported | Minor | Medium |
| D-07 | jitter of about 150 fs | 1 | Supported |  | High |
| D-08 | drift up to 0.2 ps/min | 1 | Cannot Evaluate | Minor | High |
| E-01 | FIM performance is presented | 1 | Contradicted | Minor | High |
| E-02 | anomaly near −0.1 ps | 1 | Contradicted | Cosmetic | High |
| E-03 | time resolution 0.146(15) ps | 2 | Partially Supported | Minor | Medium |
| E-04 | elastic lines are Gaussian | 1 | Contradicted | Minor | High |
| E-05 | resolving power above 10,000 from O K to Cu L at 33 kHz | 2 | Supported |  | Medium |
| E-06 | NiO features reproduced | 1 | Supported |  | Medium |
| E-07 | ten times better resolution than ref 70 | 1 | Cannot Evaluate | Minor | High |
| E-08 | La2CuO4 spectrum reproduced | 1 | Supported |  | High |
| E-09 | out of reach of earlier LCLS spectrometers | 1 | Supported |  | Medium |
| F-01 | reference frames suppress artifacts | 1 | Unsupported | Minor | High |
| F-02 | reference and −2 ps spectra both at equilibrium | 1 | Partially Supported | Minor | Medium |
| F-03 | magnon shoulder | 1 | Supported |  | Medium |
| F-04 | resolution of about 0.1 eV in the LBCO run | 1 | Unsupported | Minor | Medium |
| F-05 | quasielastic line suppressed after time zero | 2 | Supported |  | Medium |
| F-06 | consistent with charge-order melting of ref 28 | 1 | Partially Supported | Minor | Medium |
| G-01 | agreement with Phase 1 design goals | 2 | Supported |  | Medium |
| G-02 | what commissioning demonstrates | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nicolas and Cocco, Photonics 9, 367 (2022) | full_text | confirmed |
| C-002 | Mitrano et al., Sci. Adv. 5, eaax3346 (2019) | full_text | confirmed |
| C-003 | Duda et al., Phys. Rev. Lett. 96, 067402 (2006) | abstract | confirmed |
| C-004 | Robarts et al., Phys. Rev. B 103, 224427 (2021) | full_text | confirmed |
| C-005 | Miao et al., PNAS 114, 12430 (2017) | full_text | confirmed |
| C-006 | Hoffman et al., Rev. Sci. Instrum. 97, 083003 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Ref 70 was read as abstract only; DORA PSI and MDPI were blocked, and the Okayama and DiVA repository links did not resolve. The 0.5 eV comparison is unjudged.
- Refs 21, 28, 40, 72 and 74 were read as repository or arXiv versions.
- Refs 29–32 and most background references were not opened or record-checked.
- Line widths and tail values come from digitizing the figure images; no source data were available.
- Fused-silica dispersion coefficients and La2CuO4 lattice constants are recalled values, not checked in this run.
- No supplementary material exists for this version.
