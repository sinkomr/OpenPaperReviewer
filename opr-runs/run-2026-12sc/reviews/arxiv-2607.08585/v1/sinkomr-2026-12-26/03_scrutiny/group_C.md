# Group C

### C-01: telegraph noise in V(t)

**Check.** Figs. 3(b) and 5(b) show two-level switching with two segment types. Switching levels agree with the V–I branches, and the pattern of Fig. 2 ties it to the field region where a flux offset matters. Attribution to vortices rests on A-01 and A-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), 5(b); C-001
- **Summary:** Telegraph switching is shown; the vortex attribution is consistent with the sensor evidence.

### C-02: distant-vortex timescale

**Claim (verbatim).** "a distant quasi-stationary vortex (timescale ∼ 10³ s) slowly modifies the energy landscape" (Sec. IV A)

**Internal evidence.** In Fig. 3(b) segments change at about 95, 445, 765 and 965 s: durations of 200–350 s. Fig. 5(b) has a silent stretch of at least 150 s. No histogram of segment durations is given.

**Literature.** Ref. [47] quotes switching segments of order 100 s and silent ones of order 1000 s at 100 mK [C-002].

**Alternatives.** —

**Standard practice.** P-8.

**Strongest reading.** The slow timescale is of order 10² to 10³ s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); C-002
- **Would settle it:** Distribution of segment durations at each temperature.
- **Summary:** The 7 mK trace shows a few hundred seconds.

### C-03: trapped vortices modulate fast fluctuations

**Claim (verbatim).** "Measurements of Ic (B) and V (t) are interpreted in terms of multi-vortex processes where fast vortex fluctuations in the leads are modulated by quasi-stationary vortices trapped in the leads." (Abstract)

**Internal evidence.** Two segment types have exit and entry rates differing by about 12 and 60 times (Fig. 3(c)) and dissipation levels differing by about 0.2 µV. The slow object is never observed separately: its position is not fitted and no jump of the Fraunhofer pattern is tied to its arrival.

**Literature.** Ref. [46] shows quasi-stationary vortex shifts with strong leads [C-001]; Ref. [47] offers the same reading and defers detail [C-002].

**Alternatives.** A slow two-state change that moves the effective field or barrier: a charge trap or gate fluctuator, or a rearrangement in the twist-angle disorder. Junction metastability is argued against (Sec. II A, Sec. IV A; C-06). The others are not tested.

**Standard practice.** P-5, P-11: a field-cooling or field-sweep history test, or fitting the V level to a specific vortex position, is absent.

**Strongest reading.** Two slowly alternating states have different fast-switching rates and voltages. A trapped distant vortex is a plausible cause, consistent with the sign of V(B) and with quasi-stationary vortices seen with strong leads. The abstract words it as an interpretation; Sec. VI states "The latter control the former" without that hedge.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4(b), 5; C-002
- **Would settle it:** Track the slow state against field history or cooldown, or show that a single vortex position reproduces both the voltage step and the rate change.
- **Summary:** Two slow states are shown; their identification as trapped vortices is not tested.

### C-04: level assignment and its reversal

**Claim (verbatim).** "At this low temperature, we have B∗ < B0, see Fig. 2(f), and we associate the superconducting state with the presence of a vortex in the leads" (Sec. IV A)

**Internal evidence.** B* = 2 mT lies below B0 = 2.13 mT at 7 mK and above it above about 45 mK. The extracted rates carry on smoothly across the reversal: Snv(slow) 28.9 at 40 mK and 28.8 at 50 mK; Sv(slow) 26.4 at 40 mK and 26.1 at 55 mK. A wrong assignment would swap entry and exit rates, which differ by a factor of several.

**Literature.** —

**Alternatives.** A fixed assignment at all T would put a jump in the rates at 45 mK.

**Standard practice.** P-4: the reversal acts as a consistency test.

**Strongest reading.** The assignment is supported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2(f), 6
- **Summary:** Rates are continuous across the reversal.

### C-05: cyan level as distant vortex

**Claim (verbatim).** "we associate the state with the higher dissipation (cyan in Fig. 3(b)) with the presence of a distant vortex." (Sec. IV A)

**Internal evidence.** Fig. 4(b) gives a negative slope at 2 mT. But V(4 nA) at 2.0 mT is 0.74 µV in Fig. 4, while the pristine level at B* = 2 mT in Fig. 3 is about 1.2 µV, which Fig. 4 reaches near 1.8 mT. The paper does not mention the difference. The slope between 1.8 and 2.0 mT is still negative, so the sign argument survives at the sampled resolution.

**Literature.** —

**Alternatives.** A field offset from flux history, or different trapped-vortex background between the two data sets.

**Standard practice.** P-8.

**Strongest reading.** A small reduction of the effective field would raise the voltage, as argued.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), (b); Fig. 4
- **Would settle it:** State the field history of both data sets and show V(B) taken in the same cooldown and state as the time traces.
- **Summary:** Sign argument holds; the calibration curve does not match the trace levels.

### C-06: two dissipative levels against junction metastability

**Check.** With the short-junction estimate (A-04), two distinct dissipative voltages are not what a single static junction current pattern gives. A long junction with different fluxon states could also differ in dissipation, so this is supporting rather than decisive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II A, Fig. 3(b)
- **Summary:** Consistent with the short-junction estimate, which carries most of the weight.

### C-07: timescale separation allows analysis

**Claim (verbatim).** "The different timescales associated with these processes allow for their disentangling and quantitative analysis." (Abstract)

**Internal evidence.** Fig. 3(c) shows two clusters separated by one to two orders of magnitude in both coordinates; the fitted inverse rates pass through them. Fig. 6 rates vary smoothly.

**Literature.** Digitisation follows [57]; not opened.

**Alternatives.** Manual histogram adjustments (App. C) could bias rates; size not reported.

**Standard practice.** P-6, P-10: event counts not given.

**Strongest reading.** The processes separate well enough to assign rates.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c), (d)
- **Summary:** Clusters are clearly separated.

### C-08: bandwidth correction

**Claim (verbatim).** "This adjustment recovers the events lost at short waiting times, ensuring the decay rates accurately reflect the intrinsic vortex dynamics." (App. C)

**Internal evidence.** Eqs. (C2), (C3) invert Γ* = Γ Γdet/(Γdet + Γv + Γnv), a relation for mean dwell times. The rates come from slopes of histograms. Ref. [70], Eq. (3), gives a different expression for the long-time exponential tail rate; when the other rate is negligible the tail rate equals the true rate and needs no factor [C-004]. For Γv(fast) = 334 Hz at 95 mK the factor applied is 334/Γ* = 1 + 334/1098 = 1.30 (Γ* = 256 Hz).

**Literature.** [C-004], read as arXiv v2.

**Alternatives.** If the authors corrected mean dwell times, or fitted including the short bins where detection delay shapes the histogram, the factor may be appropriate. The text does not say.

**Standard practice.** P-12.

**Strongest reading.** The correction is small (below 3 per cent at 85 mK and below) and changes only the fastest points: 10 per cent at 90 mK, up to 30 per cent at 95 mK. Without it, U from the 85–95 mK orange points would be about 1.8 K instead of 2.0 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. C; C-004
- **Would settle it:** State which dwell-time statistic the correction was applied to, or apply Naaman and Aumentado Eq. (3) and compare.
- **Summary:** Formula matches mean dwell times, while rates come from histogram fits.

### C-09: detection rate against filter limit

**Claim (verbatim).** "Across multiple temperatures, we find Γdet = 1098(93) Hz, consistent with the setup's expected 1100 Hz limit." (App. C)

**Internal evidence.** Γdet is an exponential rate (s^-1); 1.1 kHz is a filter cutoff frequency. A single-pole filter at cutoff f has rate 2πf: 6900 s^-1 for 1.1 kHz and 1260 s^-1 for the 200 Hz low-pass that App. C applies before digitisation. The measured 1100 s^-1 is close to what the 200 Hz filter would give.

**Literature.** [C-004] treats Γdet as the response of filter and algorithm together.

**Alternatives.** Second-order filter shape changes the factor somewhat; not the factor of about six.

**Standard practice.** P-13.

**Strongest reading.** Γdet was measured from the data and can be used as measured; the agreement with 1100 Hz is not the check it is presented as, and the resolution is set near 200 Hz, not 1.1 kHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B, App. C; C-004
- **Would settle it:** Show the averaged transition with and without the digital filter.
- **Summary:** Compares a rate with a cutoff frequency and omits the 200 Hz filter.

### C-10: silent segments above 100 mK

**Check.** Fig. 5(b) shows none; Γv(fast) reaches 334 Hz at 95 mK and rises about threefold per 5 mK, so it passes the detection rate near 100 mK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown and consistent with the rate trend.

## Group C summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-07
- Registry changes made in this phase: none
