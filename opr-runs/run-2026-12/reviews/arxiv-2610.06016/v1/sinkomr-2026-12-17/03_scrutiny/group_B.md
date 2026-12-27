# Group B: The two third-harmonic components and the drive-field dependence

### B-01: A pump-timed component and a drive-locked component

**Check.** Fig. 1a shows a burst (3f)_P whose centre moves from about +11 ps (t_pd = 20.0 ps) to about -5 ps (37.4 ps), a slope of about -1 (read from the 300 dpi crop, +-1 ps), and a second burst that stays near t_gate = +3 ps at 37.4, 76.0 and 309.5 ps. Phase 7 read the vector traces of Fig. 1a: the main (3f)_P burst is centred at about +11.5, +6, 0 and -6 ps for t_pd = 20.0, 25.3, 30.7 and 37.4 ps; a weaker trailing burst also moves with t_pd over 20.0 to 37.4 ps (about +20, +14, +10 and +2.5 ps), so a fixed position near +3 ps is seen only at 37.4, 76.0 and 309.5 ps (envelopes at 1 ps resolution, +-2 ps). This is what one expects when the pump arrives during the drive (a pump-timed transient) and when it arrives before the drive (a state that is quasi-static during the drive). The observation is clear and it is a result about timing, not yet about the nature of the states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1a shows a pump-timed burst and a drive-locked burst at later delays.

### B-02: Separation of the two bursts by less than 8 ps

**Check.** At t_pd = 37.4 ps the two bursts in Fig. 1a are centred near -6 ps and +2 ps (Phase 7 reading of the traces; Phase 3 read -5 and +3), a separation of about 8 +-2 ps (reading uncertainty of the burst centres), consistent with "even shorter than 8 ps". The separation is partly set by t_pd, so it is a statement about this delay and about the 30 ps drive pulse (which is also what sets the minimum useful t_pd).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two bursts in the 37.4 ps trace are about 8 ps apart within reading uncertainty.

### B-03: "A rich set of distinctly different spectral characteristics"

**Check.** The only spectral evidence is Fig. 1f: three spectra at one fluence (74.6 uJ/cm2) and delays 16.0, 30.7 and 69.4 ps. At 69.4 ps the spectrum is a narrow line at 1.04 +-0.03 THz (3 x 0.35 = 1.05 THz); at 16.0 and 30.7 ps they are broader (FWHM about 0.2 THz) and centred near 0.95 THz. The traces are filtered by two 1 THz bandpass filters (+-30%), which sets the window and shape of any broadband emission. The 16.0 and 30.7 ps spectra are labelled as sums (3f)_P + (3f)_E, so they are not spectra of (3f)_P alone. What is shown is "narrower and at 3f for the late delay, broader and slightly lower for the early delays", which is less than "a rich set" (P-8, P-17).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** spectra of the separately windowed (3f)_P and (3f)_E at one delay, without the bandpass filters, on a common scale.
- **Summary:** One figure shows a narrow line at late delay and broader early-delay spectra, within a filter-limited window.

### B-04: Plasma THG is linear in drive fluence

**Check.** Fig. 2b: eight plasma points between I_f = 0.11 and 0.98 lie near the line I_f^1 (for example 0.24 at 0.25, 0.67 at 0.67, 0.95 at 0.97; the 0.45 point is about 20% above the line, the 0.11 point about 15% below). Slope is close to 1 over a factor of 9 in I_f. Error bars are absent on most points and the scan is not replicated, but the trend is plain (P-19, P-20).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Eight points in Fig. 2b follow a slope close to 1 over a factor of 9.

### B-05: Exciton THG exponent 2.9 +- 0.1

**Check.** Read from Fig. 2b: exciton points at (0.25, 0.022), (0.45, 0.08), (0.67, 0.20), (0.86, 0.45), (0.97, 0.65), (0.98, 0.63). The 0.25 point sits at the noise level (dashed line at about 0.022). Local slopes from my readings: 2.7 (0.45 to 0.97) and 3.1 (0.67 to 0.97). Only about a factor 2.2 in I_f (a factor 1.5 in field) lies above the noise. The fit method (which points, weights) and the origin of +-0.1 are not stated. With these points an exponent of 3 +- 0.3 is established; +-0.1 cannot be checked. The "nearly perturbative cubic" wording is the paper's own (see B-07).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the fit stated (points, weights), repeats at several fields, and more points between 0.3 and 1 with error bars.
- **Summary:** The data give an exponent near 3 within about 0.3; the +-0.1 is not checkable from the fit details given.

### B-06: Attribution of the linear plasma response

**Check.** A signal whose intensity is linear in drive fluence has an amplitude linear in the drive field. That is the signature of a response that is linear in the drive and arises from a pump-induced change in conductivity (a time-dependent linear medium), not of a third-order process. The paper's attribution to "the photoinduced change in the THz optical conductivity" fits this reading, and ref. [22] (opened, C-001) describes the same plasma emission as the drive pulse's "sudden absorption by the electron-hole plasma" giving a broadband emission whose content in the 3f window is filtered out. So "plasma THG" is a broadband transient seen through the 1 THz filter window rather than harmonic generation; the paper uses both "third-harmonic" and "nonlinear" for it and does not separate the two. This does not change the observation (B-04) but changes what the contrast with the exciton component means: a linear time-dependent response against a cubic one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the transmitted fundamental and the unfiltered emission spectrum vs pump fluence at one delay (as in [22], Fig. 4), showing the broadband emission and the fall of the 0.35 THz peak.
- **Basis:** paper: p. 3, Fig. 2b; C-001
- **Summary:** The attribution is plausible, but a linear-in-field response to a conductivity change is not harmonic generation, which the paper does not separate.

### B-07: "Nonperturbative nonlinear terahertz response"

**Claim (verbatim).** "a nonperturbative nonlinear terahertz response" (Abstract 3); "characterized by a nonperturbative power-law THz field dependence" (Conclusion, p. 4)

**Internal evidence.** The paper's own text (p. 3) gives "a nearly perturbative cubic power-law dependence of I_3f proportional to I_f^(2.9+-0.1)". A third-order response gives E_3f proportional to E^3, which is I_3f proportional to I_f^3. The abstract and the conclusion then call the same dependence "nonperturbative". Nothing else in the paper is offered as nonperturbative, and the exponent is measured only at 22 to 65 kV/cm.

**Literature.** In the group's earlier report [22] (opened, C-001), I_f^3 is drawn as the perturbative law (Fig. 3 caption: dashed line "perturbative power-law dependence I_3f proportional to I_f^3") and an exponent of 2.3 is called nonperturbative, "in clear contrast to a perturbative third-order nonlinear response". By that source's convention the Si exponent 2.9 is the perturbative value.

**Alternatives.** No other meaning of "nonperturbative" is given anywhere in the paper.

**Standard practice.** The exponent is compared with the perturbative value (P-23, P-13, P-15).

**Strongest reading.** The excitonic component follows a power law with exponent about 3 (B-05), which is the perturbative third-order value, and the plasma component is linear; neither is nonperturbative as the paper itself defines it on p. 3.

- **Headline:** no. Settled here: the abstract lists this as one of three features, but the paper's central findings are the excitonic assignment (D-01) and the density dependence (C-01, C-05). This word describes the exponent that B-05 reports. It is a substantial conclusion, not a headline claim.
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: p. 3 ("nearly perturbative cubic power-law dependence"), Fig. 2b; C-001
- **Would settle it:** either the exponent measured over a wider range of field showing a departure from 3, or the abstract and conclusion reworded to match p. 3.
- **Summary:** The paper's own p. 3 calls I_f^2.9 "nearly perturbative"; the abstract calls it nonperturbative, against the convention in [22].

### B-08: Weak signal at negative delay

**Check.** The -357.5 ps trace in Fig. 1a shows oscillations clearly above the flat no-pump trace, with an envelope about 2.5 times the no-pump noise and about half that of the 0 ps trace (Phase 7 reading of the traces). One trace only; no amplitude vs negative delay, no spectrum, no fluence dependence. The observation is plain; it shows a persistent excitation population at 1 ms (the pulse spacing), which also means every positive-delay trace rides on a background of long-lived carriers (D-07, C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One trace in Fig. 1a shows weak THG at a negative delay, clearly above the no-pump trace.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-04, B-05 (D-01), B-08 (D-07)
- Registry changes made in this phase: B-07 confirmed as not headline, reason recorded in the block
