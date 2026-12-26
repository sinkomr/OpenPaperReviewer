# Phase 3: Group B, Electrochemistry and performance

### B-01: Pristine C20 evolves on cycling

**Check.** Fig. 2a shows capacity rising to about 218 mAh/g by cycle 50; the energy inset dips over the first ~10 cycles and then rises to slightly above its start.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Fig. 2a shows the evolution, after an initial dip.

### B-02: N20 reference fades

**Check.** Fig. 2b shows profiles moving to lower voltage and capacity, with energy falling from about 850 to about 650 Wh/kg in 50 cycles. The paper states N20 may not be optimal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Fig. 2b shows the fade.

### B-03: Pulsing accelerates N20 fade

**Check.** This is the main control for whether the protocol or the composition produces the benefit, and it is not visible.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Supplementary Fig. 6.
- **Summary:** The pulsed-N20 control is only in the supplement.

### B-04: Capacity and energy after activation

**Check.** Figs. 2a and 2d show the values (energy/capacity gives average discharge voltages of 3.29 V after and 3.59 V before activation). Per mass of active material, Li half cell; number of cells not stated (P-3). The voltage difference is treated under B-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,d
- **Summary:** Plotted data give the stated values for the cell shown.

### B-05: Lower overpotential after activation

**Check.** The main text shows no overpotential data.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Supplementary Fig. 7.
- **Summary:** GITT data are only in the supplement.

### B-06: No voltage fade after activation

**Check.** Fig. 2f shows a flat average discharge voltage of about 3.29–3.31 V over 100 cycles and discharge capacity falling from 256 to about 228 mAh/g (89%). The normalized profiles are in the supplement. One cell shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Summary:** Fig. 2f shows stable average voltage and 89% retention over 100 cycles.

### B-07: Headline performance and no voltage fade

**Claim (verbatim).** "eliminates voltage fade and yields an initial energy density of 843 Wh/kg, retaining >750 Wh/kg after 100 cycles"

**Internal evidence.** 756 Wh/kg after 100 cycles follows from about 228 mAh/g × 3.31 V (Fig. 2f). "Initial" is the first discharge after a ~5-day, 80-pulse treatment at 50 °C (Fig. 2c), not the first discharge of the material. Pristine C20 gives 682 Wh/kg at 190 mAh/g, so 3.59 V; activated C20 gives 3.29 V (843/256). The average voltage therefore falls by about 0.30 V during activation. The energy gain comes from the added capacity.

**Literature.** No outside source needed.

**Alternatives.** The flat voltage after activation could mean the voltage decrease has already occurred during activation rather than been prevented; the numbers above show that a decrease of about 0.3 V does occur then.

**Standard practice.** Cell-to-cell replicates and spread are not reported (P-3); values are per active mass, at 3–4 mg/cm², 70% active material, against Li metal (P-7).

**Authors' reply considered.** The paper gives the activated average voltage (3.29 V, p. 4) and the pristine energy and capacity (682 Wh/kg, 190 mAh/g, p. 8), and p. 8 words the claim for "transformed C20". The pristine-to-activated fall is still not stated as a voltage loss, and the abstract and p. 4 present the result as removal of the fade that transformation causes in conventional materials, so the headline sentence needs the narrower wording.

**Strongest reading.** After an electrochemical activation that lowers the average voltage from about 3.59 to 3.29 V, the cell shown delivers 843 Wh/kg (active-material basis, Li half cell) and about 756 Wh/kg after 100 cycles with no further voltage fade.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a,d,f
- **Would settle it:** Report average voltage from the first cycle through activation and 100 cycles, with replicate cells.
- **Summary:** The figures hold after activation; activation itself lowers average voltage by about 0.3 V, which the paper does not state as a loss.

### B-08: Rate capability

**Check.** No rate data appear in the main text; refs. 45 and 46 were not opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Supplementary Figs. 8b,c with test conditions matched to refs. 45 and 46.
- **Summary:** The rate data are only in the supplement.

### B-09: Protocol is optimal

**Check.** Page 7 states "we did not yet attempt any optimization of the pulsing protocol to minimize its total time." A lower upper cut-off (4.5 V) was tried (p. 22), but that is one variation. "Fast" relative to weeks of cycling stands. The p. 7 sentence concerns total time only, so it does not strictly contradict "optimal"; but no comparison shows the protocol to be optimal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; paper: p. 7
- **Would settle it:** Remove "optimal", or show a protocol optimization.
- **Summary:** No optimization is shown; the paper says it did not yet try to minimize the protocol's time.

### B-10: Transformation saturates

**Claim (verbatim).** "the transformation to a saturated state beyond which it does not proceed further, stabilizing the voltage profile and capacity"

**Internal evidence.** Fig. 2f shows stable average voltage for 100 cycles. Capacity is not stable: it falls 11%. All structural data (Fig. 3) are from after activation only; no XRD, microscopy or spectroscopy after the 100 cycles appears in the main text. In the same series, C30 and C35 gain capacity after pulsing (Fig. 5e), which the paper reads as continuing transformation; it also says these Cr-rich compositions are not fully transformed by the protocol (p. 18), so this does not show that C20 is still changing. The paper words saturation cautiously on p. 22 ("consistent with reaching a stable, saturated structure"), but states it as fact on p. 4.

**Literature.** Ref. 59 reports gradual capacity growth with spinel-like evolution over long cycling in Li–Mn–Ni–O [C-008], so slow transformation over more than 100 cycles is a known behaviour.

**Alternatives.** A flat average voltage can persist while the structure keeps changing, or while transformation gain offsets capacity loss. Nothing excludes either.

**Standard practice.** A claim of structural saturation normally compares diffraction or microscopy before and after extended cycling (P-15).

**Strongest reading.** Over 100 cycles at 30 °C, the average voltage of activated C20 does not change.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f; Fig. 5e; C-008
- **Would settle it:** XRD and ptychography of the same electrode type after 100 or more cycles.
- **Summary:** Electrochemical voltage stability is shown; no structural measurement after cycling shows the transformation stopped.

### B-11: Unprecedented Co/Ni-free performance

**Check.** Supplementary Table 3 was not available. One outside example checked, nanostructured LiMnO2, reports an estimated 820 Wh/kg initially for heat-treated material, and 660 Wh/kg at cycle 100 when coated and cycled in a concentrated electrolyte [C-009]; it is below C20 and is not an unmodified micron-sized material, so it does not contradict the statement. The claim is hedged "to our knowledge".

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-009
- **Would settle it:** Supplementary Table 3, with matched voltage windows and mass basis.
- **Summary:** The comparison table is in the supplement.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: B-07, B-10
- Registry changes made in this phase: none
