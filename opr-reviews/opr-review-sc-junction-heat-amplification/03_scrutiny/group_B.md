# Group B: Heated DC characteristic

### B-01: Negative differential resistance

**Claim (verbatim).** "The shaded regions exhibit negative differential resistance (NDR): the current decreases as the junction voltage increases (dIT/dVT < 0)." (Sec. II, p. 3; Fig. 1(c))

**Internal evidence.** Fig. 1(c) shows the current falling from about +3.8 nA at -88 µV to about -3.8 nA at +85 µV, with flat or wiggly structure only within about ±10 µV of zero. Fig. 6(a) shows the unsmoothed heated curves at 22, 68 and 73 pW with the same monotonic decrease from about 10 to 85 µV. The PH = 0 curve shows no NDR in this range. The decrease (about 3.5 nA over 70 µV) is more than ten times the visible noise on the curves.

**Literature.** NDR below the matching voltage under a thermal bias is predicted for SIS' junctions with the larger gap hot [C-003] and was seen as absolute negative conductance in [17] [C-002].

**Alternatives.** A slow drift during the sweep, or the series-load measurement configuration, could distort an I-V; the antisymmetry of Fig. 1(c) and the agreement of three heater settings in Fig. 6(a) argue against drift. Josephson-related structure (Fiske steps, residual supercurrent) would appear at specific voltages and not as a broad slope over 70 µV.

**Standard practice.** The unheated control is shown (P-7). What "smoothed" means for Fig. 1(c) is not stated (P-14), but Fig. 6(a) shows comparable raw-looking curves (P-15).

**Strongest reading.** The claim as written, for Device A at 25 mK.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), Fig. 6(a)

### B-02: Absolute negative conductance at the operating point

**Claim (verbatim).** "At the selected operating point, the junction also exhibits absolute negative conductance: the thermoelectric current flows against the applied junction voltage, so that IT VT < 0." (Sec. II, p. 3)

**Internal evidence.** At the operating point (VT ≈ 42 µV), Fig. 1(c) and Fig. 1(d) give IT ≈ -1.3 nA, so IT VT ≈ -55 fW. The PH = 0 curve in Fig. 6(a) sits at about -0.15 nA between 10 and 90 µV, which looks like a current offset (Q-2). Even if the full offset were removed, the current at the operating point would be about -1.15 nA, still negative.

**Literature.** ANC is the expected signature [C-003] and matches the earlier experiment [C-002].

**Alternatives.** (i) Current or voltage offsets: the -0.15 nA offset is an order of magnitude too small, and the characteristic is antisymmetric in Fig. 1(c). (ii) Leakage of heater current into the measurement branch: the heater current is about 125 nA, so a 1 % leak would matter; but the curves at 22 and 73 pW (different heater currents) coincide in Fig. 6(a), which a leak proportional to heater current would not do, and a leak would break the antisymmetry. Neither test is made explicitly by the paper.

**Standard practice.** Offset handling is not described (P-25). A check with the heater biased in reverse polarity would close the leakage question; it is optional given the evidence above.

**Strongest reading.** The claim as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), Fig. 1(d), Fig. 6(a)

### B-03: The junction delivers DC electrical power from the thermal imbalance

**Claim (verbatim).** "The junction therefore delivers DC electrical power, converting part of the energy supplied by the thermal imbalance into electrical work." (Sec. II, p. 3)

**Internal evidence.** Follows from B-02: a passive junction in equilibrium cannot have IV < 0, so some energy source drives the current. The only applied non-electrical drive is the heater, and the ANC appears only with heating (Fig. 6a). The delivered power is about 55 fW at the operating point against about 68 pW of heating, an efficiency below 10⁻³; the paper does not quote this.

**Literature.** [14] predicts thermoelectric power from ANC [C-003]; [17] demonstrated it with a load [C-002].

**Alternatives.** Energy supplied electrically through leakage from the heater circuit (see B-02) would also give IV < 0 without a thermal mechanism; the coincidence of the 22 and 73 pW curves makes this unlikely. Electrode temperatures were not measured (P-28), so "thermal imbalance" is inferred rather than shown (AH-1).

**Standard practice.** [17] deduced the temperature bias by fitting the I-V with theory [C-002]; this paper does not. That would strengthen the attribution but the claim as written does not require a temperature value.

**Strongest reading.** The claim as written; the thermal origin rests on the heater dependence and on theory, not on a measured temperature difference.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c), Fig. 6(a); C-003; C-002

### B-04: Estimated heating power 68 pW

**Check.** Eq. A1 with IH ≈ 125 nA and IH VH ≈ 137 pW gives VH ≈ 1.10 mV and PH ≈ 68.5 pW. The heater line in App. A3 (0.19 mV + 125 nA × 7.2 kΩ = 1.09 mV) agrees. The equal partition of heater power between the two electrodes of each heater junction is a stated assumption, not tested, and no uncertainty is given (P-21); the paper calls the value an estimate. The arithmetic is right.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II p. 3, Eq. A1, App. A3

### B-05: "estimated heating power of 100 pW" in the abstract

**Claim (verbatim).** "At an estimated heating power of 100 pW applied to this electrode" (Abstract)

**Internal evidence.** The body gives 68 pW for the characteristic that shows NDR and is used for amplification (p. 3; Fig. 1(c) caption; Fig. 6 legend "main text: 68"), and "approximately 70 pW" for Fig. 4. No measurement at 100 pW is shown; Fig. 6 has 73 and 590 pW. Neither 137 pW (total) nor 68 pW rounds to 100 pW.

**Literature.** Not applicable.

**Alternatives.** The abstract could refer to an order of magnitude; it says "estimated heating power of 100 pW", which reads as a value.

**Standard practice.** P-3.

**Strongest reading.** NDR is observed at an estimated 68 pW (and at 22-73 pW).

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II p. 3; Fig. 1(c) caption; Fig. 6 legend
- **Would settle it:** A corrected abstract value, or the 100 pW characteristic if one was measured.

### B-06: Response changes little between 22 and 73 pW

**Check.** In Fig. 6(a) the 22 and 73 pW curves coincide within line width from 0 to 120 µV, and the 68 pW curve lies close to them. The observation is as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(a)

### B-07: Stronger heating weakens the negative-current branch

**Check.** At 590 pW the minimum is about -3.0 nA at 72 µV (against -3.8 nA at 85 µV); at 2300 pW the current is positive from near zero voltage (Fig. 6a), and Fig. 6(b) shows a strongly broadened characteristic. As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6

### B-08: Stability attributed to thermal anchoring of the cold electrode

**Claim (verbatim).** "This behavior is consistent with effective thermal anchoring of the cold electrode, aided by the Cu quasiparticle trap." (Sec. II, p. 3)

**Internal evidence.** No temperature of either electrode is measured or modelled, and no comparison without the trap is shown. The observation (B-06) is that a threefold change of heating power leaves the I-V unchanged.

**Literature.** [19] is cited for the trap design; it was not opened (low priority). Not needed for the verdict, which rests on what this paper shows.

**Alternatives.** The unchanged response could equally come from (i) a hot-electrode temperature that changes little because its cooling grows steeply with temperature; (ii) a thermoelectric current that depends weakly on TH near its maximum; (iii) an inaccurate power estimate (the partition assumption). Cold-electrode anchoring is one possibility among these; nothing in the paper separates them.

**Standard practice.** AH-1: estimating TH and TC by fitting the curves with Eq. B1, as [17] did [C-002], would test it.

**Strongest reading.** The response is insensitive to heating power between 22 and 73 pW; the cause is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), App. A3 ("Electrode electronic temperatures were not measured directly")
- **Would settle it:** Fits of the Fig. 6 curves with Eq. B1 giving TH and TC for each heating power.

## Group B summary

- Verdicts: 6 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-04
- Registry changes made in this phase: none
