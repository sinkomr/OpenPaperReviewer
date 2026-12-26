# Scrutiny, group B: Q and resonance frequency against flux bias

### B-01: Q depends on flux bias

**Claim (verbatim).** "We find that Q depends on the SQUID flux-bias point, increasing near the shallow-slope point of the SQUID modulation curve and decreasing near the steep-slope point" (Abstract; Sec. III A)

**Internal evidence.** Fig. 3: Q = 1.99e6 near the shallow-slope maximum (Φ ≈ 0.33) and 1.51–1.55e6 near the steep-slope maximum (Φ ≈ 0), with point-to-point scatter of about 0.01e6 away from the low-gain gaps. Periodicity was checked over 2 Φ0 (not shown). Fig. 5 reproduces the ordering.

**Literature.** [23] reports flux-periodic resistive and reactive changes from the same kind of SQUID [C-003].

**Alternatives.** A thermal or time drift during the sweep would not be periodic in feedback flux. Gain-dependent ringdown fitting bias is possible but the independent noise-peak fits give the same ordering.

**Standard practice.** The unbiased measurement serves as the control (P-4).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** A smooth, periodic 27 % peak-to-peak modulation of Q far above the point scatter, repeated in the noise-peak fits.

### B-02: Consistency with earlier damping observations

**Check.** [23] (read in full, preprint copy) measures SQUID-induced changes in resonator resistance and inductance that are periodic in flux [C-003]. Its text does not state which slope damps more, so the agreement established is that SQUIDs damp a coupled resonator in a flux-periodic way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [23] reports flux-periodic SQUID-induced resistance on resonators; the slope-resolved sign is not stated in the text read.

### B-03: Range and reduction of net dissipation

**Check.** Q = 1.99e6 against Q0 = (1.79 ± 0.09)e6 is a 2.2σ excess, and Q0 is taken through a separate room-temperature loop (P-13). The flux-dependent change in dissipation is well established; that it falls below the unbiased dissipation is likely but not settled. Negative dynamic resistance from output-to-input feedback is a known route [C-008].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 3, Fig. 1 caption
- **Would settle it:** Repeat Q0 through the same readout path, or measure it at the zero-gain bias points with the same chain.
- **Summary:** Q exceeds the unbiased value by 2.2 standard uncertainties of that value, which was measured through a different loop.

### B-04: Sizes of the fractional changes

**Check.** δQ = Q − Q0 ranges from −0.28e6 to +0.20e6, so max |δQ|/Q0 = 0.16; 0.27 is the peak-to-peak range divided by Q0, but the appendix calls 0.3 the largest deviation. fr in Fig. 3 lies 0.28–0.38 Hz below fr,0 = 248552.219 Hz, so |δfr|/fr,0 = 1.1–1.5e-6; 2e-7 is about half the peak-to-peak variation (4.2e-7) over fr,0. The ordering δfr/fr,0 ≪ δQ/Q0, which the approximation needs, still holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 3
- **Would settle it:** Correct the two numbers and say whether they are deviations or ranges.
- **Summary:** Against Q0 and fr,0 as defined, the largest |δQ|/Q0 is 0.16 and |δfr|/fr,0 is 1.1-1.5e-6.

### B-05: Resonance frequency variation

**Check.** Plotted points run from 248551.840 to 248551.944 Hz, 104 ± 4 mHz (smoothed curve about 91 mHz). The minimum is at Φ ≈ 0.08–0.10, near the |dV/dΦ| minimum at 0.12. The frequency dependence itself is clear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** State how 111 mHz was obtained (for example from the unshown second period).
- **Summary:** The plotted points span 104 ± 4 mHz and the minimum sits near Φ = 0.09, close to the gain minimum at 0.12.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05
- Registry changes made in this phase: none
