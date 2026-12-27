# Group B: Photovoltaic performance and diode analysis

### B-01: Gr/n-Si reference performance

**Claim (verbatim).** "The pristine Gr/n-Si Schottky junction solar cell exhibits typical performance, with a PCE of 4.56% and a FF of 34.5%, consistent with previous studies" (Sec. 3, p.10, Fig. 2a, Table 1)

**Internal evidence.** Fig. 2a and Table 1 agree; 0.47 V x 28.2 x 0.345 = 4.57 %. Integrating the Gr/n-Si EQE of Fig. 4a over AM1.5G [C-016] gives 20.3 mA/cm2 (400-1100 nm; at most 1.4 more below 400 nm), against 28.2 from J-V.

**Literature.** Consistent with the range the paper cites; ref [9] reports 5.53 % for a single-layer device [C-002].

**Alternatives.** An illuminated area larger than the 2.5 mm window, or lamp intensity above 100 mW/cm2, would raise Jsc.

**Standard practice.** No mask, calibration or replicate is described (P-3, P-10, P-12).

**Strongest reading.** The J-V curve of this cell, under the stated lamp, corresponds to 4.56 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 4a; C-016
- **Would settle it:** Masked re-measurement with a calibrated reference cell.
- **Summary:** The curve is consistent but the current scale is not corroborated by EQE.

### B-02: trilayer efficiency

**Claim (verbatim).** "Consequently, the trilayer device achieves a PCE of 8.52%" (Abstract; Conclusions)

**Internal evidence.** Table 1 and Fig. 2a agree (33.0 x 0.434 x 0.595 = 8.52 %). The paper's own EQE (Fig. 4a), integrated over AM1.5G [C-016], gives 21.0 mA/cm2 for this cell, not 33.0 (ratio 1.57). Adding the most that 280-400 nm could give (1.4) still leaves 22.4. At Jsc = 21.0 the same FF and Voc would give about 5.4 %.

**Literature.** No external benchmark settles the absolute value.

**Alternatives.** (1) Light collected from outside the 2.5 mm window: PEDOT:PSS and graphene extend over the oxide (Fig. 1a) and no aperture mask is stated. (2) Lamp above 1 sun or poor spectral match. (3) EQE calibrated low. (3) would scale all cells alike, but the J-V/EQE ratio is 1.39, 1.40 and 1.57, so it cannot explain all of it. Nothing in the paper excludes any of these.

**Standard practice.** Small-area silicon cells need a mask, a calibrated simulator, J-V/EQE agreement and replicate devices (P-3, P-10, P-11, P-12).

**Strongest reading.** One trilayer cell gave a J-V curve with FF 59.5 % and Voc 0.43 V; with its EQE current the efficiency would be about 5-6 %. A higher efficiency than the Gr/n-Si cell survives (B-03); the figure 8.52 % is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 4a; Table 1; C-016
- **Would settle it:** Aperture-masked J-V on a calibrated simulator, checked against EQE, on several devices.
- **Summary:** The paper's EQE implies a much smaller current than the J-V curve used for 8.52 %.

### B-03: better than Gr/n-Si

**Claim (verbatim).** "markedly outperforming the pristine Gr/n-Si reference cell (4.56%)" (Abstract)

**Internal evidence.** FF rises from 34.5 to 59.5 % (Fig. 2a), visible directly in the curve shapes. Rescaling both currents to the EQE integrals (20.3 and 21.0) still gives about 3.3 % against 5.4 %.

**Literature.** Ref [9] reports 5.53 % for another single-layer Gr/n-Si device [C-002]. That is below the trilayer's J-V value (8.52 %) but not below its EQE-rescaled value (about 5.4 %). The claim compares with this paper's own reference cell, so this does not change it.

**Alternatives.** Device-to-device spread; only one cell per type is shown (P-10).

**Standard practice.** Replicates would give the size of the gain.

**Strongest reading.** For the cells shown, the trilayer clearly outperforms the Gr/n-Si cell.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 4a; Table 1
- **Summary:** The FF gain is large and independent of the current calibration.

### B-04: better than PP/n-Si too

**Claim (verbatim).** "substantially outperforming both the pristine Gr/n-Si (4.56%) and PP/n-Si (7.46%) reference cells" (Conclusions, p.16)

**Internal evidence.** The two cells have the same FF x Voc: 0.595 x 0.434 = 0.258 V and 0.505 x 0.511 = 0.258 V. The whole J-V advantage (8.52 vs 7.46 %) is therefore the Jsc ratio 33.0/28.9 = 1.14. The EQE spectra of Fig. 4a are nearly equal for the two cells, and their AM1.5G integrals are 21.0 and 20.7 mA/cm2 (a second reading: 21.2 and 20.6; ratio 1.01-1.03) [C-016]. With those currents the efficiencies are about 5.4-5.5 and 5.3 %.

**Alternatives.** Current collection beyond the window differing between cells; cell-to-cell scatter; lamp drift. The text's recombination explanation (C-05) would also appear in EQE, and does not. A calibration offset in EQE would cancel in the ratio. The paper's side: J-V is the direct 1-sun measurement, EQE without a stated bias light can read low, and the trilayer current stays higher at day 75 (31.5 vs 25.7 mA/cm2). A shortfall would have to differ between the coated cells by about 11 %, which is not shown; day 75 repeats the same cell and area.

**Standard practice.** Several devices per type with J-V/EQE agreement (P-10, P-11).

**Strongest reading.** The trilayer and PP/n-Si cells are not shown to differ in efficiency.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 4a; Table 1; C-016
- **Would settle it:** Masked J-V and EQE on a set of devices of both types.
- **Summary:** The advantage over PP/n-Si rests on a current difference the EQE does not reproduce.

### B-05: origin of gain

**Claim (verbatim).** "This enhancement is driven primarily by significant gains in short-circuit current density (33.0 mA cm⁻²) and fill factor (59.5%)." (Conclusions; Sec. 3, p.10)

**Internal evidence.** The FF gain over Gr/n-Si (34.5 to 59.5 %) is clear and agrees with the lower Rs of Fig. 2c. The Jsc gain (28.2 to 33.0, +17 %) corresponds to EQE integrals of 20.3 and 21.0 mA/cm2 (+3 %) [C-016].

**Literature.** Not applicable.

**Alternatives.** Area or illumination differences (see B-02).

**Standard practice.** J-V/EQE agreement (P-11).

**Strongest reading.** The gain over Gr/n-Si is driven mainly by fill factor; a small current gain from antireflection is supported.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,c; Fig. 4a; C-016
- **Would settle it:** Masked J-V with EQE cross-check.
- **Summary:** The FF part holds; a large Jsc contribution is not corroborated.

### B-06: lower Voc

**Check.** Fig. 2a and Table 1: 0.43 V against 0.47 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3, p.10
- **Summary:** Read directly from the curves.

### B-07: Gr/n-Si diode parameters

**Claim (verbatim).** "The pristine Gr/n-Si cell exhibits favorable diode parameters, with n = 1.74 and ΦSB = 0.84 V, but a relatively high RS of 5.30 Ω cm²." (Sec. 3, p.10, Fig. 2b,c)

**Internal evidence.** The ln J guide line (about 24 /V) gives n near 1.6 and barrier near 0.86 V, close to the table. The slope of Fig. 2c gives Rs = 5.3 ohm cm2, as stated. Its intercept, which by the Cheung relation [C-008] equals n kT/q, is 0.083 V, so n is about 3.2, not 1.74.

**Literature.** Ref [9] reports ideality 1.01-1.13 for its Gr/n-Si cells [C-002].

**Alternatives.** Bias-dependent ideality (two-diode behaviour, interfacial layer).

**Standard practice.** Stated fit ranges and Richardson constant (P-6, P-13).

**Strongest reading.** Rs is about 5.3 ohm cm2; n depends on the method and window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; C-008
- **Would settle it:** Report fit windows and reconcile both methods.
- **Summary:** Rs holds; n is not robust across the paper's own two plots.

### B-08: PP/n-Si diode parameters

**Claim (verbatim).** "The PP/n-Si cell, by contrast, shows a large ideality factor (n = 3.11) and a reduced ΦSB of 0.69 V, but benefits from a markedly lower RS of 1.04 Ω cm²." (Sec. 3, p.10)

**Internal evidence.** The ln J guide line gives n = 3.1 and barrier 0.68 V, matching the table. Fig. 2c gives Rs = 1.02 ohm cm2, but its intercept 0.045 V gives n near 1.8 by the Cheung relation [C-008].

**Literature.** None needed.

**Alternatives.** Curvature of ln J below 0.3 V shows the data do not follow one exponential.

**Standard practice.** Fit windows (P-6, P-13).

**Strongest reading.** Rs is about 1.0 ohm cm2; n is 1.8-3 depending on method.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; C-008
- **Would settle it:** Report fit windows and reconcile both methods.
- **Summary:** Table values match one plot and not the other.

### B-09: trilayer diode parameters

**Claim (verbatim).** "The trilayer PP/Gr/n-Si cell yields the best overall diode parameters: n = 1.51, ΦSB = 0.84 V, and RS = 1.30 Ω cm²." (Sec. 3, p.10)

**Internal evidence.** The dashed guide line for this cell in Fig. 2b has slope about 20.6 /V and intercept about -14.3, giving n = 1.9 and barrier 0.79 V (A* = 112 A cm-2 K-2, 300 K), not 1.51 and 0.84 V. The same procedure reproduces the PP values (3.1, 0.68 V). The plotted points: slope is about 10 /V near 0.2-0.3 V and about 23 /V near 0.35-0.45 V, so n runs from about 1.7 to 4 with window. The best window (0.35-0.45 V) gives about 1.7 and 0.82 V. The guide lines also give Gr/n-Si a lower n (1.6) than the trilayer. Fig. 2c intercept 0.096 V gives n about 3.7 [C-008]; its slope gives Rs 1.22 ohm cm2.

**Literature.** Cheung and Cheung [C-008] define both plots.

**Alternatives.** Shunt or second transport path at low bias (reverse current is large); window choice. The dashed lines are called guides to the eye, and the paper uses dV/dlnJ only for Rs, so the table may come from an unstated fit; none is shown.

**Standard practice.** Stated window, A*, temperature and both methods in agreement (P-6, P-13).

**Strongest reading.** Rs is about 1.2-1.3 ohm cm2. n and barrier are not determined; the trilayer is not shown to have the best n.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; C-008
- **Would settle it:** Raw J-V with the fit windows marked; C-V barrier measurement.
- **Summary:** The stated n and barrier do not follow from the plotted guide line or the Cheung intercept.

### B-10: barrier set by Gr/n-Si

**Claim (verbatim).** "This indicates that the junction properties of the trilayer PP/Gr/n-Si device are primarily governed by the Gr/n-Si Schottky junction." (Sec. 3, p.10)

**Internal evidence.** The inference rests on the two barriers being 0.84 V. The trilayer guide line gives about 0.79 V (B-09), and the trilayer reverse current at -1 V (ln J about -8.7) exceeds that of Gr/n-Si (about -14.3) by a factor of roughly 250.

**Literature.** None cited.

**Alternatives.** Parallel PEDOT:PSS/Si junction through graphene defects or uncovered areas would add current; nothing excludes it.

**Standard practice.** Barrier by an independent method, such as C-V (P-5). Ref [12] shows a Mott-Schottky method for this system [C-003].

**Strongest reading.** The trilayer forward characteristic lies between the two references; its Voc (0.43 V) is nearer Gr/n-Si (0.47 V) than PP/n-Si (0.51 V), which does not by itself fix the junction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Fig. 2b; Table 1
- **Would settle it:** C-V barrier heights for all three cells.
- **Summary:** Equal tabulated barriers are not borne out by the dark J-V.

### B-11: compensation

**Claim (verbatim).** "where the expected increase in ΦSB from p-doping is likely offset by a decrease in ΦSB caused by the PEDOT:PSS deposition." (Sec. 3, p.10)

**Internal evidence.** No measurement separates the two shifts; the text says "tentatively" and calls for future work.

**Literature.** None cited.

**Alternatives.** Doping may be negligible at the Si side; the barrier values themselves are uncertain (B-09).

**Standard practice.** Kelvin probe or C-V before and after coating (P-5).

**Strongest reading.** A hypothesis consistent with equal tabulated barriers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3, p.10
- **Would settle it:** Work-function measurement of graphene before and after PEDOT:PSS.
- **Summary:** Offered as a tentative explanation without evidence.

## Group B summary

- Verdicts: 2 Supported, 5 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-09
- Registry changes made in this phase: none
