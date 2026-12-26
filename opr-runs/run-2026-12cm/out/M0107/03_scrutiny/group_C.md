# Phase 3: Group C, Spectroscopy and dynamics at 12 K

### C-01: 12 K line positions

**Check.** Fig. 3(b) shows the peaks; 655.6 nm converts to 1.891 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Summary:** Fig. 3(b) shows the peaks; 655.6 nm converts to 1.891 eV.

### C-02: Ratio typical of other hosts

**Check.** The green-curve ratio of about 11 lies between ref 23 values of about 5 and 15 at 12 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); C-001
- **Summary:** The green-curve ratio of about 11 lies between ref 23 values of about 5 and 15 at 12 K.

### C-03: Stable through cooling

**Claim (verbatim).** "confirming that the single-molecule emitters remain stable on the hBN surface throughout the vacuum pumping and cryogenic cooling cycles" (p. 6)

**Internal evidence.** g2(0) = 0.3 on one 12 K spot. No spot was followed from before cooling; p. 8 names same-spot 300 K to 12 K recording as future work.

**Literature.** None.

**Alternatives.** Molecules could move, bleach or change site during pumping.

**Standard practice.** Map the same area before and after (P-5).

**Strongest reading.** Single emitters with GQD-like spectra are present after cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: p. 8
- **Would settle it:** Same-area maps and spectra before and after a cooling cycle.
- **Summary:** Antibunching after cooling shows single emitters exist at 12 K, not that the same molecules survived.

### C-04: Many stable emitters at 12 K

**Check.** Several traces last 150-300 s; the fraction is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Summary:** Several traces last 150-300 s; the fraction is not quantified.

### C-05: S6 is a clean emitter

**Claim (verbatim).** "S6 shows a single Gaussian count-rate distribution with a small Mandel parameter Q=3, together with a flat PSD (slope ∼0) characteristic of a clean quantum emitter" (p. 7)

**Internal evidence.** Poisson counting at R ≈ 30 kcounts/s gives a one-sided PSD of 2R ≈ 6e4 (counts/s)^2/Hz. The S6 floor is about 1.7e5, about 3 times higher; Q = 3 means 4 times the Poisson variance. The S6 fit also includes a telegraph term (fc = 1.74 Hz).

**Literature.** None.

**Alternatives.** White excess noise faster than the 10 ms bin, or laser/detection fluctuations.

**Standard practice.** Compare the floor with the shot-noise level (P-12).

**Strongest reading.** S6 is the quietest of the shown emitters, with no resolved slow switching.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6; paper: Fig. 4(c)
- **Would settle it:** Shot-noise line on the PSDs, and a reference measurement on a stable source.
- **Summary:** The PSD is flat but its floor is about three times shot noise, consistent with Q=3.

### C-06: S7 has at least four states

**Claim (verbatim).** "The count-rate distribution of emitter S7 shows blinking between at least 4 states, a behavior not observed at room temperature." (p. 7)

**Internal evidence.** The S7 histogram has maxima near 25, 39 and 52 kcounts/s; a fourth is at most a shoulder. 'Not observed at room temperature' rests on the five room-temperature traces shown.

**Literature.** None.

**Alternatives.** Drift or spectral diffusion through the filter can add apparent levels.

**Standard practice.** Report a state-fitting procedure (P-12).

**Strongest reading.** S7 switches among at least three levels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Would settle it:** Change-point or hidden-Markov analysis of the trace.
- **Summary:** Three maxima are resolved in the histogram.

### C-07: S8 coupled to one close trap

**Claim (verbatim).** "Emitter S8 is a heavily perturbed emitter strongly coupled to a single, high-proximity two-level defect trap" (p. 7)

**Internal evidence.** The S8 PSD fits a Lorentzian (fc = 0.94 Hz) plus 1/f and white terms. The distance to a trap is not measured.

**Literature.** None.

**Alternatives.** Intrinsic dark states or molecular reorientation also give two-state Lorentzian spectra.

**Standard practice.** A field- or power-dependence would test a charge-trap origin (P-5).

**Strongest reading.** S8 switches between two states at a rate of order 1 Hz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6
- **Would settle it:** Power and electric-field dependence of the switching rates.
- **Summary:** A Lorentzian PSD indicates two-state switching; proximity and trap nature are not measured.

### C-08: Grey state at 12 K

**Check.** S7 and S9 show non-zero lower levels at about 0.5-0.65 of the upper one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Summary:** S7 and S9 show non-zero lower levels at about 0.5-0.65 of the upper one.

### C-09: Fit parameters given in SI

**Claim (verbatim).** "We have discussed and shown in detail the fitting model and parameters for the individual PSDs of these emitters in the supplementary information section." (p. 7)

**Internal evidence.** Figs. S5, S6 legends give fc only; A_pink, A_rtn and C are not listed. S7's fc prints as 0.00 Hz.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Tabulate parameters with uncertainties (P-12).

**Strongest reading.** The model and cut-off frequencies are given.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI pp. 16-17
- **Would settle it:** A table of A_pink, A_rtn, fc, C with uncertainties.
- **Summary:** The SI gives the model and cut-offs but no amplitudes.

### C-10: Linewidths of hundreds of µeV

**Claim (verbatim).** "A distinct class of emitters exhibits narrow ZPLs at 12 K, with the full width at half maximum (FWHM) of approximately a few hundred µeV, which is close to the resolution limit of our current setup" (p. 8; abstract)

**Internal evidence.** The vector paths of Fig. 5(c) give FWHM 1.07, 1.45, 3.2, 1.18, 1.53 meV, and Fig. 3(b) orange 1.45 meV (re-measured in Phase 7); sampling is about 0.3 meV, so reading error is about ±0.3 meV. p. 8 cites these as representative narrow ZPLs. No linewidth fit, instrument response or resolution value is given.

**Literature.** Ref 23, from overlapping authors, gives about 0.7 meV as the current spectral resolution of their setup and 1.5 meV as a narrow ZPL in another host [C-001].

**Alternatives.** Narrower emitters may exist but are not shown. A resolution near 0.7 meV would be the authors' best reply ("hundreds of µeV, close to the resolution"), but the plotted lines are 1.1 meV or wider.

**Standard practice.** Show the narrowest ZPL on an expanded axis with a fit and a lamp or laser line (P-9).

**Strongest reading.** 12 K ZPLs as narrow as about 1 meV are observed.

*Severity note.* Headline claim of the abstract. The stated width is inconsistent with the plotted spectra; the narrower statement that stands is that 12 K ZPLs as narrow as about 1 meV are observed, hence Partially Supported and Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c); paper: Fig. 3(b)
- **Would settle it:** Expanded spectrum of the narrowest emitter with the measured instrument response.
- **Summary:** Narrow ZPLs exist, but the spectra offered as examples are about 1.1 to 3.2 meV wide, not hundreds of µeV.

### C-11: Spectral diffusion examples

**Check.** Fig. 5(b) shows wandering of about that size; 1-2 nm is 3-6 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b)
- **Summary:** Fig. 5(b) shows wandering of about that size; 1-2 nm is 3-6 meV.

### C-12: Narrow ZPLs span 657-705 nm

**Claim (verbatim).** "The ZPL positions are highly dispersive, ranging from 657 nm to 705 nm." (p. 8)

**Internal evidence.** Fig. 6(b) has counts from 652-654 to 724-726 nm. The sentence may refer only to the narrow-ZPL class, whose members are not listed; Fig. 5(c) spans 658-706 nm.

**Literature.** None.

**Alternatives.** The narrow class is a subset.

**Standard practice.** Say which set the range describes (P-6).

**Strongest reading.** Narrow examples span about 658-706 nm; the full set is wider.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b); paper: p. 8
- **Would settle it:** State the population the range refers to.
- **Summary:** Fig. 6(b) runs from 652 to 726 nm, and the same page says up to 725 nm.

### C-13: Majority within 657-662 nm

**Claim (verbatim).** "While a majority of the molecules exhibit ZPLs between 657 nm and 662 nm" (p. 8)

**Internal evidence.** Bins 656-658, 658-660 and 660-662 nm hold 23 + 12 + 14 = 49 of 132. The bin totals sum to 132.

**Literature.** None.

**Alternatives.** None: the count is below half even including 656-657 nm.

**Standard practice.** Quote the fraction (P-6).

**Strongest reading.** The most populated region is 656-662 nm, holding about a third.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(b)
- **Would settle it:** Recount and restate.
- **Summary:** At most 49 of 132 counts (37 %) lie in 656-662 nm.

### C-14: Broader ZPL spread at 12 K

**Check.** Spread is 12.9 nm at 12 K against 4.8 nm at 300 K, and stays broader without the far-red tail.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); paper: Fig. 6(b)
- **Summary:** Spread is 12.9 nm at 12 K against 4.8 nm at 300 K, and stays broader without the far-red tail.

### C-15: Broader lifetimes at 12 K

**Check.** Standard deviation from the bins is 0.59 ns at 12 K against 0.35 ns at 300 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(c); paper: Fig. 6(d)
- **Summary:** Standard deviation from the bins is 0.59 ns at 12 K against 0.35 ns at 300 K.

### C-16: 12 K lifetime range

**Claim (verbatim).** "spanning from 1.5 ns to 4.1 ns" (p. 8)

**Internal evidence.** Figs. 6(d) and S9 show one count in 1.00-1.25 ns and one in 4.00-4.25 ns.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Text and figure should agree (P-6).

**Strongest reading.** The range is about 1.1-4.1 ns.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(d); paper: Fig. S9
- **Would settle it:** Correct the range or the histogram.
- **Summary:** One emitter is plotted at 1.0-1.25 ns.

### C-17: Fewer than half near 2 ns

**Check.** At most 20 of 42 counts lie in 1.75-2.5 ns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(d)
- **Summary:** At most 20 of 42 counts lie in 1.75-2.5 ns.

## Group C summary

- Verdicts: 8 Supported, 5 Partially Supported, 0 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
