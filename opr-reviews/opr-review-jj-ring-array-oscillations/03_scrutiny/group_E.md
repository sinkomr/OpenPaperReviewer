# Group E: Intermediate-field regime

Re-read before judging: Sec. VI (p. 6), Fig. 4 (and panel c at 300 dpi), Fig. 3(b), Fig. S8, App. I, App. K.

### E-01: strong maximum near zero field; oscillatory while only the hole fills

**Check.** All nine maps in Fig. S8 and the four in Fig. 4 show a maximum of the zero-resistance region near B ≈ 0 (offset by up to ≈2 G). The second sentence is an interpretation of the same field window in which Fig. 3(b) and Fig. S7 show oscillations; it is consistent with the hole-only simulations (Figs. 2c, S10). Supported at the level stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: periodicity lost once vortices enter the array

**Claim (verbatim).** "Once vortices enter the array itself the periodicity is lost and the critical current lowers to a slowly decreasing background value." (Sec. VI, p. 6)

**Internal evidence.** Fig. 3(b) shows regular oscillations within ≈ ±4 G and an aperiodic, decreasing Ic outside it; Figs. 4 and S8 show the same envelope. That the change marks plaquette vortex entry is inferred from the simulations: all configurations for a 6×6 array (Fig. 2c) and the kink of the hole-only envelope for N = 40, M = 20 (Fig. S10), which keeps the plaquettes empty and so models a different mechanism (current redistribution, App. J). No measurement locates vortices in plaquettes.

**Literature.** None specific.

**Alternatives.** (i) The App. J kink: multiple rows reaching their critical current, without plaquette vortices. (ii) Field-enhanced penetration near the leads (Fig. S4), which the paper itself invokes in Sec. VI. (iii) Junction-Ic spread causing early local switching (note [28]). The paper does not separate these.

**Standard practice.** Simulations with all configurations for the measured sizes are not feasible (note [29]); a comparison of the field where periodicity ends with the predicted crossover field for each device would be the usual test (P-8).

**Strongest reading.** The regular low-field oscillations end within a few gauss and Ic then decreases aperiodically; plaquette vortex entry is one plausible cause, consistent with small-array simulations, but not distinguished from the alternatives above.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); Fig. 2(c); App. J Fig. S10
- **Would settle it:** the field at which periodicity ends, compared across devices of different M with the hole-only kink field and with the plaquette-entry field from simulations including plaquette vortices.

### E-03: peaks and plateaus in different devices

**Check.** Fig. 4(a,c) (Au) show a flat-topped region of Ic over a few gauss; Fig. 4(b,d) (TI) and most of Fig. S8 show peaked maxima; Fig. S8(d) (TI, M = 24) shows a plateau. The observation is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: large βL as the plateau's cause

**Claim (verbatim).** "The plateau can arise when arrays have a large screening parameter βL . ... If we consider the Au devices with their significant βL value this can a plausible explanation for our plateau as well." (Sec. VI, p. 6)

**Internal evidence.** The general statement relies on App. J–K and Fig. S11(b), where increasing βL flattens the simulated envelope (A-08). The application to the Au devices relies on their βL being "significant", which the paper does not quantify and which its own numbers put at ≈0.1 or less (B-03). The paper itself notes the TI plateau (E-05) does not fit this explanation.

**Literature.** The cited MgB2 work [27] could be read only as an abstract, which does not mention a plateau or screening [C-003].

**Alternatives.** Disorder (the paper's alternative for the TI device); flux focusing near the leads; a hole-loop inductance larger than the plaquette inductance. Not tested.

**Standard practice.** P-8, P-17: a βL value from stated Ic and L per device.

**Strongest reading.** Simulations show a flatter envelope for βL up to 1; whether the Au devices are in that regime is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: App. I, Fig. 3(b), Fig. S11; C-003
- **Would settle it:** βL computed per device from the junction Ic and the relevant inductance, and simulated envelopes at that βL compared with the measured plateau.

### E-05: a TI device with a plateau despite βL ≪ 1

**Check.** Fig. S8(d) (TI, N = 44, M = 24) shows a flat-topped Ic ≈ 1.3 µA between ≈ −3 and +2 G. With array Ic ≈ 1.4 µA and L ≈ 2 pH, βL is below 0.01 even if the whole array current flowed through one junction (and ≈4×10⁻⁴ if it divides over 20 rows), so βL ≪ 1 holds. This device is one of the two the paper calls severely disordered (App. F).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-06: the next switching current exceeds the plateau Ic

**Check.** In Fig. 4(c) (Au, N = 54, M = 34), the plateau sits at ≈410 µA for |B| ≲ 2 G, and the boundary of the partially dissipative region beside it reaches ≈435 µA at |B| ≈ 1–3 G, above the plateau level. The feature is visible; the current axis ends at ≈440 µA, so the full extent is cut off.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-07: intermediate-field oscillations with a slightly larger period, closer to the hole area

**Check.** No period value, figure or extraction is given for these oscillations; Fig. 4 shows fine structure in the dissipative region but no analysis. "Slightly larger" and "closer to the actual area of the hole" cannot be checked without a number. The claim would be testable with the measured period, its uncertainty and the device it belongs to.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI (no value or figure)
- **Would settle it:** the extracted intermediate-field period per device, compared with Ahole and Atot.

### E-08: outer rings stop contributing to the effective area

**Check.** Offered as a tentative explanation ("We therefore think") for E-07, which itself has no number, and built on the Eq. 1 picture, which the paper's own simulations do not reproduce (D-04). No test is offered.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-07, D-04
- **Basis:** paper: Sec. VI
- **Would settle it:** simulations with vortices pinned in the outer rings, compared with a measured intermediate-field period.

### E-09: plaquette vortices cause multiple switching; strongest for large βL or disorder

**Claim (verbatim).** "in the intermediate field regime we showed how the appearance of vortices in the plaquettes leads to multiple switching transitions of segments of the array before all plaquettes are dissipative. These features seem most prominent when either the inductance parameter is large or when an array is heavily disordered." (Sec. VII, pp. 6–7)

**Internal evidence.** Multiple switching transitions (several boundaries in dV/dI between the zero-resistance region and the fully dissipative state) are clearly visible in Fig. 4(a,c) and Fig. S8(d,f,h). Their attribution to plaquette vortices in segments of the array is a reasoned interpretation (Sec. VI: weak spots, current funnelling, flux focusing) with no direct test. The second sentence links prominence to large βL, which is not established (B-03), and to heavy disorder, which is supported for the TI device in Fig. S8(d) (SEM, Fig. S6d). The features are most prominent in the Au devices, which have array Ic two to three orders larger than the TI devices; Ic magnitude, temperature (0.5 K vs 30 mK) and film (Au vs BST) all differ between the two groups, so "inductance parameter" is not separated from these.

**Literature.** None that was read supports the βL link [C-003].

**Alternatives.** Heating at mA-scale bias in the Au devices (P-25), proximity-coupling differences between Au and BST, and junction-Ic spread can each produce partial switching. None is tested.

**Standard practice.** P-8, P-31: relate the prominence of the features to measured device properties (βL value, disorder from SEM, Ic) across all devices.

**Strongest reading.** Multiple partial switching transitions occur in the intermediate field regime, most strongly in the Au devices and in one disordered TI device; the link to heavy disorder is suggested by one device; the link to a large inductance parameter is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 4, Fig. S8, Fig. S6(d); App. I
- **Would settle it:** βL, Ic per junction and a disorder measure for each device, set against the presence and strength of partial-switching features.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02 (F-05), E-09 (F-02)
- Registry changes made in this phase: none
