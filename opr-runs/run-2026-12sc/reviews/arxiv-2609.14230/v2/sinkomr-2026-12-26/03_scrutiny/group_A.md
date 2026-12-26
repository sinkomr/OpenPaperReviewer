# Phase 3: Group A, Device, fabrication and parameters

### A-01: all-vdW transmon realized

**Claim (verbatim).** "Here we report an all-vdW superconducting qubit based on a NbSe2 –hBN–NbSe2 junction" (Abstract; conclusion)

**Internal evidence.** Two-tone spectroscopy shows f01, f02/2 and f12 with the anharmonic ordering of a transmon (Fig. 2A), Rabi chevrons and coherence decays follow (Figs. 2B–C, 3), and the 0–3 transition shows offset-charge dispersion (Fig. 4). Fig. 1C shows the stack. A resonator or spurious mode would not give this level structure.

**Literature.** Prior all-vdW merged-element transmons with a WSe2 barrier are reported by Balgley et al. [C-001]; the paper cites them and does not claim priority. "All-vdW" applies to the junction and shunt; readout and ground wiring are Al (p. 5).

**Alternatives.** No ordinary alternative produces the anharmonic spectrum and coherent oscillations. A junction formed by a direct NbSe2–NbSe2 contact through a pinhole would still be a vdW junction.

**Standard practice.** The claim needs spectroscopy and coherent control, which are shown (P-3, P-9). One device is enough for an existence claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. 3
- **Summary:** Spectroscopy, Rabi control and coherence data show a working qubit in the pictured NbSe2/hBN device.

### A-02: hBN gives both coupling and shunting

**Claim (verbatim).** "a thin hBN layer simultaneously provides Josephson coupling and capacitive shunting between two NbSe2 leads" (Abstract; p. 3; conclusion)

**Internal evidence.** Josephson coupling through the barrier follows from the spectrum. For the shunt, EC/h = 0.134 GHz (the value that reproduces the spectrum, see A-05) means a total capacitance C = e²/(2h·(EC/h)) = (1.602e-19 C)²/(2 × 6.626e-34 J s × 1.34e8 1/s) = 145 fF. A parallel plate with an assumed relative permittivity of 3.5 and three layers (assumed 1.0 nm) gives ε0εr/d = 31 fF/µm², so about 4.7 µm² of overlap would supply it. The overlap area is not stated, and no capacitance simulation appears in the main text.

**Literature.** Merged-element transmons rely on the junction capacitance [C-011]; Wang et al. report 76.8–91.0 % participation for separate hBN capacitors [C-002].

**Alternatives.** Capacitance from the long electrodes to ground and to the resonator could supply part of the 145 fF. The geometry (no separate capacitor pads in Fig. 1C) makes the junction the likely main shunt, but does not give the fraction.

**Standard practice.** A capacitance budget is expected for a merged-element design (P-13).

**Strongest reading.** The device is designed as a merged-element transmon with no visible external shunt pad.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1C, Table 1
- **Would settle it:** Junction overlap area, AFM or optical thickness of the hBN, and a simulated capacitance matrix.
- **Summary:** The junction area, barrier thickness measurement and capacitance budget are not given, so the share of the shunt supplied by the hBN cannot be checked.

### A-03: barrier thickness

**Claim (verbatim).** "A 2–3-layer hBN barrier is used to realize a superconducting transmon qubit with a frequency in the few-gigahertz range." (p. 3)

**Internal evidence.** p. 3 and p. 13 say 2–3 layers; p. 5 says "A three-layer hBN flake". No method of layer counting is given in the main text.

**Literature.** None needed.

**Alternatives.** Layer number could differ between devices (A-08), but the main text refers to one device.

**Standard practice.** Tunnel current depends exponentially on thickness, so the value and how it was obtained should be stated (P-7).

**Strongest reading.** A thin, few-layer hBN barrier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, p. 5, p. 13
- **Would settle it:** One stated thickness for the measured device and how it was determined.
- **Summary:** The barrier is called 2–3 layers in two places and three layers in another, with no thickness measurement shown.

### A-04: fabrication by dry transfer in argon

**Check.** The steps are described on p. 5 and drawn in Fig. 1B; the references are technique sources.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 1
- **Summary:** The procedure is described with temperatures, stamps and atmosphere.

### A-05: extracted EJ and EC

**Claim (verbatim).** "Fitting the measured transition frequencies yields a Josephson energy 𝐸 J /ℎ = 4.29 GHz and a charging energy 𝐸 C /ℎ = 0.13 GHz" (p. 7, Table 1)

**Internal evidence.** I diagonalized Eq. (1) in the charge basis. With EJ/h = 4.29 and EC/h = 0.130 GHz: f01 = 1.973, f02/2 = 1.894, f12 = 1.815, f03(ng=0) = 5.437 GHz, against 2.00, 1.92, 1.84 and 5.515 in the paper. With EC/h = 0.134 and EJ/h = 4.30 GHz: f01 = 2.000 and f03 = 5.515 GHz. EJ/EC is then 32, not 33.

**Literature.** The model is the standard one [C-006, C-007].

**Alternatives.** A rounding of 0.134 to 0.13 explains the difference.

**Standard practice.** Three significant figures and fit uncertainties are needed (P-2, P-8).

**Strongest reading.** EJ/h ≈ 4.3 GHz, EC/h ≈ 0.134 GHz, EJ/EC ≈ 32.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 2A; reviewer diagonalization of Eq. (1)
- **Would settle it:** Fit values to three figures with uncertainties (Sec. 6 may hold them).
- **Summary:** The printed pair gives f01 = 1.97 GHz, not 2.00; EC ≈ 0.134 GHz reproduces the data, so the printed value is over-rounded and has no uncertainty.

### A-06: transitions identified

**Check.** Lines are visible at the arrow positions (f12 is faint), and a single (EJ, EC) pair reproduces all three to about 2 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2A
- **Summary:** The three lines appear at the arrows and agree with one Cooper-pair-box parameter set.

### A-07: 01 charge dispersion

**Check.** My diagonalization gives 156 kHz (EJ 4.295, EC 0.134) and 167 kHz (4.29, 0.135). The printed EC = 0.130 would give 125 kHz (see A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1); reviewer calculation
- **Summary:** Recomputed: 156–167 kHz for EC/h = 0.134–0.135 GHz.

### A-08: tunable SQUID device

**Claim (verbatim).** "We also fabricated a frequency-tunable device using a SQUID configuration, shown in Supplementary Figs. S2 and S3" (p. 5)

**Internal evidence.** No main-text figure shows the device.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Parameters of all measured devices would show how typical the reported one is (P-9).

**Strongest reading.** Nothing can be established.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** The supplementary figures and Table S2.
- **Summary:** The only evidence is in supplementary material that is not available.

### A-09: main-text data are from the pictured device

**Claim (verbatim).** "All measurements reported in the main text were performed on this device." (p. 5)

**Internal evidence.** Fig. 1D marks the device at top right. The printed label above its resonator reads 4.4580 GHz; a label reading 6.268 GHz sits above the Al transmon's resonator. Table 1 gives fres = 6.27 GHz.

**Literature.** None.

**Alternatives.** The labels may be design or legacy text, the micrograph may show a different chip of the same layout, or the label may belong to another resonator. Nothing in the text says which.

**Standard practice.** One stated correspondence between chip, resonator and data (P-7).

**Strongest reading.** The statement may well be right; the figure and table cannot be matched from what is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 1D, Table 1
- **Would settle it:** The measured resonator frequencies of all four circuits and which one is the device in Fig. 1C.
- **Summary:** The chip label beside the highlighted qubit's resonator reads 4.4580 GHz while the measured resonator is at 6.27 GHz.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-05
- Registry changes made in this phase: none
