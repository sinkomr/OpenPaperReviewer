# Phase 3: Group E, Simulations


### E-01: Simulated resistance rises with contact width

**Check.** Fig. 5d shows the stated rise, and Fig. S5b the analogous rise to 4/3. Code and parameter files are not provided, so the result was not rerun. The SI's site count (644 622) exceeds what an 1800a × 300a rectangle holds (about 416 000).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d
- **Summary:** The plotted averages rise from about 1.07 to 1.50 h/e².


### E-02: Experimental contacts wide enough

**Claim (verbatim).** "with a normalized contact width w/lB = 56. According to the simulations in Fig. 5d, this value is sufficiently large to enable complete equilibration of the hole-type helical edge channel" (p. 6)

**Internal evidence.** 1.4 µm / 25.7 nm = 55, matching the quoted 56. The simulations are at B = 100 T (l_B = 2.6 nm) with W_c = 7 eV chosen by hand. Equilibration is set by a scattering length, which the paper does not show to scale with l_B; 56 also lies beyond the largest simulated value (about 43).

**Literature.** Equilibration lengths are material and disorder dependent [C-011].

**Alternatives.** Not applicable.

**Standard practice.** Show the threshold's dependence on W_c, V_g and B.

**Strongest reading.** In the model, equilibration is complete beyond some tens of l_B for the chosen parameters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d; Methods; SI E
- **Would settle it:** Threshold width against disorder strength and field in the simulation, tied to a measured equilibration length.
- **Summary:** The threshold in w/l_B depends on a hand-chosen disorder and doping at 100 T; it does not transfer to a device at 1 T.


### E-03: Multi-terminal simulations capture the experiment

**Claim (verbatim).** "Nevertheless, our simulations capture well the experimental observations." (SI G; Fig. S6)

**Internal evidence.** Fig. S6b at w/l_B = 5.7 and 8.5: long path about 1.52 h/e² at both (data about 1.39, ideal 1.67); adjacent about 1.02 then 0.96 (data about 1.04-1.12, ideal 0.92). The SI's statement that larger width brings the averages closer holds for the adjacent pair only.

**Literature.** Not applicable.

**Alternatives.** Backscattering in the narrow simulated channel.

**Standard practice.** More widths and error analysis (P-7).

**Strongest reading.** The simulation gives an adjacent value above and a long value below the ideal, as observed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6b
- **Would settle it:** Simulations over a wider range of widths with parameters fixed from data.
- **Summary:** Signs of the deviations are reproduced; only two widths are shown and the long-path value does not change with width.


### E-04: Contact disorder is key

**Check.** Fig. S6d against S6b: the long path moves away from 5/3; the adjacent pairs change little. The statement is about the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S6b,d
- **Summary:** Removing disorder at one contact lowers the long-path value from about 1.52 to 1.26-1.30 h/e² in the model.


## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
