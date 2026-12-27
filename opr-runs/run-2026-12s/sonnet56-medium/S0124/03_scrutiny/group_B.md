# Group B

### B-01: MS versus thickness

**Check.** Fig. 7a at 175 K reads 558 (2 nm) and 1253 (10 nm) emu/cm³, consistent with Fig. 6. No uncertainty is given and the sample volume is not described; the statement is about the size of a large trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7a
- **Summary:** Trend and end values match the figures.

### B-02: temperature dependence of MS

**Check.** From Fig. 7a, 175 to 380 K: 10 nm −2.2%, 6 nm −1%, 4 nm −1.6%, 2 nm −11% (558 to 497).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7a
- **Summary:** Percentages recompute from the plot.

### B-03: Table 1 value for 4 nm

**Claim (verbatim).** "4 5.22 863 2.2 3.3 1134 127 206, 236 +48" (p. 11, Table 1 (4 nm row))

**Internal evidence.** Table 1 gives 863 emu/cm³ at 175 K. Fig. 7a plots about 811 (±5) at 175 K and 804 at 300 K. Fig. 6a and 6c plateaus read about 865 ± 25, and the Fig. 7c inset point (≈3450 at tCo = 4) also matches 863 rather than 804. The other three table entries match Fig. 7a.

**Literature.** No outside source needed.

**Alternatives.** Fig. 7a may have been made from an earlier data reduction.

**Standard practice.** One value per quantity (P-8).

**Strongest reading.** The table agrees with the loops; Fig. 7a disagrees by about 50 emu/cm³.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 7a; Fig. 6a
- **Would settle it:** The raw moment and volume of the 4 nm sample.
- **Summary:** Table 1 and Fig. 7a differ by 6% for the 4 nm stack.

### B-04: fitted M0

**Check.** A straight-line fit of MS·tCo against tCo using the four 300 K values of Fig. 7a gives M0 = 1430 ± 100 emu/cm³ (standard error, review arithmetic), consistent with 1422. The agreement is with a wide uncertainty that the paper does not state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a, c
- **Summary:** The intercept-slope fit reproduces, with about ±100 uncertainty.

### B-05: temperature dependence of δ

**Claim (verbatim).** "A small but systematic increase in δ of ∼0.768 nm at 175K to 0.778 nm at 380K is observed." (p. 7, Fig. 7b)

**Internal evidence.** The whole change is 0.009 nm (Fig. 7b). The same four-point fit gives a standard error on the dead thickness of order 0.2 nm (review arithmetic: x = 1.60 ± 0.34 nm), more than twenty times the change.

**Literature.** No outside source needed.

**Alternatives.** The drift follows the 2 nm stack's 11% change in MS, which the paper attributes to thin or discontinuous Co, not to the interfaces.

**Standard practice.** Propagate fit uncertainty (P-2, P-9).

**Strongest reading.** δ is constant with temperature within its uncertainty.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7b
- **Would settle it:** Uncertainties on δ(T).
- **Summary:** A 0.01 nm change is far inside the fit uncertainty.

### B-06: δ per buried interface

**Claim (verbatim).** "Dead-layer thickness δ per buried interface from fits of Eq. (2) with tox = 1.1 nm at each temperature" (p. 7, Fig. 7 caption; Eq. 2)

**Internal evidence.** Eq. 2, Ms = M0(1 − 2δ/tCo), contains no tox, though the caption says the fits include tox = 1.1 nm. MS is normalised to the whole Co volume, 2tCo (the text's 2 and 10 nm check, 2.6 nm missing out of 4 and 20 nm, confirms it). Fitting Ms = M0(1 − x/tCo) then means a total inactive thickness of 2x per trilayer. The 175 K table values give x = 1.51, the Fig. 7a values x = 1.57; x/2 ≈ 0.76–0.79 is the plotted δ. So the plotted δ comes from Eq. 2 without tox, and the total it implies is 4δ ≈ 3.0–3.2 nm, not 2δ + tox = 2.6 nm. With the paper's own tox = 1.1 nm and two buried interfaces, δ = (3.1 − 1.1)/2 ≈ 1.0 nm.

**Literature.** Ref [14] not opened; the check is arithmetic only.

**Alternatives.** A per-layer normalisation of MS would change the reading, but contradicts the paper's own 2.6 nm cross-check and the size of MS.

**Standard practice.** Write the model with every inactive contribution and fit it with its uncertainty (P-11).

**Strongest reading.** Total inactive Co is about 3 nm per trilayer on average, with large uncertainty.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 2; Fig. 7 caption; Table 1; Fig. 7a
- **Would settle it:** The fitting script and the definition of the volume used for MS.
- **Summary:** The plotted δ follows from Eq. 2 without tox; adding tox afterwards miscounts the inactive Co, so Table 1 thicknesses are off.

### B-07: constant inactive thickness

**Claim (verbatim).** "Together with dead layers at the two Co/Ir interfaces, this removes a nearly constant, temperature-independent thickness of magnetic Co from each stack" (p. 10, Sec. 4 (also p. 7: 2.6 nm in every stack))

**Internal evidence.** Inactive thickness stack by stack is 2tCo(1 − MS/M0). With M0 = 1422 and the 175 K values of Table 1: 2.4, 3.1, 3.9 and 2.4 nm for tCo = 2, 4, 6, 10 nm; with Fig. 7a at 300 K: 2.6, 3.5, 4.0, 2.6 nm. The paper checks only the 2 and 10 nm stacks. The Fig. 7c inset shows the 6 nm point clearly below the line. Table 1's own layer thicknesses predict MS = 978 and 1126 emu/cm³ for 4 and 6 nm, against the tabulated 863 and 961. Changing M0 within the paper's 1400–1450 range shifts each value by at most about 0.3 nm and does not remove the spread. The XRR thickness excesses (A-05) add a further volume uncertainty.

**Literature.** No outside source needed.

**Alternatives.** Unequal inactive thickness from unequal growth or oxidation, or errors in sample volume. Either contradicts the premise that all stacks carry the same loss.

**Standard practice.** A per-sample table with uncertainties from measured volumes (P-2, P-8, P-11).

**Strongest reading.** Every stack lacks a few nanometres of magnetic Co, between about 2.4 and 4 nm. This narrower form stands (all four MS values are well below bulk, Table 1), so the severity is Major, not Critical; constancy does not stand.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 7a, c; Sec. 3.2.1
- **Would settle it:** Moments and measured volumes for each sample with errors, or polarized neutron reflectometry.
- **Summary:** The paper's own MS values give 2.4 to 4.0 nm of inactive Co, not a constant 2.6 nm.

### B-08: sharp Si/Co interface

**Claim (verbatim).** "the HF-cleaned Si/Co interface, which we take as sharp" (p. 4, Sec. 3.1.3)

**Internal evidence.** No measurement of the Si/Co interface is shown: the TEM films grew on carbon, and the XPS profile reports no Si. The Introduction says Co–Si intermixing is expected there, citing [20].

**Literature.** Banu et al. [C-001] found nonmagnetic high-density Co about 3.5 nm thick at the Co/Si interface of HF-etched, air-exposed e-beam films; a different growth method, so it shows the possibility, not the value here.

**Alternatives.** A silicide or dead region at the bottom interface; the magnetometry only fixes the sum of all inactive Co.

**Standard practice.** Cross-section TEM with chemical mapping, XRR layer fit, or polarized neutron reflectometry (P-5).

**Strongest reading.** The bottom interface is unmeasured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 1; Sec. 3.1.3; C-001
- **Would settle it:** A depth-resolved magnetic profile of one stack.
- **Summary:** Assumed without evidence, against the Introduction's own expectation; it decides how inactive Co is split between layers.

### B-09: top layer 1.1 nm thinner

**Claim (verbatim).** "making the top layer’s magnetic thickness about 1.1 nm smaller than the bottom layer’s" (Abstract; p. 7; Sec. 4)

**Internal evidence.** The 1.1 nm is tox itself: it follows only if both layers lose the same δ and the bottom layer loses nothing at the Si interface. tox is uncertain (A-07: 1.1–2.1 nm) and the split of the measured total is not measured (B-08).

**Literature.** C-001 reports dead Co at Co/Si in a related system.

**Alternatives.** A bottom Si/Co dead region could reduce or reverse the difference; a thicker oxide would enlarge it.

**Standard practice.** A layer-resolved moment measurement (P-5, P-11).

**Strongest reading.** The layers are inequivalent and the top one loses Co to oxidation; the net difference in magnetic thickness is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1.3; Sec. 3.2.1; C-001
- **Would settle it:** Polarized neutron reflectometry giving each layer's moment.
- **Summary:** Rests on an estimated oxide thickness and an assumed dead-layer split.

### B-10: 0.15 nm left on top at 2 nm

**Claim (verbatim).** "For tCo = 2 nm, less than one monolayer of magnetic Co (about 0.15 nm) remains in the top layer" (p. 7)

**Internal evidence.** 2 − 0.75 − 1.1 = 0.15 nm, a small difference of estimates with no uncertainty. With δ = 1.0 (B-06) it is negative; with tox ≈ 2 nm (A-07) it is negative.

**Literature.** None needed.

**Alternatives.** The top layer may be wholly oxidized, or partly metallic if the bottom loses more.

**Standard practice.** State the uncertainty (P-2).

**Strongest reading.** Most of the 2 nm top layer is probably oxidized.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; Sec. 3.2.1
- **Would settle it:** Layer-resolved measurement of the 2 nm stack.
- **Summary:** The value 0.15 nm has no meaningful precision; "largely oxidized" stands.

### B-11: thin or discontinuous Co in the 2 nm stack

**Check.** Slow approach to saturation and an 11% fall of MS to 380 K (Figs. 6, 7a) fit this reading, which is worded as a suggestion. Other explanations (paramagnetic background subtraction, disordered interfacial spins) are not excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7a
- **Summary:** A hedged suggestion consistent with the data.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported (B-09, B-10), 2 Unsupported (B-05, B-08), 3 Contradicted (B-03, B-06, B-07), 0 Cannot Evaluate
- Claims that other groups depend on: B-07, B-09
- Registry changes made in this phase: none
