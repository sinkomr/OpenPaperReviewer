# Phase 3: Group E, conclusions and literature

### E-01: Rise time continuously tunable from picosecond to femtosecond

**Claim (verbatim).** "we demonstrate a continuously tunable rise time of the trion signal from the picosecond to the femtosecond regime" (Abstract)

**Internal evidence.** No rise time is plotted or tabulated against voltage, and no τR is reported. WSe2 has three voltages with 10-90 % rises of about 160, 340 and 170 fs. WS2 has seven: 90 % of the 1.5 ps maximum at about 1.3 ps or later (0 V, still rising), 1.0, 0.71, 0.60, 0.26, 0.12 and 0.13 ps; 10-90 % about 0.93, 0.82, 0.59, 0.54, 0.24, 0.18 and 0.19 ps (reviewer extraction from Fig. 3c).

**Literature.** Not a citation claim.

**Alternatives.** "Continuous" tuning is an interpolation between discrete voltages; it is plausible and not at issue. The WS2 traces (Fig. 3c) span about a picosecond to about 0.1-0.2 ps by either measure, so the abstract's sentence holds; the missing definition and values, and the small range in WSe2, are caveats.

**Standard practice.** A headline on rise times needs a definition, values and uncertainties (P-2, P-7).

**Strongest reading.** In WS2 the net trion signal can be moved by gate voltage from a rise of about a picosecond at low doping to an instrument-limited rise at high doping; in WSe2 the change is from about 0.16 to 0.34 ps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g-i, Fig. 3c
- **Would settle it:** Rise time versus gate voltage for both devices with a stated definition.
- **Summary:** The WS2 traces move from about a picosecond to about 0.1-0.2 ps with gate voltage; a rise-time definition and values are not given, and WSe2 spans far less.

### E-02: Tunability over one order of magnitude

**Claim (verbatim).** "we demonstrate complete control of the dynamics related to the trion TA signal in 1L-TMDs, including a tunability of the effective rise time over one order-of-magnitude." (Introduction, p. 4)

**Internal evidence.** With the time to 90 % measured from time zero, WS2 spans about 1.3 ps to 0.12 ps (a factor of ten or more). With 10-90 % rise it spans about 0.93 to 0.18 ps (factor about five), a lower limit because the 0 V trace is still rising at 1.5 ps. WSe2 spans a factor of about two.

**Literature.** Not a citation claim.

**Alternatives.** The factor depends on the metric and on the window; the fast end is set by the instrument. Times from time zero give a factor of ten or more (to 90 %: about 1.3 to 0.12 ps; to 50 %: about 660 to 35 fs), but at 0 V the signal first goes negative, so those times include the sign change. The 10-90 % width, a common definition, gives about five.

**Standard practice.** The metric is not stated (P-2).

**Strongest reading.** An order of magnitude is reached in WS2 with times measured from time zero; "complete control" of the dynamics is broader than what was varied.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** A stated rise-time metric with values over a window long enough for the slowest trace.
- **Summary:** The order of magnitude holds in WS2 for times measured from time zero, not for 10-90 % widths or in WSe2; the metric is not stated.

### E-03: Both contributions form within 150 fs

**Check.** The 0 V and 2 V WSe2 traces and the WS2 difference traces all rise at the instrument limit. That the overlapped 1 V components are each this fast is model dependent but consistent.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, i; paper: Fig. 3c
- **Summary:** The separately observable limits and difference traces are instrument limited.

### E-04: Literature reports both slow and fast trion formation

**Claim (verbatim).** "have reported both slow 15,30 and fast 31,32 trion signal formation over timescales from hundreds of femtoseconds to a few picoseconds" (Results, p. 13)

**Internal evidence.** Ref. 32 is listed among reports of fast formation.

**Literature.** The preprint of ref. 32 [C-001] reports a trion rise time of about 2.4 ± 0.3 ps in gated monolayer WS2/hBN at 5 K, and no appreciable change of the transfer time with gate voltage from -50 to 50 V. Ref. 30 [C-002] reports picosecond formation, as cited. Refs. 15 and 31 were not opened [C-011, C-004].

**Alternatives.** The published version of ref. 32 could differ from the preprint read. The authors could reply that 2.4 ps lies within "a few picoseconds": the quoted range does survive (p. 13), but ref. 32 then belongs with the slow reports, as ref. 30 at 1.6-2.3 ps does. Ref. 31 is left as the only listed support for "fast".

**Standard practice.** Cited values should match the source (P-7).

**Strongest reading.** The literature contains a range of reported timescales; ref. 32 belongs with the slow ones and includes a gate-dependent null result.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** The published text of ref. 32 and a discussion of its gate series.
- **Summary:** Ref. 32 reports a 2.4 ps trion rise with no gate dependence, not fast formation.

### E-05: Doping variation explains the spread of reported formation times

**Claim (verbatim).** "Our results provide an explanation for the wide range of trion spectral signatures and formation times reported from TA experiments on TMDs, which we attribute to variations in the intrinsic doping of the source material." (Conclusion, p. 15; Introduction, p. 4)

**Internal evidence.** The paper shows cancellation in its own two devices. It does not vary sample source, defect density, pump energy, fluence or temperature. The Introduction (p. 4) and p. 13 are more hedged ("we suggest", "may reflect") and add preparation, substrate and environment; the Conclusion drops the hedge.

**Literature.** Ref. 32 [C-001] reports a 2.4 ps rise, at zero gate, in a sample it describes as heavily n-doped, and no appreciable change from -50 to 50 V, under 3.1 eV pumping. The authors of that work themselves call the density modulation limited (about 1.6e12 cm-2 at 50 V), and pumping far above the gap may add photocarriers, so this does not refute cancellation; it is a slow rise that doping has not been shown to explain. Ref. 30 [C-002] reports 1.6 to 2.3 ps formation in naturally n-doped MoSe2 under resonant exciton pumping, with a pump-energy dependence that doping alone does not explain, and time resolution near 1 ps.

**Alternatives.** Real exciton-to-trion conversion on picosecond scales, hot-carrier relaxation after high-energy pumping, localization and fluence can all change rise times.

**Standard practice.** Explaining other experiments needs their conditions, or at least one reproduction (P-4, P-7).

**Strongest reading.** Cancellation can produce an apparent slow rise in moderately doped samples and may account for part of the spread; the data do not show that it accounts for the whole range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-001; C-002
- **Would settle it:** Reproducing a published slow rise and removing it by gating, under the same pump conditions.
- **Summary:** Cancellation is a demonstrated contributor, not a demonstrated explanation of the literature spread.

### E-06: Efficient charge generation only far above the gap

**Claim (verbatim).** "since in 1L-TMDs efficient charge photogeneration is observed only for excitation far above the quasiparticle gap. 55,58" (Results, p. 13)

**Internal evidence.** Used to argue that the photogenerated carriers are a small fraction.

**Literature.** Handa et al. [C-009] report, in monolayers at 293 K, a dissociated fraction of about 10 % under above-gap excitation and a prompt photoconductivity, not quantified as a yield, under excitation resonant with the 1s exciton, in WS2 from vapour-transport crystals; they attribute it to mid-gap defects and report that it is suppressed in low-defect flux-grown monolayers. Kozawa et al. [C-006] does not report a charge-yield threshold.

**Alternatives.** This paper's samples are flux-grown (p. 5), encapsulated and at 8 K, where the yield may well be small, as the authors suppose. Handa et al.'s defective samples show that charge generation near resonance can occur, but whether a yield of this size counts as "efficient" is a matter of wording, so the general statement is not clearly contradicted.

**Standard practice.** The statement should be limited to what the sources show.

**Strongest reading.** Photocarriers are probably a minority, but the cited sources do not show that generation depends on excitation far above the gap. The WS2 pump (2.36 eV) is itself about 120 meV above the gap of about 2.238 eV [C-012].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009
- **Would settle it:** A yield measurement versus pump energy under the conditions of this work.
- **Summary:** Neither cited source shows the rule; ref. 58 ties dissociation to defects and sees it even at resonance.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03
- Registry changes made in this phase: none
