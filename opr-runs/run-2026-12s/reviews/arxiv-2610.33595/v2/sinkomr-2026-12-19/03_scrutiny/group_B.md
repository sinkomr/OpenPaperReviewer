# Group B: Magnetization, dead layer and layer asymmetry

### B-01: MS rises from about 550 to 1250 emu/cc

**Check.** Table 1 (558 and 1253 emu/cc at 175 K) and Fig. 7a (about 558 and 1255) agree with the text. The 300 K loops in Fig. 6c show high-field values of about 490 and 1230 emu/cc. The moment-to-volume normalisation (area, nominal or XRR thickness, whether tCo or 2tCo) is not stated, and no uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two end values agree across text, Table 1 and Figs. 6–7; normalisation and uncertainty are not stated.

### B-02: Temperature dependence of MS

**Check.** From Fig. 7a, 175 to 380 K: 2 nm 558 to 495 (−11.3%); 4 nm 810 to 797 (−1.6%); 6 nm 960 to 951 (−1%); 10 nm 1255 to 1222 (−2.6%). These agree with "less than 3%" and "about 11%". The bulk-Co decrease over this range is of the same order as the 10 nm change.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values read from Fig. 7a reproduce the stated 3% and 11%.

### B-03: Reduced active volume rather than reduced moment per atom

**Claim (verbatim).** "The strong thickness dependence of MS is consistent with a reduced magnetically active Co volume rather than a reduced moment per Co atom [53]." (Sec. 3.2.1, p. 6)

**Internal evidence.** MS·tCo against tCo has a negative intercept, which a nonmagnetic layer and an interfacial region of reduced moment (an interdiffused Co–Ir or Co–Si alloy) both produce. The data cannot separate the two. Neither is excluded by a measurement such as XMCD, polarised neutron reflectometry or a moment-per-atom estimate.

**Literature.** [53] is cited (abstract read in Phase 7: Co films, thickness-dependent structure, coercivity and saturation field; it does not address active volume against moment per atom; C-015).

**Alternatives.** Reduced-moment alloy layers at the interfaces; a distributed moment reduction near surfaces.

**Standard practice.** A dead-layer analysis usually states the assumption that the layer is non-magnetic and, where possible, supports it with a layer-resolved technique.

**Strongest reading.** MS(tCo) shows a thickness-independent magnetic deficit; whether it is a nonmagnetic layer or a reduced-moment region is not determined. The conclusions that follow use the deficit as a thickness, which is the same in either case.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. 3.2.1, p. 6–7; Fig. 7c
- **Would settle it:** A layer-resolved moment measurement (PNR or XMCD).
- **Summary:** "Consistent with" is correct; "rather than" is not tested.

### B-04: M0 = 1422 emu/cc is consistent with bulk hcp Co

**Check.** M0 is set by the slope of MS·tCo against tCo, which the 6 and 10 nm points control. My least-squares fit of the values read from Fig. 7a at 300 K (503, 805, 952, 1233 emu/cc, ±10) gives M0 ≈ 1431 emu/cc, and the Table 1 values at 175 K give 1434 emu/cc: both agree with 1422 and the quoted bulk range of 1400–1450 emu/cc within the reading uncertainty. The paper prints no fit parameter uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Independent fits to the plotted values give M0 of 1430 emu/cc, matching bulk Co.

### B-05: A systematic increase of δ from 0.768 to 0.778 nm

**Claim (verbatim).** "A small but systematic increase in δ of ∼0.768 nm at 175K to 0.778 nm at 380K is observed." (Sec. 3.2.1, p. 7; Fig. 7b)

**Internal evidence.** The change is 0.010 nm (1.3%) over 205 K and the Fig. 7b axis spans exactly 0.768–0.778 nm, which exaggerates it visually. No uncertainty is attached. A four-point fit of MS·tCo against tCo has large residuals (B-06 and B-07: about 40% at 2 nm), so the uncertainty on δ is much larger than 0.01 nm. A 1% change in the MS of the 2 nm stack alone (it changes by 11% between 175 and 380 K) moves δ by about the plotted amount. A smooth monotonic trend through four temperatures with no error bars is not a demonstrated systematic change.

**Literature.** None cited.

**Alternatives.** The ordinary Bloch-type decrease of M0 with temperature and the reduced Curie temperature of the thinnest stack (the paper's own B-12), neither of which is a change in dead-layer thickness.

**Standard practice.** Fit uncertainties and a check of the fit against the data (P-3, P-26).

**Strongest reading.** The fitted δ values at the four temperatures differ by 0.01 nm. That difference is not shown to exceed the uncertainty of the fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 7b; Sec. 3.2.1, p. 7
- **Would settle it:** The fit uncertainty of δ at each temperature, from the residuals and the Ms uncertainty.
- **Summary:** A 0.01 nm change without uncertainty from a four-point fit with large residuals is not a trend.

### B-06: Each stack holds about 2.6 nm of inactive Co

**Claim (verbatim).** "Each stack thus contains tin ≈ 2 × 0.75 + 1.1 = 2.6 nm of inactive Co" (Sec. 3.2.1, p. 7)

**Internal evidence.** The paper checks this only for the 2 and 10 nm stacks. I computed the inactive thickness of every stack as T_in = 2·tCo·(1 − MS/M0), with the paper's M0 = 1422 emu/cc (using M0 = 1440 changes the values by under 0.1 nm):

| Stack | MS, Table 1 (175 K) | T_in (nm) | MS, Fig. 7a (300 K, ±10) | T_in (nm) |
|---|---|---|---|---|
| 2 nm | 558 | 2.43 | 503 | 2.59 |
| 4 nm | 863 | 3.14 | 805 | 3.47 |
| 6 nm | 961 | 3.89 | 952 | 3.97 |
| 10 nm | 1253 | 2.38 | 1233 | 2.66 |

The 4 and 6 nm stacks lack 0.5–0.9 and 1.3 nm more than 2.6 nm. A 3% error in MS (not stated by the paper) is 0.15 nm for the 4 nm stack and 0.25 nm for the 6 nm stack, so the excess is 3 to 5 times that. Separately, Table 1 gives 863 emu/cc for the 4 nm stack but Fig. 7a shows about 810 (175 K) and 805 (300 K) while Fig. 6c saturates near 860: the 4 nm value differs between figures by about 6%. The XRR thicknesses (A-03) are 2.1 and 3.1 nm above nominal for the 2 and 4 nm stacks, so normalising by the measured thickness (if the excess is Co) would give much larger T_in for those two stacks.

**Literature.** None.

**Alternatives.** Thickness and normalisation errors, sample-to-sample differences in oxide or interface, and a bad MS for the 4 nm stack.

**Standard practice.** Show the thickness series with its fit residuals; use measured thicknesses (P-26, P-16).

**Strongest reading.** The 2 and 10 nm stacks lack about 2.4–2.7 nm of magnetic Co against bulk, as the paper says. The 4 and 6 nm stacks lack 3.1–3.5 nm and 3.9–4.0 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Table 1; Fig. 7a; Fig. 6c; Sec. 3.2.1, p. 7
- **Would settle it:** Moment per area against measured Co thickness for repeated depositions, with uncertainties.
- **Summary:** The paper's own MS values give 3.1–3.9 nm for the 4 and 6 nm stacks, not 2.6 nm.

### B-07: The bottom layer loses only δ ≈ 0.75 nm

**Claim (verbatim).** "whereas the bottom layer loses only δ ≈ 0.75 nm" (Sec. 3.2.1, p. 7; Table 1)

**Internal evidence.** Eq. (2) with a single intercept fixes only the total inactive thickness per stack; it does not say how much sits in the top layer, the bottom layer, the Co/Ir interfaces, the Si/Co interface or the oxide. δ = 0.75 nm is obtained by subtracting an XPS-derived tox (one stack, about ±40%, A-07) from a total of 2.6 nm and halving, on the assumption that the Si/Co interface adds nothing (A-09). The bookkeeping is also not self-consistent. Fig. 7b gives δ ≈ 0.77 nm from Eq. (2), whose term 2δ/tCo is a loss of 2δ per Co layer; if MS is normalised to the nominal Co volume 2tCo (the paper does not say), the stack deficit is 4δ ≈ 3.1 nm, not the 2 × 0.75 + 1.1 = 2.6 nm of Table 1. The Fig. 7 caption calls δ "per buried interface" and says the fit uses tox = 1.1 nm, but Eq. (2) contains no tox.

Recomputed fit of Eq. (2) to the plotted values (Fig. 7a, 300 K): M0 ≈ 1431, δ ≈ 0.80 nm, residuals +44% (2 nm), −6% (4 nm), −10% (6 nm), +3% (10 nm); with the Table 1 values, +38%, −3%, −12%, +3%. Eq. (2) with M0 = 1422 and δ = 0.775 gives 320 emu/cc for the 2 nm stack against about 500 plotted, and 1055 for 6 nm against 952.

**Literature.** The model is cited as [14] (record only; C-013).

**Alternatives.** Any other split of 2.6 nm between interfaces and oxide fits the same intercept.

**Standard practice.** A dead-layer model with several unresolved contributions needs additional constraints; the fit should reproduce the data (P-26).

**Strongest reading.** The thickness series gives a total deficit of about 2.4–2.7 nm for the 2 and 10 nm stacks. Its division between the layers is an assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-09
- **Basis:** paper: Eq. (2); Table 1; Fig. 7; Sec. 3.2.1, p. 7
- **Would settle it:** A layer-resolved moment measurement or a series with a capped or oxide-free stack.
- **Summary:** The magnetization intercept cannot apportion the deficit; the fit misses the 2 and 6 nm stacks by 10–44%.

### B-08: The top layer is about 1.1 nm magnetically thinner than the bottom layer

**Claim (verbatim).** "making the top layer’s magnetic thickness about 1.1 nm smaller than the bottom layer’s" (Abstract; Sec. 3.2.1, p. 7; Conclusion p. 10; Table 1; Fig. 12)

**Internal evidence.** Stated as the difference tox. It follows only if: the oxide is 1.1 nm in every stack (A-08, unsupported), the Si/Co interface has no more inactive Co than the top Co/Ir interface (A-09, unsupported), and the two Co/Ir interfaces have equal δ although the bottom Co/Ir interface is Ir grown on Co and the top is Co grown on Ir (an asymmetry the paper does not test). Table 1's ttop and tbot (0.2, 2.2, 4.2, 8.2 and 1.3, 3.3, 5.3, 9.3 nm) are thus outputs of those assumptions and carry no uncertainty (about ±0.4 nm from tox alone, A-07).

**Literature.** None independent of the paper.

**Alternatives.** If the Si/Co interface carried a dead layer of about 1 nm, the asymmetry would vanish; if the top Co/Ir interface were more intermixed than the bottom one, it would grow. The paper's own XRR shows the 2 and 4 nm stacks thicker than nominal (A-03).

**Standard practice.** An asymmetry of this kind is normally shown by a layer-resolved measurement (PNR, XMCD) or by comparing with a capped control (P-6, P-8).

**Strongest reading.** The top Co layer has an oxidised region of about 1 nm on the 10 nm stack, which the bottom layer lacks. The net difference in magnetic thickness between the layers is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-08, A-09, B-07
- **Basis:** paper: Sec. 3.2.1, p. 7; Table 1; A-08; A-09
- **Would settle it:** Layer-resolved magnetometry (PNR or XMCD) on the four stacks, or the same stacks with a capping layer.
- **Summary:** The 1.1 nm top–bottom difference is the XPS oxide thickness, carried over under unverified equalities.

### B-09: Less than one monolayer of magnetic Co remains in the top layer of the 2 nm stack

**Check.** ttop = 2 − 0.75 − 1.1 = 0.15 nm is a difference of numbers each uncertain by several tenths of a nm (A-07, B-07). With ±0.4 nm on tox and ±0.3 nm on δ the result ranges from slightly negative to about 0.8 nm, so "less than one monolayer" is not distinguishable from a layer of several monolayers. The qualitative statement that the top layer of the 2 nm stack is mostly lost is plausible but not measured; the 2 nm stack's MS(T) and slow saturation (B-12) are consistent with some residual thin Co.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** B-08
- **Summary:** The 0.15 nm is a small difference of uncertain terms; "mostly oxidized" is plausible, "0.15 nm" is not measured.

### B-10: A 5 nm Ir spacer decouples the Co layers

**Claim (verbatim).** "which decouples the two Co layers so that each responds to its own interfaces" (Sec. 1, p. 1; Sec. 3.2, p. 4)

**Internal evidence.** No coupling measurement is shown (no minor loops, no layer-resolved data). The paper itself says that apart from "weaker magnetostatic (Néel) coupling through correlated roughness [51]" the layers are independent "to first order".

**Literature.** Parkin [33] (abstract reached, C-001): oscillatory indirect exchange with a period of about 10 Å through transition-metal spacers, with strength lowest for 5d metals. A 5 nm Ir spacer spans five such periods, so direct indirect-exchange coupling is expected to be negligible; this is not what the abstract states and is my reading.

**Alternatives.** Magnetostatic coupling between the layers (domain-wall stray fields in thin, continuous in-plane films) can synchronise the reversal of two layers. The paper's own limitation sentence acknowledges it.

**Standard practice.** Independence is normally checked by a minor-loop or FMR measurement.

**Strongest reading.** Indirect exchange across 5 nm of Ir is expected to be negligible; magnetostatic coupling is not excluded, and the independence of reversal is assumed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. 3.2, p. 4; C-001
- **Would settle it:** A minor loop of one layer or FMR of the stacks.
- **Summary:** Exchange decoupling is expected at 5 nm; magnetostatic coupling is acknowledged and not tested.

### B-11: Coupling through Ir is significant only below about 1 nm

**Check.** C-001 (abstract only): period about 10 Å, strength weakest for 5d metals. The abstract does not state the decay length or the 1 nm cut-off, which is the part of the claim that is a number. Changed in Phase 7 from Supported: only the narrower statement (oscillatory coupling, weakest for 5d metals) is established. It is used only to justify a 5 nm spacer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** The abstract supports oscillatory coupling, weakest for 5d metals; the 1 nm cut-off for Ir was not seen.

### B-12: The 2 nm stack holds thin or discontinuous Co with a reduced Curie temperature

**Check.** The stack's MS falls by 11% from 175 to 380 K against 1–3% for the others, and its loop approaches saturation only slowly up to about 3 kOe (Figs. 6, 7a), which fits a distribution of small or weakly coupled regions. The paper offers it as a suggestion, cites a thickness-dependent Curie-temperature study [52] (abstract read in Phase 7: the Curie temperature falls rapidly with decreasing film thickness; C-014), and the observation is directly visible in the figures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 11% drop and slow saturation are in Figs. 6–7; the interpretation is hedged.

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-07, B-08 (D-08, E-05, E-08, F-01, F-02)
- Registry changes made in this phase: none (B-06's text was changed to the "Each stack ..." sentence while the registry was being written).
