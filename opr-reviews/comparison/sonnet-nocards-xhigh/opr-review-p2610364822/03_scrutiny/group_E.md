# Group E: Critical-current oscillations and the Josephson-array model

### E-01: Ic(H,T) has a central maximum at low field followed by a long tail

**Claim (verbatim).** "The critical current I c(H,T) shows a central maximum at low fields, followed by a long tail" (Abstract (p. 1); Conclusion (pp. 33-34); Sec. V (p. 34); Figs. 16-18 (pp. 23-24))

**Internal evidence.** The Ic(H) plot itself is one of the figures cited as 'Ref. [XX]' ('figure 26', p. 32) and is not in the PDF. What the PDF has are the I-V curves it would be built from. Fig. 16 (2 K, Cu20wt%Nb, 5 Oe steps to 200 Oe) shows Ic at the 1e-7 V criterion of about 0.17 A at 0 Oe, 0.16 A at 5 Oe, 0.135 A at 10 Oe, ordered in field, and a bundle of curves at a few hundredths of an ampere above about 50-60 Oe, in the noisy part of the plot. Fig. 18 (4 K) gives about 0.16 A at 0 Oe falling to about 0.09 A at 16 Oe. So a maximum at the lowest field and a fall exist in the I-V data. A 'central' maximum would need negative fields; only positive fields are shown. The long tail cannot be read from curves that bunch at low current, with baseline offsets of 0.02-0.03 µV against a 0.1 µV criterion. Fig. 17 (same sample and temperature) gives overlapping curves with onset near 35 mA, which conflicts with Fig. 18 (D-07).

**Literature.** No outside source is needed for the reading of the I-V curves. The model of [23] is the paper's explanation; it was reached only as a record [C-014].

**Alternatives.** A monotonic decay of Ic with field of the kind seen in any weak-link or pinned superconductor; the paper does not claim more in this claim. A tail also arises from the voltage criterion approaching the noise floor.

**Standard practice.** The claim needs Ic(H) as data points with criterion, baseline handling, error bars and field steps (P-26, P-9), and one consistent set of I-V data (P-18).

**Strongest reading.** At 2 K and 4 K, Cu20wt%Nb has its largest Ic at the lowest positive fields, and Ic falls with field to a low residual value by 50-60 Oe. The tail and the symmetry about zero are not shown, and Fig. 17 disagrees with Fig. 18.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Figs. 16-18 (pp. 23-24); 'Ref. [XX]' figure absent (p. 32)
- **Would settle it:** The Ic(H) figure with data points, for both polarities, at two temperatures, from one stated data set.

### E-02: Small Ic oscillations of period about 24 Oe

**Claim (verbatim).** "small oscillations of period ΔH≈24 Oe" (Abstract (p. 1); Sec. III (pp. 30-32); Conclusion (p. 33); Ic(H) figure cited as "Ref. [XX]" and "figure 26")

**Internal evidence.** The only evidence is the Ic(H) figure cited as 'Ref. [XX]' or 'figure 26' (caption, p. 32), which is not in the PDF, so the oscillations cannot be seen. What can be seen does not show them: the 2 K curves of Fig. 16, taken at 5 Oe steps, are ordered monotonically in field in the inset, so any oscillation lies within the 5 Oe spacing of that plot; the 1e-7 V criterion is within a factor of 3-5 of the baseline scatter (Fig. 18). The text also says the 24 Oe is estimated 'from this curve (dashed line for the exponent 2)', that is from a model curve whose exponent was changed to make oscillations larger (Eqs. 55-56, p. 32), not stated as read from data. The amplitude of the 'small' oscillations is not given anywhere.

**Literature.** No outside source bears on the existence of the oscillations in these data.

**Alternatives.** Magnet remanence or field-step artefacts, noise and criterion effects near the baseline, and trapped-flux history could each give structure on a decaying Ic(H); the paper shows no repeat or second sample.

**Standard practice.** A periodic structure on a decaying background is shown with data points, amplitude, error bars, a statement of field history and repeat runs (P-9, P-10, P-20, P-26), and a check of period against temperature and sample (P-6, P-19).

**Strongest reading.** Not assessable. The visible I-V curves show a decay of Ic with field and no sign of structure at the plotted resolution.

- **Verdict:** Cannot Evaluate
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 32 caption and Eqs. 55-56; Figs. 16-18; Abstract
- **Would settle it:** The Ic(H) data points at fields in steps of about 2 Oe with error bars and the I-V files they come from, for a second sample and temperature.

### E-03: Oscillations are quantum interference between coupled grains

**Claim (verbatim).** "attributed to quantum interference between coupled grains" (Abstract (p. 1); Sec. III (pp. 31-33); Sec. V (p. 34))

**Internal evidence.** Two arguments are offered: the fit with the model of [23] (Eqs. 45-55, figure missing) and the flux-quantization estimate (Eqs. 57-62), by which one flux quantum through a mean area 8.6e-9 cm² gives 24 Oe. Visible problems: (i) the 24 Oe is read from the model curve (E-02); (ii) the stated ζ = 0.065 per Oe implies a period 2π/ζ of about 97 Oe; 24 Oe needs ζ about 0.26 per Oe, which the stated H1 = 15 Oe and R/λ_c = 1.5 do give (ζ = 0.27, period 23 Oe), but those two numbers are themselves fitted (E-08, E-10); (iii) the model of Eq. 45 is stated for H < H1, with H1 = 15 Oe 'measured' at 4 K in an inset that is not shown, while the oscillations are claimed to reach 199 Oe; (iv) in a random three-dimensional array the loops have a distribution of areas, and one period needs a narrow distribution, which the SEM numbers of A-05 do not show; (v) by Eq. 31 the coupling energy is of the order of k_B T_cJ, only 1.6-1.8 k_B T at 4 K.

**Literature.** Nb-Cu-Nb coupling falls off exponentially over a thermal length of about 0.04-0.3 µm (reviewer estimate, see A-06) [C-002]; the paper does not compare the 1 µm loop dimension with it. The model source [23] was not reached [C-014].

**Alternatives.** Vortex matching with the array of Nb grains gives the same form of period, Φ0 divided by the area per grain: 0.56 µm² (1.785 grain per µm²) gives 37 Oe and 1.44 µm² (1.2 µm spacing) gives 14 Oe; the paper's own period (24 Oe) lies between the two, so a pinning effect cannot be separated from Josephson interference. Also instrumental periodicity (field steps, remanence) and noise.

**Standard practice.** Interference claims normally show the period scaling with temperature and with an independent area, a check on the lineshape beyond the period, and tests of competing mechanisms (P-6, P-7, P-11, P-12).

**Strongest reading.** A single period of about 24 Oe from a model curve corresponds to a loop area of about 0.86 µm², comparable to the area per grain in the SEM statistics. That does not distinguish interference from matching or noise.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Eqs. 45-62 (pp. 29-33); Abstract; C-002
- **Would settle it:** Ic(H) data at several temperatures showing the period independent of temperature, with a second sample of different grain spacing showing a period change in proportion.

### E-04: Oscillations disappear exactly at Hc2J = 199.25 Oe

**Claim (verbatim).** "the value of the fieldwhere the oscillations dampen completely isexactly in H c 2 J ( H c 2 J =199,25 Oe)" (Sec. III, p. 32)

**Internal evidence.** The statement (p. 32) refers to the missing Ic(H) figure. The Ic data of Fig. 16 are taken at 5 Oe steps and could not locate a field to 0.25 Oe. The 199.25 Oe is the 2 K loop feature of Fig. 13, while the Ic data discussed are at 4 K in Fig. 18 and 2 K in Fig. 16. A coincidence of a damping field with a loop feature at one temperature is not shown to hold at the other.

**Literature.** No outside source bears on it.

**Alternatives.** A decay of Ic to the noise floor by about 60 Oe (Fig. 16) would look like oscillations 'disappearing' at any field in the tail.

**Standard practice.** A coincidence claim needs both numbers with uncertainty, at the same temperature (P-3, P-20, P-26).

**Strongest reading.** Not assessable without the figure.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02, C-02
- **Basis:** paper: p. 32; Fig. 13 (p. 17); Fig. 16 (p. 23)
- **Would settle it:** Ic(H) at 2 K with 1-2 Oe steps and error bars, next to the loop feature measured on the same sample at 2 K.

### E-05: Flux gradients destroy phase coherence and randomize the phase

**Claim (verbatim).** "At higher fields, magnetic flux gradients destroy phase coherence and randomize the phase θ of the order parameter ψ = |ψ|eiθ, suppressing the oscillations." (Abstract (p. 1); Conclusion (p. 33))

**Internal evidence.** Stated in the abstract and the Conclusion, with no data on flux gradients or on the phase. The only observation in the PDF is that Ic falls to a low value at fields above about 50-60 Oe (Fig. 16). The text of the Final remarks mentions frustration of the coupling, but the paper offers no measurement of the order-parameter phase and no calculation of a flux gradient in the sample.

**Literature.** The statement is the model's description (the model of [23] is cited), whose text was not reached [C-014]; it cannot be checked here.

**Alternatives.** The simplest reading is that Ic is suppressed by field below the criterion and noise floor, so structure disappears; flux flow, field self-heating and a critical-state profile also reduce structure. The paper does not separate these.

**Standard practice.** A phase-randomization claim needs an independent signature (for example noise, temperature dependence or a second probe) and a stated regime where the model applies (P-7, P-12).

**Strongest reading.** Ic is strongly reduced at higher fields.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Abstract; Conclusion p. 33; Fig. 16
- **Would settle it:** Voltage noise or I-V exponent versus field showing the onset of dissipation that the phase-randomization picture predicts.

### E-06: Magnetic and transport results correlated and described by effective-medium theory; 3D junction array

**Claim (verbatim).** "Magnetic and transport results are correlated and described by an effective-medium theory for superconducting grains in a normal matrix under magnetic field and current, supporting a three-dimensional Josephson junction array in a Cu matrix." (Abstract (p. 1); Sec. V (p. 34))

**Internal evidence.** Three parts. 'Correlated': the paper's link is the coincidence of oscillation damping with Hc2J (E-04) and the use of H1 = 15 Oe from an unshown M(H) at 4 K; no quantitative correlation of M and transport data is shown. 'Described by an effective-medium theory': Eq. 45 is given, the comparison figure is missing, the stated ζ = 0.065 does not give 24 Oe (E-03), the exponent was changed from 1/2 to 2 to display oscillations (E-10), and R/λc = 1.5 is obtained from ζ and then called 'typical' (E-08). 'Supporting a 3D array': the structural basis is A-05 and A-06, which do not hold as printed.

**Literature.** The model source [23] was reached only as a record [C-014]; whether it predicts what is claimed, and in which regime, could not be checked. Percolating Nb chains are the established alternative origin [C-001].

**Alternatives.** A percolating Nb network, a shell effect (A-09), or a granular response with a smooth decay of Ic with field fitted by a flexible function.

**Standard practice.** A model comparison needs parameters fixed independently, a stated validity range and a figure of data with the model curve (P-27, P-12, P-20).

**Strongest reading.** The paper states a model and its inputs; magnetic features (Hc1J, Hc2J) and transport (Ic fall-off to about 60 Oe) are both at the 100 Oe scale. A quantitative correlation is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-09
- **Basis:** paper: Eqs. 45-56 (pp. 29-33); Abstract; Sec. V p. 34; C-001
- **Would settle it:** Ic(H) with the model curve using parameters from independent measurements, and a table of those parameters.

### E-07: Coupling energy E_J = k_B T_cJ (Eqs. 30-37)

**Check.** The k_B*T arithmetic reproduces (1.0093e-22, 1.0549e-22, 0.8781e-22, 0.9485e-22 J). Set 1 (Eqs. 32-33) says T_cJ is 7.31-7.64 K 'for 15-150 Oe' from Figs. 1, 2 and 9-12, but Figs. 1-2 mark T_cJ at 6.5-7.01 K for those fields; 7.31 and 7.64 K are the 'Tc(H)' values of the ac curves (Figs. 3-6). The relation E_J = k_B T_cJ is an assumption, stated as one, giving an order of magnitude (P-4, P-16).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 31-37 (p. 26) against Figs. 1-6
- **Would settle it:** Use of the TcJ values actually marked in Figs. 1-2, and a stated uncertainty.

### E-08: R/λ_c = 1.5 as a typical value

**Check.** No source is cited for 'typical for granular superconductors'. R/λ_c = 1.5 is obtained by solving Eq. 48 for a given ζ = 0.065 and then λ_j = L/1.5 = 0.06 cm is derived from it (Eqs. 50-52), so the number is a fit-derived quantity and not a separate check. With ζ = 0.065, H1 = 15 Oe gives R/λ = 0.36 (H1 = 99.93 Oe gives 2.4) (P-27, P-16).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 46-52 (pp. 30-31)
- **Would settle it:** A source for typical values of R/λ_c in Nb-grain systems, with R and λ_c measured independently.

### E-09: The fit with Eq. 55 follows the measured Ic(H)

**Claim (verbatim).** "The adjustment performed through equation 55 satisfactorily follows the behavior of our experimental measures." (Sec. III, p. 32 ('figure 26', 'Ref. [XX]'))

**Internal evidence.** The comparison is in the figure 'Ref. [XX]' / 'figure 26' (p. 32), not in the PDF. The text says the fit 'satisfactorily follows' the data and, with exponent 2 (Eq. 55), shows 'excellent agreement'. Eq. 55 is not the model of Eq. 45: its exponent is 2 instead of 1/2. No goodness of fit, parameter values with uncertainty, or number of data points is given.

**Literature.** Model source [23] not reached [C-014].

**Alternatives.** A smooth, flexible function of the form 1 - sin(x)/x with free scale parameters can follow a decaying curve with a few wiggles.

**Standard practice.** A fit claim needs fit quality, parameters from independent data, residuals and a stated range of validity (P-10, P-20, P-27).

**Strongest reading.** Not assessable without the figure.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 32 caption and Eqs. 53-56
- **Would settle it:** The Ic(H) data with the Eq. 45 curve (exponent 1/2), parameters and residuals.

### E-10: Results explained 'without any change or mathematical adjustment'

**Claim (verbatim).** "we can relate the inductive and magnetotransport measurements to explain our results without any change or mathematical adjustment" (Sec. III, p. 29)

**Internal evidence.** The same Sec. III says: the fit is 'the adjustment performed through equation 55' (p. 32); the exponent 1/2 of Eq. 45 is replaced by 2 to show the oscillations 'in greater amplitude'; the model parameter H1 is set to 15 Oe, a value said to be measured in an M(H) curve at 4 K, shown in an inset that is not in the PDF, while Hc1J is 99.93 Oe at 2 K; and R/λ_c = 1.5 is derived from the fitted ζ (E-08). The statement of no adjustment (p. 29) is therefore contradicted by the paper's own text.

**Literature.** Model source [23] not reached [C-014].

**Alternatives.** Not an interpretation.

**Standard practice.** A test of a model with fixed parameters is the point of the comparison (P-27); changing the exponent and choosing H1 and R/λ to fit makes it a fit.

**Strongest reading.** The paper adjusted the model: it changed an exponent and chose H1 and R/λ_c to fit.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 29 ('without any change or mathematical adjustment') against p. 32 (Eqs. 54-56)
- **Would settle it:** The parameter values used for the curve and their independent sources.

### E-11: Flux-quantization spacing of 1.0475 µm agrees with SEM spacing 1.20 µm

**Claim (verbatim).** "it's at excellent agreement with the results measured for this distance in the scanning electron microscopy experiments" (Sec. III, p. 33, Eqs. 57-62 (<d> = 1.0475 µm against <d_m> = 1.20 µm))

**Internal evidence.** The arithmetic: a = Φ0/24 Oe = 8.6e-9 cm²; the radius of a circle of that area is 0.5237 µm (the paper writes 0.52368e-5 m, which is 5.2 µm, a unit slip) and the diameter 1.0475 µm. This is then compared with the SEM 'distance between grains' of 1.20 µm, but the area is a loop area, and the SEM figure is the spacing (the Conclusion calls the 1.0475 µm a grain size, <D_m>). A loop with the SEM spacing has an area between π (0.6)² = 1.13 µm² and 1.44 µm², giving periods of 18 or 14 Oe, not 24 Oe. The 24 Oe itself comes from a model curve (E-02), and the SEM numbers are not mutually consistent (A-05). A 13 per cent match in diameter is a 26 per cent match in area, from numbers with no uncertainty.

**Literature.** The SEM numbers rest on Ref. [16], reached only as a record [C-013].

**Alternatives.** The same numbers fit a vortex-matching period (E-03).

**Standard practice.** An independent check needs the same definition of the quantity on both sides, uncertainties, and the distribution of loop areas (P-3, P-15, P-16, P-31).

**Strongest reading.** The loop area for a 24 Oe period (0.86 µm²) is of the order of the area per grain in the SEM numbers. 'Excellent agreement' is not established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02, A-05
- **Basis:** paper: Eqs. 57-62 (pp. 32-33)
- **Would settle it:** Loop areas from imaging (with distribution) and the period measured on a second sample with different spacing.

### E-12: 'Unprecedented result'

**Claim (verbatim).** "which is unprecedented result for this type of arrangement threedimensional superconducting grains dispersed in normal matrix" (Sec. II.III, p. 25)

**Internal evidence.** The statement (p. 25) has no comparison with earlier work on critical-current oscillations in granular, network or Josephson-array systems. The paper's own references [19, 20, 21] are experimental studies of critical current and ac susceptibility of superconducting wire networks, and sub-items (d) and (e) of [23] are titled as quantum interference in a granular superconductor and critical currents of a randomly oriented three-dimensional assembly of point contacts (record titles only). Field-dependent interference effects in such systems are therefore a known topic; what would be new is their observation in this material. That depends on E-02.

**Literature.** Abstracts of Itzler et al. (ac susceptibility of superconducting networks) [C-008] were read; no outside source on three-dimensional random arrays was opened, so no priority claim is made or denied.

**Alternatives.** Not an interpretation.

**Standard practice.** A novelty claim for a tier-3 result needs a literature comparison and strong evidence (P-11, P-13).

**Strongest reading.** No claim of priority can be assessed.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: p. 25
- **Would settle it:** A literature comparison naming the closest prior observations of Ic(H) oscillations in three-dimensional granular or Josephson-array superconductors.

### E-13: Quantum fluctuation properties are investigated

**Claim (verbatim).** "We investigate the superconducting behavior, phase coherence and quantum fluctuation properties" (Title; Abstract (p. 1); Conclusion (p. 33))

**Internal evidence.** The title, abstract, introduction and Conclusion state that quantum fluctuation properties are investigated. No measurement or analysis of quantum fluctuations (phase slips, macroscopic quantum tunnelling, quantum suppression of Tc or Ic, noise) appears in the text. The model used (Eqs. 27-29, p. 26) is a classical Hamiltonian with fixed order-parameter amplitude and phase variables, and the paper says Coulomb (charging) effects are not relevant for grains much larger than λ. 'Quantum' appears elsewhere only in 'quantum condensate', 'quantum character' of coherence and 'quantum interference'.

**Literature.** Not applicable.

**Alternatives.** The word may be used for quantum interference, which is a coherence effect (E-03).

**Standard practice.** A study of quantum fluctuations normally measures temperature or resistance scaling at the lowest temperatures or noise, or states the quantum parameters (P-13).

**Strongest reading.** The paper studies phase coherence and an interference interpretation. It does not study quantum fluctuations.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Title; Abstract; Conclusion p. 33; model p. 26
- **Would settle it:** Remove the term, or add measurements of fluctuation-driven phenomena with a quantum-fluctuation analysis.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 7 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
