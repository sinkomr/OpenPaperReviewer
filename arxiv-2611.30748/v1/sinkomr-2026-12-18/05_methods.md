# Phase 5: Methods deep-dive

## Topic 1: Growth, structure and layer identification

**What the paper does.** Water-assisted CVD with a 60:40 wt % MoSe2:WSe2 source at 1050 °C and substrates at 750–800 °C on 285 nm SiO2/Si; MoSe2 for 8 min, then a switch of carrier gas to grow WSe2 at the edges (Methods p. 11). One optical image (Fig. 1a), one HAADF-STEM image and a SAED pattern of one interface (Fig. 1b). Raman and PL are described (Methods p. 12) but not shown. Layer number is said to be bilayer (captions) and thickness 1.2 nm (abstract).

**What standard practice requires.** Layer number from AFM, Raman or PL on the measured device; interface width and composition profile for each junction used; the number of growths and the domain widths.

**Assessment.** Gap. The growth recipe is given in enough detail to try; the single STEM interface supports coherent stitching. Layer number, thickness, domain widths (from Fig. 1c inset, about 2–4 µm) and interface width at the device junctions are not given.

**Claims affected.** A-02, A-03, A-04, A-08.

**What would close it.** AFM and Raman or PL of the measured device, EDS or STEM across each junction.

## Topic 2: Device fabrication and contacts

**What the paper does.** EBL and O2-plasma etching define channels; Ni/Au (20/50 nm) on MoSe2, Pd/Au (10/60 nm) on WSe2, a 6 h vacuum anneal (Methods p. 12). Contacts are called ohmic from linear output curves of separate FETs (p. 3, curves not shown). The CG is a metal contact on WSe2 (Fig. 1c).

**What standard practice requires.** Contact characterisation of the actual device (two-terminal I–V of each segment, transfer length) and the measurement of the gate current for a contact-based gate.

**Assessment.** Gap. The process is described. Whether the contacts are ohmic on the actual device, and the gate current drawn by the CG, are not shown; the CG is therefore a base-injection contact, not a field-effect gate, until I_G is reported.

**Claims affected.** A-06, D-01, D-02.

**What would close it.** Segment-by-segment I–V and I_G against CG.

## Topic 3: Electrical measurement protocol (current-source sweeps, ambient)

**What the paper does.** Keithley 4200-SCS and 26XX SMUs in a probe station in ambient air, current-source mode "with a high input internal impedance", sweeps from 1 nA to 100 µA in steps of about 99 nA, Linkam stage for temperature (Methods p. 12).

**What standard practice requires.** Voltage compliance, settling or delay time per point, substrate bias, atmosphere and light, and repeat sweeps for a device that breaks over at 183 V and shows hysteresis; a current-driven sweep of an S-type device needs a stated series resistance to be stable.

**Assessment.** Gap. Current-source drive is the right way to see S-type switching. Not stated: substrate potential (183 V over 285 nm oxide is 6.4 MV/cm if grounded), compliance, per-point delay (needed to map dI/dt onto the quoted dt of 0.01–1 s), repeatability, and any damage after breakover. The step of about 99 nA is larger than the nA-scale currents in Figs. 1g, 2c and 2h, so those must use another protocol.

**Claims affected.** B-01, B-02, B-04, D-04, D-06.

**What would close it.** Settings per figure, substrate bias, repeat sweeps and a post-test check of the device.

## Topic 4: Avalanche analysis and field estimate (processing)

**What the paper does.** An empirical multiplication law fitted to a section of one curve (Fig. 1f); E_critical = V_BO/W with W from KPFM (p. 5).

**What standard practice requires.** A defined M (ref. 36 uses I/I_sat, C-001), a fit window with its sensitivity, an uncertainty on n; a field from a junction model, with the junction voltage, not V_BO over a zero-bias width.

**Assessment.** Gap (see C-02, C-04, C-05). The Fig. 1f axis range (17–24 V) does not match the 183 V curve it is attributed to; M is undefined; the width has no data. n of 32 exceeds the range of the source the paper cites (6–16, C-001).

**Claims affected.** C-02, C-03, C-04, C-05.

**What would close it.** The M extraction from the Fig. 1d data with fit windows varied; the KPFM data and model.

## Topic 5: Statistics and the choice of the shown device

**What the paper does.** Box plots of V_BO, V_H and ΔV (Fig. 2d–g), V_BO against temperature (3e) and light (4c); about 20–25, 10–15 and 6–10 devices per box. The device in Fig. 1d is described as "representative" (p. 3) and "(maximum)" (p. 4). Which device appears in each figure is not stated.

**What standard practice requires.** The number of devices and flakes, the selection rule for the displayed device, the measures of spread, and the same devices used when different figures make quantitative comparisons.

**Assessment.** Mixed. The box plots show the spread honestly (V_BO of 45–86 V at CG = 0 V), which is the strength of the data set. But the abstract quotes the single extreme device (183 V; ΔV = 175 V), which is 2.1 and 2.7 times the largest and the median in the paper's own distribution; the devices of Figs. 1g, 2c, 2h, 3 and 4b differ from one another by up to 40× in V_BO with no identification.

**Claims affected.** B-01, B-04, A-08, E-01, F-01.

**What would close it.** A table of devices with their geometry, and which panel uses which device.

## Topic 6: Gate-pulse latching measurement

**What the paper does.** CG pulse about 2 ms, I_AK about 4 ms, measurement window after the gate pulse (Fig. 2c inset), I_L and I_H from Fig. 2h.

**What standard practice requires.** A reference without the gate pulse at identical I_AK, and long retention checks.

**Assessment.** Gap. The reference is in the plot (CG = 0 V), and it coincides with the CG = 1 and 2 V traces, so the gate pulse has no visible effect in Fig. 2c, contrary to Fig. 2a and 2e. The inset I_AK amplitude (0.2 µA) and the plotted current axis (0–2 nA) differ in units.

**Claims affected.** D-03, D-04, G-06.

**What would close it.** See D-03.

## Topic 7: Temperature and optical measurements

**What the paper does.** Linkam stage with PID control, 21–160 °C (Fig. 3); a 532 nm laser focused at J2, 0.74–70 µW (Fig. 4).

**What standard practice requires.** Temperature calibration at the channel; for light, the power at the sample, the spot size, the wavelength dependence and a control for photothermal heating.

**Assessment.** Gap. The Linkam stage temperature is taken as the channel temperature (no calibration noted). The laser power is quoted without the objective and aperture; the spot size is 0.1 µm in the caption and ~1 µm in Methods; the heating by 70 µW is not bounded, although the paper shows that temperature alone lowers V_BO at CG = 2 V.

**Claims affected.** F-01, F-02, F-06, E-01, E-03.

**What would close it.** Power and spot calibration, wavelength dependence and pulsed illumination.

## Topic 8: Consistency across figures

**What the paper does.** Presents values from different devices and conditions in separate figures.

**What standard practice requires.** A stated reason where values for the same nominal condition differ.

**Assessment.** Departs: the same nominal CG = 2 V and 21 °C give V_BO of about 27 V (Fig. 2e) and 57 V (Fig. 3e); V_BO of about 183 V (Fig. 1d) against about 29 V (Fig. 1g) at CG = 0; the Fig. 1g peak current of about 5.5 nA against the inset axis "log I_AK (nA)" with values 4–8; a text saying a lower dI/dt gives a smaller ΔV where Fig. 2f shows the opposite; and an uncited reference block (39–45) with a comparison that is not in the PDF.

Added 2026-12-23: the ON branches of Fig. 2a (five gate voltages), Fig. 2f (five sweep rates) and Fig. 3a (five of eight temperatures) coincide within 0.18 V from 0.05 to 0.48 µA, while their breakover points differ. Within Fig. 3a, six of the seven differences between neighbouring curves are constant to within 7 mV (standard deviation). Curves measured under different conditions are expected to differ in detail; a curve shown more than once, or offset, should be stated. The values are in D-01 and E-01. Only the ON branches of these three panels, and the points of Fig. 3d, were compared.

**Claims affected.** B-01, C-03, D-01, D-06, D-08, E-01.

**What would close it.** Device identification per panel, corrected labels, and the raw sweeps behind Figs. 2a, 2f and 3a.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** "Supplementary files available online" (p. 12); no data or code statement; the arXiv record has no ancillary files; no supplementary item is named in the text.

**What standard practice requires.** A data statement, the raw I–V files for the main figures, and the Raman, PL, KPFM and layer-dependence data that the text refers to.

**Assessment.** Gap. Several statements rest on measurements that are described but not shown (A-02, A-03, A-05, A-06, A-07, C-05, D-09, F-05).

**Claims affected.** As listed.

**What would close it.** Deposit the raw data and the supplementary files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9; A-03, A-05 |
| P-2 | Analysis repeatable | departs | Topic 4; C-02 |
| P-3 | Uncertainty on headline quantities | departs | B-01, C-02, F-01 |
| P-4 | Uncertainty carried into E and n | departs | C-04; Topic 4 |
| P-5 | Calibration described | departs | Topic 7; F-06 |
| P-6 | Control where effect absent | departs | B-03; A-07 |
| P-7 | Alternatives tested by measurement | departs | C-01, D-03, F-02 |
| P-8 | Every processing step described | departs | C-02; Topic 4 |
| P-9 | Raw data for headline shown | departs | B-01 (single sweep); E-03 |
| P-10 | n robust to fit choices | not enough detail to tell | C-02 |
| P-11 | Evidence strength vs tier-3 claims | departs | C-02, C-03 |
| P-12 | Independent lines of evidence | departs | C-01, G-06 |
| P-13 | Conclusions traced to results | departs | B-06, G-01–G-04 |
| P-14 | Values beyond limits accounted for | departs | C-02 (n), B-01 (oxide field) |
| P-15 | Same values everywhere | departs | B-01, E-01, F-06, abstract vs listing |
| P-16 | Numbers recomputable | departs | C-04, D-06 |
| P-17 | Figures show what text says | departs | D-03, D-08, C-09 |
| P-18 | Separate panels are separate data | departs | Topic 8; D-01, D-06: ON branches of Figs. 2a, 2f and 3a coincide (corrected 2026-12-23; first recorded as "complies") |
| P-19 | Independent device counts stated | departs | Topic 5 |
| P-20 | Effect sizes with uncertainty | departs | F-01, E-04 |
| P-21 | Choice of shown device disclosed | departs | B-01 |
| P-22 | Scatter fits the measurement | departs | Fig. 2d, 2e show wide scatter, consistent with device variation; the ON branches of Fig. 3a differ by constant voltages with no independent scatter (E-01; corrected 2026-12-23) |
| P-23 | Avalanche fit well-posed | departs | C-02 |
| P-24 | Thyristor identification with controls | departs | B-03, C-10, D-03 |
| P-25 | Avalanche signature beyond tempco | departs | C-01, C-07, C-09 |
| P-26 | KPFM width and field | departs | C-04, C-05 |
| P-27 | SCLC form | departs | C-11 |
| P-28 | Light: heating separated; spot size consistent | departs | F-02, F-06 |

## Effect on verdicts

No verdict changed in the original review. The correction of 2026-12-23 changed D-01 and D-06 from Supported to Partially Supported (`07_verification.md`, section 8).
