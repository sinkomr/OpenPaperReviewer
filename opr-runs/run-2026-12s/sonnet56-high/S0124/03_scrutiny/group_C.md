# Phase 3: Group C, saturation magnetization and inactive Co

### C-01: MS against thickness and temperature

**Check.** The values traced from Fig. 7a at 175/250/300/380 K are 558/528/504/496 (2 nm), 810/806/804/797 (4 nm), 961/955/953/952 (6 nm) and 1253/1245/1233/1224 (10 nm) emu cm-3, and saturation of the loops in Fig. 6 agrees. The quoted changes (11 % for 2 nm, under 3 % otherwise) reproduce. Table 1 lists 863 for 4 nm at 175 K where Fig. 7a shows 810; the text does not say which volume normalizes M.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Trends reproduce from the plotted data; one 4 nm value differs between Table 1 and Fig. 7a.

### C-02: thin or discontinuous Co with lower Curie temperature

**Check.** Offered as a suggestion, it fits the stronger temperature dependence and slow approach to saturation of the 2 nm stack. Thickness-dependent Curie temperature of ultrathin films is established [C-012]. No microscopy of the top layer tests discontinuity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A plausible reading, worded as a suggestion.

### C-03: reduced active volume rather than reduced atomic moment

**Check.** MS normalized to nominal Co volume falls as the layer thins, the usual dead-layer behaviour, and "consistent with" is the stated strength. The cited ref. [53] does not state reduced active volume in its abstract [C-013]. Magnetometry alone cannot separate the two readings.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with a dead layer, as worded.

### C-04: fitted M0 matches bulk Co

**Check.** A refit of the four 300 K values read from Fig. 7c gives a slope of about 1420 to 1440 emu cm-3, inside the bulk range quoted. The agreement concerns the slope only; the intercept is treated under C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fitted slope reproduces and matches bulk hcp Co.

### C-05: the dead-layer fit contains no oxide term

**Claim (verbatim).** "Dead-layer thickness δ per buried interface from fits of Eq. (2) with tox = 1.1 nm at each temperature" (Fig. 7 caption, p. 7)

**Internal evidence.** Eq. (2) is MS = M0(1 - 2 delta/tCo) and has no tox. The red line in Fig. 7c (traced from the PDF) has slope 1420 and x-intercept 1.525 nm. Under Eq. (2) delta = 1.525/2 = 0.76 nm, which is the value plotted in Fig. 7b (0.77 nm). So the plotted delta comes from a fit with no oxide term, against the caption "with tox = 1.1 nm". Also, MS is referred to the total Co of two layers, 2 tCo: the inactive thickness per stack is then 2 x 1.525 = 3.05 nm, which equals 4 delta, not 2 delta + tox. With tox = 1.1 nm entered properly, delta would be (3.05 - 1.1)/2 = 0.98 nm.

**Literature.** The dead-layer form is standard; ref. [14] was not opened [C-016].

**Alternatives.** A different normalization of MS would change the bookkeeping, but the paper states none, and Table 1 with Fig. 7c is consistent with M per total Co volume.

**Standard practice.** State the normalization volume, write the fitted equation with every term, and give the fit uncertainty (P-4, P-25).

**Strongest reading.** The data give a total inactive thickness of about 3 nm per stack on average; its split between dead layers and oxide is not determined by this fit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2); Fig. 7 caption; Fig. 7b, c
- **Would settle it:** The fit expression actually used and the Co volume used to normalize MS.
- **Summary:** The plotted delta follows from Eq. (2) without the oxide term that the caption says it includes.

### C-06: weak rise of delta with temperature

**Claim (verbatim).** "A small but systematic increase in δ of ∼0.768 nm at 175K to 0.778 nm at 380K is observed." (Sec. 3.2.1, p. 7, Fig. 7b)

**Internal evidence.** delta changes from 0.768 to 0.778 nm, 0.01 nm over 200 K.

**Literature.** No literature point is needed.

**Alternatives.** Fit noise, sample remounting and normalization errors all exceed this. A refit of the 300 K points gives an intercept uncertainty of about 0.3 nm, that is 0.15 nm in delta.

**Standard practice.** Uncertainties on delta at each temperature (P-15, P-17).

**Strongest reading.** delta is the same at all four temperatures within any realistic uncertainty.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7b
- **Would settle it:** Error bars on delta from the fits.
- **Summary:** The 0.01 nm change is far below the fit uncertainty.

### C-07: 2.6 nm of inactive Co in each stack

**Claim (verbatim).** "Each stack thus contains tin ≈ 2 × 0.75 + 1.1 = 2.6 nm of inactive Co, out of 4–20 nm of Co" (Sec. 3.2.1, p. 7)

**Internal evidence.** The sum 2 x 0.75 + 1.1 = 2.6 nm reproduces. The measured deficit per stack is 2 tCo (1 - MS/1422). At 175 K with the Table 1 MS it is 2.43, 3.14, 3.89 and 2.38 nm (tCo = 2, 4, 6, 10); at 300 K with Fig. 7a it is 2.59, 3.48, 3.96 and 2.66 nm. The rounded Table 1 thicknesses predict MS = 533, 978, 1126, 1244 (498, 960, 1114, 1237 from an unrounded 2.6 nm) against measured 558, 863, 961, 1253. The fit of C-05 itself implies 3.05 nm.

**Literature.** Not at issue.

**Alternatives.** Errors in nominal Co thickness (A-04) would shift every value; this does not rescue a common 2.6 nm.

**Standard practice.** The derived per-stack thickness should be shown against the measurement for each sample (P-4).

**Strongest reading.** About 2.4 to 2.7 nm of Co is missing in the 2 and 10 nm stacks and about 3.1 to 4.0 nm in the 4 and 6 nm stacks.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Table 1; Fig. 7a, c
- **Would settle it:** MS with uncertainties (film area and measured Co thickness) for each stack.
- **Summary:** The paper's own MS values give 2.4 to 4.0 nm, not 2.6 nm in each stack.

### C-08: the 2 and 10 nm stacks lack about 2.6 nm

**Check.** Recomputed: 2.4 nm at 175 K and 2.6 to 2.7 nm at 300 K for both stacks, against M0 = 1422 emu cm-3. The sentence is restricted to these two samples and is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic on the measured values reproduces.

### C-09: a nearly constant inactive thickness in each stack

**Claim (verbatim).** "this removes a nearly constant, temperature-independent thickness of magnetic Co from each stack" (Sec. 4, p. 10; also Sec. 1)

**Internal evidence.** This is the organizing result. The paper's MS values give a missing thickness of 2.4 to 3.9 nm at 175 K and 2.6 to 4.0 nm at 300 K (numbers under C-07); the spread, about 1.5 nm, is larger than the 1.1 nm asymmetry the paper builds on it. The fitted line in Fig. 7c (MS tCo = 1420 (tCo - 1.525)) predicts 676 for tCo = 2 nm against a plotted point of 990, and 6370 for 6 nm against 5790. Temperature independence does hold for tCo of 4 nm and above (MS changes by under 3 %), but not at 2 nm (11 %).

**Literature.** A constant dead layer is a common model, not a guaranteed property of sputtered films: interfaces, continuity and crystallinity can change with thickness.

**Alternatives.** Thickness errors in the nominal values (A-04 shows totals off by up to 3 nm), sample-area errors and a different top-layer morphology at 2 nm would each produce or hide a trend. None is quantified.

**Standard practice.** MS with error bars, measured Co thickness, and ideally more thicknesses (P-3, P-4, P-25).

**Strongest reading.** Established: every stack lacks magnetic Co, 2.4 to 3.9 nm at 175 K (equal in the 2 and 10 nm stacks, Sec. 3.2.1), nearly temperature independent for tCo of 4 nm and above. Near-constancy is not shown; without error bars it is also not firmly excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 7a, c; Sec. 4
- **Would settle it:** Measured Co thickness and film area with uncertainties, so that MS tCo against tCo can be tested for a single intercept.
- **Summary:** Every stack lacks magnetic Co, but the paper's own values give 2.4 to 3.9 nm at 175 K, not a shown constant.

### C-10: top layer magnetically thinner by 1.1 nm

**Claim (verbatim).** "making the top layer’s magnetic thickness about 1.1 nm smaller than the bottom layer’s." (Abstract; Sec. 3.2.1; Sec. 4)

**Internal evidence.** The 1.1 nm is tox itself: Table 1 sets ttop = tCo - delta - tox and tbot = tCo - delta. It is not measured. No layer-resolved probe is used. It inherits B-02 and B-03 (tox of 1.6 to 2.1 nm from the plotted areas) and C-05.

**Literature.** Oxidation of uncapped Co is established [C-005].

**Alternatives.** The model gives no dead layer to the Si/Co interface. Sec. 1 says Co-Si intermixing is expected there, while Sec. 3.1.3 takes the same interface "as sharp": an assumption the paper states but does not test, and the Abstract drops. A silicide-type dead layer of the order of a nanometre would reduce, remove or reverse the asymmetry. The bottom Co/Ir and top Ir/Co interfaces are also assumed equal.

**Standard practice.** Layer-resolved magnetization (polarized neutron reflectometry, or XMCD depth sensitivity) or control stacks: capped, and single Co layers on Si and on Ir (P-10, P-18).

**Strongest reading.** The top layer loses some Co to oxidation. Whether it ends up magnetically thinner than the bottom layer, and by how much, is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Table 1; Sec. 1; Sec. 3.1.3; Sec. 3.2.1
- **Would settle it:** A capped twin of the series, or polarized neutron reflectometry on one stack.
- **Summary:** Oxidation of the top layer is shown; the size and even the sign of the layer difference rest on unmeasured assumptions.

### C-11: less than a monolayer left on top at 2 nm

**Claim (verbatim).** "For tCo = 2 nm, less than one monolayer of magnetic Co (about 0.15 nm) remains in the top layer, so this layer is almost fully oxidized and the bottom layer carries most of the moment." (Sec. 3.2.1, p. 7)

**Internal evidence.** 2 - 0.75 - 1.1 = 0.15 nm (Table 1 rounds to 0.2). It is the difference of two estimates whose uncertainties (delta about 0.15 nm, tox at least 0.5 nm) exceed the result, on a stack whose XRR thickness is 2.1 nm above nominal.

**Literature.** No source is needed.

**Alternatives.** With tox from the plotted areas the top layer would be entirely oxidized; with a thicker actual Co layer, several monolayers could remain.

**Standard practice.** Direct evidence of the top layer state (P-18).

**Strongest reading.** The top Co of the 2 nm stack may be largely oxidized.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; Sec. 3.2.1
- **Would settle it:** Cross-section TEM/EELS of the 2 nm stack.
- **Summary:** The remainder is smaller than the uncertainty of the numbers it is subtracted from.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05, C-07, C-09, C-10
- Registry changes made in this phase: none
