# Scrutiny, group D: XPCS two-time analysis

### D-01: no dynamics at 98 Gy/s

**Claim (verbatim).** "At 98 Gy/s the matrix, as well as the extracted cuts, look flat with no visible decay. This indicates a stable sample with no observable dynamics" (Results, p6; Fig. 4)

**Internal evidence.** Cuts scatter by about 0.01 in C (vector, standard deviation below 30 s delay), a few per cent of a contrast near 0.17, and extend to 700 s, not 1000 s. The same spot series shows rising SAXS intensity (C-02).

**Literature.** None needed.

**Alternatives.** Dynamics slower than the window, or faster than 1 s.

**Standard practice.** State the smallest detectable decay (P-12).

**Strongest reading.** No decay larger than the noise between 1 and 700 s; this does not show the sample is unchanged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Rebinned or q-averaged g2 with error bars.
- **Summary:** No decay is visible, but the noise hides decays below about 0.01 and the cuts stop at 700 s or earlier.

### D-02: fast decay at 409 Gy/s

**Claim (verbatim).** "Here, an initial fast decay with a relaxation time in the range of seconds is observed." (Results, p6; Fig. 4)

**Internal evidence.** Vector values at 409 Gy/s: (legend markers excluded) t_w = 10 s: 1.170 (Δt 1-3 s), 1.168 (8-12), 1.167 (28-33); t_w = 300 s: 1.184, 1.180, 1.183; t_w = 500 s: 1.184, 1.184, 1.179. No seconds-scale decay appears in any shown cut, and no fit gives the quoted time.

**Literature.** None needed.

**Alternatives.** A narrow ridge on the diagonal in the map may exist at other waiting times; it is not plotted or fitted.

**Standard practice.** Show the cut and fit that give the relaxation time (P-5).

**Defence.** A fast decay at 1704 Gy/s is fitted in Fig. 5A-B (p7), so the abstract's "initial fast process" does not rest on this sentence; only the 409 Gy/s statement needs correcting.

**Strongest reading.** Slow loss of correlation of about 0.01 over hundreds of seconds.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** The cut at the waiting time where the fast decay is claimed, with its fit.
- **Summary:** The plotted 409 Gy/s cuts show no seconds-scale decay; they are flat to within 0.005 from 1 to 30 s.

### D-03: oscillations at 409 Gy/s

**Check.** The map shows stripes; the plotted cuts show only weak modulation. No period is extracted (P-14).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Stripes parallel to the diagonal are visible from about 100 s in the 409 Gy/s map.

### D-04: slow-down in first 100 s at 835 Gy/s

**Claim (verbatim).** "Increasing the dose rate further to 835 Gy/s, the behavior throughout the measurement becomes even more heterogeneous, with a slow-down of the relaxation during the first 100 s." (Results, p6; Fig. 4)

**Internal evidence.** C at Δt = 100 s (vector): 1.136 (t_w = 10 s), 1.116 (300), 1.117 (500), 1.137 (700): correlation is lost faster at 300 s than at 10 s. This follows the first 100 s and so does not test the claim; the paper itself reports a "drastic change" at that point. The same paragraph says the map "first gets narrow (acceleration) and then the funnel opens up". No cut between 10 and 300 s is shown to support a slow-down in the first 100 s (P-6).

**Literature.** None needed.

**Alternatives.** The map may briefly broaden between 0 and 100 s; the diagonal there is weakly resolved.

**Standard practice.** Fitted relaxation time against waiting time.

**Defence.** The faster loss at 300 s is the "drastic change" the text describes next (p6). The overall conclusion is carried by D-05; this sentence needs data or removal.

**Strongest reading.** At 835 Gy/s the dynamics are heterogeneous and change over the measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: p6
- **Would settle it:** Relaxation time against t_w for the 835 Gy/s data.
- **Summary:** The dynamics are strongly heterogeneous, but no cut or fit shows a slow-down within the first 100 s.

### D-05: fast then overall slow-down

**Claim (verbatim).** "a complex dynamical behavior is observed, consisting of an initial fast process, followed by an overall slow-down during the restructuring process." (Abstract)

**Internal evidence.** At 835 Gy/s correlation is longer-lived at t_w = 700 s than at 300 s (D-04). At 1704 Gy/s the fitted slow time falls from 4250 to 3360 s (Fig. 5C), the text says the dynamics end by "gradually speeding up again" (p7), and the Summary says they "slow down during the first 100 s and subsequently speed up again". The cuts at 1704 Gy/s differ little (C at 300 s: 1.138, 1.146, 1.143, 1.140). The 409 Gy/s fast process is not shown (D-02). The Summary also speaks of "an overall dynamic slow-down" (P-6, P-8).

**Literature.** None needed.

**Alternatives.** Changes in contrast, intensity or flow can mimic acceleration or slow-down (P-12).

**Standard practice.** One relaxation-time against t_w plot for all rates.

**Strongest reading.** Above the lowest rates the two-time maps evolve non-monotonically, differently at each rate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: Fig. 5C; paper: Summary, p8
- **Would settle it:** Relaxation times against t_w and dose for 409, 835 and 1704 Gy/s with one fit model.
- **Summary:** Dynamics are complex, but an overall slow-down is not shown at the highest rate, where the slow time falls.

### D-06: oscillations from multiple populations

**Claim (verbatim).** "The two-time correlation functions exhibit an oscillatory behavior related to the development of multiple dynamic populations in the polymer network." (Abstract)

**Internal evidence.** Stripes and oscillating cuts are visible at 409 and 835 Gy/s. No frequency, q dependence or second-component fit is given (P-14).

**Literature.** Heterodyne mixing of a moving and a static component explains such oscillations [C-002]; relative motion in sheared suspensions does too [C-003]. Neither is about beam-damaged hydrogels.

**Alternatives.** The static or moving partner may be window scattering, gas bubbles, bulk flow or spot-scale drift (P-12).

**Standard practice.** Show that the oscillation frequency follows q.v, and measure a static reference.

**Strongest reading.** At the higher rates more than one scattering component with relative motion probably contributes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: p6; C-002; C-003
- **Would settle it:** Oscillation frequency against q and azimuth, and the same analysis on an empty cell and water.
- **Summary:** Oscillations are seen and heterodyning is a sound explanation, but polymer populations are not shown to cause it.

### D-07: 1704 Gy/s description

**Claim (verbatim).** "an initially fast decay is observed that slows down, developing oscillations at t < 200 s, similar to the measurement at 409 Gy/s (see SI)" (Results, p7)

**Internal evidence.** The 1704 Gy/s cuts are smooth; no SI was supplied.

**Literature.** None needed.

**Alternatives.** Not assessable.

**Standard practice.** Show the data (P-7).

**Strongest reading.** A small slow-down then speed-up is consistent with the cuts.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** The supplementary figure.
- **Summary:** The oscillations are not visible in Fig. 4 and the SI cited for them is absent.

### D-08: slow-down means permanent structures

**Claim (verbatim).** "A general slowing down indicates an inhibition of the transient binding and a formation of more permanent structures." (Results, p7)

**Internal evidence.** The premise is not general (D-05). No measurement probes metal-ligand exchange.

**Literature.** None cited.

**Alternatives.** Slower motion also follows from higher concentration, loss of flow or lower bubble activity (P-4).

**Standard practice.** Rheology or spectroscopy of irradiated gel.

**Strongest reading.** Permanent crosslinking by radiation is a plausible hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5C; paper: p7
- **Would settle it:** Rheology or swelling and dissolution tests on irradiated material.
- **Summary:** No binding or structural permanence is measured, and at 1704 Gy/s the slow time falls.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
