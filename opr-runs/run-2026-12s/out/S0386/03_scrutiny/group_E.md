# Group E: Stability

### E-01: PP/n-Si loses efficiency

**Claim (verbatim).** "The PP/n-Si device exhibits significant PCE degradation after 75 days, retaining only approximately 29% of its initial value" (Sec. 3, p.15; Abstract)

**Internal evidence.** Table S1 and Table 1: 2.14/7.46 = 28.7 %; FF x Voc x Jsc reproduces 2.14 %. Fig. 5c shows the collapse of fill factor.

**Literature.** Not applicable.

**Alternatives.** One cell; stated as an observation on it.

**Standard practice.** Replicates would show how typical it is (P-10).

**Strongest reading.** The PP/n-Si cell measured kept about 29 % after 75 days at 20-30 % RH.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c; Table S1
- **Summary:** Recomputes and is visible in the curves.

### E-02: trilayer retains 90 %

**Claim (verbatim).** "This enables the trilayer device to retain approximately 90% of its initial efficiency over the same 75-day period." (Abstract; Conclusions)

**Internal evidence.** 7.65/8.52 = 89.8 %. Table S1 lists Voc 0.48 V, which with 52.0 % and 31.5 mA/cm2 gives 7.86 %, not 7.65; Fig. 5b reads 0.47 V, which gives 7.70 %. So 0.48 appears to be a rounding or transcription slip. The absolute current scale (B-02) does not affect a ratio if the setup was the same on both days, which is not stated.

**Literature.** Not applicable.

**Alternatives.** Lamp or area changes between days.

**Standard practice.** Intermediate time points and replicates (P-10).

**Strongest reading.** The trilayer cell measured retained about 90 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; Table S1
- **Summary:** The ratio recomputes for the one cell shown.

### E-03: impermeable barrier

**Claim (verbatim).** "Crucially, the atomic impermeability of the graphene sheet serves as a robust environmental barrier." (Abstract; Conclusions)

**Internal evidence.** The trilayer cell kept 90 % against 29 % for PP/n-Si (Fig. 5). Its Rs still rose from 1.30 to 4.08 ohm cm2 and FF fell from 59.5 to 52.0 %. No water, permeation or humidity-variation measurement is made. Humidity was 20-30 %.

**Literature.** CVD graphene gave short-term but not long-term oxidation protection, with worse long-term corrosion on Cu [C-004]. The paper's own Raman shows disorder after annealing (ID/IG about 0.5).

**Alternatives.** The paper's best support: Rs rose alike in both coated cells (to 4.18 and 4.08), but only PP/n-Si's n rose (3.11 to 5.53; Tables 1, S1), so graphene did protect the junction; this does not show water is blocked. (1) The trilayer junction is graphene/oxide/Si, so polymer ageing acts mainly on a series resistance, not on the junction, with no need for impermeability. (2) Graphene may block acid contact or Si oxidation without blocking water. (3) Scatter between single cells.

**Standard practice.** A permeation test, controlled humidity series and several devices (P-4, P-5).

**Strongest reading.** Inserting graphene went with far smaller efficiency loss in this pair of cells, over 75 days at low humidity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Table S1; Sec. 3, p.15; C-004
- **Would settle it:** Humidity-controlled ageing of several devices with a water-uptake measurement under and over graphene.
- **Summary:** Better retention is observed; atomic impermeability as its cause is not tested.

### E-04: moisture cause in PP/n-Si

**Claim (verbatim).** "This has been attributed primarily to the absorption of atmospheric moisture, which leads to increased RS and parasitic charge blocking at the polymer–silicon interface" (Sec. 3, p.15)

**Internal evidence.** Table S1 shows PP/n-Si Rs rising from 1.04 to 4.18 ohm cm2. No moisture measurement or dry control is made. The trilayer Rs rose similarly (1.30 to 4.08), so the PP/n-Si loss is mostly in n and FF, not Rs alone.

**Literature.** Ref [31] abstract attributes instability of solution-processed layers to water absorption but gives no statement about this mechanism in these cells [C-001].

**Alternatives.** Silicon oxidation at the interface; PSS acidity; contact degradation.

**Standard practice.** Dry-storage control (P-4).

**Strongest reading.** Moisture is a plausible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; C-001
- **Would settle it:** Parallel ageing in dry nitrogen.
- **Summary:** No control identifies moisture in these devices.

### E-05: Gr/n-Si stable, as reported

**Claim (verbatim).** "retaining approximately 93% of its initial PCE and exhibiting a slight S-kink feature near the VOC, consistent with previously reported values" (Sec. 3, p.15, Fig. 5a)

**Internal evidence.** 4.24/4.56 = 93 %, and Fig. 5a shows an S-shaped curve.

**Literature.** Ref [9] reports that single-layer Gr/n-Si cells fell from 5.53 to 4.40 % (80 %) over 70 days with Rs doubling [C-002], a larger loss than here. Refs [10], [11], [15] were not opened.

**Alternatives.** Device and ambient differences.

**Standard practice.** Not needed for the trilayer conclusion.

**Strongest reading.** This cell kept 93 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-002
- **Would settle it:** State which earlier values agree.
- **Summary:** The number holds; the result in cited ref [9] differs.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03
- Registry changes made in this phase: none
