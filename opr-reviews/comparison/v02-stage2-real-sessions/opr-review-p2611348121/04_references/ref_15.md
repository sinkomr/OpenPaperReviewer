# Reference [15]: Ye, Ellaboudy, Albrecht, Vudatha, Jacobson, Nichol, PRB 110, 235305 (2024)

**Why it is on the reading list.** High priority in Phase 1. It is the sole source of every experimental input of the paper under review (the gate-referred shift, the five detuning lever arms, the device and its tuning), and claims D-01 to D-03 and D-07 rest on those inputs.

## 1. Record

Record check: matches. Crossref (doi:10.1103/physrevb.110.235305) gives the title "Characterization of individual charge fluctuators in Si/SiGe quantum dots", the six authors as cited, Physical Review B, vol. 110, issue 23, article number 235305, issued 2024-12-11. The arXiv record (arXiv:2401.14541, v1 25 Jan 2024, v2 12 Dec 2024) carries journal reference "Phys. Rev. B 110, 235305 (2024)". The paper under review prints no DOI; the Phase 1 record check already matched it.
Notices on the source: none found. The Crossref record has no `update-to` or `updated-by` entry, and a Crossref title search returned no erratum or correction. The publisher's own page was not opened.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/2401.14541v2 (arXiv v2, 41 pages: main text pp. 1 to 12, references to p. 13, Supplemental Material pp. 14 to 41). The page images of main-text p. 2 and p. 8 and of Supplement p. 15 (Fig. S1) were also viewed. The published journal version was not opened, so any difference between arXiv v2 and the printed version is unchecked. Page numbers below are PDF pages of arXiv v2. The Zenodo data record cited by [15] (doi:10.5281/zenodo.10568688) was not opened.

## 3. What the source reports

- **System, material or population:** One primary TLF ("the TLF on the first transport peak") in "Device 1", a quadruple-dot overlapping-gate Si/SiGe device with two rf charge sensors. The TLF is measured through the right sensor dot. Stack: undoped Si/SiGe, 8 nm natural Si well "approximately 50 nm beneath the surface", 2 nm Si cap (Device 1; 4 nm for Device 2), 15 nm ALD Al2O3 (p. 1, Suppl. p. 15). The main dots are tuned so that "dots 1 and 2 ... accumulation, and dots 3 and 4 ... (0, 1) charge configuration, with 0 (1) electron in dot 3 (4)" (p. 2). Other TLFs in Devices 1 and 2 are shown only qualitatively (Suppl. Figs. S2 to S6).
- **Method:**
  - The sensor is sat on the flank of a Coulomb-blockade peak and read by rf reflectometry at 60 Hz.
  - Time traces of 34 min are analysed with the Allan variance and a factorial hidden Markov model (FHMM). Forward and reverse rates Γ01, Γ10 come with 30 repeats per setting.
  - The conversion of signal to electrochemical potential is δε = α δS/(dS/dVP) (p. 2). α is found by heating to 500 mK and fitting the peak to a thermally broadened Coulomb-blockade line shape "assuming Te = TMC = 500 mK" (Suppl. p. 15, Eq. S1). No numerical value of α, and no uncertainty on it, is printed in the main text or the Supplement (searched in the text layer; Fig. S1 shows only Te versus TMC).
  - The TLF is a two-level system with H = (ε σz + tc σx)/2. The bias is ε = λ·(V − V0), with λ a lever-arm vector over the five sensor-side gates (VP, VS, VSS, VT1, VT2) (p. 10, Eq. 3).
  - Detailed balance ln(Γ10/Γ01) = −ΔE10/kB T, with ΔE = sqrt(ε² + tc²) (the eigenstate splitting), is fitted to all ratio data jointly (Suppl. pp. 36 to 37).
  - T is not measured. It is a model temperature, TTLF = (TMC^(1+β) + κ VDAQ)^(1/(1+β)), with β = 3 fixed, "not tightly constrained", and a free heating lever arm κ per dataset (p. 10, Eq. 6; Suppl. Eq. S14).
- **Conditions or regime:**
  - Mixing chamber 10 mK for the base datasets (Fig. 3 and the others), 10 to 570 mK in the temperature sweep (Fig. 4), and 200 mK for the five-gate sweeps (Fig. 6, caption).
  - The Fig. 5a dataset "was taken several months after" the others, and a bias offset is fitted for "few to tens of mV differences in device tuning voltages" (Suppl. p. 36).
  - Sensor current heats the TLF: the effective temperature ratio is 1.61 ± 0.09 top versus bottom of the peak and 2.76 ± 0.20 between high and low rf power (p. 7). The origin of the heating "is not clear".
- **Main results:**
  - Switching times depend strongly on gate voltage, by "several orders of magnitude" for a few mV (p. 4), and decrease with temperature and with sensor current.
  - The amplitude is "a few to about 10 µeV" (p. 2). The effective P gate-referred voltage dipole is "approximately 200 µV" (Suppl. p. 33).
  - The ratio fit (167 data points, 12 parameters, cost 153) gives Table I (Suppl. p. 37). The five lever arms are λP = −5.6 [−6.0, −5.0], λS = −0.03 [−0.46, 0.72], λSS = 0.005 [−0.047, 0.053], λT1 = 0.24 [−0.36, 1.09], λT2 = 1.33 [1.15, 1.60] µeV/mV, and tc = 1.30 [0.00, 2.90] µeV, all "best-fit values and 95% confidence intervals".
  - Intervals are obtained by "numerically estimating the change in each parameter required to raise χ²(df = 12) to the value corresponding to the 95% point" (Suppl. p. 36). The threshold applied is not spelled out. It reads as a threshold taken from the 12-parameter distribution, which would give wider intervals than a one-parameter 95% interval.
  - The main-text rate fit uses lever arms "fixed ... to be (λP, λS, λSS, λT1, λT2) = (−5.4, 1.2, 0, −0.8, 1.5) µeV/mV and tc = 2 µeV", said to be "consistent with the results of separate detailed balance fits"; the full-rate fit has χ² = 3349 for 334 points, "poor" (Suppl. p. 37). The text quotes only λP = −5.6 (+0.6/−0.4), λT2 = 1.3 (+0.3/−0.1) and tc = 1.3 (+1.6/−1.3) µeV (p. 10).
- **Limitations its authors state:**
  - The TLF temperature is hard to measure and the heating "origin ... is not clear".
  - The model fit to rates is poor, and "unmodeled parameter variation" or a better model may be needed (p. 11).
  - The κ values vary by a large factor between datasets, which may reflect tuning-dependent changes (Suppl. p. 36).
  - The local heating complicates measuring gate-voltage sensitivities. The five-gate sweeps were not made at fixed sensor chemical potential, "the TLF switching time is affected by both the gate voltage-controlled energy splitting and the local heating effect" (p. 7).
  - Their modelling "provides plausible evidence that the TLF may be a bistable charge dipole in close proximity to the P gate electrode" (p. 11). The microscopic nature and location are left open.

Supporting quotation: "The asymmetric confidence intervals represent the 95% bounds of the χ2" (p. 10, Sec. VIII.B). Table I (Suppl. p. 37) lists "Voltage lever arm, λP -5.6 [-6.0, -5.0] µeV/mV".

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "We simulated the exact device used in recent experimental characterization of a single TLF [15]"; stack 8/50/2/15 nm; "1 electron under P3, 0 electrons under P4 and 18 electrons under the charge sensing dot" (p. 2) | The device, its stack and its tuning | A-01 |
| "These six datasets were reported in prior work [15]"; "five most strongly coupled gates" (pp. 2 to 3) | Six measured numbers on one TLF; the five gates are the most strongly coupled of the device | A-03, C-02, D-01 |
| "The plunger-gate lever arm, αp was experimentally determined to be 0.053 eV/V" (p. 3); ΔVg,eq = Δµ/(e αP) | A calibrated sensor lever arm and the conversion of the reflectometry signal to a gate-referred shift | A-02 |
| "The detuning lever arms for P, T2, T1, S and SS2 are measured to be ... (95% confidence interval bounds)[15]" (p. 3) | Five lever arms with 95 % bounds | A-03, B-01, B-02 |
| Detailed balance with Teff, ΔE = sqrt(t² + ε²) "for small values of detuning"; "ε was inferred at each applied gate voltage, and a linear fit of ε versus gate voltage offset provided the detuning lever arm" (p. 3) | The extraction method | A-04 |
| "independent constraints on the TLF response, enabling spatial triangulation" (Intro, p. 2) | The five lever arms as independent constraints | C-02 |
| "gate-referred voltage shift ... 200 µV[15]" versus "at least 2.4 mV" for traps (App. A, p. 7) | The measured shift that the trap model is compared with | D-07 (and D-06) |
| "using measurements readily accessible in existing architectures" (Conclusion, pp. 4 to 5) | The six measurements are routine | F-02 |
| The claims that rest on the numbers: localization region, bulk-oxide host, vertical orientation with 3 to 4 eÅ (Results, p. 4) | Inputs to the search | D-01, D-02, D-03 |

## 5. Alignment

Findings are numbered as in the task.

1. **The five lever arms: values, units, level.**
   - They are the same numbers as in [15]. Converting Table I bounds to offsets from the best fit reproduces every printed interval: P −5.6 (+0.6/−0.4), T2 1.33 (+0.27/−0.18), T1 0.24 (+0.85/−0.60), S −0.03 (+0.75/−0.43), SS 0.005 (+0.048/−0.052). Units are µeV/mV. The level is 95 %.
   - Differences: [15] gives the gate as "SS" (Fig. 1a, Table I), the paper under review as "SS2". [15] says what its 95 % means only as a threshold on χ² with df = 12 (Suppl. p. 36, see Section 3), conditional on the model; the paper under review says "95% confidence interval bounds" without that context.
   - [15]'s own main-text fit uses fixed lever arms S = 1.2 and T1 = −0.8, which lie outside the Table I intervals for S ([−0.46, 0.72]) and for T1 ([−0.36, 1.09]); T1 also changes sign. The main text of [15] calls them "consistent with the results of separate detailed balance fits"; that holds for P and T2 but not by interval for S and T1.
   - Within [15], the T2 lower bound is printed as −0.1 in the main text (p. 10) and −0.18 in Table I.
2. **Gate-referred shift, α, conversion.**
   - [15] gives "approximately 200 µV" for the P gate-referred voltage dipole, with no uncertainty (Suppl. p. 33). It was obtained by using the proportionality of the FHMM dipole (in "arb V") to the slope of the sensor peak (Fig. S16). The inferring step is stated in one sentence only.
   - The value α = 0.053 eV/V is not printed anywhere in [15] as read. [15] describes only the method of calibration (500 mK, Te = TMC assumed; Fig. S1 shows Te above TMC at low TMC, "likely to be significant overestimates"). The number 0.053 may be in the Zenodo data, which was not opened.
   - The conversion in [15] is δε = α δS/(dS/dVP) (p. 2) with no factor e. The paper under review writes ΔVg,eq = Δµ/(e αP) with α in eV/V (compare Q-15). The shift in [15] is "a few to about 10 µeV" (p. 2), which agrees with 200 µV × 0.053 eV/V = 10.6 µeV, assuming that α.
   - The shift is already a gate-referred voltage in [15]; α is needed only to turn it into a chemical-potential shift for the simulation matching. The lever arms λ come from rate ratios and do not use α.
3. **Lever-arm extraction.**
   - [15]: ΔE = sqrt(ε² + tc²), the splitting of a quantum two-level Hamiltonian. The same expression is used in the high-temperature classical case (p. 4: "ΔE is the difference in energy, or asymmetry, between the two potential-energy minima"; at low T "the detuning between the quantum states"). The qualifier "for small values of detuning" in the paper under review is not in [15]. tc = 1.30 [0.00, 2.90] µeV, so a classical limit tc = 0 is not excluded.
   - Teff is not measured. It is TTLF from the model above, with κ fitted per dataset (0.0041, 0.011, 0.08 K⁴/V, with 95 % intervals spanning a factor of about 11 to 14), β = 3 fixed, and all heating ascribed to the sensor current. tc and κ are free parameters in the same fit, so their uncertainty is in the Table I intervals through the fit. β, the heating-law form and the 60 Hz aliasing choices are not varied.
   - Sign convention: ε = λ·(V − V0) with states 0 and 1 defined by the sensor signal (0 = lower signal). The text does not map those labels to a physical site, and Eq. 2 (N0/N1 = exp(−ΔE/kB T)) and the ground/excited wording of Sec. V do not obviously agree. The relative signs of the five λ are fixed by the data; the overall sign relative to an electrostatic two-site picture is not defined in [15] (inference from the text, not a statement of [15]).
4. **Gates, tuning, stack.**
   - Only five gates, all on the sensor side, were varied and fitted: P, S, SS, T1, T2 (Eq. 3; Fig. 6). No lever arm is reported for any other gate (P1 to P4, accumulation gates). The paper's "five most strongly coupled gates" is not what [15] says: it is the set of gates measured. [15] says the TLF is "only weakly coupled to the other gates" meaning S, SS, T1.
   - The six numbers are for the same TLF, but not from one sitting or one tuning: the ratio fit pools Figs. 3, 4, 5a and 6(a to e), with Fig. 5a taken months later with offsets fitted (Suppl. p. 36); Fig. 6 is at 200 mK. The 200 µV comes from the Fig. 6 type of data and Figs. S14 to S16.
   - Occupancy: [15] says "0 (1) electron in dot 3 (4)"; the paper under review says "1 electron under P3, 0 electrons under P4". These are mirrored, if dot n is the dot under Pn. The 18-electron sensor occupancy is not in [15], and the paper under review calls it an estimate.
   - Stack: 8 nm well, 2 nm cap, 15 nm ALD Al2O3 agree. The 50 nm SiGe spacer is not stated in [15], which says the well is "approximately 50 nm beneath the surface". With cap 2 nm plus spacer 50 nm the well top is 52 nm below the semiconductor surface, consistent with that wording. The Ge fraction is not given.
   - Geometry: Fig. 1a of [15] is an SEM of a device "nominally identical to the one used here", so "the exact device" in the paper under review rests on the geometry of a nominally identical device.
5. **Location, noise, rates.**
   - [15] gives no depth, no host material, no dipole size and no orientation measurement. It lists possible locations: disordered dielectric near the surface, SiGe buffer, buffer/well interface, buried quantum well (p. 7). Its model is "a vertically oriented double-well potential defect"; it adds that "a horizontally oriented TLF near the edge of the plunger gate might also respond in a similar way", and that the large amplitude and local heating are consistent with a defect "near the dot under the plunger gate" (p. 8).
   - No gate-referred noise floor in µV is given. The only noise statements are the FHMM white-noise component, 60 Hz sampling, and 0.42 µeV²/Hz at 1 Hz for another device (Device 2, from Ref. [13]). The 20 µV "noise threshold" of Fig. 4 of the paper under review does not come from [15].
   - Timescales: Allan-variance peaks at about 0.1 to 10 s (Fig. 3, as read from the axes), switching times change by orders of magnitude over a few mV, and rates above 40 Hz are excluded as aliased (Suppl. p. 37).
6. **Where [15] disagrees with, or does not support, the paper's description:** the P3/P4 occupancy, the "five most strongly coupled" wording, the "exact device" geometry, the absence of α_P and of any uncertainty on the 200 µV, and the "for small values of detuning" qualifier. None changes the five printed lever-arm values.

Short answers:
- Same system, material or population? Yes for the TLF and device, with the occupancy and geometry differences above.
- Same regime? Yes in device and tuning, with datasets from different sessions and temperatures pooled.
- Same quantity? Yes for the lever arms. The effective temperature is a model parameter.
- Experiment or theory, and does the paper treat it as the right one? Experiment with a fitted phenomenological model; the paper treats the numbers as direct measurements.
- Does the source report the opposite, or a null result? No. It does report that three of the five lever arms are consistent with zero and that the fit to rates is poor.

## 6. Citation verdict

Supports in part. [15] reports the five lever arms with the same values, units and 95 % level, and a gate-referred shift of about 200 µV, but it prints no α_P and no uncertainty on the 200 µV, its tuning has the P3/P4 occupancy opposite to the paper's, and it does not describe the five gates as "the most strongly coupled" of a larger set.

## 7. Consequence

None of the claim verdicts is changed in the Phase 3 files by this file (Phase 3 files were not edited, by instruction). What the verdicts should take from this reading:

- **A-01:** [15] supports the stack (8, 2, 15 nm) and the main-dot tuning only in mirrored form (0 under dot 3, 1 under dot 4). The 50 nm spacer is not stated, the sensor occupancy of 18 is not in [15], and the geometry comes from a nominally identical device. The simulation's occupancy mirror was not checked against the result; it bears on D-01 to D-03.
- **A-02:** [15] gives the calibration method but no value and no uncertainty for α. The value 0.053 eV/V is unsourced in what was read. The e in ΔVg,eq = Δµ/(e αP) does not appear in [15].
- **A-03:** the numbers and the 95 % level are as in [15] (Table I). The label "SS2" differs from [15]'s "SS". The intervals are model-conditional (fixed β, fitted κ), and three of the five (S, T1, SS) include zero.
- **A-04:** the description matches [15] in outline. Teff is a fitted model temperature and tc is 1.30 [0.00, 2.90] µeV; [15] gives no sign mapping, and the paper under review states none. The main-text fit of [15] uses S = 1.2 and T1 = −0.8, outside its own Table I intervals. Relevant to Q-4, Q-6 and to the sign question in Phase 0.
- **C-02 and D-01 to D-03:** the five lever arms come from one joint 12-parameter fit (correlated estimates, pooled sessions), not five independent measurements. Only P and T2 are tightly determined (|λ|/interval of order 10 and 5). T1, S and SS add constraints only through their intervals around zero. [15] gives no independent evidence of orientation or depth. The vertical model is a "plausible" proposal there, with a horizontal alternative named. The 200 µV has no stated uncertainty, which bears on Q-1.
- **D-07 (and D-06):** the 200 µV is "approximately" and unquantified in [15], but the comparison is against a factor of 12 (2.4 mV versus 0.2 mV), so a modest uncertainty would not alter its direction. The trap comparison takes its shift from the Fig. 6 type of sensor data.
- **F-02:** [15] needed 34-min traces at many voltages for each of five gates, data from several months, a heating correction and a fitted model, with a poor goodness of fit for the full rates. [15] itself says that local heating "complicates this procedure". This bears on "readily accessible".
- **Q-18 (open question):** answered by [15]: only five sensor-side gates were measured; no other gate's lever arm exists. Q-20: the 20 µV threshold is not from [15].

Citation id in the citations table: C-001

## Citation table entry

| id | Source | Access | URL | Supporting quotation |
|---|---|---|---|---|
| C-001 | Ye et al., PRB 110, 235305 (2024); arXiv:2401.14541v2 | full text (arXiv v2); metadata (Crossref) | https://arxiv.org/pdf/2401.14541v2 ; https://api.crossref.org/works/10.1103/physrevb.110.235305 | "we infer an effective P gate-referred voltage dipole for the TLF of approximately 200 µV." (Suppl. p. 33) |
