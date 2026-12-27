# Scrutiny, group C: Experimental validation (UPS, XPS, STS)

### C-01: eWF measured by photoemission on the same stacks

**Claim (verbatim).** "we prepared electron beam deposited metals on TMD/sapphire. These samples were then transferred from the sapphire to a Si substrate using Ag glue." (Experimental validation, p. 8; Methods)

**Internal evidence.** The stack TMD/metal(30 nm)/Ag/Si is described. The text then says 'The eWFs were measured using an X-ray source (XPS). Defects and bonding characteristics were studied using a UV source (UPS)', the reverse of the Methods, Table 3 and the Fig. 4 caption, where UPS gives work functions and XPS gives core levels. How the clean-metal WF column of Table 3 was measured is not stated, and no UPS spectra are shown. The WF of the same metal differs between the two sample sets (Au 5.46 vs 5.20 eV).

**Literature.** Not applicable.

**Alternatives.** Air exposure, residues and the delamination step can change both eWF and WF.

**Standard practice.** Secondary-cutoff spectra, sample history and number of spots are normally given (P-4). Items: P-4, P-6.

**Strongest reading.** Stacks of this kind were made; the measurement of eWF and WF cannot be reconstructed in full.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; paper: Methods
- **Would settle it:** Show UPS cutoff spectra, say how bare-metal WF was measured, fix the XPS/UPS sentence.
- **Summary:** Preparation is described, but sources are swapped in one sentence and the WF measurement is not described.

### C-02: Experimental pinning factors for MoS2

**Claim (verbatim).** "For MoS2, the SBH has a pinning factor of S = 1.12 against the eWF, and S = 0.54 against the WF." (Experimental validation, p. 9; Fig. 4b, Table 3)

**Internal evidence.** Least squares on Table 3 gives 1.19 ± 0.32 (standard error; the paper prints 1.12) against eWF and 0.53 ± 0.15 against WF. Both rest on the Bi point: without Bi the eWF slope is 0.51 and the WF slope is -0.68. Dropping any other single metal leaves the eWF slope at 1.25-1.29. Fig. 4b plots Au's WF at about 5.30 eV (± 0.01) where Table 3 says 5.46. The Bi barrier is given as 0.006 eV, about a quarter of kT at the 300 K measurement temperature, with no uncertainty.

**Literature.** Much smaller S values against metal WF have been reported for monolayer MoS2 devices (0.11 [C-006]), a different measurement.

**Alternatives.** A Bi contact differs from Au, Pd and Pt in bonding as well as work function, so a single lever-arm point can carry any metal-specific effect.

**Standard practice.** No uncertainties, number of spectra or number of samples (P-1, P-3). Items: P-1, P-2, P-3.

**Strongest reading.** A fit of four points gives a slope near 1 against eWF with a standard error of 0.3, set by the Bi point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 3; paper: Fig. 4b
- **Would settle it:** Barriers for several metals with intermediate and low work functions, with uncertainties.
- **Summary:** Slope is about 1.2 ± 0.3 and depends entirely on one of four metals (Bi).

### C-03: Experimental pinning factors for WSe2

**Claim (verbatim).** "For WSe2, S = 1.22 against the eWF, and S = 0.8 against the WF." (Experimental validation, p. 9; Fig. 4b, Table 3)

**Internal evidence.** Table 3 gives 1.22 ± 0.98 against eWF and 0.84 ± 0.11 against WF (standard errors). The eWF slope is compatible with anything from about 0 to 2; without Bi it is -0.54.

**Literature.** Sotthewes et al. report S = 0.28 for pristine WSe2 by conducting AFM [C-010].

**Alternatives.** Scatter in the eWF plot may make the slope meaningless.

**Standard practice.** No uncertainties (P-1). Items: P-1, P-2.

**Strongest reading.** Against eWF the data do not determine a slope.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 3
- **Would settle it:** More metals and repeated measurements.
- **Summary:** Numbers roughly reproduce, but the eWF slope is 1.2 ± 1.0 and carries no information.

### C-04: eWF describes the measured barriers better than WF

**Claim (verbatim).** "Based on four studied contact metals (Bi, Au, Pd, Pt), the eWF provides a better description of interface properties by accounting for the dipole-induced potential shift." (Experimental validation, p. 9)

**Internal evidence.** The answer depends on the test. With slope fixed at 1 and the paper's affinities (p. 6, ΦSBH + χ = eWF), rms misses are 0.13 (eWF) and 0.41 eV (clean WF) for MoS2, and 0.31 and 0.52 eV for WSe2, so eWF lies closer. With slope 1 and a free offset (the paper says barriers are accurate only up to a constant), they are 0.11 and 0.27 eV (MoS2) but 0.31 and 0.10 eV (WSe2). With fitted lines, WSe2 favours WF: r^2 is 0.44 against eWF (quoted by the paper) and 0.97 against WF (not quoted); rms residuals are 0.30 and 0.07 eV. For MoS2 the two are indistinguishable (r^2 0.88 against eWF, 0.86 against WF; rms 0.11 eV both). The fitted WSe2 slope against WF (0.84) is also as near 1 as that against eWF (1.22).

**Literature.** Not needed: the tests use the paper's own tables and values.

**Alternatives.** Slope near 1 can arise from a compressed eWF range dominated by one point.

**Standard practice.** A comparison of two descriptors needs residuals or an information criterion with uncertainties (P-2). Items: P-1, P-2, P-3.

**Strongest reading.** eWF lies nearer the Schottky-Mott line than clean WF, clearly for MoS2; it does not follow the metal-to-metal variation of the WSe2 barriers better.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 3; paper: Fig. 4b
- **Would settle it:** Repeat with more metals and replicates, and compare residuals of both descriptors.
- **Summary:** eWF is nearer the unit-slope Schottky-Mott line, but for WSe2 fitted WF tracks the barriers far better (r^2 0.97 against 0.44).

### C-05: Measurements affirm Schottky-Mott for MoS2 and WSe2

**Claim (verbatim).** "for monolayer MoS2 and WSe2 contact structures, these measurements largely affirm the predictions of the Schottky-Mott relation." (Introduction, p. 4)

**Internal evidence.** Schottky-Mott predicts eWF - SBH = chi for each material. Table 3 gives 4.41, 4.09, 4.24, 4.26 eV (MoS2) and 3.88, 3.19, 3.20, 3.71 eV (WSe2) for Bi, Au, Pd, Pt: a spread of 0.3 eV and 0.7 eV. The XPS core levels in Fig. S4 (read ± 0.1 eV) relative to Bi move 0.62 and 0.67 eV for Pd and Pt on MoS2, against barrier differences of 0.76 and 0.69 eV, but only 0.22 against 0.57 eV for Au. For WSe2 the mismatch is larger: W 4f7/2 is at 32.86 (Au) and 32.88 eV (Bi), implying nearly equal Fermi-level positions, while the STS barriers differ by 0.94 eV (derivation, assuming equal screening and chemical shifts).

**Literature.** Transferred (van der Waals) metals approach the Schottky-Mott limit on MoS2 [C-008]; the deposited contacts here are not of that kind.

**Alternatives.** Tip-induced band bending, edge determination at 300 K, contamination and transfer damage could each shift individual barriers by a few tenths of an eV.

**Standard practice.** STS band edges need stated setpoint, edge criterion, statistics and uncertainty (P-4). Items: P-1, P-4, P-5.

**Strongest reading.** The MoS2 barriers agree with eWF - 4.2 eV to within about 0.2 eV; WSe2 does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 3; paper: Fig. S4
- **Would settle it:** STS with uncertainties at low temperature, cross-checked against core-level shifts for every metal.
- **Summary:** Roughly holds for MoS2 within 0.2 eV; WSe2 departs by up to 0.38 eV.

### C-06: Abstract: eWF rigorously established as the figure of merit

**Claim (verbatim).** "Through the synergistic application of first-principles calculations and experimental validation via ultraviolet photoelectron spectroscopy (UPS) and scanning tunneling spectroscopy (STS), we rigorously establish the metal effective work function (eWF) as the definitive figure of merit" (Abstract)

**Internal evidence.** The calculated part holds as an alignment relation (A-01). The experimental part favours eWF only in part: at unit slope, not in the WSe2 trend (C-04). The eWF is a property of the particular metal/TMD interface, so it is not a metal parameter known before the interface is computed or made.

**Literature.** The same quantity and relation are in [C-001].

**Alternatives.** As for C-04 and A-01.

**Standard practice.** 'Rigorously' and 'definitive' need an experiment that can fail between descriptors. Items: P-1, P-9.

**Strongest reading.** In DFT for pristine monolayers, the barrier is the TMD-side work function minus the affinity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Table 3; paper: Table 1; C-001
- **Would settle it:** An experiment where eWF and WF predict clearly different barriers, with uncertainties.
- **Summary:** Stands as a DFT bookkeeping relation; the experiments do not establish it.

### C-07: Findings validate Schottky-Mott for CVD monolayer MoS2

**Claim (verbatim).** "Our findings validate the Schottky-Mott relation for CVD-grown monolayer MoS₂ samples." (Conclusion)

**Internal evidence.** See C-02 and C-05: four barriers, each within 0.21 eV of eWF - 4.2 eV; the slope of 1 depends on the Bi point; no replicate statistics. Fig. 4d's MoS2 points agree with DFT to 0.11 eV.

**Literature.** Deposited metals on monolayer MoS2 have given strong pinning in device measurements [C-006].

**Alternatives.** Agreement of four points within 0.2 eV could accompany slopes well below 1 against eWF.

**Standard practice.** Uncertainties and more metals are needed. Items: P-1, P-3.

**Strongest reading.** The four MoS2 barriers are consistent with Schottky-Mott using eWF, to about 0.2 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 3; paper: Fig. 4d
- **Would settle it:** Replicated barriers for more metals.
- **Summary:** Consistent within 0.2 eV, but a unit slope rests on one of four points.

### C-08: STS agrees with DFT for MoS2, deviates for WSe2

**Claim (verbatim).** "good agreement is observed for MoS2 systems (except Bi), deviations are evident for WSe2 systems, particularly with Au, Pd, and Pt contacts." (Experimental validation, p. 9; Fig. 4d)

**Internal evidence.** The WSe2 x-values plotted in Fig. 4d are 0.29, 0.73, 0.83, 0.91 eV: these are the WS2 column of Table 1 for Bi, Au, Pt, Pd. The WSe2 values are 0.38, 0.83, 0.88, 0.98 eV. Correct differences STS - DFT: -0.13, +0.36, +0.15, +0.28 eV (Bi, Au, Pt, Pd), against -0.11, +0.06, +0.01, -0.03 eV for MoS2. The qualitative statement survives; the plotted WSe2 deviations are too large by 0.05-0.10 eV.

**Literature.** Not needed.

**Alternatives.** None for the mislabelled values; the match to the WS2 column is exact for all four.

**Standard practice.** Not applicable. Items: P-10, P-11.

**Strongest reading.** WSe2 deviates from DFT for Au, Pd and, less, Pt; Bi deviates as much as for MoS2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d; paper: Table 1
- **Would settle it:** Replot Fig. 4d with the WSe2 column.
- **Summary:** Trend holds, but Fig. 4d plots WS2 calculated barriers as WSe2.

### C-09: Pinning seen for high-WF metals on WSe2

**Claim (verbatim).** "FLP is observed for high work function contact metals on WSe2 samples, a phenomenon not evident in MoS2 samples (refer to Figure S4)." (Experimental validation, p. 9)

**Internal evidence.** Fig. S4 shows XPS core levels and no pinning analysis. In Table 3 the three high-WF metals have WF 5.20, 5.24 and 5.20 eV on WSe2, so no slope can be drawn among them; their barriers spread by 0.23 eV. Over all four metals the slope against WF is 0.84.

**Literature.** Pinning on WSe2 is reported by others [C-010].

**Alternatives.** Scatter among barriers at equal WF is as consistent with measurement noise as with pinning.

**Standard practice.** Pinning is a slope and needs metals spanning a WF range. Items: P-2.

**Strongest reading.** The data do not test pinning among high-WF metals.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 3; paper: Fig. S4
- **Would settle it:** High-WF metals spanning at least 0.5 eV.
- **Summary:** The three high-WF metals have equal work functions, so no pinning can be inferred among them.

## Group C summary

- Verdicts: 0 Supported, 8 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
