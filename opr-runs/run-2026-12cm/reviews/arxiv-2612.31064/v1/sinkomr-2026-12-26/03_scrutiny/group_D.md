# Group D

### D-01: oscillation survives to 100-200 ps in ρ

**Check.** A fit to the digitized Fig. 4a gives period 10.92 ps, matching short delays, with fitted amplitude 0.04 to 0.09; Var shows no matching oscillation. The single sine explains only about a third of the variance of the trace, and fits to 25 ps windows with a free period give 9.7-11.9 ps. The amplitude is larger at 125-175 ps than at 100-125 ps, and the scatter is unexplained (B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** The same period is visible in ρ at long delay.

### D-02: complete dephasing only beyond 200 ps

**Check.** No data beyond 200 ps are shown, and ρ is not monotonic between 100 and 200 ps. The 200 ps histogram (Fig. 5a) shows a nearly uniform phase, which would suggest dephasing by then in the phase statistics, while ρ still oscillates. Where correlation vanishes entirely is not observed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 5a
- **Would settle it:** Delay scans extended until the oscillation amplitude reaches the noise floor.
- **Summary:** No measurement beyond 200 ps shows where the correlations vanish.

### D-03: decay measures the coherence time

**Claim (verbatim).** "The decrease of correlations versus delay measures the condensate’s coherence time."

**Internal evidence.** No coherence time is reported anywhere: no envelope fit, value or uncertainty. Figs. 3a,b show no resolvable decay over 50 ps; Fig. 4a shows smaller amplitude (0.04-0.09) than at 0-50 ps (0.22), but not monotonic. Only the S-state variance has a quoted scale ("order of 200 ps"), unfitted (C-07). The model adds pump noise and a factor k to reproduce dephasing (pp. 12-13; Supp. Note 3). The decay of the beat in ρ measures how long the relative phase of the two modes stays predictable (and any drift of ΔE), which need not equal either mode's coherence time.

**Literature.** Delay-dependent interferometric coherence with exponential fits is the established way to extract such times in coupled condensates [C-002].

**Alternatives.** Slow fluctuation of the splitting (reservoir noise, chopper heating) or setup drift would also damp the beat without a change in either condensate's own coherence.

**Strongest reply.** The abstract states what the decay measures, not a value; for a two-mode condensate the beat decay is the relevant coherence time, and pp. 8-9 give scales ("order of 200 ps", "beyond 200 ps"). The first scale is for the single-mode phase variance, the second is a bound read by eye, and neither is extracted from the two-mode decay.

**Standard practice.** A fitted envelope with a stated model and uncertainty, and the relation of that time to g(1) (P-2, P-8).

**Strongest reading.** Delayed correlations weaken between tens and hundreds of ps, giving an order-of-magnitude scale for the decay of the two-mode beat.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract; Figs. 3, 4a
- **Would settle it:** Envelope fit of ρ(τ) over 0 to several hundred ps, compared with g(1)(τ) of each mode.
- **Summary:** A decay is visible, but no coherence time is extracted and the beat decay is not one condensate's coherence time.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
