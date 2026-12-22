# Group A: Framing and method

### A-01: small-signal method at a working point

**Claim (verbatim).** "As a small-signal technique operating around a working point (e.g., one-sun-equivalent illumination), IMPLS bypasses the aforementioned challenges of TRPL." (p.1, introduction)

**Internal evidence.** Linearisation about a steady state holds for the stated 10 % AC/DC ratio (S19). Interpreting the frequencies still needs a model in stacks and devices, which the paper itself shows (p.4).

**Literature.** No outside source needed.

**Alternatives.** None material.

**Standard practice.** Checklist P-7.

**Strongest reading.** A small-signal response at fixed bias gives a differential lifetime at that bias by construction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: eqs. (1)-(2); S19
- **Summary:** A small-signal response at fixed bias gives a differential lifetime at that bias by construction.

### A-02: prior perovskite IMPLS work

**Claim (verbatim).** "The few existing reports focused either on low frequencies, investigating the dynamics of mobile ions rather than charge carriers [18–20], or used a single frequency in the kHz range [21]" (p.1, introduction)

**Internal evidence.** [18] works on ionic processes at low frequencies, as cited [C-002]. [19]-[21] were not opened, and a search cannot show that no other report exists. Two searches found no earlier perovskite study of carrier lifetimes by broadband IMPLS.

**Literature.** Cited: [18]-[21]. Sources opened are in the citations table.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-7.

**Strongest reading.** One of four sources was read; [19]-[21] were not opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002
- **Would settle it:** Reading [19]-[21] in full.
- **Summary:** One of four sources was read; [19]-[21] were not opened.

### A-03: frequency range shown

**Claim (verbatim).** "we show IMPLS data spanning orders of magnitude in both frequency (up to tens of MHz) and illumination levels" (p.1, introduction)

**Internal evidence.** The axes read ω [Hz] and the fits use tau = 1/w_c, so the axis is angular frequency (the Fig. 1b top peak near 1.4e6 matches tau_c of 0.7 µs). The highest points are 5e7 to 7e7, or f of 8-11 MHz; S19 states a sweep to 50 MHz. Illumination spans more than three decades. Narrower statement: data to about 10 MHz.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-8.

**Strongest reading.** Plotted data end near 7e7 angular frequency, about 11 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3; S19
- **Would settle it:** State the plotted quantity and the highest frequency with usable signal.
- **Summary:** Plotted data end near 7e7 angular frequency, about 11 MHz.

### A-04: two shared frequencies and a third

**Claim (verbatim).** "IMPLS shows not only the same two characteristic frequencies as IMVS, but also a third one" (Abstract)

**Internal evidence.** Fig. 4c (treated cell): tau_c1 agrees except at the lowest intensities (about 2.7 against 5 µs); tau_c2 from IMPLS is 45-85 ns and from IMVS 90-145 ns, a ratio of about 1.5-2. Control cell (S16a, no text in S15): above about 0.7 suns the two IMVS constants merge near 0.19-0.25 µs, while IMPLS gives about 0.29-0.40 µs and 80-85 ns, so neither pole is shared, one sun included; fast-pole ratios reach nearly 3. The paper reports only the fast-pole deviation ('up to a factor of 2'). A third, zero-like frequency is visible as the shoulder in Re(IMPLS) (Fig. 4a). The circuit model [C-001] requires identical poles for both observables on one device. Narrower statement: IMPLS resolves three frequencies, of which the slowest pole agrees with IMVS above about 0.1 suns in the treated cell and from about 0.1 to 0.5 suns in the control.

**Literature.** Cited: [25]. Sources opened are in the citations table.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-5, P-11.

**Strongest reading.** The fast frequency differs by 1.5 to nearly 3 times; in the control cell above 0.7 suns the slow one differs too.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c; Fig. S16a; C-001
- **Would settle it:** IMVS with short, characterised cabling showing the fast pole moving onto the IMPLS value.
- **Summary:** The fast frequency differs by 1.5 to nearly 3 times; in the control cell above 0.7 suns the slow one differs too.

### A-05: circuit mapping of three unknowns

**Claim (verbatim).** "IMVS maps the three unknowns τeff , τexc , τelec onto two characteristic frequencies" (p.6)

**Internal evidence.** From S58-S61 and S70, w0/(wc1 wc2) = Rrec*Cmu and wc1+wc2 = w0 + 1/tau_exc + 1/tau_eff, which gives eqs. (9)-(11). This is a statement about the circuit model [C-001].

**Literature.** Cited: [25], [44]. Sources opened are in the citations table.

**Alternatives.** None material.

**Standard practice.** Checklist P-8.

**Strongest reading.** The algebra of S57-S74 was checked and holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S14; C-001
- **Summary:** The algebra of S57-S74 was checked and holds.

### A-06: lifetime depends on injection

**Claim (verbatim).** "The charge-carrier lifetime in halide perovskites often varies by orders of magnitude with the injection level" (Abstract)

**Internal evidence.** Fig. 1d: OAI tau_rec falls from about 18 to 1.4 µs. Differential-lifetime analysis over wide ranges is established [C-003].

**Literature.** Cited: [4]-[7]. Sources opened are in the citations table.

**Alternatives.** None material.

**Standard practice.** Checklist P-7.

**Strongest reading.** The paper's OAI film shows more than a tenfold change.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-003
- **Summary:** The paper's OAI film shows more than a tenfold change.

### A-07: lifetime at a set injection level

**Claim (verbatim).** "Carried out under operating conditions, it yields the lifetime at a specific injection level, e.g., one-sun-equivalent illumination." (Abstract)

**Internal evidence.** The steady bias sets the injection level and for films a single pole gives the differential lifetime. 'Operating conditions' means steady illumination at open circuit, not the maximum-power point. The device extraction is judged in D-05.

**Literature.** No outside source needed.

**Alternatives.** None material.

**Standard practice.** Checklist P-7.

**Strongest reading.** Holds directly for films; for devices it is at open circuit and model-based (D-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; p.2
- **Summary:** Holds directly for films; for devices it is at open circuit and model-based (D-05).

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
