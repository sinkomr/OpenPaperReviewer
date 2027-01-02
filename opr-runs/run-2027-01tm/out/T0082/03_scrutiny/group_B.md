# Phase 3: Group B, Phases at charge neutrality

### B-01: Three phases at n = 0

**Check.** Fig. 2a shows the sequence in all three devices. In 4L the intermediate window is only about 0.09 to 0.12 V/nm (Fig. 2c), but temperature-independent crossings are visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1f-h, 2a
- **Summary:** Insulator, low-resistance region and insulator are visible in all three line cuts; the 4L intermediate window is narrow.

### B-02: Zero-field insulator is the LAF state

**Check.** The data exclude a Chern state (no quantization) and show a transition-like upturn. The layer-antiferromagnetic spin order itself rests on earlier work [C-010], [C-011], and the wording 'can be attributed' reflects that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b, S3; C-010; C-011
- **Summary:** Consistent with the cited transport work; no spin-sensitive probe in this paper.

### B-03: Transition signature near 20 K

**Check.** Fig. 2b has the upturn near 1/20 K^-1; SI Sec. 3 quotes about 24 K. The device is not named, and the caption's range 1.5-200 K does not match data that stop at 10 K (cosmetic).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. S3c,d
- **Summary:** Fig. 2b shows a steep rise of resistance near 20 K, unlike the thermally activated field-induced insulator.

### B-04: Semimetal confirmed by two-carrier fits

**Check.** Recomputed zero-field resistivity 1/(e(n·μn + p·μp)): 4.1 kΩ (4L) and about 160 Ω (6L), matching Fig. S4. No fit uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Summary:** Two-band fits with nearly equal electron and hole densities reproduce both resistivity components.

### B-05: 6L carrier density is an order of magnitude larger

**Claim (verbatim).** "r-6LG exhibits carrier densities (~1012, comparing to 1010 in r-4LG and 1011 in r-5LG) that are approximately an order of magnitude larger and substantially lower mobilities" (SI 4, p. 21)

**Internal evidence.** Fitted densities: 2.1-2.2×10^10, 2.3-2.5×10^11, 1.70×10^12 cm^-2, so 6L/5L ≈ 7 and 5L/4L ≈ 11.

**Literature.** SI 7 of the paper itself says density falls as D rises within the semimetal phase.

**Alternatives.** The difference may partly reflect the choice of D within each window, or device-to-device disorder.

**Standard practice.** One device and one D per layer number; no uncertainties (P-3, P-12).

**Strongest reading.** At the three chosen fields the 6L device has much higher carrier density and lower mobility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Would settle it:** Two-band fits at several D in each device, compared at matched D or matched position in the semimetal window.
- **Summary:** The three fits are at different displacement fields (-0.11, -0.16, -0.256 V/nm), so layer number is not isolated.

### B-06: LPI gap grows linearly with D

**Check.** Fig. S5 supports this over the measured ranges; the Arrhenius fits and uncertainties are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5
- **Summary:** Arrhenius gaps rise close to linearly with D in 4L-6L (6L slightly curved).

### B-07: LAF critical field constant, 4L to 6L

**Claim (verbatim).** "the critical displacement field (Dc) for the layer-antiferromagnetic (LAF)-to-semimetal transitions remains constant across tetralayer to hexalayer graphene" (Abstract; Fig. 2c)

**Internal evidence.** Read from Fig. 2c: 0.092 (4L), 0.108 (5L), 0.099 (6L) V/nm, ±0.005 reading. The body says 'almost constant', which is the accurate wording.

**Literature.** Liu et al. [C-010] report the 4L zero-field gap vanishing near 0.1 V/nm, in agreement.

**Alternatives.** Gate-capacitance or hBN-thickness errors could shift individual devices by several percent; none are reported (P-4).

**Standard practice.** No uncertainties or extraction procedure beyond 'crossing points'; one 4L device.

**Strongest reading.** Dc is about 0.1 V/nm, without a trend, across these devices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. S2; C-010
- **Summary:** Read values 0.092, 0.108, 0.099 V/nm agree to about ±8 percent; three pentalayers agree, with one tetralayer.

### B-08: LPI onset field rises with layer number

**Claim (verbatim).** "the Dc for semimetal-to-layer-polarized-insulator (LPI) transition increases with layer number" (Abstract; Fig. 2c)

**Internal evidence.** Fig. 2c: 0.116, 0.217, 0.312 V/nm; Fig. S5 gap onsets agree.

**Literature.** Shi et al. [C-001] found the critical field rising with film thickness. Liu et al. [C-010] quote onset above 0.15 V/nm for 4L, higher than 0.116 here, but still below the 5L value.

**Alternatives.** None that reproduces a factor 2.7 across layer numbers.

**Standard practice.** Uncertainties shown only as error bars of unstated origin.

**Strongest reading.** The monotonic rise holds.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. S5; C-001
- **Summary:** Onsets of 0.12, 0.22 and 0.31 V/nm for 4L to 6L differ far more than any plausible device scatter.

### B-09: LAF begins at four layers

**Claim (verbatim).** "The LAF state (blue region in Fig. 2c) starts to appear from r-4LG" (Results A, p. 5; Fig. 2c,d)

**Internal evidence.** The paper measures no trilayer (Methods and SI list 4L, 5L, 6L, 8L). Fig. 2c,d nevertheless plot N = 3 with zero critical field. The introduction lists LAF insulators in rhombohedral trilayer among known states.

**Literature.** Lee et al. [C-005] (preprint read) report a 42 meV layer-antiferromagnetic gap in suspended r-3LG; Bao et al. [C-006] about 6 meV.

**Alternatives.** Screening by graphite gates and hBN can suppress the trilayer gap, which would make the statement true for this device type; the paper does not say so.

**Standard practice.** A thickness threshold needs data below it (P-5).

**Strongest reading.** In encapsulated, graphite-gated devices the trilayer point may well be zero; the paper does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d; C-005; C-006
- **Would settle it:** State the source of the N = 3 point, or measure an encapsulated trilayer under the same conditions.
- **Summary:** No trilayer data or source is given for the zero at N = 3, and suspended rhombohedral trilayers are reported insulating at zero field.

### B-10: LAF weakens above seven layers

**Check.** Shi et al. [C-001] say the zero-field gap is present in films thinner than 4 nm. The 7L and 9L points are taken from refs. 14 and 25, which the figure labels only briefly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, S2c; C-001
- **Summary:** The cited work reports the spontaneous gap only in films thinner than 4 nm; the 8L data show a narrower window.

### B-11: Critical fields reproduce across pentalayers

**Check.** Figs. 2a and S2a,b agree for 5L. Replication is shown only for 5L; the other thicknesses have one or two devices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2
- **Summary:** Three pentalayer devices show transitions near 0.1 and 0.2 V/nm.

## Group B summary

- Verdicts: 9 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-07, B-08
- Registry changes made in this phase: none
