# Scrutiny, group D

### D-01: Transmission modulation values

**Claim (verbatim).** "at 𝑑 = 6 mm the magnon enhances the inter-ring transmission by up to +3.1 dB and suppresses it by up to −5.2 dB, rising to +6.4 and −9.6 dB at 18 mm." (p.7)

**Internal evidence.** My colour-scale readings of Fig. 4 give about +3/−6 dB at 6 mm and +7/−9 dB at 18 mm (±1 dB), matching the text. How the magnon-free reference was formed is not stated and no uncertainty is given.

**Literature.** None needed.

**Alternatives.** Reference subtraction could add an offset; the far-field regions of Fig. 4 are near 0 dB, limiting this.

**Standard practice.** P-6.

**Strongest reading.** The stated modulation is what Fig. 4 shows.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a),(c), p.7
- **Summary:** Text values agree with the Fig. 4 colour scale.

### D-02: Why modulation grows

**Claim (verbatim).** "The modulation grows with separation for the same reason the magnon’s coupling to the lower mode does" (p.7)

**Internal evidence.** Two separations only. Using Eq. (6) with the paper's κ, g0 and J, the computed change of S12 is about +1.6/−7.4 dB at 6 mm and +1.7/−8.7 dB at 18 mm (+1.6/−7.8 and +1.7/−9.0 with in-situ ring frequencies read from Fig. S7); ±15 MHz of Jd does not change this much. The model grows in the stated direction but does not produce the measured near-doubling of the enhancement (+3.1 to +6.4) or suppression (−5.2 to −9.6).

**Literature.** None.

**Alternatives.** Changing in-situ ring frequencies or linewidths with d, or dissipative coupling, could change the lineshape contrast.

**Standard practice.** P-11, P-14.

**Strongest reading.** Modulation is larger at 18 mm than at 6 mm; mode redistribution predicts growth of the right sign but has not been shown to account for its size.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Eq. (4), Eq. (6), p.7
- **Would settle it:** Fit Eq. (6), with in-situ parameters, to S12 at several d and compare the predicted modulation.
- **Summary:** The model grows in the stated direction but reproduces little of the measured near-doubling.

### D-03: 16 dB peak-to-peak by field tuning

**Claim (verbatim).** "across which a magnon hosted on only one of them controls the transmission by up to 16 dB peak-to-peak, tuned in situ by the static field." (p.7)

**Internal evidence.** 6.4 + 9.6 = 16.0 dB adds the largest enhancement and the largest suppression anywhere in the 18 mm map. In Fig. 4(c) these lie at different frequencies (red near 6.28 GHz, blue near 6.18 GHz). Mapping the panel's colours onto its colour bar gives extrema of +7.3 and −9.5 dB and a largest range at any single frequency of about 10 dB (±1, near 6.24 GHz).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-7, P-9.

**Strongest reading.** Field tuning changes S12 at a given frequency by about 10 dB; 16 dB is the spread of extrema over different frequencies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c), p.7, p.9
- **Would settle it:** S12 against field at fixed frequencies.
- **Summary:** 16 dB combines extrema at different frequencies; about 10 dB is reachable at one frequency.

### D-04: 20 ns storage time

**Claim (verbatim).** "the magnon stores energy for 1/2𝜅 𝑚 ≈ 20 ns, against ≈ 1.3 ns for the rings. Energy entering the link near the magnon resonance is therefore held in the magnetic system long after the ring fields have decayed." (p.8)

**Internal evidence.** 1/(2κm) = 1/(4π×3.9 MHz) = 20.4 ns is the uncoupled magnon energy lifetime. Coupled to the lossy rings, the magnon-like mode decays faster. For one ring this is about (1+C)κm, C ≈ 2. My eigenvalue calculation for the two-ring model with the paper's g, κ and J and the magnon near the ring modes gives lifetimes of about 7-10 ns for J = 27-59 MHz and 14 ns for J = 108 MHz.

**Literature.** A magnon window of linewidth 2(1+C)κm in the transparency regime [C-001].

**Alternatives.** 20 ns applies when the magnon is detuned from the rings, where it also barely exchanges energy with them.

**Standard practice.** P-9, P-12.

**Strongest reading.** The bare magnon outlives the bare rings; near resonance the stored energy still outlasts the ring fields (about 1.3 ns), but by roughly 7-14 ns rather than 20 ns. The paper's comparison with 1.3 ns (p.8) therefore survives, and neither abstract nor summary uses the figure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4, p.8; C-001
- **Would settle it:** Ring-down measurement of S12 after a pulse.
- **Summary:** 20 ns is the uncoupled magnon; near resonance about 7-14 ns, still longer than the rings.

### D-05: Delay and advance values

**Claim (verbatim).** "the signal is delayed by up to 17.8 ns at 𝑑 = 18 mm, consistent with energy being held in the magnon before being passed on to ring 1. On the other, the delay becomes negative, reaching −31.9 ns." (p.8)

**Internal evidence.** Colour-scale readings of Fig. 4(d) (about +21/−34 ns, ±4 ns) agree with +17.8 and −31.9 ns. The background subtraction and derivative are not described; no uncertainty. Group delay near an antiresonance takes both signs; the positive value alone does not measure storage time.

**Literature.** None.

**Alternatives.** Phase-derivative noise near transmission minima can enlarge extrema.

**Standard practice.** P-6, P-3.

**Strongest reading.** A magnon-induced group delay and advance of tens of ns at most near these values is measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b),(d), p.8
- **Summary:** Values agree with the figure scale; processing is undescribed.

### D-06: Three orders longer than transit

**Check.** 17.8/0.06 ≈ 300 and 31.9/0.06 ≈ 530: between two and three orders of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p.8
- **Summary:** Ratios are about 300 and 530.

### D-07: Delays of tens of nanoseconds

**Check.** The largest positive delay quoted is 17.8 ns; the 31.9 ns figure is an advance. Not treated as headline: it is absent from title and abstract.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.8, p.9
- **Would settle it:** State delay and advance separately.
- **Summary:** Delay is up to about 18 ns; the larger value is an advance.

### D-08: Store and retrieve proposal

**Check.** Hedged as "this suggests". No time-domain data; an electromagnet field is not switched on ns scales here, and the lifetime near resonance is about 7-14 ns (D-04).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.8
- **Would settle it:** Pulsed transfer experiment.
- **Summary:** Outlook with no time-domain evidence.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: D-07 and C-05 set to headline no; D-07 narrowed to the delay
