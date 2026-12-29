# Phase 3: Group D: c-axis resistivity

### D-01: Temperature dependence similar to crystals

**Check.** Fig. 4c shows the same curve shape as the literature; [33] reports metallic c-axis transport in Tl2201 [C-006] and [34] reports metallic rho_c [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-005; C-006
- **Summary:** The metallic temperature dependence matches published crystals.

### D-02: Transition widths of 1-2 K

**Claim (verbatim).** "The superconducting transition widths are typically ∆Tc ∼ 1–2 K, compared with ∆Tc ≳ 4 K reported for comparable bulk single crystals" (p.5)

**Internal evidence.** The paper defines Delta Tc from susceptibility (20-80 %, p.10) and shows no susceptibility for any device. Applying 20-80 % of the shoulder value to the resistive curves of Fig. 4b (pixel measurement on a 900 dpi render) gives about 2 K (13 K curve), 2.9 K (31 K), 2.5 K (42 K) and 3.4 K (53 K); 10-90 % gives about 3-5 K.

**Literature.** The bulk figure of 4 K or more was not verified: [16], [33], [34] abstracts give no widths; [17], [35] not opened.

**Alternatives.** A different criterion or different, sharper curves would give 1-2 K; neither is shown.

**Standard practice.** Stating the criterion and per-device values is normal (P-3).

**Strongest reading.** The plotted device transitions are a few kelvin wide.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p.10
- **Would settle it:** A table of Tc and width per device with the resistive criterion used.
- **Summary:** The plotted resistive transitions are wider than the quoted 1-2 K and the criterion is undefined.

### D-03: Resistivity falls with hole doping

**Check.** Table III averages rise monotonically with Tc from 290 (15 K) to 1592 mOhm cm (86 K), i.e. fall with increasing doping.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table III, Fig. 4b
- **Summary:** The tabulated averages are monotonic in Tc.

### D-04: c-axis resistivity about three times larger

**Claim (verbatim).** "we obtain absolute ρc (T ) values approximately three times larger than previously reported" (Abstract; Fig. 4c)

**Internal evidence.** Fig. 4c at about 275 K: device about 465, literature about 140-180 mOhm cm (ratio 2.6-3.3). Table II: rho(200 K) = 292 for the 13 K state. Nine devices of different size give values of the same order (Table II), for example 750-815 at 79-80 K from cross-sections of 2 to 24 square micrometres. No uncertainty on l, w, t or rho is given.

**Literature.** Literature curves are taken from [17], [33], [34] as plotted; their full texts were not opened here. Rourke et al. [C-001] quote bulk anisotropy of 2.5e3 at 30 K, lower than this work.

**Alternatives.** Geometry error: SEM dimensions would need a 3-fold error, unlikely. Microcracks or delamination across the c current would raise rho and keep the temperature dependence and RRR; size-independence across nine devices makes this less likely but it is not tested by imaging the channels after cooling. Misalignment of the channel from c would lower, not raise, rho. Extrinsic short circuits in bulk crystals are a possible reason for lower literature values.

**Standard practice.** Dimension uncertainties and a post-measurement cross-section of a channel would be normal for a tier-3 value (P-7, P-12).

**Strongest reading.** Devices made this way give rho_c about three times the published curves at 13 K, reproducibly in order of magnitude across nine devices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Table II, Fig. A1
- **Summary:** The measured devices give a c-axis resistivity about three times the plotted literature values.

### D-05: Consistency across devices

**Claim (verbatim).** "The results are mutually consistent across all devices and dopings studied, demonstrating that the enhancement of ρc is reproducible and is not associated with a particular device geometry or sample." (p.5)

**Internal evidence.** Table II: at 25 K three devices give 307, 342, 357 (about 16 % spread); at 79-82 K values are 815 and 1014 (24 %). Table III 'Samples studied' sums to 24 although the text says 26 measurements, and the 35 K row (418 +/- 16) matches, to rounding, the mean of 390, 419 and 443 (417 +/- 15 s.e.m.), three anneals of the single device AM-acdev4 at 31, 36 and 39 K (reviewer recomputation). The 29 K (340) and 35 K (375) entries of Table II then fall in no row. Device AM-acdev4 gives 11 of the 26 entries. The single 86 K value (1592) follows a 300 C step, above the temperature at which the Methods say devices deform.

**Literature.** None.

**Alternatives.** Scatter at the 15-25 % level can come from geometry, doping assignment or damage from repeated anneals.

**Standard practice.** Counts per independent device with scatter is normal (P-10, P-11).

**Strongest reading.** All nine c-axis devices give rho_c well above the literature; device-to-device agreement is at the 10-25 % level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables II, III, p.9
- **Would settle it:** Re-tabulate Table III by independent device with standard deviations and Tc of each entry.
- **Summary:** Agreement is at the 10-25 % level and Table III counts anneals of one device as samples.

### D-06: Average enhancement 2.9 +/- 0.3 at 200 K

**Check.** The single-crystal values used for each doping, the matching rule and the meaning of +/- 0.3 are not given, so the average cannot be recomputed from the paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5
- **Would settle it:** A table of the literature value matched to each device entry.
- **Summary:** The comparison values behind the average are not listed.

### D-07: Above every previous measurement

**Check.** Fig. 4c plots [17], [33], [34] near 13 K. [16] and [35] are not plotted there; full texts of [16], [17], [33]-[35] could not be opened (abstracts only for [16], [33], [34], none for [17], [35]).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-004; C-005; C-006; C-008
- **Would settle it:** A table of all published rho_c values with Tc and reference.
- **Summary:** The published values needed to check 'every' were not accessible.

### D-08: Not an issue of disorder (RRR)

**Claim (verbatim).** "This is clearly not an issue of disorder: the residual resistivity ratio at Tc for the microstructured device (≈ 22) is larger than that of the bulk crystal datasets (11.8–12.5)." (p.5)

**Internal evidence.** Fig. 4c: rho(300 K)/rho(Tc) of the green curve is about 20, consistent with the quoted 22 given reading error; literature curves about 11-12.

**Literature.** None needed.

**Alternatives.** A geometric factor such as cracks leaves RRR unchanged and is not 'disorder'; added point disorder would lower RRR.

**Standard practice.** Sound argument for point disorder.

**Strongest reading.** The higher rho_c is not caused by added elastic scattering in the devices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** A larger residual resistivity ratio argues against added disorder as the cause.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
