# Review of "Local Broadband Gigahertz Spectroscopy via SQUID-on-Tip DC Readout"

| | |
|---|---|
| Paper | arXiv:2610.35737, v1 (26 Oct 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper shows that a commercial tapping-mode SQUID-on-tip develops Shapiro steps when it picks up microwaves. The steps give an exact, DC-read measure of drive frequency, and the critical-current reduction gives a measure of the microwave current through the SQUID. Parked over the shorted end of a Nb λ/4 resonator, the probe reproduces the resonator's power-dependent line shape and bifurcation seen in transmission. Scanning records microwave response, topography and a flux-sensitive channel together. These core demonstrations hold (B-01, B-03, B-07, C-04, F-02). The paper's broader wording holds only in narrower forms. Its "quantitative" excitation strength is a current in the SQUID with an unknown coupling to the local field (B-08). The probe is neither shown to be broadband (only 2–6 GHz, with strong probe resonances) nor local (lead pickup over tens to hundreds of µm) (C-05). The "experimentally validated" simulations agree only qualitatively (E-05). The temperature-limited sensitivity is not tested (F-01), and the correlation platform is not yet demonstrated (F-04). The most important reason is that the probe's coupling to the field is non-local and uncalibrated, as the paper itself shows.

**In plain language.** The authors turned a tiny superconducting magnetic sensor on a scanning tip into a microwave detector that is read out with simple DC electronics. It correctly tells the microwave frequency, and it can see a superconducting resonator's behaviour change with power, just as a standard measurement does. But the sensor picks up microwaves through its long connecting wires, so it "sees" over tens of micrometres rather than at its own sub-micrometre size, and its readings are not yet converted into absolute field strengths. Some identifications in the images (vortices, screening currents) are plausible but not tested.

## 2. What the paper establishes

- **Frequency readout by DC electronics (B-01, B-07, B-10).** Step voltages match nΦ0f at 2.873 GHz (5.9, 11.9, 17.8 µV) and steps up to n = 7 appear at 4.10 GHz. The Ic suppression is linear in drive amplitude, which Fig. 2d confirms independently: a factor of 2.25 between −33 and −26 dBm, against 2.24 expected. The paper states the main limitation itself, the unknown coupling factor.
- **Current drive, not loop-flux drive (B-03).** The first (odd) step is prominent at By ≈ 0, where the Ic maximum lies within about 1 mT of zero (Fig. 1b). Together with the linear Ic suppression, this is the signature of a current-driven junction; the cited flux-drive models give even-step dominance at zero DC flux [C-005, C-006].
- **Local spectroscopy reproduces the nonlinear resonance (C-01–C-04).** At three powers, ΔIc(f) tracks the S21 line shape: a weak dip, then an asymmetric dip, then a low-frequency jump. The bifurcation phenomenology matches the cited source [C-002].
- **Combined instrument (F-02, D-01, D-04, D-07).** One instrument records Shapiro-step microwave response, a flux-sensitive dV/dI channel and AFM topography. The maps place the microwave maximum at the shorted end. They also show the broadening that motivates the PSF analysis. The probe platform for static imaging is established [C-001].
- **Probe characterisation is internally consistent (A-01, A-02, A-05, E-07).** The SQUID area (0.080 µm²), Vc (199 µV), fc (96.2 GHz) and the Table 1 power arithmetic all recompute correctly.
- **A useful negative finding, reported openly.** The microwave PSF is set by extended pickup, not by the nanoSQUID (D-04, E-01). The paper also states where its model fails (Fig. 4 position 1).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**"Quantitative measurements of ... excitation strength" (B-08; also A-04, B-05, B-09).** ΔIc is converted to a microwave current amplitude in the SQUID through an RSJ comparison whose mapping (√P axis to iµw, the threshold offset, the 4.1 GHz simulation) is not shown. Conversion to the field at the sample involves "an a priori unknown coupling factor" (Sec. 2). That factor varies strongly with frequency (probe self-resonances, SI Fig. 8) and position (Sec. 5). Field values in Table 1 rest on an estimated −5 dB cable loss and a 100 nm simulation height (the tip is at 300 nm). No quantity carries an uncertainty. There are also internal tensions: 12.3 µA at −29 dBm (Fig. 3) against 12.6 µA at −26 dBm (Fig. 2d), and a Fig. 3b colour bar topping out near 11 µA. Would resolve: a calibration of ΔIc against a known local field across frequency, with uncertainties.

**"Local broadband microwave probe" (C-05, A-03; title).** The S21/ΔIc agreement spans 5 MHz at one frequency. Bandwidth evidence is 2–6 GHz, with a strongly non-uniform response; 1–20 GHz is inferred from fc. Locality is limited by lead pickup, which reaches the resonator from the feedline (C-07) and broadens maps over tens of µm. Earlier scanning-SQUID work reported broadband microwave imaging at about 15 µm resolution [C-009]. Would resolve: a calibrated frequency response and a measured resolution on a known point-like source.

**Static magnetic features identified by appearance (D-03, via D-05, D-06).** The dV/dI channel mixes DC flux with microwave amplitude. Edge contrast and dots are consistent with Meissner currents and vortices, but no microwaves-off or field-cooling control is shown. With the sensor tilted 66° and mostly sensitive to By, a single vortex should appear as a red–white pair, so "each red and white feature corresponds to an individual vortex" is ambiguous. Would resolve: maps after field cooling at two fields, and with the drive off.

**"Experimentally validated" PSF simulations (E-05, with E-01–E-04, E-06).** Agreement is visual and normalised, on one probe and one sample. The model compares signed total flux with unsigned ΔIc, fails in sign at Fig. 4 position 1 (explained but not calculated, E-03), and uses a perfect conductor at 4.8 GHz and a 100 nm height. Fig. 11's simulation power is unstated, and its flux scale is about 100 times smaller than Fig. 4b's. Electric-field pickup along the same leads is not modelled, and the open end of the resonator, where the paper said E and H sensitivity could be told apart, was never measured (D-02, B-04). The proposed remedy of reducing lead area would also reduce the induced signal, a trade-off not discussed (E-06). Would resolve: an arm-resolved current model fitted quantitatively, an open-end map, or a second probe geometry.

**Sensitivity "limited primarily by the probe temperature" (F-01, B-06).** The only basis is the mismatch between a noise-free RSJ and the data. There is no temperature series, no noise model and no number for the sensitivity. The threshold was measured on a probe self-resonance (B-05). Would resolve: the threshold measured at two or more probe temperatures.

**A platform "for correlating microwave circuit dynamics with the local structural and magnetic environment" (F-04).** No correlation between a microwave feature and a structural or magnetic feature is shown. The microwave PSF (tens of µm) is coarser than the vortex spacing (a few µm). Would resolve: a map in which one defect or vortex appears in both channels.

## 4. Minor and cosmetic points

- D-08 (Contradicted, Cosmetic): "∆Ic recovers to zero" in the ground plane conflicts with the Fig. 3b colour bar, the Fig. 3d tail and SI Fig. 11b (ΔIc ≈ 1.5–3.5 µA), and with the paper's own next paragraph.
- C-08 (Cosmetic): Fig. 2c's "S21 · Pin" reaches −6 µW at Pin = 2.5 µW, which exceeds the stated input power; the plotted quantity's normalisation is undefined.
- B-02: "only even" steps under flux drive holds only near zero DC flux and for a symmetric SQUID [C-005, C-006]; Fig. 1b's Ic minimum (≈11 µA) indicates some asymmetry.
- C-04 (note, verdict unaffected): the SOT resonance sits 0.2–0.6 MHz below the S21 resonance at every power. Whether the data were simultaneous, and whether the tip perturbs the resonator, is not stated.
- C-06: the Fig. 7 transmission check does not cover the two lowest probe "self-resonances" (2.2, 2.4 GHz); a probe origin is untested.
- B-05: the detection threshold has no noise criterion and was taken at a probe self-resonance; the Fig. 1d dashed line sits about 1 dB above −31.8 dBm.
- A-04, E-01: tip height is 300 nm in Sec. 2 but 100 nm in the simulations.
- F-05: the outlook on resolving individual resonators in dense arrays is untestable here; non-local pickup works against it.
- C-01: the 15 % shift of fr from design (4.8 → 4.10 GHz) is not discussed; Q is loaded only, with no fit model.
- Cosmetic: Fig. 4b's x axis reads "250" where −250 is meant; SI 7.2 gives attenuators as "−6 dBm" (dB); SI 7.2 says "closed-cycle helium refrigerator" while Sec. 3 says Bluefors cryostat (not necessarily inconsistent).
- Reference list: ref. [13]'s DOI (10.1063/1.117699) belongs to a different article; the cited Vlahacos et al. paper is doi:10.1063/1.118033 [C-012]. Ref. [11], the group's own DC-operated Josephson-array microwave platform [C-008], is cited only as background on device degradation, not in the discussion of prior DC-readout detection.
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Deep-dives (folder `04_references/`): [32] Rog et al. supports the probe design and simultaneous topography and static imaging [C-001]. [56] Swenson et al. supports the bifurcation description [C-002]. [57] Ullmann et al. supports in part: the DC PSF is set by device and film geometry, not the loop alone [C-003]. [62] Panghotra et al. supports in part: RSJ describes SNS Shapiro response, with a non-sinusoidal current–phase relation; its author correction does not affect this use [C-004]. [64] Mizugaki et al. and [65] Kondo et al. support in part: under flux drive, step order depends on DC flux, and even steps are "dominant", not exclusive, at zero field [C-005, C-006]. [61] Davis et al. supports in part: GHz resonances in SQUID sensors, but internally driven, not absorption [C-007]. [11] Vervoort et al. is related prior DC-readout work, cited for something else [C-008]. Abstracts of [36]–[38] were read for the novelty claim F-03 [C-009–C-011]. [44], [47] and [54] were not opened (unverified); no verdict rests on them.

## 7. Methods

Topic 1 (Shapiro readout and RSJ conversion): frequency readout sound; the amplitude conversion is not described in reproducible detail. Topic 2 (coupling mechanism): current drive sound at ΦDC ≈ 0; the electric vs magnetic test was not done. Topic 3 (power calibration): arithmetic sound, inputs uncertain, Fig. 2c scale undefined. Topic 4 (PSF modelling): informative approach, qualitative validation only. Topic 5 (static imaging): capability shown, identification not tested. Topic 6 (back-action and thermal conditions): an unexplained resonance offset, and no heating or temperature tests. Topic 7 (replication and availability): one probe, one resonator, no uncertainties, no data statement.

## 8. What would settle the open questions

1. A ΔIc map at the open end of the λ/4 resonator, compared with magnetic and electric pickup models (settles D-02, B-04; strengthens E-05).
2. A calibration of ΔIc against a known local microwave field across 1–20 GHz, with uncertainties (B-08, C-05, A-03, A-04).
3. A quantitative, arm-resolved current model of the probe fitted to Figs. 3 and 4 at the measured tip height, or a second probe with smaller leads (E-02, E-03, E-05, E-06).
4. The detection threshold at two or more probe temperatures (B-06, F-01).
5. dV/dI maps with the drive off and after field cooling at two fields (D-03, D-05, D-06).
6. S21 with the tip engaged and retracted at the imaging position (C-04 offset; probe back-action).
7. One map in which a vortex or defect appears in both the static and microwave channels (F-04).

No Critical findings; no minimal set is needed for them.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: step voltages equal nΦ0f (frequency readout) | established |
| B-03: SQUID driven by microwave current, not loop flux | established |
| B-08: quantitative frequency and excitation strength with DC readout | established in part |
| C-04: local spectroscopy reproduces power-dependent resonance and bifurcation | established |
| C-05: SOT is a local broadband microwave probe | established in part |
| D-03: maps with simultaneous topography, vortices and Meissner currents | established in part |
| E-05: validated simulations show lead coupling dominates PSF and limits resolution | established in part |
| F-01: sensitivity limited primarily by probe temperature | established in part |
| F-02: microwave spectroscopy, nanoscale magnetic sensing and topography in one SOT | established |
| F-04: platform for correlating microwave dynamics with local environment | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SQUID area 0.08 µm² vs SEM 0.06 µm² | 1 | Supported | none | High |
| A-02 | Ic 76.5 µA, Rn 2.6 Ω, Vc 199 µV | 1 | Supported | none | High |
| A-03 | fc 96.2 GHz; suited to 1–20 GHz | 2 | Partially Supported | Minor | High |
| A-04 | −20 dBm ↔ Bµw 1.8 µT | 2 | Partially Supported | Minor | Medium |
| A-05 | current enhancement ~1.6√Ql | 1 | Supported | none | Medium |
| B-01 | step voltages = nΦ0f | 1 | Supported | none | High |
| B-02 | flux drive gives only even steps | 2 | Partially Supported | Minor | High |
| B-03 | odd steps → current drive | 2 | Supported | none | Medium |
| B-04 | leads act as antennas | 2 | Partially Supported | Minor | Medium |
| B-05 | threshold −31.8 dBm (0.5 µT) | 2 | Partially Supported | Minor | Medium |
| B-06 | sub-threshold Ic set by thermal fluctuations | 2 | Unsupported | Minor | Medium |
| B-07 | linear Ic suppression, RSJ-consistent | 1 | Supported | none | High |
| B-08 | quantitative frequency and strength by DC readout | 2 | Partially Supported | Major | High |
| B-09 | 12.3 µA ΔIc ↔ 13.9 µA Iµw | 2 | Partially Supported | Minor | Medium |
| B-10 | coupling factor unknown | 1 | Supported | none | High |
| C-01 | fr 4.1024 GHz, Ql 5030 | 1 | Supported | none | High |
| C-02 | S21 downshift and bifurcation | 1 | Supported | none | High |
| C-03 | Ic reduced only at resonance; n = 7 | 1 | Supported | none | High |
| C-04 | SOT reproduces bifurcation | 2 | Supported | none | Medium |
| C-05 | local broadband microwave probe | 2 | Partially Supported | Major | High |
| C-06 | 2–3.1 GHz dips are probe self-resonances | 2 | Partially Supported | Minor | Medium |
| C-07 | resonator seen non-locally from feedline | 1 | Supported | none | Medium |
| C-08 | Fig. 2c "S21 scaled by input power" | 1 | Unsupported | Cosmetic | Medium |
| D-01 | ΔIc maximum above shorted end | 1 | Supported | none | High |
| D-02 | SOT sensitive to magnetic component | 2 | Partially Supported | Minor | Medium |
| D-03 | maps with topography, vortices, Meissner currents | 2 | Partially Supported | Major | Medium |
| D-04 | broadening attributed to PSF | 2 | Supported | none | Medium |
| D-05 | edge contrast = Meissner currents | 2 | Partially Supported | Minor | Low |
| D-06 | dots = individual vortices | 2 | Partially Supported | Minor | Medium |
| D-07 | dV/dI at V1/2 detects DC flux | 2 | Supported | none | Medium |
| D-08 | ΔIc recovers to zero in ground plane | 1 | Contradicted | Cosmetic | Medium |
| E-01 | flux model reproduces line-scan trends | 2 | Supported | none | Medium |
| E-02 | bend smearing confirms lead coupling | 2 | Partially Supported | Minor | Medium |
| E-03 | arm currents cancel at position 1 | 2 | Unsupported | Minor | Medium |
| E-04 | lead geometry, not SQUID, sets PSF | 2 | Partially Supported | Minor | Medium |
| E-05 | validated simulations: leads dominate PSF | 2 | Partially Supported | Major | Medium |
| E-06 | smaller contacts straightforward route | 2 | Partially Supported | Minor | Medium |
| E-07 | fields extend to 80 µm | 1 | Supported | none | High |
| F-01 | sensitivity limited by probe temperature | 2 | Partially Supported | Major | Medium |
| F-02 | three modalities in one SOT | 2 | Supported | none | High |
| F-03 | prior SQUID microwave work lacks topography | 2 | Supported | none | Medium |
| F-04 | platform for correlation | 2 | Partially Supported | Major | High |
| F-05 | could resolve individual resonators | 2 | Unsupported | Minor | Medium |
| F-06 | global measurements do not resolve local fields | 1 | Supported | none | High |

Totals: 20 Supported, 19 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rog et al., Nano Lett. 26, 1608 (2026) [32] | full_text | confirmed |
| C-002 | Swenson et al., J. Appl. Phys. 113, 104501 (2013) [56] | full_text | confirmed |
| C-003 | Ullmann et al., arXiv:2607.17414 [57] | full_text | confirmed |
| C-004 | Panghotra et al., Commun. Phys. 3, 53 (2020) + correction [62] | full_text | confirmed |
| C-005 | Mizugaki et al., SUST 12, 992 (1999) [64] | abstract | confirmed |
| C-006 | Kondo et al., IEEE TAS 11, 900 (2001) [65] | abstract | confirmed |
| C-007 | Davis, Kirtley, Moler, Sensors 20, 204 (2020) [61] | full_text | confirmed |
| C-008 | Vervoort et al., Commun. Phys. 8, 292 (2025) [11] | full_text | confirmed |
| C-009 | Black et al., APL 66, 1267 (1995) [37] | abstract | confirmed |
| C-010 | Black et al., IEEE TAS 5, 2137 (1995) [36] | abstract | confirmed |
| C-011 | Talanov et al., SUST 27, 044032 (2014) [38] | abstract | confirmed |
| C-012 | Vlahacos et al., APL 69, 3272 (1996), doi:10.1063/1.118033 [13] | abstract | confirmed |
| C-013 | Shapiro, PRL 11, 80 (1963) [44] | metadata | unverified |
| C-014 | Likharev, Dynamics of Josephson Junctions and Circuits (1986) [47] | none | unverified |
| C-015 | Pozar, Microwave Engineering (2011) [54] | none | unverified |

## Appendix C: Limits of this review

- No supplementary material is missing (SI 7.1–7.8 are in the PDF; arXiv lists no ancillary files). No raw data or code is available, so values were read from figures at up to 300 dpi; readings of colour bars and curve positions carry a reading uncertainty of a few per cent.
- [64], [65] and [36]–[38] were read at abstract level only (publisher pages behind browser challenges or not reachable); [44] at metadata level; the books [47], [54] and the thermal-fluctuation references [49]–[51] were not opened. No verdict of Contradicted or severity of Critical rests on any of them.
- The whole review was run by a single agent; no sub-agents were available in this run, so the Phase 7 check was not done in a fresh context.
