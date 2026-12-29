# Group D: Design rules and tuning

### D-01: Fano orientation rule

**Claim (verbatim).** "its zero lies above the resonance in both the measurement and an electromagnetic simulation (Fig. 6a,b). Under strong drive it shifts by 3.1 half-linewidths while its zero stays almost fixed (Fig. 6c), and its contrast stays between −4.0 and 1.1 dB" (Design rules, Fig. 6a-d)

**Internal evidence.** Fig. 6a shows zero above resonance, 6c the shift with a fixed zero, 6d the small contrast.

**Literature.** Orientation dependence is expected from Fano bistability.

**Alternatives.** Mode 1 also has ρ = 1.40 and a different linewidth, so it is not a single-variable control; the paper says so.

**Standard practice.** A within-device control of this kind is good practice (P-4).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a-d
- **Summary:** Mode 1, with the opposite orientation, shows only a few dB of contrast despite a large shift.

### D-02: orientation alone explains the difference

**Claim (verbatim).** "At the same Kerr shift, mode 2 reaches about 20 dB. The modes also differ in coupling ratio and linewidth, but reversing only the orientation of mode 1 in the model raises its contrast to about 41 dB" (Design rules, Fig. 6e)

**Internal evidence.** Read from Fig. 6e: mode 2 data end at δ/γ ≈ 1.9 near 18 dB; no common point at 3.1. Reversed-mode-1 line (downward) is about 32 dB at 3.1 and about 41 dB only above 3.3; the upward-sweep line is about 19 dB at 3.1. The single-mode model gives about half the measured mode-2 contrast in dB at δ/γ = 1.

**Literature.** None.

**Alternatives.** Coupling ratio and linewidth differences, addressed only through the same model.

**Standard practice.** State the shift at which a model value is quoted (P-9).

**Strongest reading.** In the model, orientation raises mode 1 contrast from a few dB to tens of dB; measured mode 2 reaches about 18 dB at 1.9.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e
- **Would settle it:** Quote model values at a common measured shift and show the model against mode-2 data with fitted nonlinear parameters.
- **Summary:** Mode 2 data stop at 1.9 half-linewidths (18 dB); the reversed model reaches 41 dB only beyond mode 1's measured 3.1, and the model misses mode 2 data.

### D-03: orientation alternates between modes

**Check.** Fig. 6a,b show two modes with opposite orientation; alternation further up is in the supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Design rules (Supplementary Information not supplied)
- **Would settle it:** The missing supplementary material.
- **Summary:** Only two modes are shown.

### D-04: route to lower insertion loss

**Claim (verbatim).** "At 3 × 10^4, a value reached in NbN resonators 37, the loss limit of the same design drops to about 1.9 dB." (Design rules)

**Internal evidence.** With γi/2π = 0.17 MHz and Z rescaled to the narrower linewidth, |tb|^2λ+ = -1.9 dB. The same rescaling gives ε = -0.22, lowering the linear contrast ceiling from 45.8 to about 39 dB, so "same design" buys loss at the cost of contrast.

**Literature.** Ref. 37 reports single-photon Qi = 2.5e4 and about 3e4 at 10 mK in a 40 nm NbN nanowire resonator [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The claim as written for the loss limit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Design rules; C-004
- **Summary:** Recomputed 1.9 dB with fixed leakage; the same change moves the zero off its optimum, which the text does not mention.

### D-05: DC tuning preserves operation

**Claim (verbatim).** "The DC port shifts the Fano resonance by several linewidths while preserving its orientation and the spacing of zero and maximum (Methods), so the operating frequency can be matched to a given tone in situ." (Conclusions; Methods, Tuning)

**Internal evidence.** 38 MHz at 400 µA with loss rising to 2.6 MHz, low power only. No contrast versus current is reported in the main text.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Demonstrate the function at the tuned point (P-10).

**Strongest reading.** The linear Fano feature tunes with current; nonlinear performance at tuned points is untested, and the bonded state performs worse.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, Tuning with a direct current; Time-domain operation
- **Would settle it:** Measure CW contrast and loss at several currents.
- **Summary:** Low-power lineshape shifts are reported, but no diode operation under current; bonding the port already cut CW contrast from 53 to about 35 dB.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
