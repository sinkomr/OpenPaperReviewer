# Phase 0: Extraction

## 1. Bibliographic header

- Title: Real-Time Cryo-CMOS Photon-Number Readout from a Single SNSPD
- Authors (as printed): Niklas Lamberty, Dileep V. Reddy, Aishi Barua, Martin J. Stevens, Tim J. Bartley
- Server: arXiv:2611.34135v1 [quant-ph], submitted 25 Nov 2026 (paper dated 26 November 2026). Publicly available.
- Notices: none found on the arXiv abstract page (fetched 2026-12-26). No ancillary files listed.
- Size: 9 pages, 8 figures, 1 table, appendices A to E, 39 references.

## 2. Abstract (verbatim)

"Measurements leveraging the intrinsic photon-number resolution of Superconducting Nanostrip Single-Photon Detectors (SNSPDs) have recently gained traction due to the simplicity of the detector design. Intrinsic photon-number measurement schemes using SNSPDs encode the photon-number information in picosecond signal timing; these systems thus require high bandwidth readout and sensitive electrical measurement equipment. We show a cryogenic electronic circuit operating close to the SNSPD in the cryostat, which can isolate single-photon detection events directly from the SNSPD signal. This reduces the latency of the photon-number readout to (13.9 ± 0.3) ns, which enables feedforward operations based on intrinsic photon-number measurements with low latency."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): conventional readout against the cryogenic filter; the filtered setup takes a laser clock.
- Fig. 2 (p. 2): simplified and complete circuit: amplifiers, trigger, NAND with laser clock, pulse extender, SR latch, inductive shunt. One output line.
- Fig. 3 (p. 3): (b) count rate after the filter against laser-clock delay: about 81 kcps at 0 ps, plateau about 31 kcps near 1100 ps, near 0 above 1600 ps; (c) its derivative and a TDC histogram. Red line "n=1" near 1120 ps.
- Fig. 4 (p. 5): (a) SPDC heralding setup with two SNSPDs in the signal arm, variable delay on the clock; (b) heralded photon-number distribution at the highest pump power, caption "mean detected photon number of 0.45"; bars: single-photon heralded about 0.49, 0.39, 0.10, 0.014; click heralded about 0.43, 0.39, 0.14, 0.030 (n = 0 to 3, reading uncertainty 0.005); (c) g(2) against mean photon number, data and simulation.
- Fig. 5 (p. 6): count rate and derivative against trigger supply voltage VFB; four labelled peaks.
- Fig. 6 (p. 7): counts and calibrated efficiency against bias current (20 to 40 µA); efficiency about 86 % at the top.
- Fig. 7 (p. 7): full schematic; BFP 640 SiGe HBTs and TinyLogic ULP-A CMOS gates.
- Fig. 8 (p. 7): proposed two-threshold extension (not built).
- Table I (p. 7): voltages and currents: amplifier collector 0.580 V, 5 ± 1 mA; CMOS supply 3.300 V, 3 ± 1 mA; SNSPD bias 4.000 V, 0.042 ± 0.005 mA; trigger lines below 1.4 V, below 0.5 mA; laser clock 2 V into 50 Ω at 1 % duty.
- Eq. (B1) (p. 6): g(2) from P(n).

Numbers in the text: efficiency (86 ± 5) % (p. 2); power 12.8 mW = 3.1 (amplifier) + 4.8 (trigger and logic) + 4.9 (signal transmission outside) (p. 3); appendix D: transmission correction 2.5 mW from a 200 ns pulse, 100 kHz, 2.5 V (p. 7); latency (13.9 ± 0.3) ns (p. 4); multi- to single-photon ratio reduced by up to 34 % (p. 4); g(2) reduced by (24 ± 5) % (p. 4); losses about 64 % (p. 4); other works 13.0 ± 0.4 %, 20 %, 26.9 ± 0.1 % (p. 4); unheralded g(2) 1.3 (p. 6).

## 4. Methods

- Source for characterization: pulsed laser diode, 1550 nm, 9 ps, attenuated. Repetition rate not stated in Sec. II.
- Detector: high-inductance, large-area SNSPD on the 1 K stage; electronics on the 4 K stage. Material, geometry, inductance not stated.
- Timing: external digital delay generator for the laser clock (supply-voltage tuning as alternative).
- Latency: photodiode (Thorlabs DET08CFC) substitution, reflection measurements of fibre and coax.
- Heralding: type-II ppKTP SPDC; idler to the filtered SNSPD; signal to two SNSPDs read as two-photon-resolving detectors with a TDC; POVM correction (appendix B); simulation with three equal Schmidt modes and Klyshko efficiencies.
- Samples: one SNSPD, one circuit board, one SPDC source. Six pump settings are plotted in Fig. 4c.
- Unstated: integration times, repetition rate of the SPDC pump, pump powers, clock delay used at each power, operating bias current in the text, how the g(2) error bars were computed, the definition behind "± 0.3 ns", any smoothing of Fig. 3c.

## 5. Supplementary material

None referred to apart from appendices A to E, which are in the PDF. The data and analysis scripts are on Zenodo (doi:10.5281/zenodo.24471773) [C-001]; see below.

## 6. Data and code availability

"The data that support the findings of this study are openly available in Zenodo at https://doi.org/10.5281/zenodo.24471773." The record holds a README and a 5.7 GB archive. In this run the README, all scripts, all processed arrays, the latency traces and the delay-scan data were read (single files fetched by byte range); the raw time-tag streams (*.1.ttbin) were not.

## 7. Headline claims

1. A cryogenic circuit near the SNSPD isolates single-photon events (abstract; Figs. 2, 3). Tier 2.
2. Latency (13.9 ± 0.3) ns (abstract; Sec. II). Tier 2.
3. The latency enables low-latency feedforward on intrinsic photon-number measurements (abstract; Sec. IV). Tier 1.
4. The readout heralds single photons from an SPDC source (Sec. IV; Fig. 4). Tier 2.

(The paper has few headline statements; fewer than five are listed for that reason.)

## 8. Open questions

- Q-1 (p. 3): How was ± 0.3 ns on the latency obtained?
- Q-2 (p. 4): At which pump power does (24 ± 5) % apply, and how was ± 5 % obtained?
- Q-3 (p. 4): Does "heralding probability" mean per herald or per pulse?
- Q-4 (p. 3, 7): Why is the transmission power 4.9 mW in Sec. II and 2.5 mW in appendix D?
- Q-5 (p. 5): Does the caption's 0.45 match the analysed mean photon number?
- Q-6 (p. 3): Is the TDC trace independent of the circuit's own front end?
- Q-7 (p. 4): Can a single-output circuit distinguish n = 0 from n ≥ 2?
- Q-8 (p. 6): Is the POVM inversion well defined?
- Q-9 (p. 4): Is the 20 % attributed to [35] what that work reports?
- No text addressed to a reviewer or an AI system was found.
