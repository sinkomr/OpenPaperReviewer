# Group C: Switching current and current-phase relation

### C-01: CPR access through asymmetric SQUID

**Check.** The reference current (of order 1 µA) is about 100 times the SQPC modulation (up to 15 nA), and the modulation is periodic in flux and vanishes when the SQPC is pinched off (Fig. 3a,c, above -0.47 V), which is a working null. The switching-current caveat of p. 4 limits amplitudes, not access to the phase dependence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,c
- **Summary:** Flux-periodic modulation that vanishes at pinch-off, large asymmetry.

### C-02: Skewness and amplitude versus gate

**Check.** Fig. 3b shows clearly forward-skewed traces at the most negative gates and smaller, more nearly sinusoidal ones towards onset, with data scatter of about 1 nA following the fits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Visible directly in the line cuts.

### C-03: Supercurrent plateaus match conductance plateaus

**Claim (verbatim).** "Three distinct plateaus emerge, closely matching the conductance plateaus measured in the normal state." (p. 3, Fig. 3c; Abstract)

**Internal evidence.** Fig. 3c has steps near 5, 10 and 15 nA; Fig. 1d plateaus near 1, 2, 3. The step midpoints are about -0.50, -0.54, -0.59 V against plateau centres near -0.485, -0.525, -0.58 V (±0.005 V), an offset of about 15 mV that the paper does not mention. The two measurements differ in temperature and in VREF, which would shift the gate axis.

**Literature.** Correlated supercurrent and conductance steps have been reported before [C-004] [C-005], including in Ge [C-006].

**Alternatives.** Steps from resonances rather than modes would not be expected to repeat at equal heights in both quantities.

**Standard practice.** A simultaneous or same-conditions comparison would remove the offset; it is not needed for the one-to-one count. (P-9, P-11)

**Strongest reading.** Three equal supercurrent steps correspond one to one with three conductance steps in device A, up to a gate offset.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d, Fig. 3c
- **Summary:** One-to-one correspondence of three steps in device A.

### C-04: Step height against theory

**Check.** eΔ/ħ = e × 76 µeV / ħ = 1.602e-19 C × 1.218e-23 J / 1.055e-34 J s = 18.5 nA, and the steps in Fig. 3c are about 5 nA. The value of [2] holds only for a constriction short against ξ [C-001] (see D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-001
- **Summary:** Arithmetic and figure agree.

### C-05: Causes of the reduced steps

**Claim (verbatim).** "The measured step heights therefore reflect the combined influence of finite transmission, thermal ABS occupation, and switching dynamics, rather than the intrinsic critical current alone." (p. 4)

**Internal evidence.** For one mode the short-junction maximum is (eΔ/ħ)(1 - sqrt(1-τ)) = 0.55 × 18.5 = 10.2 nA at τ = 0.8, leaving a factor of 2 to the 5 nA observed. Thermal occupation is negligible at 10 mK (kT ≈ 1 µeV against a lowest ABS energy of about 34 µeV). Switching dynamics is argued from Fig. S9 and not quantified. Finite length is not listed: L = 500 nm.

**Literature.** [26] is cited for the τ dependence; its abstract concerns Andreev reflection and current-voltage characteristics, not supercurrent [C-003]. [29] gives the thermal factor [C-002]. Finite-length effects were found in shorter (350 nm) Ge junctions [C-009].

**Alternatives.** A channel not short against ξ reduces the current of each mode; nothing in the paper excludes it.

**Standard practice.** A budget with each contribution estimated. (P-5, P-12, P-14)

**Strongest reading.** Finite transmission accounts for part of the deficit; switching dynamics is a plausible further part; thermal occupation is small at base temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. S9; C-002; C-009
- **Would settle it:** An estimate of L/ξ and of the premature-switching reduction.
- **Summary:** Thermal occupation is small at base temperature and finite length is omitted.

### C-06: Modes open and close the supercurrent

**Claim (verbatim).** "Therefore, the stepwise evolution of ∆I∗SW demonstrates that the supercurrent is controlled by opening and closing successive modes in the SQPC." (p. 4)

**Internal evidence.** Equal steps in the amplitude alongside conductance plateaus (C-03).

**Literature.** The mechanism is the established one [C-001] [C-005] [C-006].

**Alternatives.** Gate-dependent switching efficiency would not produce equal steps aligned with conductance steps.

**Standard practice.** Two independent quantities are compared. (P-10, P-11)

**Strongest reading.** The claim as written, for device A.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d, Fig. 3c
- **Summary:** Follows from the matching steps.

### C-07: Temperature dependence by mode number

**Claim (verbatim).** "The temperature dependence is particularly pronounced in the single-mode regime, where the signal is rapidly suppressed, whereas the three-mode regime appears more robust against thermal fluctuations." (p. 3, Fig. 3f)

**Internal evidence.** Read from the point positions against the printed labels, the amplitude falls from about 3.8 to 1.3 nA (mode 1, 25 to 180 mK), 7.6 to 3.9 nA (mode 2, 25 to 185 mK) and 13.2 to 9.7 nA (three modes, 25 to 200 mK): relative drops of about 65, 50 and 27 %. The ordering does not depend on which y scale is right (C-08). The last mode-1 point, at 200 mK, rises back to about the low-temperature value.

**Literature.** None.

**Alternatives.** The reference junction's switching current also falls with temperature (Fig. S9c), which can change the measured amplitudes.

**Standard practice.** Error bars and a repeated temperature sweep. (P-8, P-9)

**Strongest reading.** Between 0 and 180 mK the relative drop is largest for one mode.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Summary:** Relative ordering holds up to 180 mK.

### C-08: Amplitude falls with temperature

**Claim (verbatim).** "Consistently, ∆I∗SW decreases with increasing temperature for all three gate-voltage configurations, as shown in Fig. 3(f)." (p. 4, Fig. 3f)

**Internal evidence.** The y tick labels of Fig. 3f (0, 5, 10, 15) do not sit on the tick marks: the marks are spaced 30.5 pt and the labels about 36 pt apart in the PDF's vector content. A point on the three-mode series at low T reads 15.2 nA by the marks and 13.0 nA by the labels. Neither reading matches Fig. 3e throughout: the fit curves there give about 15.6 nA cold and 9.0 nA at 200 mK, against 15.2 to 11.3 (marks) or 13.0 to 9.7 (labels) in Fig. 3f. The three-mode series is flat from 150 to 200 mK, the values differing by about 0.02 nA, much less than the scatter in Fig. 3e; the mode-1 point at 200 mK rises from about 1.3 to 3.3 nA (label scale).

**Literature.** None.

**Alternatives.** Differences in extraction between the panels could explain the mismatch; the paper gives none.

**Standard practice.** Uncertainties on each point and one consistent axis (P-8). (P-8, P-9)

**Strongest reading.** All three series fall between 25 and 180 mK, and the Fig. 3e amplitude falls over the whole range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e,f
- **Would settle it:** A corrected axis, the extraction used for Fig. 3f, and uncertainties.
- **Summary:** Downward trend holds, but Fig. 3f has a broken axis and disagrees with Fig. 3e.

### C-09: Thermal occupation explains the temperature dependence

**Claim (verbatim).** "This behavior is consistent with thermal occupation of excited ABSs, which also reduces the amplitude and skewness of the current–phase relation (CPR)." (p. 4)

**Internal evidence.** Calculation for this review: I(φ,T) = (eΔ(T)/2ħ) τ sin φ / sqrt(1 - τ sin²(φ/2)) × tanh(E(φ)/2kB T), E = Δ(T) sqrt(1 - τ sin²(φ/2)), Δ(T) from the paper's BCS formula with Tc = 550 mK. From 7 to 200 mK the amplitude falls by 10, 12 and 16 % for τ = 0.75, 0.8, 0.9 with Δ0 = 76 µeV, and by 20, 22 and 27 % with Δ0 = 55 µeV. Fig. 3e (three modes, VG = -0.65 V) falls by about 40 % (15.6 to 9.0 nA). The direction agrees; the size is about 1.5 to 4 times too small.

**Literature.** The finite-temperature tanh factor is the standard expression [C-002].

**Alternatives.** Temperature-dependent premature switching and phase diffusion: the reference junction's mean switching current falls from 2.37 to 1.65 µA over the same range and its distribution width changes (Fig. S9c,d). A finite-length junction with lower-energy states would also be more temperature sensitive [C-009]. Neither is tested.

**Standard practice.** Compare the measured curve with the model (P-14). (P-5, P-14)

**Strongest reading.** Thermal ABS occupation acts in the observed direction and accounts for part of the drop (roughly a quarter to two thirds, depending on the gap), not all of it.

**Authors' reply and rating.** The claim is worded as 'consistent with', and p. 4 goes on to say that switching dynamics affect the measured switching current and cannot be corrected (also SI S4). No claim in the abstract or conclusions rests on the temperature mechanism, so a caveat leaves every conclusion standing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f; Fig. S9c,d; C-002
- **Would settle it:** The measured amplitude and skewness against T plotted with the finite-temperature model at the fitted τ and measured Δ.
- **Summary:** Thermal occupation acts in the observed direction but predicts a much smaller drop than measured.

### C-10: Switching current underestimates critical current

**Check.** Fig. S9 shows non-monotonic distribution widths and kinked escape rates at low temperature, which a single escape mechanism would not give. The fits tried are described and not shown; the statement is a limitation and claims no result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S9
- **Summary:** Fig. S9 behaviour is not that of simple escape.

## Group C summary

- Verdicts: 7 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
