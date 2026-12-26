# Phase 0: Extraction

## 1. Header
- **Title:** Development of a low-level radio frequency system for remote in situ superconducting radio frequency cavity measurements and calibrations in conduction-cooling systems
- **Authors:** C. Lim, K. Seol, S. E. Park, E.-S. Kim, E. Kako, S. Lee, B. R. Ko
- **Venue:** arXiv preprint (physics.ins-det; physics.acc-ph), marked "Preprint submitted to Elsevier"
- **Identifier:** arXiv:2611.33680v1, submitted 25 Nov 2026; 13 pages, 7 figures; publicly available
- **Notices:** arXiv abstract page (https://arxiv.org/abs/2611.33680v1) checked: no withdrawal, comment, journal reference or ancillary files.

## 2. Abstract (arXiv listing; same wording as the PDF)
We developed a low-level radio frequency (LLRF) system for superconducting radio frequency (SRF) cavity measurements in a conduction-cooling system. A voltage-controlled oscillator (VCO) was used in a phase-locked loop (PLL) to track the frequencies of SRF cavity modes. {\tt{Python}}-based software developed in-house controlled and monitored the system. By introducing an additional circulator and associated components, we developed an LLRF system enabling fully remote in situ SRF cavity measurements for the first time. This design also enables remote in situ calibrations. Hence, our LLRF system improves safety through fully remote operation and enhances measurement precision through in situ calibrations, with safety always taking priority. These calibrations are important for measurements in conduction-cooling systems because temperature stability and uniformity in these systems are poorer than those in convection-cooling systems using costly liquid helium and can vary over time and with environmental conditions.

## 3. Figures, tables, equations
- Fig. 1 (p. 9): block diagram. SSPA, high-power circulator, cavity, low-power circulator after the cavity output port, variable attenuator in the calibration path, two RF switches, component labelled **"Manual Phase Shifter"**, AD8302 phase detector, voltage-offset circuit, signal generator (FM) used as VCO.
- Fig. 2 (p. 10): photograph of two racks, set up for the PLL test. The PLL box front panel carries an "OP MODE / CAL MODE" toggle switch, an "ATT" knob and a further knob.
- Fig. 3 (p. 11): PLL block diagram (no phase shifter drawn). Fig. 4 (p. 11): photographs of the two RF boxes.
- Fig. 5 (p. 12): bench test: one generator as "simulated cavity", one as FM carrier; no SSPA, cavity or resonator; 10 MHz common reference.
- Fig. 6 (p. 12): tracking range against FM deviation per volt, printed point labels (Hz): 10: +7/-9; 100: +79/-88; 1 k: +797/-876; 10 k: +7978/-8758; 100 k: +79774/-87566; 400 k (read from the axis, and 319059/0.798): +319059/-350208. Grey "out-of-lock" region begins near 450 kHz/V. No error bars.
- Fig. 7 (p. 13): software screenshots. (a) signal generator FM deviation 500.000 kHz; power-meter channels between -64 and -79 dBm with sensor frequency settings 1500, 2000 and 1000 MHz; VNA trace near -100 dB. (b) temperature history 11-13 Oct 2026 with four traces near 300, 360, 380 and 385 K, read from the axis (±5 K).
- Eq. 1-2 (p. 2): Q0 = (1+βin+βout)QL; βi = Pi/P0 = Q0/Qi. Eq. 3: two-port correction. Eq. 4: Eacc. Eq. 5-7 (p. 4): |Γ| from on/off-resonance power, and β*. Eq. 8-10 (p. 5): output-path calibration.

## 4. Methods
- Operating frequency 1.3-1.6 GHz (filter ZX75BP-1450-S+, p. 3 footnote); test at 1.5 GHz.
- Phase detector AD8302; offset output -0.9 to +0.9 V; measured maximum PD output 1.7 V (p. 3).
- VCO: R&S SMB100B in FM mode; FM deviation limit 1 MHz; test limited to about 450 kHz (p. 3).
- Bench test only, "with the cryogenic system not yet implemented" (p. 3).
- Software kullrf: PyQt6 GUI, FastAPI web monitor, SQLite database, VISA/Modbus. Device modules listed: spectrum analyzer, network analyzer, oscilloscope, power meters, signal generator (p. 5); Modbus temperature sensors.
- Samples: none. No cavity is measured anywhere (abstract, results and summary name no cavity specimen).
- Not stated: how lock edges were determined; number of repeats; uncertainties; circulator, coupler and switch part data (isolation, directivity); whether switches, attenuator and phase shifter can be driven remotely; how L_hot is obtained; how over- or under-coupling is decided; where the web server runs.

## 5. Supplementary material
None supplied, none referred to.

## 6. Data and code availability
No statement. Code is not linked.

## 7. Headline claims
| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | An LLRF system with a VCO-PLL and in-house software was developed | Abstract, Sec. 4 | 1 |
| 2 | It enables fully remote in situ cavity measurements and calibrations | Abstract, Sec. 4, Fig. 1 caption | 2 |
| 3 | It does so for the first time | Abstract, Sec. 4 | 2 |
| 4 | Remote operation improves safety | Abstract | 1 |
| 5 | In situ calibrations enhance measurement precision | Abstract | 2 |
| 6 | Stable PLL range slightly above 300 kHz | Sec. 4 | 2 |
| 7 | That is more than sufficient for typical microphonics | Sec. 4 | 2 |

## 8. Open questions
- Q-1: Was any cavity, resonator or calibration measured? (pp. 3-5)
- Q-2: Which of the phase shifter, attenuator and mode switch can be set remotely? (Fig. 1, Fig. 2, p. 5)
- Q-3: How is L_hot measured so that L_var can be matched to it? (p. 5)
- Q-4: How are the lock edges in Fig. 6 found, and are the values measured or K times a voltage? (p. 3)
- Q-5: How large are circulator isolation and coupler directivity errors in |Γ|? (p. 4)
- Q-6: How is over- versus under-coupling decided for Eq. 7? (p. 4)
- Q-7: Can the web monitor survive a power cycle of the control PC if the database is local? (p. 6)
- Q-8: What do the 300-385 K traces in Fig. 7b represent? (p. 13)
- Q-9: Does the system cover cavities outside 1.3-1.6 GHz? (p. 3, p. 6)
- Q-10: How does the "at temperatures as low as the critical temperature" VNA statement fit with no cryogenic system? (p. 3)

No text addressed to a reviewer or AI system was found. The paper includes a declaration that part of the software was developed with an AI coding assistant; it is not an instruction.
