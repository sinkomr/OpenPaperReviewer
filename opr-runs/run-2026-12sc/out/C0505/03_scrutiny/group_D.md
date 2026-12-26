# Phase 3: Group D, Test chip and measurement

### D-01: test chip and measurement

**Check.** One chip with ten resonators was fabricated and measured; ten dips are seen. Evidence: Figs. 8-10, Table II.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 8-10
- **Summary:** One chip with ten resonators was fabricated and measured; ten dips are seen.

### D-02: parameters varied on the chip

**Claim (verbatim).** "Variants of the resonators, incorporating the four critical parameters mentioned above, are summarized in Table II." (Sec. IV, p. 9)

**Internal evidence.** The four parameters named in Sec. IV are l_s, l_o, l_c and d. Table II lists all four, but l_c and l_s have one value each. l_o and d increase together (2 to 10 µm with 3101.5 to 4121.5 µm), so their effects are not separated. The position sweep of Fig. 7 is compared with HFSS only.

**Literature.** Not needed.

**Alternatives.** The sentence says the variants incorporate the parameters, not that each is varied. Position dependence is checked against HFSS (Sec. III-B, Fig. 7), and Sec. V claims only measurements of "varying geometries".

**Standard practice.** A validation would vary each input separately (P-8).

**Strongest reading.** Measurements cover five (d, l_o) pairs, with and without one pad, at fixed coupler length and l_s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II, Sec. III-B, Sec. V
- **Would settle it:** Measure resonators varying l_s and l_c at fixed d.
- **Summary:** All four parameters are listed, but l_c and l_s are fixed and d changes with l_o, so the experiment does not test them separately.

### D-03: the 7.6 GHz feature

**Claim (verbatim).** "An additional dip occurs at approximately 7.6 GHz, which corresponds to an unwanted resonance attributed to impedance mismatch" (Sec. IV-B, p. 10)

**Internal evidence.** Fig. 10(a) shows a broad dip just above the Res. 2 line. Res. 2 has the largest relative Q_c disagreement (D-05).

**Literature.** Impedance mismatch can distort notch line shapes [C-006].

**Alternatives.** Box or slot-line mode, or a feed-line standing wave. A hybridised background near Res. 2 could bias its fitted Q_c (speculation).

**Standard practice.** Show the Res. 2 fit and a second chip or package.

**Strongest reading.** An unassigned background feature exists.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10(a)
- **Would settle it:** Show the Res. 2 fit; measure in another package.
- **Summary:** No test of the attribution is shown; the feature sits beside the Res. 2 dip.

### D-04: f_r against measurement

**Claim (verbatim).** "Comparisons with finite element method (FEM) simulations and experimental measurements confirm the model's accuracy, with resonance frequencies" (Abstract)

**Internal evidence.** Res. 6: measured 6.165, model 6.167 (Fig. 10d; 6.16 in Table II), simulation 6.21 GHz. Fig. 11(a) shows the model near the data for all ten at the plot's resolution (±0.03 GHz). The paper says kinetic inductance, L_k/L_g = 3.1%, lowers model or simulation frequencies. Factor 1/√1.031 = 0.985 gives model ≈6.074 and simulation ≈6.116 GHz for Res. 6, so the corrected model is 91 MHz (1.5%) low and the corrected simulation 49 MHz low. Measured h_s also differs from the 10 µm used.

**Literature.** Li et al. include kinetic inductance before comparing and reach near-zero mean offset for their simulations [C-001].

**Alternatives.** The paper states the omission and its size (p. 11), but neither the abstract nor Sec. V carries it into the reading of the agreement. The raw agreement can come from cancellation between the missing kinetic inductance and the model's offset below FEM (C-01). L_k itself is computed, not measured (D-08), so the size is uncertain.

**Standard practice.** Include L_k and measured h_s per resonator, then compare (P-16, P-15).

**Strongest reading.** f_r is predicted to about 1-2% on this chip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 11(a), Fig. 10(b,d), p. 11
- **Would settle it:** Recompute all ten f_r with L_k and local h_s and list measured values.
- **Summary:** Raw model and measurement agree closely, but the model omits a kinetic-inductance shift of about 1.5%, so the agreement is not accuracy at that level.

### D-05: Q_c against measurement

**Claim (verbatim).** "and coupling Q-factors aligning closely across configurations." (Abstract)

**Internal evidence.** Measured Q_c read from Fig. 11(b) (×10³, ±1.5): 14.6, 17.0, 33.1, 66.9, 103, 19.8, 33.7, 71.2, 93.5, 173. Model (Table II): 17.1, 30.7, 50.7, 79.8, 122.1, 30.7, 54.1, 86.9, 132.9, 197.3. (model - meas)/meas: 17, 81, 53, 19, 19, 55, 60, 22, 42, 14%. The rank order within each half matches. The text notes ΔQ_c > 10×10³ against simulation but gives no model-measurement figure.

**Literature.** Li et al. report -20% to +10% between their calculation and measurement [C-001].

**Alternatives.** Feed-line mismatch and standing waves change measured Q_c [C-006], [C-002]; a fit problem on a single cooldown. None is tested.

**Standard practice.** Report per-resonator fits with uncertainties (P-3).

**Strongest reading.** The model ranks Q_c correctly and is good to within a factor of about 1.8 on this chip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 11(b), Table II
- **Would settle it:** Tabulate measured Q_c with uncertainties; repeat on a second chip and cooldown.
- **Summary:** Order and trend agree, but the model exceeds measured Q_c by 14% to 81%.

### D-06: size of the downshift

**Claim (verbatim).** "The results show a frequency downshift of approximately ∆fr ≈ 60 MHz" (Sec. IV-B, p. 10)

**Internal evidence.** Fig. 10(d) places the dips at 6.2100 (simulation) and 6.1650 GHz (measurement); the fit value is 6.165 GHz. The difference is 45 MHz. The Fig. 11(a) inset marks the same two levels and labels them 60 MHz.

**Literature.** Not needed.

**Alternatives.** A comparison with another simulation value is not indicated.

**Standard practice.** P-10.

**Strongest reading.** Downshift 45 MHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 10(d), Table II
- **Would settle it:** Correct the value and the inset.
- **Summary:** Simulation 6.210 minus measurement 6.165 GHz is 45 MHz (Table II: 6.21 vs model 6.16 is 50 MHz).

### D-07: kinetic inductance and the closer match

**Claim (verbatim).** "the measurements show a downshift in the spectrum and align more closely with the proposed model. This behavior is typical for superconducting resonators, as the kinetic inductance is not accounted for the simulations." (Sec. IV-B, p. 10)

**Internal evidence.** A downshift from simulation is what omitted kinetic inductance would give. It does not explain the closer match to the model: p. 11 says the effect is not in the model either and applies to "either the proposed model or the simulation". For Res. 6 the corrected values are 6.074 (model) and 6.116 GHz (simulation) against 6.165 GHz measured.

**Literature.** Li et al. add L_k to both calculation and simulation [C-001].

**Alternatives.** Closeness of the raw model to the data is consistent with two offsets of opposite sign cancelling. "This behavior" may refer to the downshift alone.

**Standard practice.** P-16.

**Strongest reading.** Kinetic inductance explains why raw simulation lies above the data, not why the model matches them. The paper's conclusion (Sec. V) claims agreement with both, not that the model beats the simulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11 (model also omits L_k), Fig. 10(d), Sec. V; C-001
- **Would settle it:** Compare L_k-corrected model and simulation with data for all resonators.
- **Summary:** L_k accounts for the downshift from simulation, not for the closer match to the model, which omits L_k too.

### D-08: penetration depth

**Check.** Gubin et al. report about 80 nm for thick Nb films, rising only below 50 nm. Evidence: cited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** Gubin et al. report about 80 nm for thick Nb films, rising only below 50 nm.

### D-09: agreement of L_k/L_g with experiment

**Check.** No experimental characterization is shown or cited. Evidence: asserted without evidence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** The missing test or number, shown in the paper.
- **Summary:** No experimental characterization is shown or cited.

### D-10: size of the kinetic-inductance shift

**Claim (verbatim).** "Therefore, an approximately 2% downshift for resonance frequencies determined by either the proposed model or the simulation should be added on." (Sec. IV-B, p. 11)

**Internal evidence.** Eq. (40) scales f_r by √(L_g/(L_g+L_k)) = 1/√(1 + 12/388) = 0.985.

**Literature.** Not needed.

**Alternatives.** Rounding up does not reach 2%.

**Standard practice.** P-10.

**Strongest reading.** About 1.5%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (40), p. 11
- **Would settle it:** Quote 1.5%.
- **Summary:** 1 - 1/√1.031 = 1.5%, not 2%.

### D-11: chip spacing as the explanation

**Claim (verbatim).** "These noticeable discrepancies can be attributed to the control over the chip spacing parameter (hs) during the fabrication process." (Sec. IV-B, p. 11)

**Internal evidence.** Fig. 12(c): model Q_c for Res. 6 falls only from 32.4 to 26.5 ×10³ between 9.5 and 11.5 µm (simulation 33.2 to 25.1); measured 19.9. Res. 6 sits near h_s ≈ 11.3 µm in Fig. 12(a). My re-implementation needs h_s ≈ 14 µm to reach 20×10³. For Res. 2, where Fig. 12(a) shows h_s within about 0.6 µm of nominal, measured Q_c is 17 against 30.7; my sweep gives 30.6 at 10 µm and 26.0 at 12 µm.

**Literature.** Norris et al. measure how spacing and tilt vary with this process [C-003].

**Alternatives.** Feed-line impedance mismatch and standing waves [C-006], [C-001], the 7.6 GHz feature (D-03), coupling not captured by the model, or fit bias. None is tested.

**Standard practice.** Evaluate the model at each resonator's local h_s and compare (P-15).

**Strongest reading.** h_s can contribute roughly 10-15% to Q_c; it does not account for differences of 35-45%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 12(a), 12(c), Fig. 11(b)
- **Would settle it:** Plot model Q_c at local h_s against measurement; test mismatch with a calibrated or second package.
- **Summary:** The paper's own sensitivity curve gives Q_c ≥ 26×10³ for Res. 6 up to 11.5 µm, against 19.9×10³ measured.

### D-12: spacing spread and tilt

**Claim (verbatim).** "the hs values are found to vary within the range of 10.5 µm ± 1 µm, which is consistent with the tolerance range reported in [7]." (Sec. IV-B, p. 11)

**Internal evidence.** The Fig. 12(a) plane runs from about 9.2 µm at (8, 0) mm to 11.7 µm at (0, 6) mm, about 310 µrad. The edge images read 9.34 and 10.24 µm. No measurement uncertainty or number of positions is given.

**Literature.** [7]: (9.6 ± 0.8) µm over nine devices; tilt (76 ± 35) µrad with spacers [C-003].

**Alternatives.** SEM edge measurement may include chip-edge effects.

**Standard practice.** P-15.

**Strongest reading.** Spacing near 10.5 µm with about 1 µm variation across the chip.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 12(a); C-003
- **Would settle it:** Report the measured points, their uncertainty and the tilt.
- **Summary:** The spread in mean spacing is comparable to [7], but the implied tilt is about four times that reported there.

### D-13: sensitivity to chip spacing

**Claim (verbatim).** "the resonance frequency fr shows a maximum variation of approximately 150 MHz, while Qc is more sensitive to hs, with a maximum variation of about 8 × 103." (Sec. IV-B, p. 11)

**Internal evidence.** Fig. 12(b): model 6.195 to 6.098 GHz (97 MHz), simulation 6.240 to 6.137 GHz (103 MHz). Only the span across both series reaches 142 MHz. Fig. 12(c): model 5.9×10³, simulation 8.1×10³. The same passage says the sweep used 'the standard range of 0.5 µm ± 1 µm', evidently 10.5 µm.

**Literature.** Not needed.

**Alternatives.** The 150 MHz may mix model and simulation.

**Standard practice.** P-10.

**Strongest reading.** About 100 MHz and 6-8×10³ over 9.5-11.5 µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 12(b,c)
- **Would settle it:** Correct the numbers and the range.
- **Summary:** f_r varies by about 100 MHz in each of model and simulation; 8×10³ is the simulation's Q_c range, the model's is 6×10³.

### D-14: trend of measured Q_c

**Check.** Measured Q_c rises monotonically within each half as model and simulation do. Evidence: Fig. 11(b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11(b)
- **Summary:** Measured Q_c rises monotonically within each half as model and simulation do.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07, D-09
- Registry changes made in this phase: none
