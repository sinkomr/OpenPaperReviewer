# Phase 3: Group D, Temperature dependence and assignment

### D-01: Fraction decreases monotonically

**Claim (verbatim).** "The fraction of two-component positions decreases monotonically with temperature: 61%, 27%, 11%, 5% and 2% at 558, 563, 568, 573 and 578 K, respectively" (III C, p. 4; abstract)

**Internal evidence.** Table S1 and Fig. 4(a) agree with the text; the F-test and uncorrected BIC fall the same way. The supplement gives 3% and 5% at 583 and 588 K, attributed to crystallization.

**Literature.** None.

**Alternatives.** The meaning of the decrease is judged in D-02; the measured count itself is as stated. It is one specimen and one temperature sequence.

**Standard practice.** A repeat on a second specimen would be normal (P-12) but is not needed for the statement of what was counted. (items P-10, P-12)

**Strongest reading.** As written, for this series and this classifier.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1; Fig. 4(a)
- **Summary:** The classified fraction falls monotonically from 558 to 578 K in one temperature series.

### D-02: Relaxation changes from two- to one-component

**Claim (verbatim).** "As the temperature is increased toward the glass transition, the fraction of positions requiring two components decreases, and the local relaxation changes from two-component to one-component." (Abstract)

**Internal evidence.** At 578 K tau_s = 4.1 s is about two frame intervals, and the longest delay is 277 s; extrapolating the paper's tau_fast (423 kJ/mol) gives about 5 s, or 2.6 frames. At 563-568 K, where the fraction already falls to 27% and 11%, tau_fast is still about 12-27 frames (23 s measured at 568 K, about 52 s interpolated at 563 K), so lost resolution is a weaker explanation there. Sec. IV states that a one-component position is not necessarily one where the second component is absent; the abstract and conclusion do not carry this.

**Literature.** None.

**Alternatives.** With the decay over a few frames, a two-KWW form is hard to identify, so some fall is expected at the upper temperatures whatever happens physically. Detection power at 563-568 K was not tested either. The specimen also accumulates time at temperature and dose.

**Standard practice.** No injection test showing two components would be recovered at the faster rates (P-20). (items P-6, P-16, P-20)

**Strongest reading.** The fraction for which the data require two components falls as temperature rises.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III C; SM III B
- **Would settle it:** Inject the 558 K two-component parameters, time-compressed to each temperature, sample at 1.9 s with measured noise, and report the recovery rate.
- **Summary:** The fraction falls, but loss of detectability is not separated from a change of the local relaxation, especially near 578 K.

### D-03: Decrease caused by temperature, not acquisition time

**Claim (verbatim).** "The decrease was therefore caused by the temperature, not the acquisition time." (III C, p. 5)

**Internal evidence.** Truncated data give 55-56% (558 K) and 38-39% (563 K), far above 11% at 568 K with the same number of frames, which answers the frame-count objection. First and last 300 frames at 558 K agree (0.55, 0.56; SM II). The 563 K value rises from 27% on truncation, so the fraction does depend on record length.

**Literature.** None.

**Alternatives.** Sampling interval relative to tau changes with temperature (judged in D-02), and the order of the temperatures and time held at each are not stated.

**Standard practice.** See D-02. (items P-6, P-16)

**Strongest reading.** The number of frames does not explain the fall from 61% to 11%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III C; SM II
- **Would settle it:** State the temperature sequence and hold times, or repeat a temperature.
- **Summary:** Record length is excluded; specimen history is not addressed.

### D-04: Fast component dominates where two remain

**Claim (verbatim).** "At the positions that still require two components, the mean f increases from 0.46 at 558 K to 0.90 at 578 K [Fig. 4(a)], so the fast component also comes to dominate the relaxation where two components remain." (III C, p. 5)

**Internal evidence.** 2% of 2500 is about 40 positions at 578 K; the paper itself calls values from fewer than 150 positions reference only for times but not for f.

**Literature.** None.

**Alternatives.** At 578 K the 10% slow part (fitted near 3e2 s against a 277 s window) may be a residual baseline.

**Standard practice.** No uncertainty on mean f (P-3). (items P-3, P-12)

**Strongest reading.** Mean fitted f rises from 558 to 568 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III C; Table S1
- **Would settle it:** Uncertainties on mean f and the recovery test of D-02.
- **Summary:** Means are correct as fitted; above 573 K they rest on few positions and are unresolved.

### D-05: Activation energies

**Claim (verbatim).** "apparent activation energies are 423 ± 40 kJ mol−1 for τfast (558–568 K) and 604 ± 23 kJ mol−1 for τs (558–578 K)." (III C, p. 5)

**Internal evidence.** R ln(116/23)/(1/558 - 1/568) = 426 kJ/mol; R ln(335/4.1)/(1/558 - 1/578) = 590 kJ/mol; both consistent with the quoted values.

**Literature.** None.

**Alternatives.** tau_s is averaged over a changing population (39% to 98% of positions), which can bias its slope; temperature uncertainty is not given.

**Standard practice.** Propagate temperature and selection uncertainty (P-4). (items P-3, P-4)

**Strongest reading.** Apparent slopes of the reported log-averages.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); III C
- **Would settle it:** Stated temperature calibration and selection sensitivity.
- **Summary:** Values recompute; tau_fast rests on three temperatures and uncertainties carry only fit scatter.

### D-06: Neither component is beta relaxation

**Claim (verbatim).** "Neither component therefore corresponds to the β relaxation; both belong to the time scale of the structural relaxation." (III C, p. 5; V)

**Internal evidence.** Observed times are 4 to 1e3 s. Eα = 58.5 x ln 10 x R x 570 K = 638 kJ/mol against 604 for tau_s.

**Literature.** Qiao et al. give 25 < U_beta/RT < 28 (C-006, abstract), matching 120-130 kJ/mol.

**Alternatives.** Beam-driven or instrumental plateaus would be neither beta nor alpha; the statement only excludes beta.

**Standard practice.** The beta time of 1e-3 s or less at 558-578 K rests on [29-31], only the abstract of [29] read. (items P-6)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: III C; C-006
- **Summary:** Observed times exceed the cited beta times by more than three orders of magnitude.

### D-07: Relation to a split alpha relaxation

**Claim (verbatim).** "the two components observed here may be related to such a splitting of the structural relaxation." (III C, p. 5)

**Internal evidence.** A hedged analogy with no test in this paper.

**Literature.** [12] reports two glass transitions in La55Al25Ni20 by its title (C-007); full text and abstract not reached.

**Alternatives.** A La-Al-Ni result need not apply to Pd-Ni-Cu-P.

**Standard practice.** Mechanical spectroscopy on this alloy would test it. (items P-6)

**Strongest reading.** A possibility, offered as such.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-007
- **Would settle it:** Mechanical spectroscopy of this alloy showing or excluding two alpha peaks.
- **Summary:** The source, on a different La-based alloy, could not be read.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
