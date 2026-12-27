# Phase 3: Group B, Reliability

### B-01: Retention over 10^5 s

**Claim (verbatim).** "different polarization states can be retained for over 105 s without any degradation as seen in Fig. 6 a)" (p. 8, Fig. 6a)

**Internal evidence.** The last plotted points in Fig. 6a sit near 6×10⁴ s (log axis: 249 px per decade, last point 1.8 decades above 10³ s; about ±10 %), not beyond 10⁵ s. The lines run to the plot edge without data. The traces are flat up to the last point. The 3 V states sit at ±24 µC/cm², which matches the 300 K wake-up loop (Fig. 5a), not the ±16 µC/cm² of the 4 K wake-up loops (Figs. 3b, 5a); the wake-up condition is not stated.

**Literature.** Not needed.

**Alternatives.** A plotting offset or axis mislabel; the figure as printed shows about 6×10⁴ s.

**Standard practice.** Retention to the quoted time, or an extrapolation labelled as such, with the wake-up condition (P-17).

**Strongest reading.** No visible loss of the two written states up to about 6×10⁴ s at 4 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Would settle it:** The retention table with times.
- **Summary:** Data end near 6×10⁴ s.

### B-02: Endurance beyond 10^9, degradation below 8 %

**Claim (verbatim).** "these multibit FeCAPs exhibit endurance beyond 109 cycles with polarization degradation below 8%" (Abstract; p. 8, Fig. 7a)

**Internal evidence.** Fig. 7a shows 4 K polarization with no loss up to 10⁹. Read at 600 dpi the values go from about +8.8/−8.8 to +9.4/−10.4 µC/cm² (±0.3): no decrease, so the abstract's 'degradation below 8%' is met as a bound on loss. The text's 'ΔPr < 8%' is not met as a bound on change: about +7 % on one branch and +18 % on the other. The stress amplitude is 2 V in the caption, where Pr is about half the 3 V value (Fig. 3), so the 'multibit' full range is not what was stressed. The caption states 2 V, but the abstract does not and the text says 3 V, which is why the limitation counts. The data end at 10⁹; 'beyond' is not shown. One trace, device count unstated. The abstract does not say that the figure is at 4 K, while at 300 K the same figure shows breakdown near 10⁷.

**Literature.** Not needed.

**Alternatives.** The late rise, mostly on the negative branch, could be growing leakage or imprint entering the PUND integral (P-16).

**Standard practice.** Several devices, stress at the operating voltage, leakage check after stress (P-12, P-16).

**Strongest reading.** One device at 4 K loses no switched polarization over 10⁹ cycles of 2 V, 100 kHz stress.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a and caption; paper: p. 8
- **Would settle it:** Endurance at 3 V on several devices with leakage measured before and after.
- **Summary:** No loss at 2 V partial switching; one branch changes by about 18 %.

### B-03: Multilevel integrity preserved

**Claim (verbatim).** "preserving multilevel integrity" (Abstract)

**Internal evidence.** The abstract ties multilevel integrity to endurance beyond 10⁹. Intermediate states are tracked only to 10⁶ cycles (Fig. 7b). After 10⁸ cycles the 4 K level curve shifts (Fig. 7d; the caption says 'linearity is influenced'), and the simulated 4 K error probability rises from about 0.5 to 9 % (4×4), 0.7 to 24.3 % (4×8), 26 to 62.5 % (4×16) and 22 to 53 % (8×8) (Fig. 8b). No state distributions are shown at or beyond 10⁹.

**Literature.** Not needed.

**Alternatives.** Part of the error increase could be a correctable level shift if decision boundaries were recalibrated; this is not tested.

**Standard practice.** State distributions after the quoted cycle count (P-16).

**Strongest reading.** Level means stay put to 10⁶ cycles at 4 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7b; paper: Fig. 8b
- **Would settle it:** State means and σ, and the multiplication error, after 10⁹ cycles.
- **Summary:** Error rises many-fold after 10⁸ cycles.

### B-04: Endurance cycling at 3 V

**Claim (verbatim).** "Endurance at 4 K is beyond 109 (Fig. 7a)) when cycled with 3 V pulses with 100 kHz frequency" (p. 8)

**Internal evidence.** The Fig. 7 caption says panel a used 2 V. The plotted Pr of about 9 µC/cm² matches 2 V switching (Fig. 3c gives 2Pr ≈ 16 µC/cm² at 2 V), not 3 V (2Pr ≈ 33). The text's 3 V therefore disagrees with its own figure.

**Literature.** Not needed.

**Alternatives.** Stress at 3 V with readout at 2 V would reconcile the two; the Experimental section does not say so.

**Standard practice.** One stress and read condition stated once (P-16).

**Strongest reading.** The 10⁹ result refers to 2 V.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 caption; paper: Figs. 3b, 7a
- **Would settle it:** A statement of stress and read amplitudes.
- **Summary:** Caption and plotted values indicate 2 V.

### B-05: Hard breakdown at 300 K near 10^7

**Check.** Fig. 7a shows both 300 K branches diverging between 5×10⁶ and 2×10⁷. Figs. 7c and 8 use 300 K data 'fatigued 1E7', so those presumably come from a device that had not yet broken down; the paper does not say.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Divergence is visible in Fig. 7a.

### B-06: Intermediate states show no fatigue

**Claim (verbatim).** "Intermediate states endurance tested at 4 K also show absence of fatigue (Fig. 7 b)." (p. 8, Fig. 7b)

**Internal evidence.** Fig. 7b shows flat intermediate levels, but only to 10⁶ cycles, three decades short of the 10⁹ quoted beside it. The sentence does not give the range.

**Literature.** Not needed.

**Alternatives.** Fatigue onset after 10⁶ is not excluded; Fig. 7d shows a shift by 10⁸.

**Standard practice.** State the cycle range.

**Strongest reading.** No fatigue of intermediate levels up to 10⁶ cycles at 4 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7b
- **Would settle it:** Extend Fig. 7b to 10⁹.
- **Summary:** Tested only to 10⁶.

### B-07: 4 K linearity constant under cycling

**Claim (verbatim).** "the linearity remains constant over 107 pulsing cycles of the programming voltage at 4 K (Fig. 7 d))" (p. 9)

**Internal evidence.** The text says 10⁷; the legend and caption say 10⁸. The caption says 'No significant degradation ... but linearity is influenced'. In Fig. 7d the after-cycling curve is visibly shifted and more bowed than the wake-up curve, and in Fig. 8b the 4 K linearity score falls by 0.66–1.17 points while the error probability rises many-fold.

**Literature.** Not needed.

**Alternatives.** Cycling to 10⁷ might leave linearity unchanged; no 10⁷ data at 4 K are plotted.

**Standard practice.** Linearity against cycle count (P-16).

**Strongest reading.** At 4 K the level curve changes much less after 10⁸ cycles than the 300 K curve does after 10⁷, and the linearity score falls by about 1 point. The caption itself says linearity is influenced, so correcting 'constant' leaves the fatigue-mitigation conclusion standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 caption; paper: Figs. 7d, 8b
- **Would settle it:** Linearity score against cycle number at both temperatures.
- **Summary:** Linearity changes slightly; the caption says so.

### B-08: CIM and HDC resilient to fatigue at 4 K

**Claim (verbatim).** "Unlike the performance at 300 K, HDC and CIM at 4 K remains resilient to electric-field-cycling-induced fatigue" (Abstract)

**Internal evidence.** For CIM, 4 K wake-up values are far better than 300 K and linearity and R² drop less with cycling (about 1 point against 2–5). Error probability, however, rises from about 0.7 to 24.3 % for 4×8 and 22 to 53 % for 8×8 at 4 K (Fig. 8b), and the increase is larger at 4 K than at 300 K for 4×16 (36.5 against 13.2 points) and 8×8 (30.6 against 11.9). Those configurations start higher at 300 K and have less room to rise. So 'CIM remains resilient' does not stand for error probability, the headline metric. For HDC, the 4 K accuracy does not fall after cycling (Fig. 9c).

**Literature.** Not needed.

**Alternatives.** The cycle counts differ (10⁸ at 4 K, 10⁷ at 300 K), which works against the 4 K case; the 300 K device also breaks down near 10⁷ (Fig. 7a). The same 2 V stress switches about ±9 µC/cm² at 4 K against ±21 µC/cm² at 300 K (Fig. 7a), so less switched charge, not only temperature, could explain part of the difference.

**Standard practice.** Same cycle count at both temperatures, several devices (P-7, P-12).

**Strongest reading.** 4 K operation after 10⁸ cycles is still better than 300 K right after wake-up in error probability and linearity; simulated HDC accuracy does not fall.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8b; paper: Fig. 9c
- **Would settle it:** Error probability against cycle number on several devices at both temperatures.
- **Summary:** 4 K error probability grows from under 1 % to about 24 % after cycling.

### B-09: Vacancy freeze-out mechanism

**Claim (verbatim).** "cooling down leads to freeze-out of thermal activation energy making oxygen vacancy redistribution much more difficult" (p. 9)

**Internal evidence.** The only measurement offered is lower leakage (Fig. 4c), which shows that conduction is thermally activated, not that vacancies stop moving. The paragraph ends in an unfinished sentence ('In the current experiments, we see that').

**Literature.** The fatigue study cited as [20] was read only as an abstract, which names fatigue and recovery mechanisms but does not settle this wording [C-010].

**Alternatives.** Less switched charge at 2 V, slower domain kinetics or reduced charge injection could also reduce fatigue; none is tested.

**Standard practice.** Temperature-dependent defect spectroscopy or fatigue-recovery tests (P-8).

**Strongest reading.** Reduced vacancy motion is a plausible hypothesis for the reduced fatigue.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Fatigue rate and leakage activation energy against temperature.
- **Summary:** Leakage reduction alone does not show vacancy immobility.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
