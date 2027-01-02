# Phase 3: group D

### D-01: early oscillations

**Check.** Fig. 4(a) shows about 50 ps periods decaying over about 1 ns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** Read from Fig. 4(a).

### D-02: residual at negative delay

**Check.** An enlarged crop of Fig. 4(a) shows a small ripple on the pre-pulse offset. The model sets all amplitudes to zero before the pump (eqs. S13-S15), so it omits accumulation from the pulse train.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Summary:** Ripple visible before time zero.

### D-03: two magnon branches

**Check.** Both branches are visible in Fig. 4(b); Fig. S2(a) gives a separation of 2.2 to 2.4 GHz. The origin of the lower branch is not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); Fig. S2(a)
- **Summary:** Visible in Fig. 4(b).

### D-04: phonon signal enhanced at the crossing

**Claim (verbatim).** "At a field of 1.35 T, the magnon and phonon modes are tuned in resonance, and we observe a clear increase in the phonon ASD." (p. 5, Figs. 4(c,d), 5(b))

**Internal evidence.** Fig. 4(d) shows the 16.8 GHz line brightest near 1.3-1.36 T. Fig. 5(b) rises from about 2-7 (arbitrary reading error 1) at detunings below -1 GHz to about 41 near zero. Fig. 4(c) shows the same qualitatively.

**Literature.** No outside source needed for the observation.

**Alternatives.** A field-dependent optical response could shape the envelope (see E-06); it does not remove the observation.

**Standard practice.** P-6: the far-detuned fields act as an internal comparison. P-18, P-20: one sample, one sweep, no repeat or noise estimate. The sharp second peak at +2.7 GHz has no repeat.

**Strongest reading.** In one device the phonon-frequency amplitude is several times larger when the magnon is near the phonon than at the detuned ends of the sweep.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4(c,d), 5(b)
- **Summary:** The enhancement is plain in the data.

### D-05: asymmetry in the 1.9-3.8 ns window

**Check.** Fig. 4(c) is noisy, but the line is visible below 1.35 T and hardly above 1.4 T; Fig. 5(b) shows the same asymmetry at later delays.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(c), 5(b)
- **Summary:** Visible, and repeated in the later window.

### D-06: linewidth and lifetime

**Check.** sqrt(3)/(pi x 0.5 GHz) = 1.10 ns, so the arithmetic holds. But a rectangular 1.8 ns window broadens a 1 ns decay to about 0.76 GHz FWHM (reviewer calculation), so 0.5 GHz cannot be the raw window linewidth; Fig. S2(b) gives 0.40 GHz at 1 T and 0.68 GHz at 1.3 T, amplitude times 2/gamma = 0.80 and 0.47 ns. The extraction behind 0.5 GHz is not described.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. S2(b)
- **Would settle it:** The fitted linewidth and its uncertainty at a stated field, with the window accounted for.
- **Summary:** The lifetime is of order 0.5 to 1 ns and depends on field.

### D-07: late magnon amplitude argued to exceed single decay

**Claim (verbatim).** "This factor being much higher than expected from the lifetime extracted in stage (III) hints at a much longer second decay constant of the magnon." (p. 5–6)

**Internal evidence.** With the ASD as a time integral (eq. S46; units microvolt per GHz), a single exponential with tau = 1 ns gives a window-b to window-d ratio of 0.755/0.0224 = 34, close to the observed 40, so with the quoted lifetime the factor shows no excess. The result is very sensitive to tau: 0.9 ns gives 53, 0.8 ns gives 91. The linewidths in Fig. S2(b) (0.40 GHz at 1 T, 0.74 GHz near resonance) imply 0.8 ns or less, and then a ratio of 40 does mean excess late signal. Fig. S3 and the faint branches in Fig. 4(d) also show magnon signal at long delay.

**Literature.** None needed.

**Alternatives.** The field at which 40 was read and any normalisation by window length are not stated.

**Standard practice.** P-15.

**Strongest reading.** A long-lived magnon component exists (Figs. 4(d), S3); the factor of 40 shows it only if the early lifetime is below the quoted 1 ns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: eq. (S46), Figs. 4(b,d), S2(b), S3, p. 5
- **Would settle it:** A semilog plot of the magnon-line amplitude against delay at one field.
- **Summary:** The second component is visible, but 40 against 1 ns does not itself show it.

### D-08: blueshifting long-lived line

**Check.** In Fig. S3 a faint line at 18.6 to 19 GHz appears from about 6 ns. It is at the edge of visibility, one field is shown, and it strengthens toward 9.5 ns rather than decaying, which is not discussed. The cause is offered as "likely" thermal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. S3
- **Would settle it:** Line-centre fits against delay at several fields, with a logarithmic colour scale.
- **Summary:** A faint late line exists; its shift and origin are weakly shown.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-07
- Registry changes made in this phase: none
