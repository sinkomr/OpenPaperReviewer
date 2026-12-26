# Methods deep-dive

## Topic 1: From intensities to J and d̂

**What the paper does.** Peak positions from intensity maxima, integration over ±1.5 meV, ratio J, inversion at two G (Methods 1-2).

**What standard practice requires.** Background handling, resolution and Q-dependent factors stated before a ratio across different Q; a rule for unresolved or absent peaks (P-15 to P-17).

**Assessment.** Sound algebra (Eq. M.1) and a good choice of a normalised quantity that cancels C(Q) at one Q. Gaps: L=1 and L=2 intensities are combined without a stated correction; no background or resolution treatment; no rule near K; the special-case d̂y formula has the wrong sign.

**Claims affected.** A-08, B-02, B-03.

**What would close it.** Code, the I+ and I− maps, and representative cuts.

## Topic 2: Sign and branch conventions

**What the paper does.** Defines + as the upper branch (p. 3), labels branches by L (p. 4), plots d̂ at L=1 and L=2 (Fig. 2).

**What standard practice requires.** One convention, checked against a known limit, here the in-phase acoustic mode at Γ.

**Assessment.** Gap: text, caption, maps and definitions disagree in sign. The metric is quadratic in d̂ and is not changed by an overall sign.

**Claims affected.** C-02, C-04, C-05.

**What would close it.** State the branch assignment and plot d̂ once.

## Topic 3: From d̂ to the metric

**What the paper does.** Main panels of Fig. 3 use a Dirac-cone closed form; insets use smoothed finite differences.

**What standard practice requires.** A closed form consistent with Eq. (3), defined axes, units, smoothing test, uncertainties.

**Assessment.** Gaps: the closed form lacks the factor 1/4 and its xy sign disagrees with Fig. 3c; x and y are not defined (the angular patterns agree with Eq. (3) for x along (K,−K)); no units or errors; insets unscaled.

**Claims affected.** D-01 to D-05.

**What would close it.** Recompute from Eq. (3); show the derivative maps with scales for several smoothing widths.

## Topic 4: Validity of the two-band reduction

**What the paper does.** Uses Gd's two equivalent sublattices and symmetry to set d̂z = 0.

**What standard practice requires.** A statement of the assumptions and a test on the data (P-18, P-19).

**Assessment.** Sound for Gd [C-002]. The data would allow a test, |d̂| = 1, that the paper does not report; the reviewer's digitization finds it satisfied away from K. Transfer to other materials is not shown.

**Claims affected.** A-04, A-09, E-04, E-06.

**What would close it.** Report |d̂| with uncertainties.

## Topic 5: Data, code and supplement

**What the paper does.** Cites a data DOI; no code statement; refers to S1-S7.

**What standard practice requires.** Data, code and supplement available (P-1, P-2).

**Assessment.** Data DOI given (not opened: host blocked by the session's network policy). Gaps: no supplement, no code; instrument conditions left to references.

**Claims affected.** E-03, A-04, E-06.

**What would close it.** Post the supplement and the analysis script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | complies | Topic 5 |
| P-2 | Analysis repeatable | departs | Topics 1, 3; A-07 |
| P-3 | Uncertainties | departs | D-02, C-01 |
| P-4 | Calibration and resolution | not enough detail to tell | Topic 5; refs 33, 34 |
| P-5 | Control or null | complies | C-06 (Γ) |
| P-6 | Alternatives tested | not enough detail to tell | C-01 |
| P-7 | Processing stated and robust | departs | D-03, B-03 |
| P-8 | Evidence proportional | departs | D-04, E-01 |
| P-9 | Independent line | departs | D-04 |
| P-10 | Internal agreement | departs | A-02, A-08, C-02, C-04, C-05, D-01 |
| P-11 | Recomputable quantities | departs | D-01, D-02 |
| P-12 | Separate panels, separate data | not enough detail to tell | B-02 |
| P-13 | Scatter versus noise | not enough detail to tell | C-05, C-06 |
| P-14 | Choices disclosed | departs | Topic 1 |
| P-15 | Background and resolution | departs | Topic 1 |
| P-16 | Q-dependent factors | departs | B-02 |
| P-17 | Branches resolved | departs | B-03 |
| P-18 | Two-band validity | complies | E-06, Topic 4 |
| P-19 | Norm of d̂ tested | departs | C-01, Topic 4 |

## Effect on verdicts

No verdict changed.
