# Group B: Process dependence of the regime yields

Values "read" from Fig. 5 are band thicknesses sampled by pixel from the panel rendered at 300 dpi, +/- 1 percentage point. The label box in each panel covers the upper bands for r ≈ 37-48 mm; readings there were made through the box tint and are less certain (+/- 3 points).

### B-01: Three most influential variables

**Claim (verbatim).** "identifies the three most influential variables governing device variability: radial device position on the wafer" (Sec. II B, p. 8; the sentence continues with sputtering power and deposition time)

**Internal evidence.** Fig. 9 gives the maximum yield change per parameter, averaged over the seven classes. Read: r_wafer 15 points, t_SiOx 6, P_SiOx 5.5, t_measure 2, t_deg 1.7, U_sweep 1.5, A_device 0.8, gas ratio about 0. The top three stand clear of the rest, and r_wafer clear of the other two. The KDE bandwidths of Table II order the parameters the same way (r_wafer 0.05, the smallest). The radial contrast is also visible without any processing in the wafer maps of Fig. S2 (panels b, c, f).

**Literature.** None needed.

**Alternatives.** (a) r_wafer is partly a fitted quantity: for wafers "processed off-center" the centre was chosen "by minimizing their azimuthal variance" of the cluster map (SI p. 2), which by construction strengthens the radial dependence; the result without re-centring is not shown (P-6). Fig. S2 shows the contrast is centred near, not at, the wafer centre, so the ranking is unlikely to be an artefact, but the size of the r_wafer effect is an upper estimate. (b) The eight parameters do not include the Cu deposition time (1.3-1.9 s, p. 20) or film thickness. (c) The bars in Fig. 9 are spreads across classes, not uncertainties; power and time vary between wafers, so their effects rest on at most 50 independent units (P-19, P-20).

**Standard practice.** A sensitivity ranking normally carries uncertainties from resampling the independent units (here wafers). Optional for the ranking of r_wafer; needed before the near-equal t_SiOx and P_SiOx are ordered.

**Strongest reading.** Among the eight recorded parameters, radial position changes the class yields most, and deposition time and power come next: the claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; Table II; Fig. S2
- **Summary:** Fig. 9 and the raw wafer maps show radial position, then deposition time and power, as the most influential of the eight recorded parameters.

### B-02: Variability within and across wafers at identical settings

**Check.** Fig. S2 a) and c) are two wafers at the same nominal setting (125 W, 50 s) with very different maps: a) mixed, c) a leakage-dominated centre with a resistive rim. Every wafer map shows several classes side by side at the same radius. Fig. 5 shows no class above about 53 % anywhere.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two wafers at the same nominal setting differ strongly in Fig. S2, and all wafer maps mix classes at fixed radius.

### B-03: Within-wafer variability as a stochastic contribution

**Claim (verbatim).** "within-wafer variability indicates a substantial stochastic contribution to the switching behavior." (Sec. II B, p. 8)

**Internal evidence.** Fig. S2 shows neighbouring devices on one wafer falling into different classes. That is variation not explained by the recorded parameters. Whether it is random is a further step. The paper does not say whether a device was measured once or repeatedly, whether a device keeps its class on a repeat sweep, or how classes change with time since fabrication at fixed device (t_deg ranges from 3 days to 3 months, p. 20).

**Literature.** None cited at this point.

**Alternatives.** Deterministic but unrecorded local differences: device area (100-2500 µm^2 devices are interleaved on a wafer), sweep amplitude and step time, which varied "depending on device behavior and measurement protocol" (p. 20), probe contact, local thickness. The KDE treats area, sweep amplitude and step time as parameters and Fig. 9 finds them weak on average, which answers part of this. Cycle-to-cycle variation of one device, against device-to-device variation, is not separated (P-23).

**Standard practice.** Repeat measurement of the same devices separates intrinsic switching stochasticity from fixed device-to-device differences (P-23). The word "stochastic" needs it.

**Strongest reading.** A large part of the device-to-device variation on a wafer is not explained by any recorded parameter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; Sec. V B p. 20
- **Would settle it:** Class assignments for repeated sweeps of the same devices, and the class agreement between nearest-neighbour devices of equal area.
- **Summary:** Unexplained within-wafer variation is shown; that it is stochastic, not fixed unrecorded device differences, is not tested.

### B-04: Resistive fraction falls with deposition time

**Claim (verbatim).** "Resistive device fractions decrease systematically with increasing deposition time across all conditions." (Sec. II B, p. 8)

**Internal evidence.** Read from Fig. 5, "resistive" band for 50, 75, 100 s. At r = 50 mm: 125 W: 28, 26, 23 %; 200 W: 18, 16, 15 %. At r = 30 mm: 125 W: 23, 21, 17 %; 200 W: 11, 11, 10 %. At r = 0: 125 W: 8, 8, 7 %; 200 W: 10, 8, 8 %. Adding the "hysteretic resistive" band at r = 0 gives 14, 13, 14 % (125 W) and 17, 16, 17 % (200 W). So the fall is 3-6 points towards the edge at 125 W and at the 200 W edge, and within the reading uncertainty at the centre and at 200 W, r = 30 mm. Fig. 5 has no uncertainty bands, and the number of wafers behind each panel is not given (P-3, P-19).

**Literature.** None.

**Alternatives.** Wafer-to-wafer differences at one setting (B-02) are larger than a 3-6 point shift; without the wafer count per condition a shift of this size cannot be told from the wafer sample.

**Standard practice.** Yields with intervals from resampling wafers (P-20). The words "systematically" and "across all conditions" need them.

**Strongest reading.** In the KDE yields the resistive fraction falls by 3-6 points from 50 s to 100 s at radii beyond about 30 mm at 125 W and at the 200 W edge; elsewhere it is flat within reading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Fig. 5 with wafer-bootstrap intervals and the number of wafers per condition.
- **Summary:** The fall is visible at outer radii but is flat at the wafer centre, and no uncertainty supports "systematically".

### B-05: Power-induced inversion

**Claim (verbatim).** "device populations toward capacitive regimes at 125 W, but toward memristive regimes at 200 W, revealing a power induced inversion of dominant switching pathways." (Sec. II B, p. 8-9; the sentence begins "increasing deposition time shifts")

**Internal evidence.** Read from Fig. 5 for 50, 75, 100 s. At 125 W the capacitive band grows at every radius: 28, 34, 45 % at r = 0 and 6, 8, 13 % at r = 50 mm; the sum of the four hysteretic and switching bands falls (29, 27, 25 % at r = 0). At 200 W the capacitive band is flat at the centre (51, 53, 51 %) and the hysteretic-plus-switching sum grows at r = 0 (25, 28, 30 %) and at r = 30 mm (47, 51, 56 %). At the 200 W edge, however, the capacitive band grows (6, 13, 20 % at r = 50 mm) while the hysteretic-plus-switching sum does not (63, 65, 60 %). So the stated contrast holds for r up to about 35 mm; at the edge both powers shift towards capacitive.

**Literature.** None.

**Alternatives.** As in B-04: no uncertainties and an unknown number of wafers per (power, time) cell. The wafers were accumulated "over three years of empirical process optimization" (p. 19), so power and time are not randomized (P-19, P-20). The KDE interpolates between the settings actually run; the example wafers at 200 W are at 32 s and 62 s (Fig. S2), and whether a 200 W wafer exists near 100 s is not stated.

**Standard practice.** Replicated wafers per cell (P-19).

**Strongest reading.** Opposite time trends at the two powers over the inner 35 mm; the edge does not follow.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Fig. S2; Sec. V A p. 19
- **Would settle it:** The list of wafers by power and time, and the yields recomputed with wafer-level resampling.
- **Summary:** The opposite time trends appear only inside about 35 mm, with no uncertainties and an unstated number of wafers per condition.

### B-06: Conditions set occupation probabilities, not states

**Claim (verbatim).** "process conditions do not deterministically define individual switching states, but instead govern the statistical occupation of distinct device state populations" (Sec. II B, p. 9)

**Internal evidence.** At every condition and radius in Fig. 5 several classes coexist, with no class above about 53 %; the class mix changes smoothly with radius, power and time. Fig. S2 shows the mix on single wafers. Both halves of the sentence describe these figures directly.

**Literature.** None needed.

**Alternatives.** "Not deterministic" is shown with respect to the eight recorded parameters. A hidden deterministic variable (local thickness, Cu dose, contact) would also give mixed classes at fixed recorded conditions; the paper cannot exclude that (P-8), and B-03 records it. The claim as worded speaks of "process conditions", which are the recorded ones.

**Standard practice.** Nothing beyond what is shown is needed for the descriptive statement; uncertainties on the yields would be good to have.

**Strongest reading.** The recorded process conditions change the probabilities of the response classes and do not fix the class of an individual device: the claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; Fig. S2
- **Summary:** Mixed classes at every recorded condition, shifting smoothly with radius, power and time, show that conditions set probabilities, not individual states.

### B-07: Weak sensitivity to gas ratio

**Check.** Fig. 9 shows the maximum yield change for F_Ar/F_O2 at about zero, and Table II gives its bandwidth as 5.11 in units where the explored range is 1, the largest of the eight. The observation is as stated. What it implies for the simulated stoichiometry is taken up in D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 9 and the KDE bandwidth show essentially no dependence of the class yields on gas ratio over 5-25 % O2.

### B-08: Stoichiometry tuning at 0-1.25 % O2 in earlier work

**Claim (verbatim).** "Prior studies have shown that substantially lower oxygen fractions, typically in the range of 0–1.25 % O2 near reactive transition boundaries, enable strong tuning of" (Sec. V B, p. 25; the sentence ends with SiOx stoichiometry and device functionality)

**Internal evidence.** None; the statement rests on Refs. [58] and [59].

**Literature.** The record of Ref. [58] matches (an elastic-recoil-detection study of RF magnetron sputter deposition of SiOx) [C-008]; its text could not be reached, and its record carries no abstract. Ref. [59] could not be found by identifier [C-015]. Neither was read, so what they report about the oxygen range cannot be confirmed. The part "and, hence, device functionality" would in any case not follow from deposition studies alone.

**Alternatives.** Not applicable to a citation claim.

**Standard practice.** Not applicable.

**Strongest reading.** Two cited deposition studies exist; their content was not verified.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. V B p. 25; C-008; C-015
- **Would settle it:** Reading Refs. [58] and [59] for the oxygen fraction at which the film composition saturates.
- **Summary:** The two cited deposition studies could not be read in this run, so what they show about the oxygen range is unverified.

### B-09: Weak area dependence and defect-correlation scales

**Claim (verbatim).** "range suggests that even the smallest studied geometries remain above characteristic defect-correlation scales" (Sec. III, p. 18; the sentence begins with the weak dependence on device area within 100–2500 µm2 and cites [31])

**Internal evidence.** Fig. 9 gives a maximum yield change of about 0.8 points for A_device, the second smallest of the eight, so the class yields barely depend on area. No correlation length is estimated anywhere in the paper; Sec. III speaks of "plausible defect-correlation lengths".

**Literature.** The abstract of Ref. [31] mentions "area‐scaling analyses" and a "parallel conduction ensemble" of Cu-particle pathways [C-003]; its text could not be reached, so whether it gives a correlation scale is unknown. Ref. [32] gives a Cu-particle areal density of about 0.30 µm^-2 [C-001], that is about 30 particles in a 100 µm^2 device and 750 in a 2500 µm^2 device, with a mean spacing of 1.8 µm against device sides of 10-50 µm.

**Alternatives.** The classes are assigned from curves that were each min-max normalized (p. 21). Scaling of the current with area, the usual sign of area-distributed against localized conduction (P-24), is removed by that step, so a weak area dependence of the class label is expected whether or not the devices exceed a correlation scale.

**Standard practice.** Current against area in absolute units, per class (P-24); the inference needs it.

**Strongest reading.** Class yields are nearly independent of device area over a factor of 25; this is compatible with devices larger than the Cu-particle spacing, and also with the normalization hiding area effects.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; Sec. V B p. 21; C-001; C-003
- **Would settle it:** Low-voltage current against device area for each class, in absolute units.
- **Summary:** Yields barely change with area, but per-curve normalization removes current scaling, so the inference about correlation scales has an untested alternative.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01 (F-03), B-06 (F-02), B-09 (F-05)
- Registry changes made in this phase: none
