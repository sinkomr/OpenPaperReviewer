# Group D: Stochasticity and field response

### D-01: Sweep-to-sweep variation

**Check.** S6, S7 and Fig. 3 show that switching currents, and hence single-sweep eta, change between consecutive sweeps in sign and size. This is the observation; what causes it is judged in D-06. Whether 'experimental parameters are unchanged' includes residual flux is not established (P-12).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, S6, S7
- **Summary:** Single-sweep eta plainly varies.

### D-02: Temperature dependence

**Claim (verbatim).** "As the temperature increases from 0.25 to 1.5 K (Fig. 3d&e), the average magnitude decreases, but stochastic polarity and amplitude persist." (Results, p.5)

**Internal evidence.** Fig. 3e: mean |eta| over six sweeps, read from the bars (about +/-0.3%), is 3.1, 2.0, 4.4, 1.5, 0.8 and 0.6% at 0.25 to 1.5 K. It falls overall but not monotonically. At 1.25 K all six values are negative, so 'stochastic polarity' is not seen at that temperature.

**Literature.** Not applicable.

**Alternatives.** Narrowing of the switching distribution on warming would give the same trend.

**Standard practice.** Six sweeps per temperature cannot fix a mean or a distribution (P-8).

**Strongest reading.** The spread of single-sweep eta is smaller at 1.25-1.5 K than at 0.25-0.75 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d, e
- **Would settle it:** More sweeps per temperature.
- **Summary:** Trend is non-monotonic and polarity is uniform at 1.25 K.

### D-03: Oxidized-device range

**Claim (verbatim).** "Device 12, for example, shows sweep-to-sweep variations of the diode efficiency between −30.86% and 17.07% (Figs. S3 to S5)." (Results, p.5)

**Internal evidence.** The values -30.86% and 17.07% are annotated in Fig. S4, whose caption says Device 13, not Device 12; Device 13 elsewhere is the etched device with a 75 ohm normal-state dV/dI, while S4 shows about 2.4 ohm. In S4e and f the two curves nearly coincide, yet eta is -30.86% and -14.07% from onsets of 16.8/31.8 and 17.4/23.1 uA on a smooth foot.

**Literature.** Not applicable.

**Alternatives.** As C-03: the onset criterion, not a change of critical current, can set the value.

**Standard practice.** As C-03 (P-5, P-7, P-10).

**Strongest reading.** Forward and backward curves of this oxidized device differ visibly in sweep #1 and little or not at all above the foot in the others.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4, p.5
- **Would settle it:** A stated criterion, eta against threshold, and a corrected device label.
- **Summary:** Values rest on unstated onsets and the device label conflicts.

### D-04: Survives field cooling

**Check.** S8 and S9 show forward/backward switching differences of both signs after cooling in 1 T and removing the field. The observation stands; the same data bear on D-09. Remanent field of the magnet after 1 T is not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. S8, S9
- **Summary:** Variation persists after field cooling.

### D-05: Time-dependent fluctuations ruled out

**Claim (verbatim).** "Control measurements presented in Fig. S12 further rule out ordinary time-dependent fluctuation near the critical current as the origin of the observed stochasticity." (Results, p.6)

**Internal evidence.** S12 records voltage against time at fixed bias (68, 70, 72, 74 uA) for about 20 min in two runs. It shows no telegraph switching. The transition lies between 70 and 72 uA in run A and between 72 and 74 uA in run B, so the switching current itself differs between ramps.

**Literature.** Ramp-to-ramp randomness of the switching current arises from fluctuation-activated escape during the ramp (C-010).

**Alternatives.** A device can be quiet at fixed bias below or above switching and still switch at a different current on each ramp. The traces sample four bias points 2 uA apart, not the distribution of switching events.

**Standard practice.** Switching statistics need repeated ramps (P-9).

**Strongest reading.** No slow two-level telegraph switching was seen at four bias points over about 20 min in two runs. This narrower statement about time-dependent fluctuation is established; exclusion of ordinary ramp-to-ramp scatter as the origin of the stochasticity is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S12; C-010
- **Would settle it:** Histograms of switching current for each polarity from repeated ramps at the sweep rate used.
- **Summary:** No telegraph switching at fixed bias is shown; ramp-to-ramp switching scatter is not tested.

### D-06: Stochasticity indicates TRS-breaking domains

**Claim (verbatim).** "the response is stochastic, with sweep-dependent polarity and magnitude, indicating metastable TRS-breaking domain configurations." (Abstract; Discussion p.7-8)

**Internal evidence.** The evidence is the sweep-to-sweep variation (D-01) and its removal by a field (D-07). Nothing measures a domain. The interpretation also presumes a diode effect of definite local sign, which is not established (C-04).

**Literature.** Le et al. and Ge et al. attribute polarity changes to domains, but they report them on thermal cycling and, in Le et al., with temperature (C-001, C-002). Sweep-to-sweep reversal at fixed temperature is not what those works report.

**Alternatives.** Random switching currents; flux trapped or re-trapped at each excursion into the normal state; residual magnet field; heating. A field would narrow or bias the first two without any time-reversal-breaking order in the material. The data do not separate these from domains.

**Standard practice.** A claim of a new internal order needs a test whose outcome differs from the ordinary ones: polarity memory, distributions, or dependence on thermal history (P-9, P-11, P-12).

**Strongest reading.** Switching behaviour is not reproducible from ramp to ramp in the asymmetric devices. Domains are one untested hypothesis for it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Figs. 3, 4, S6-S9, S12; C-001; C-002
- **Would settle it:** Show that the mean of Ic+ - Ic- over many ramps is nonzero within a cooldown and changes sign between cooldowns through the transition of the proposed order.
- **Summary:** Ordinary stochastic switching explains the data and is not excluded.

### D-07: Field stabilizes polarity and amplitude

**Claim (verbatim).** "a field of 0.1 T largely fixes the polarity while leaving a broad distribution in amplitude (Fig. 4). At 0.2 T, both the polarity and the amplitude become stable and reproducible." (Results, p.6; Abstract)

**Internal evidence.** Fig. 4, Device 13, nine sweeps per field, read from bars (about +/-0.3%): at +0.1 T all nine positive (0.3 to 4.3%), at -0.1 T all negative (-1.5 to -6.5%); at +0.2 T 0.9 +/- 0.05%, at -0.2 T -1.05 +/- 0.06%; at 0 T eight values lie between -3.8 and +1.6% and one bar runs off the +10% axis (the colour scale suggests about 13%), a mean consistent with zero. The sign is odd in B.

**Literature.** Field-induced, field-odd critical-current nonreciprocity is common in superconducting films (C-005).

**Alternatives.** Not needed for the observation itself.

**Standard practice.** One polarity sequence on one device with the field order unstated (P-8).

**Strongest reading.** In Device 13 a field of 0.1 T gives a field-odd nonreciprocity of fixed sign, and at 0.2 T it is reproducible.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Shown directly with nine sweeps per field.

### D-08: Device 14 shows the same evolution

**Claim (verbatim).** "The same field-induced evolution is observed in Device 14 (Figs. S10 and S11)." (Results, p.6)

**Internal evidence.** S11 shows Device 14 at +0.1 T out-of-plane only: no reversed field and no 0.2 T out-of-plane, so the sign reversal and the two-step narrowing are not replicated. S10 is in-plane (0.2 T mixed, 0.3 T one sign). The dV/dI shapes in S10 (0.3 T) and S11 differ strongly from zero field (peaks near 500 ohm against a 48 ohm plateau), which the text does not discuss.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Replication should repeat the field values and signs (P-7, P-8).

**Strongest reading.** Device 14 also switches with a fixed sign at +0.1 T out-of-plane.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S10, S11
- **Would settle it:** Device 14 at -0.1 T and +/-0.2 T.
- **Summary:** Only one out-of-plane field and sign was replicated.

### D-09: Field selects preexisting domains

**Claim (verbatim).** "the external magnetic field selects and stabilizes the preexisting, metastable nonreciprocal state." (Results p.6; Abstract)

**Internal evidence.** Fig. 4 shows control while the field is applied. No measurement shows that a polarity set by a field remains after the field is removed. S8 (1 T out-of-plane field cooling, then removed; starting temperature not stated) shows mixed signs, so a much larger field leaves no memory.

**Literature.** Ge et al., in contrast, report polarity memory after a normal-state training field (C-002). A field-odd diode effect from vortex edge barriers and screening currents occurs in ordinary superconducting films at fields of order 0.1 mT and above (C-005), and CsV3Sb5 flakes show vortex-motion rectification in field (C-012).

**Alternatives.** A conventional field-induced diode effect set by the etched edge asymmetry predicts an effect odd in B, present only with the field on, and no memory: what is observed. At 0.1 T about 48 flux quanta pass through each square micrometre (0.1 T x 1e-12 m2 / 2.07e-15 Wb).

**Standard practice.** Training means memory after removal (P-14); vortex mechanisms should be tested (P-13).

**Strongest reading.** The applied field imposes a sign on the nonreciprocity. Selection of preexisting domains, or training, is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Fig. 4, Fig. S8; C-002; C-005
- **Would settle it:** Apply and remove fields of each sign at several temperatures and count the zero-field polarity over many cycles.
- **Summary:** No memory after field removal; a conventional field-induced diode fits.

### D-10: Not vortex physics

**Claim (verbatim).** "ordinary vortex entry into the superconducting layer is not expected under the in-plane training condition, demonstrating that the field stabilization is not related to the vortex physics." (Fig. S10 caption)

**Internal evidence.** The S10 estimate: xi = sqrt(Phi0/(2 pi x 0.85 T)) = 19.7 nm; 2 Phi0/(pi d^2) ln(d/xi) with d = 40 nm gives 0.58 T, reproducing 0.59 T. The formula is marginal at d/xi = 2 and uses the in-plane coherence length for a field in the plane. It bounds only the parallel field component in a uniform film. A 1 degree misalignment of 0.3 T already gives about 5 mT out of plane. It says nothing about the out-of-plane training at 0.1 T on which the main text rests, where vortex entry into a micrometre-wide strip is expected, nor about a misaligned component or edges.

**Literature.** Vortex surface barriers produce diode effects in thin films under out-of-plane fields (C-005).

**Alternatives.** Out-of-plane component from misalignment in the in-plane runs; vortices at thickness steps or etched edges.

**Standard practice.** An alignment check and an angle dependence would be needed (P-13).

**Strongest reading.** For a perfectly aligned uniform 40 nm film, 0.3 T in-plane is below the estimated parallel entry field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S10 caption; C-005
- **Would settle it:** Angle-resolved diode data through the in-plane direction.
- **Summary:** The estimate does not cover the out-of-plane data or misalignment.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
