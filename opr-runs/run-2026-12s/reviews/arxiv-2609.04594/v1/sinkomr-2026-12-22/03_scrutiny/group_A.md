# Group A: Device and switching behaviour

### A-01: Square anomalous Hall loops show perpendicular anisotropy.

**Check.** Square anomalous Hall loops with about ±3 Ω remanent levels (Fig. 1e) show perpendicular anisotropy. No magnetometry is needed for that statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Summary:** Square anomalous Hall loops show perpendicular anisotropy.

### A-02: The loops show these thresholds at one unstated pulse width.

**Claim (verbatim).** "the Ta/FeCoB device requires a total current (A + B) of 3.1 mA (-1.2 mA) for upward switching and -1.2 mA (3.1 mA) for downward switching under an in-plane magnetic field (Hx) of 600 Oe (-600Oe)" (p. 2; Fig. 1c)

**Internal evidence.** Fig. 1c shows the four transitions as stated. Caveat: at -600 Oe the upward transition has partial states from about -1.25 to -1.75 mA and completes near -2.0 mA, and the pulse width and number of sweeps are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** The loops show these thresholds at one unstated pulse width.

### A-03: The loop shift has the sign that matches the current asymmetry.

**Claim (verbatim).** "which suggests that H_DMI^z favors “0” (“1”) states" (p. 2)

**Internal evidence.** The text writes this with a mathematical symbol; the sentence is rendered here as printed apart from the symbol. Fig. 1f gives a negative H_DMI^z at +600 Oe (favouring down, "0") and a positive one at -600 Oe, matching the harder upward switching at +600 Oe. The claim is worded as a suggestion about sign only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Summary:** The loop shift has the sign that matches the current asymmetry.

### A-04: Fig. 1f shows the stated symmetry within its scatter.

**Check.** H_c is even in H_x and H_DMI^z odd in H_x within the ±3 Oe error bars (Fig. 1f).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; C-002
- **Summary:** Fig. 1f shows the stated symmetry within its scatter.

### A-05: The formula's sign disagrees with the labels of Fig. 1e and the values of Fig. 1f.

**Claim (verbatim).** "the values of H_DMI^z for the Ta/FeCoB device are measured from the Hx-induced anomalous Hall resistance loop shift, i.e., H_DMI^z = (H↑+H↓)/2" (p. 2; Fig. 1e)

**Internal evidence.** At +600 Oe the switching fields are about +180 and -172 Oe, so (H↑+H↓)/2 is about +4 to +6 Oe. Fig. 1e labels that loop centre -H_DMI^z and Fig. 1f plots a negative value at +600 Oe. The definition needs a minus sign.

**Strongest reading.** The loop shift is what was measured; only the stated sign convention is wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1e, 1f
- **Would settle it:** A corrected formula.
- **Summary:** The formula's sign disagrees with the labels of Fig. 1e and the values of Fig. 1f.

### A-06: The bound is small against a 180 Oe coercivity; its derivation is not shown.

**Check.** No torque efficiency or magnetization is given. An order-of-magnitude estimate, assuming 0.1 mA over 5 µm x 5 nm (J = 4e9 A/m2), efficiency 0.12, Ms = 1.1e6 A/m and t = 1.3 nm, gives H = ħξJ/(2eMs t) of about 1 Oe. That estimate is above the quoted 0.4 Oe bound, which cannot be checked without the paper's assumptions; either way the field is under 1% of the coercivity, so the conclusion that the sense current does not matter stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p. 2
- **Summary:** The bound is small against a 180 Oe coercivity; its derivation is not shown.

### A-07: The quoted Δ values are several times smaller than the slopes in Fig. 1d allow.

**Claim (verbatim).** "yields a thermal stability factor Δ of 20 (13) and critical switching current Ic0 of 3.7 (-2.4) mA for upward and downward switching (τ0 ≈ 1ns [32])" (p. 2; Fig. 1d)

**Internal evidence.** The stated law is I_c = I_c0[1 - Δ^-1 ln(τ/τ0)], so the slope per unit ln τ is -I_c0/Δ. From the fit lines of Fig. 1d between 1e-5 and 2e-2 s (3.30 decades, ln ratio 7.6): upward 3.27 to 2.98 mA, slope 0.038 mA, I_c0 = 3.27 + 0.038 x ln(1e4) = 3.6 mA, Δ about 100 (reading range about 75-130). Downward -1.87 to -1.18 mA, slope 0.091 mA, I_c0 about -2.7 mA, Δ about 30 (27-33). With the quoted Δ the law at 1 ms (ln(1e6) = 13.8) would give 3.7 x (1 - 13.8/20) = 1.15 mA against about 3.1 mA plotted, and a downward value of the wrong sign, -2.4 x (1 - 13.8/13) = +0.15 mA.

**Literature.** [32] uses a ramp-rate form of the thermal model and, for short pulses, I = I∞(1 + τ0/τ) [C-005].

**Alternatives.** A different τ0 cannot repair both values: the slope fixes Δ/I_c0 independently of τ0.

**Strongest reading.** I_c0 = 3.7 mA upward is consistent with the plotted line; the Δ values are not, and the downward I_c0 comes out near -2.7 mA.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** The fit with its parameters, uncertainties and the raw (τ, I_c) pairs.
- **Summary:** The quoted Δ values are several times smaller than the slopes in Fig. 1d allow.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-07
- Registry changes made in this phase: none
