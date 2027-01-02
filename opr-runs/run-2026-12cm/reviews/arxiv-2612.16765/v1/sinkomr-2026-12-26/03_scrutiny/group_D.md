# Group D: Pulsed J-V and ionic PCE changes

### D-01: Route to ionic PCE changes

**Claim (verbatim).** "Equilibrating the device at 𝑉IF and measuring fast before ions can respond provides an experimental route to quantify ionic PCE losses, or gains, relative to the condition at which the net ionic space charge is minimised." (Abstract)

**Internal evidence.** The protocol is stated and applied (Fig. 4). Three conditions of the claim are not shown: that 100 ms equilibrates (C-02), that the 5 ms pulse is fast (D-02), and that the V50% used is V_IF (B-06, C-05). No uncertainty in V_IF is carried into the PCE change. From the representative curves, moving V_pre by about 0.09 V changes PCE_QSS - PCE_Vpre by about ±0.6 % (no-BCP: +1.5 to +0.3) to ±1.4 % (no-SAM: -4.3 to -7.0).

**Literature.** [3] defines the ionic loss this way [C-002]; [8] applies stabilise-and-pulse at V_flat [C-003]. The route is established; what is new here is how V_IF is chosen.

**Alternatives.** Heating, capacitive current or ion motion during the pulse could enter PCE_VIF; none is checked.

**Standard practice.** Pulse-width independence and an error bar on PCE_VIF.

**Strongest reading.** Stabilise-and-pulse at V50% gives an estimate of the ionic PCE change that is informative where the effect is large (no-SAM) and limited to about ±1 % where it is small.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, S2; C-003
- **Would settle it:** Pulse-width and t_pre series with V_IF uncertainty propagated into the PCE change.
- **Summary:** A workable estimate, with unverified timing conditions and no V_IF uncertainty.

### D-02: Pulsed curves are measured fast enough

**Claim (verbatim).** "Pulsed 𝐽𝑉 curves measured fast after stabilizing at different 𝑉pre are shown in Fig. 4a-d, for all devices." (p. 5; SI p. 16)

**Internal evidence.** Pulses are 5 ms wide. The TIC transient of a reference device after 100 ms at 1 V (Fig. S2b, vector) has J/J_0 = 0.36 at 5 ms, and 55 % of its integrated drift charge has moved by then (17 % at 1 ms). When in the pulse the current is read is not stated. Those timescales were measured in the dark at 0 V and need not equal those under 1 sun at other voltages.

**Literature.** Hart et al. report that the ramp and dwell of the cited Hill protocol are 0.8 ms and 1 ms [C-003]; Hill's full text was not opened [C-004]. So 'the approach described by Hill et al.' is used with a longer pulse.

**Alternatives.** Ions partly redistributing during the pulse would pull the pulsed curve towards the steady state and shrink the measured ionic PCE change. A read early in the pulse would avoid this.

**Standard practice.** Show pulsed curves unchanged when the pulse is shortened, and state the read delay (P-24).

**Strongest reading.** The curves are measured much faster than the 100 ms preconditioning, and they keep a clear memory of V_pre (without SAM, V_oc runs from about 0.45 to 0.99 V, Fig. 4b), so much of the ionic distribution is held. That the ions are fully frozen is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2b, p. 16; C-003
- **Would settle it:** Pulsed J-V at 0.5, 1 and 5 ms pulse width, with the read delay stated.
- **Summary:** Curves retain a strong V_pre memory, but a 5 ms pulse is comparable to the measured ionic transient, so frozen ions are not shown.

### D-03: Negligible ionic loss in reference devices

**Check.** PCE_QSS - PCE_VIF = +0.12 ± 0.18 % (s.d., n = 6, vector), no loss beyond 0.2 %. Moving V_pre by ±0.09 V in the representative device gives 0.1 to 1.1 % gain, still no loss. A too-long pulse (D-02) could shrink the difference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Summary:** No loss above 0.2 % within the protocol used.

### D-04: QSS efficiency falls without the SAM

**Check.** Representative QSS curves: P_max 21.8 (reference) against 6.2 mW/cm^2 (no SAM). Absolute PCE values per device are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 4b
- **Summary:** Large drop in the curves shown.

### D-05: Cause is recombination at bare ITO

**Claim (verbatim).** "as the bare ITO/PSK contact likely introduces a high rate of surface recombination." (p. 5)

**Internal evidence.** No recombination measurement (photoluminescence, ideality factor, lifetime) is reported.

**Literature.** Not cited.

**Alternatives.** A different film morphology or composition without co-deposited SAM, or an extraction barrier, could also cause the loss.

**Standard practice.** PL quantum yield on the two bottom contacts.

**Strongest reading.** A likely but untested explanation, worded as such.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Photoluminescence of films on ITO with and without SAM.
- **Summary:** Plausible and hedged; not tested.

### D-06: Current-dominated ionic loss without SAM

**Check.** Mean loss 5.7 % (n = 5). Representative curves: J_sc 18.7 vs 24.6, FF 0.55 vs 0.68, V_oc 0.61 vs 0.70. In a logarithmic split of P_max, J_sc is the largest term (about 43 %), ahead of FF (34 %) and V_oc (23 %).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** J_sc is the largest of three sizeable terms.

### D-07: Small gain without BCP

**Check.** +1.17 ± 0.24 % (s.d., n = 6). The sign survives a ±0.09 V change of V_pre in the representative device (+1.5 to +0.3 %) but not +0.17 V (about -0.2 %).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4c, 4e
- **Summary:** Gain of about 1 %, with sign robust to about 0.1 V.

### D-08: Gain attributed to open-circuit voltage

**Claim (verbatim).** "dominated by the higher open-circuit voltage (𝑉OC ) provided by ionic field screening." (p. 5)

**Internal evidence.** From the vector curves of Fig. 4c, V_oc is 1.032 V (QSS) and 1.012 V (V_IF), J at lowest V 23.7 and 24.4 mA/cm^2, FF 0.80 and 0.76, P_max 19.65 and 18.73 mW/cm^2. ln(P ratio) = 0.048 = V_oc 0.020 + J -0.030 + FF 0.058. The fill factor is the largest term; V_oc supplies less than half of the gain.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** A table of J_sc, V_oc and FF for all devices would settle it.

**Strongest reading.** V_oc rises with ionic screening, but in the device shown the gain comes mainly from the fill factor. The other five devices are not shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** J_sc, V_oc and FF of both curves for all six devices.
- **Summary:** In the plotted device FF, not V_oc, is the largest contribution.

### D-09: Both protocols poor without both layers

**Check.** Representative P_max 3.8 (QSS) and 4.1 mW/cm^2; mean difference -0.35 ± 0.81 % over six devices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4d, 4e
- **Summary:** Both low; difference not resolved from zero.

### D-10: Typical direction of ion effects

**Check.** Representative curves: lowest-voltage J is lower in QSS in all four stacks; V_oc is higher in three (by 8-20 mV) and lower by 97 mV without SAM.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a-d
- **Summary:** Holds for three or four of the four representative devices.

### D-11: Direction set by current loss versus voltage gain

**Claim (verbatim).** "The direction of ion-induced changes in PCE is governed by whether ion-induced current losses or photovoltage gains dominate" (p. 5)

**Internal evidence.** In the no-BCP device the largest change is in fill factor (D-08), and in the no-SAM device J_sc, FF and V_oc all fall together.

**Literature.** [3] frames the outcome as ions amplifying or suppressing recombination [C-002]; the paper's own closing paragraph says it depends on which effect dominates at the maximum power point.

**Alternatives.** Not applicable.

**Standard practice.** Decompose into J_sc, V_oc and FF.

**Strongest reading.** The sign depends on the balance of all effects at the maximum power point, fill factor included.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 4c, p. 7
- **Would settle it:** Per-device J_sc, V_oc, FF changes.
- **Summary:** A two-term balance leaves out the fill factor.

### D-12: SAM and BCP removal give opposite trends

**Claim (verbatim).** "In the devices studied here, removing the SAM or the BCP interfacial layer produced opposite trends in the ionic PCE change." (p. 7)

**Internal evidence.** No SAM: -5.7 ± 1.3 % (n = 5); no BCP: +1.17 ± 0.24 % (n = 6); reference +0.12 ± 0.18 %. The separation is far larger than device scatter, and in the representative devices the signs survive a ±0.09 V change in V_pre. Devices come from two substrates per condition, one batch, which the claim's 'in the devices studied here' respects.

**Literature.** [3] predicts either sign [C-002].

**Alternatives.** A longer pulse than needed would reduce magnitudes, not obviously reverse signs. Film differences from omitting the co-deposited SAM are part of 'removing the SAM'.

**Standard practice.** Adequate for the statement as scoped.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Summary:** Opposite signs well separated in the devices studied.

## Group D summary

- Verdicts: 7 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-04, D-07, D-08, D-10, D-12
- Registry changes made in this phase: none
