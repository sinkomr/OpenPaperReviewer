# Methods deep-dive

## Topic 1: Transmission model and inversion

**What the paper does.** Standard transfer matrix with one pass through the substrate (Eqs. 4-8); thin-film inversion (Eqs. 11-12).

**What standard practice requires.** Matched geometry between sample and reference, or explicit correction [C-012].

**Assessment.** Sound algebra. The correction of the cascaded construction is a useful, reproducible point. Gap: Eqs. (7)-(8) assume identical substrates, which Table I shows is not the case.

**Claims affected.** A-01, A-03, B-03.

**What would close it.** Carry each piece's D in Eq. (5).

## Topic 2: Phase, substrate thickness and noise floor

**What the paper does.** D from echo delays (Table I); floor from two consecutive scans of one piece; a tuned linear phase for A642.

**What standard practice requires.** Phase retrieval with matched or corrected reference geometry [C-012].

**Assessment.** Gap. 1 um of thickness mismatch is 0.68 mS at 1 THz; the mismatches are 0.4-5.6 um. The witness Im Gs has the sign and rough size of an uncorrected mismatch (hypothesis). Separately, |T| up to 1.11 and negative Re Gs point to an unexplained amplitude systematic of order 10 %, which thickness cannot cause.

**Claims affected.** B-03, B-04, C-01, C-02, C-03, D-01.

**What would close it.** Bare-versus-bare between different pieces; thickness-corrected inversion; a stated delay for A642; repeat mounting.

## Topic 3: Referencing and figure consistency

**What the paper does.** Matched-stack referencing for Fig. 6; Fig. 5 captioned as bare-referenced; Fig. 8 compares three inversions.

**What standard practice requires.** Figures, captions and equations that describe the same operation.

**Assessment.** Gap. Fig. 3(b) shows the capped curves of Fig. 5 are witness-referenced; Fig. 6 omits the cap term; the Fig. 8 exact curve is on the wrong side of the two-layer curve above 0.55 THz for the measured witness term (it matches a cap forced to be passive, which the text does not state). The amplitude data of Figs. 3, 5 and 6 are otherwise mutually consistent to plotting precision.

**Claims affected.** B-08, B-09, E-02, E-03, E-04.

**What would close it.** Release code and transfer functions.

## Topic 4: Phase convention and causality

**What the paper does.** States e^(-iwt) (Eqs. 1-2) and plots Im Gs in Fig. 6(b).

**What standard practice requires.** Plotted Re and Im consistent with a causal response in the stated convention [C-012].

**Assessment.** Gap. For A639 Im Gs is +35 mS below the 0.54 THz maximum and -7 mS above it. For a passive resonance in the stated convention Im sigma is negative below and positive above, so Fig. 6(b) appears to use the opposite sign. This changes no Re Gs value, but readers are told to use the sign of Im sigma to tell Drude from localized response. No claim in the registry rests on it.

**Claims affected.** none.

**What would close it.** State the plotted sign or replot; show a Kramers-Kronig check.

## Topic 5: Sample set and statistics

**What the paper does.** One film per thickness and treatment; Lorentzian descriptors with fit-only errors; correlations.

**What standard practice requires.** Independent specimens and uncertainties that include systematics.

**Assessment.** Gap, partly stated by the authors (one specimen per cell). The ordering of the capped set is robust to the analysis variants tried.

**Claims affected.** D-01, D-02, D-04, D-06.

**What would close it.** Replicate growths; fit window stated.

## Topic 6: Availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited waveforms and analysis code.

**Assessment.** Gap. Several findings here could be settled from the waveforms and code.

**Claims affected.** none.

**What would close it.** Deposit the THz traces and inversion scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Systematic uncertainty on values | departs | B-03, D-01 |
| P-3 | N and D recompute | departs | B-02 |
| P-4 | Null controls | departs | B-03, B-05, C-01 |
| P-5 | Alternatives for contrast tested | departs | D-06 |
| P-6 | Processing stated | departs | B-04, B-07, E-04 |
| P-7 | Robust to processing choices | departs | B-07, D-04, D-02 |
| P-8 | Conclusions match results | departs | C-03, D-05, D-06 |
| P-9 | Passivity and causality | departs | C-01, C-02, Topic 4 |
| P-10 | Values recompute and agree | departs | B-02, C-03, E-02 |
| P-11 | Figures show what captions say | departs | B-08, E-02, E-03 |
| P-12 | Independent sample number | departs | D-01, D-06 |
| P-13 | Substrate thickness mismatch | departs | B-03 |
| P-14 | Phase and sign validated | departs | Topic 4 |
| P-15 | Reference matches layer removed | departs | B-09, C-06 |

## Effect on verdicts

No verdict changed.
