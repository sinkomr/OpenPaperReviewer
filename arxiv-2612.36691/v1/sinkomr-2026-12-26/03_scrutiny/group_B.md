# Group B: Population motion

### B-01: flow biases trajectories upstream

**Claim (verbatim).** "shear flow biases cell trajectories towards the positive x-axis." (Results, p. 2)

**Internal evidence.** Fig. 2A: ⟨vx⟩ is zero within error at low ũ and positive (mostly 0.1-0.8 µm/s) above about 10² µm/s; ⟨vy⟩ stays near zero. Fig. 3B shows Ax rising with Ay near zero.

**Literature.** None needed.

**Alternatives.** A gradient along the channel (chemical, oxygen) or a setup asymmetry: zero-flow isotropy argues against the second; flow reversal, not reported, would test both. This is a note, not a reason to lower the verdict.

**Standard practice.** P-4: the zero-flow comparison is present.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2A; paper: Fig. 1
- **Summary:** Mean vx rises from zero with ũ at both channel heights while vy stays near zero.

### B-02: tenfold faster cell

**Check.** Read from Fig. 1C: 1.15 µm/s with flow, 0.13-0.16 µm/s without, a ratio of 7-9, fairly called approximately ten. It concerns two chosen cells only; see D-05 for the generalisation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1C
- **Summary:** True of the two cells plotted: about 1.15 against 0.13-0.16 µm/s.

### B-03: instantaneous velocities

**Claim (verbatim).** "we calculate the instantaneous velocity components from successive position increments over the acquisition interval τe = 1/fec" (p. 2, Eq. 4)

**Internal evidence.** At 4x the pixel is 3.45/4 = 0.86 µm. A 1 µm/s cell moves 25 nm, or 0.029 px, per 25 ms frame. With localisation error s, the two-frame velocity noise is √2 s/τe: for s = 0.02-0.2 px (17-170 nm) that is about 1-10 µm/s. Fig. 2B confines both components within ±1 µm/s, which would need s of roughly 5 nm (0.006 px) if its width were all noise. The same figure's right panel is strongly one-sided in vx (about 87% positive by my digitisation), whereas Fig. 3B gives Ax ≤ 0.16, about 58% upstream. So Fig. 2B is probably not the same quantity as Fig. 3.

**Literature.** Arithmetic only.

**Alternatives.** Positions were smoothed, velocities averaged per trajectory or over a longer lag, or the localisation is far better than assumed.

**Standard practice.** State the filter and the localisation error (P-6, P-10).

**Strongest reading.** Mean velocities are unaffected, since summed increments give net displacement. Angular statistics and PDF widths depend on the unstated processing.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 4; paper: Fig. 2B
- **Would settle it:** The localisation error from immobilised cells, and any smoothing or averaging window.
- **Summary:** Plotted velocities are far narrower than raw 25 ms steps would plausibly give; no smoothing is stated.

### B-04: no drift at zero flow

**Check.** Fig. 2A points at the lowest ũ and the flat zero-flow distribution of Fig. 3A support it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2A
- **Summary:** Both components are zero within error at the lowest ũ.

### B-05: asymmetry parameters

**Check.** Read from Fig. 3B: Ax rises to 0.16 (58% upstream), |Ay| ≤ 0.03. The values depend on the velocity processing (B-03). The bootstrap error bars described in Methods are not visible in the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B
- **Summary:** Fig. 3B shows Ax up to 0.16 and Ay near zero; A⊥ reaches about 0.2.

### B-06: predominantly transverse with upstream bias

**Claim (verbatim).** "As the flow velocity increases, cell motion becomes predominantly transverse to the flow while maintaining a net upstream bias." (Abstract)

**Internal evidence.** Fig. 3B: A⊥ is near zero below about 400 µm/s and rises to 0.17-0.23 above 2×10³ µm/s, that is 58-62% of steps within 45° of the y axis; Ax is positive. Fig. 3A shows peaks at ±90°. 'Predominantly' here means a majority of about three in five.

**Literature.** No prior study of this was found.

**Alternatives.** Isotropic localisation noise would dilute anisotropy, not create it. Passive alignment of the cell and its antiparallel cilia by the flow could give transverse gliding with no new gait; that bears on the mechanism (D-03), not on this observation.

**Standard practice.** Number of trajectories and the processing should be stated (P-6, P-9).

**Strongest reading.** As written. Fig. 2B's narrower vy than vx at high flow would not fit this if it showed the same velocities (B-03).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A-B
- **Summary:** A⊥ rises to about 0.2 (≈60% transverse) with Ax and mean vx positive.

### B-07: velocity PDFs

**Check.** Visible in Fig. 2B. vy has a slight negative mean (about −0.05 µm/s), small against the vx shift. What velocity is binned is unclear (B-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B
- **Summary:** Fig. 2B shows this; my digitisation gives vy mean −0.05, vx mean +0.25 µm/s at high flow.

## Group B summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05, B-06
- Registry changes made in this phase: none
