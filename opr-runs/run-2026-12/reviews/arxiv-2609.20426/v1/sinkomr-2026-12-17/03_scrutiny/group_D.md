# Group D: Temperature dependence

### D-01: Linear then non-linear I-V

**Check.** Fig. 3a: traces from 300 K to 120 K are straight lines over -0.5 to +0.5 V; at 40 and 20 K they are strongly non-linear with a flat region of about ±0.1 V (inset); the 80 K trace is slightly curved. The onset near 60 K is a fair description.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3a shows linear I-V down to about 120 K and non-linear I-V at 40 K and below.

### D-02: Non-linearity from Schottky contacts

**Claim (verbatim).** "The non-linearity is attributed to the Schottky behavior of the Cr/Au source/drain contacts." (p. 8)

**Internal evidence.** The flat zero-bias region and the rise at larger bias in Fig. 3a (inset) fit a contact barrier. No barrier height, Arrhenius analysis or four-probe data are shown, and the Fig. 3 caption gives a different cause, "the increasingly insulating nature of MoS2". Both may act.

**Alternatives.** Carrier freeze-out in the channel (the SI-3 model uses a donor level 0.46 eV below the conduction band), or a gate-dependent barrier (C-009).

**Strongest reading.** The low-temperature I-V is non-linear, plausibly through the contacts; the cause is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a and caption, SI-3
- **Would settle it:** four-probe or transfer-length data versus temperature, and an Arrhenius barrier extraction.
- **Summary:** A contact barrier is plausible, but the text and the caption give different causes and no barrier is extracted.

### D-03: Vth rises on cooling from 300 K

**Claim (verbatim).** "We observe an increase in the threshold voltage, Vth, as the temperature is reduced from 300 K till 70 K" (p. 9)

**Check.** Fig. 3d (read at 300 dpi, ±0.15 V): Vth = -3.4 V (300 K), -4.3 V (250 K), -2.1 V (200 K), -0.6 V (150 K), -0.3 V (110 K), +0.2 V (80 K), +0.55 V (60 K). From 250 K down it increases, with its maximum at about 60 K, not 70 K; but between 300 K and 250 K it decreases by about 0.9 V, which the text does not mention. Fig. 3b does not show the traces separately for 250 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Vth rises from 250 K to about 60 K; the first step from 300 K to 250 K goes the other way.

### D-04: Traces move left below 70 K

**Check.** Fig. 3b: the onset of the 70, 60 and 50 K traces is near +0.3 to +0.4 V, that of 45 and 40 K near +0.1 V, and that of 30 and 20 K near -0.5 V, so the traces move left on cooling from 70 to 20 K, by about 0.5-0.8 V in onset; Fig. 3d gives Vth from +0.55 V (60 K) to +0.2 V (20 K), a change of 0.35 V (±0.2 V). The 20 and 30 K traces also turn over at about +0.5 V and fall at higher VLG. One device, one cool-down, no uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3b shows the leftward shift below about 70 K, of 0.35 V in Vth, for a single device.

### D-05: Turnaround not expected on conventional substrates

**Claim (verbatim).** "This turnaround behavior in the Vth is not an expected behavior of MoS2 or other similar semiconductors on conventional substrates such as SiO2/Si." (p. 10)

**Internal evidence.** No low-temperature data on SiO2/Si or any other substrate are shown; SI-2 is room temperature only. Refs 56 and 57 are cited for the rise of Vth on cooling, not for the absence of a turnaround.

**Alternatives.** A turnaround of Vth at low temperature can arise from the interplay of donor freeze-out, contact barriers and traps in any FET with a carrier-density-dependent threshold; the paper does not test this.

**Strongest reading.** In this device the Vth passes through a maximum near 60 K; whether conventional devices do so is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 10, SI-2
- **Would settle it:** the same measurement on a matched MoS2 flake on SiO2/Si (or on an STO-free substrate) from 300 to 20 K.
- **Summary:** No conventional-substrate measurement is shown, so the contrast with other devices is not established.

### D-06: The permittivity rise causes the Vth turnaround

**Claim (verbatim).** "This results in an enhancement of the channel gating efficiency and eventually causing a turnaround in the Vth around ~ 70 K." (p. 10)

**Internal evidence.** The evidence is that the turnaround temperature is in the range where the Barrett permittivity rises steeply, and the calculated and simulated capacitances rise (Fig. 3c). (i) The effect measured is 0.35 V (±0.2 V) in Vth from 60 to 20 K, in one device. (ii) The simulation is not used to predict a Vth or a transfer curve; only the capacitance and potential maps are shown, and both take the same eps(T) as input, so their agreement (D-09) does not test the interpretation. (iii) The paper's own formula gives a permittivity 3.4 times larger at 110 K than at 300 K and 6.6 times at 70 K, although the text says it is "relatively unaffected" above 110 K (D-08); Vth nevertheless rises over that range, so the turnaround is not a threshold crossing in permittivity. (iv) The coupling at low temperature does not show the expected improvement: the on-current at VLG = +2 V falls from about 5e-8 A (300 K) to about 2e-10 A (20 K), a factor of about 250, and SS/(ln10 kT/q) rises from 10.8 to 34 (D-10). (v) The SI-4 back-gate data turn round near 110-120 K, not 70 K.

**Literature.** The STO permittivity depends on electric field (the authors' own ref 34, C-007); 3 V over 1.5 µm is 20 kV/cm, and the simulation uses a field-independent Barrett formula.

**Alternatives.** Carrier freeze-out and its saturation, the Schottky contacts of Fig. 3a (transfer curves at VSD = 10 mV sit in the flat region at 20-40 K), trap freezing, the structural transition of STO at about 105 K with domain formation, and field-dependent permittivity. None is tested.

**Standard practice.** A threshold model with n(T) and C(T) predicting Vth(T), a second device, and a measured capacitance (P-7, P-12, P-29).

**Strongest reading.** The calculated gate-channel capacitance rises about 80-fold on cooling, and in one device Vth passes through a maximum near 60 K and falls by 0.35 V by 20 K; these coincide, but the data do not show that the permittivity causes the fall.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3b-d, SI-3, SI-4; C-007
- **Would settle it:** a model of Vth(T) from the simulated C(T) and the donor and contact parameters compared with measurements on several devices, with a measured capacitance or a reference device on a non-quantum-paraelectric substrate.
- **Summary:** A 0.35 V change in one device coincides with the permittivity rise; no model or control links them, and the transfer data do not show enhanced coupling.

### D-07: The permittivity of SrTiO3 rises on cooling

**Check.** The rise of the permittivity of quantum-paraelectric SrTiO3 on cooling is established; the authors' ref 34 (C-007, full text) gives "> 20,000" in the quantum-paraelectric state, and SI-3 equation 2 gives 306 at 300 K, 1750 at 77 K and 23,000 at 4 K. Refs 32, 33, 58-60 were not opened (C-013, C-014); the claim is routine.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI-3; C-007
- **Summary:** SI-3 and the authors' ref 34 show the permittivity rising from about 300 to above 20,000 on cooling.

### D-08: Permittivity "relatively unaffected" from 300 K to 110 K

**Claim (verbatim).** "Between 300 K and ~ 110 K, the dielectric constant of STO remains relatively unaffected." (p. 10)

**Internal evidence.** With the SI-3 parameters (C = 8.05e4 K, T1 = 84 K, T0 = 38.6 K) eps = 306 (300 K), 490 (200 K), 698 (150 K) and 1050 (110 K), a factor 3.4. The calculated capacitance in Fig. 3c likewise rises about fivefold from 300 to 100 K. The sentence contradicts the paper's own SI-3 and Fig. 3c.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI-3 equation 2 and table, Fig. 3c
- **Summary:** The paper's own Barrett formula gives a 3.4-fold rise between 300 and 110 K.

### D-09: "Excellent agreement" of calculated and simulated capacitance

**Check.** Fig. 3c (read at 300 dpi): calculated 0.1 pF and simulated 0.3 pF at 300 K, 0.55 and 1.0 pF at 100 K, 8.4 and 11 pF at 10 K (±0.1 pF low end). The curves have the same shape, so the temperature scaling agrees; the magnitudes differ by 2-3 times at 300 K. Both use the same eps(T), so the agreement checks the geometry and the numerics, not the experiment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Same temperature scaling, a 2-3 times difference at 300 K, and a shared permittivity input.

### D-10: The SS decrease is "a direct consequence" of the permittivity rise

**Claim (verbatim).** "We further observe a marked reduction in subthreshold swing (SS) at cryogenic temperatures—a direct consequence of STO's rising dielectric constant as temperature decreases." (p. 3)

**Internal evidence.** In a thermally limited FET, SS = (ln10 kT/q) (1 + (Cs + Cit)/Cg) falls in proportion to T even if the capacitance ratio does not change. From Fig. 3d (±0.01 V/dec): 641 mV/dec at 300 K is 10.8 times ln10 kT/q (59.5 mV); the values are 9.8 (250 K), 10.3 (200 K), 13.8 (150 K), 16.7 (110 K), 23.9 (80 K), 23.5 (60 K), 23.9 (40 K) and 34 (20 K, 135.3 mV/dec). If the capacitance ratio had stayed at 10.8, SS would fall to 43 mV/dec at 20 K, so the observed fall to 135 mV/dec is smaller than temperature scaling alone gives, and the factor 1 + (Cs + Cit)/Cg increased threefold on cooling while the calculated Cg increased about 80-fold (Fig. 3c). A stronger gate coupling would have lowered this factor, not raised it. Alternatives (increasing depletion or trap capacitance with freeze-out, contact-limited transfer curves at VSD = 10 mV in the flat region of Fig. 3a) fit the data; nothing excludes them.

**Literature.** The abstract of [45] (C-010) treats SS as normally linear in temperature for MoS2 FETs.

**Standard practice.** SS compared via the ideality factor, with the temperature scaling removed (P-23).

**Strongest reading.** SS decreases on cooling from 641 to 135 mV/dec, as thermal scaling alone would give; the data do not show that the permittivity rise reduces it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: Fig. 3d, Fig. 3c, p. 11; C-010
- **Would settle it:** SS plotted as the ideality factor against temperature for several devices, alongside a measured capacitance and a contact-independent (four-probe) extraction.
- **Summary:** SS/(ln10 kT/q) rises from 10.8 to 34 on cooling, so the SS fall is thermal scaling and not shown to be caused by the permittivity.

### D-11: SS values from 300 K to 20 K

**Check.** Fig. 3d shows SS of 0.63 (300 K) and 0.135 (20 K) in the plotted unit, matching 641 and 135.3 mV/dec within the reading error (the axis is mislabelled mV/dec for values in V/dec). The decrease is broadly steady, with small non-monotonic steps (0.365 at 110 K, 0.38 at 80 K) at the reading limit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3d agrees with the quoted end values.

### D-12: "Contrasts with conventional FET architectures"

**Claim (verbatim).** "an effect that contrasts with conventional FET architectures" (Abstract 6)

**Internal evidence.** The effect named in the abstract is a decrease in Vth and SS on cooling. The SS decrease is the usual behaviour of FETs (D-10; C-010 describes SS as linear in temperature for MoS2 FETs); the Vth decrease is a 0.35 V change below 60 K in one device. No conventional device is measured (D-05).

**Alternatives.** The same two trends are expected from thermal scaling and from freeze-out followed by saturation.

**Strongest reading.** In this device, Vth passes through a maximum near 60 K; SS decreases on cooling as it does in other FETs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, p. 10-12; C-010
- **Would settle it:** a matched MoS2 device on SiO2/Si measured over the same temperature range, with SS expressed as the ideality factor.
- **Summary:** The SS fall is ordinary and no conventional-substrate device is measured for the Vth reversal.

### D-13: Curie temperature of 30 K

**Check.** SrTiO3 does not order ferroelectrically; it is described as a quantum paraelectric (the paper's Abstract 6), and its permittivity saturates at low temperature. The SI-3 formula uses T0 = 38.6 K as a Curie-Weiss parameter, not 30 K and not an ordering temperature. By the paper's formula the permittivity is 2600 at 60 K, 9100 at 30 K and 23,500 at 10 K, so "particularly below the Curie temperature Tc ~ 30" is loosely right as a description of the steep part, but the term and the value are inconsistent with SI-3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 10-11, SI-3
- **Summary:** The permittivity rises most steeply below about 60 K; "Curie temperature Tc ~ 30" is inconsistent with the quantum paraelectric description and with T0 = 38.6 K in SI-3.

## Group D summary

- Verdicts: 4 Supported, 7 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06, D-07, D-09, D-10
- Registry changes made in this phase: none
