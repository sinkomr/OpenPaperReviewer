# Group D: The two-cryostat comparison and the NbN control

Fig. 4 is a 300-dpi raster. Values were read by pixel analysis against the tick marks; the reading uncertainty is about ±0.3 mA in current and ±2% in voltage unless stated.

### D-01: More symmetric response in the 14 T system, with improved thermalization

**Claim (verbatim).** "In contrast, the same thin film exhibits a substantially more symmetric response in a 14T cryogenic system with improved sample thermalization." (Abstract; Sec. 3.2.4, p. 8; Fig. 4b)

**Internal evidence.** The observation holds: in Fig. 4(b) the two sweep directions nearly coincide, and the hysteresis is much smaller than in the CCR. How it shrank matters for the attribution, and three things changed together:

| Quantity at nominal 4.5 K | CCR, Fig. 4(a) | 14 T system, Fig. 4(b) |
|---|---|---|
| switching current | 12 to 14 mA | 4.0 ± 0.4 mA |
| return current | 2 to 4 mA | 3.0 ± 0.4 mA |
| resistance of the resistive branch | 7.4 Ω | 2.7 Ω |

(1) The return current, the quantity that senses heat removal from a resistive film, is the same within the reading uncertainty. (2) The hysteresis closed because the switching current fell about threefold. Before switching the film dissipates nothing, as the paper says ("the superconducting thin film initially dissipates very little power"), so better cooling cannot lower that current; a film nearer its transition, or a different current path, can. (3) The resistive branch is a straight line through the origin with slope 2.7 Ω, against 7.4 Ω in the CCR and 7.55 Ω in Fig. 1(a). For "the same thin film" in "the same four-probe configuration" these should agree; either the contact geometry differs or only part of the film is resistive.

A scale for (2), as an estimate only: Figs. 1(c) and 1(b) give 17 to 18 mA at 4.0 K and 12 to 14 mA at 4.5 K, a slope of 6 to 12 mA/K. With unchanged geometry, 4 mA would correspond to about 5.2 K or above, within about 0.1 K of the foot of the transition at 5.29 K (B-01). This assumes a linear Ic(T) and the same current path, which point (3) puts in doubt; it is an illustration, not a measurement.

"Improved sample thermalization" is not measured anywhere: no sample thermometer, thermal conductance, helium pressure or R(T) in the second system (P-5, E-05).

**Literature.** In the hotspot picture hysteresis is a low-temperature feature [C-004], and the current that sustains a hotspot follows the heat removal and the distance to Tc: the linear model "predicts that Ihs(Tb) ∝ √(Tc − Tb)" [C-009].

**Alternatives.** (a) Better cooling, as claimed. (b) A warmer film at the same nominal temperature. (c) Different contacts or current path after remounting. (d) A change in the film between runs. Fig. 4(b) fits (b) to (d) at least as well as (a); nothing excludes them.

**Standard practice.** P-22, P-6: the film must be shown to be in the same state in both systems (normal resistance, Tc, switching current). The paper's own figure shows it is not.

**Strongest reading.** At a nominal 4.5 K the same film shows much smaller hysteresis in the second cryostat. That this is because the sample is better thermalised is not shown; the switching current and the resistance also changed, and the fall in switching current is not what better cooling produces.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), (b); Fig. 1(a-c); Sec. 3.2.4, p. 8; C-004; C-009
- **Would settle it:** R(T) and I-V of the film in both cryostats with the same contacts, at matched reduced temperature, showing equal normal resistance and switching current and a return current that rises in the better-cooled system; or, in one cryostat, I-V with and without exchange gas.
- **Summary:** Hysteresis is smaller in the 14 T system, but because switching current fell threefold (12-14 to 4 mA) and resistance from 7.4 to 2.7 Ω; return current is unchanged.

### D-02: Same electrical measurement configuration in both systems

**Claim (verbatim).** "The Mo thin films were investigated in both cryogenic systems using the same electrical measurement configuration." (Sec. 2, p. 3)

**Internal evidence.** Not documented beyond this sentence and "The same four-probe configuration, current source, and nano-voltmeter were used". Fig. 4 gives a direct test: a four-probe resistance in the normal state depends only on the film and the probe geometry. It is 7.4 Ω in the CCR (148 mV at 20 mA) and 2.7 Ω in the 14 T system (53.8 mV at 19.8 mA; 21.4 mV at 8.0 mA), a factor of 2.7. If the film is fully normal on that branch in both systems, the probe geometry is not the same. If the geometry is the same, then at 20 mA and a nominal 4.5 K about two thirds of the film between the voltage probes is still superconducting in the second system, which the paper does not report and which would itself need explaining given that the whole film is normal above 14 mA in the CCR. Whether contacts were remade between the two mounts (Fig. 5 shows different pucks) is not stated.

**Literature.** Not needed.

**Alternatives.** As above: different probe spacing, or a partly resistive film. A different piece of the film would also do it.

**Standard practice.** P-12, P-22.

**Strongest reading.** The instruments were the same. That the sample and its contact geometry were in the same configuration is not established, and the normal-branch resistance argues against it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), (b); Fig. 1(a); Sec. 2, p. 3
- **Would settle it:** the contact geometry in each mount and R(T) through the transition measured in both.
- **Summary:** The resistive branch is 7.4 Ω in the CCR and 2.7 Ω in the 14 T system for "the same" film and configuration; the difference is not explained.

### D-03: Suppression under improved thermalization plus NbN indicates an electrothermal origin

**Claim (verbatim).** "The suppression of the asymmetry under improved thermalization, together with similar behavior observed in NbN reference films, indicates that the apparent diode-like response is strongly influenced by electrothermal effects." (Abstract)

**Internal evidence.** The conclusion is well founded, but mostly not by the route the sentence gives. What the CCR data show is hysteresis between switching and return currents, identical for both polarities (C-01, C-02), in two unrelated films, Mo and NbN (Fig. 4a, c). That is the standard signature of self-heating, and its polarity symmetry already rules out a diode effect. The two legs named in the sentence are weaker than they look. The Mo comparison is confounded: switching current and resistance changed between cryostats and the return current did not (D-01, D-02). The NbN comparison is not like for like: 10 K and ±20 mA in the CCR against 12 K and ±4 mA in the second system, where the curve is smooth and has no jump (D-04, D-07). Neither shows that changing the thermalization alone changes the response.

**Literature.** Self-heating as the cause of such hysteresis: [C-003] (shown by direct thermometry), [C-004], and for plain films [C-002].

**Alternatives.** For the hysteresis itself there is no serious competitor to self-heating in films carrying 10 to 20 mA with 1 to 30 mW dissipated after switching (Mo: 14 mA × 103 mV = 1.4 mW; NbN: 12.5 mA × 0.84 V ≈ 10 mW). For the difference between cryostats the alternatives in D-01 stand.

**Standard practice.** P-6, P-22: a control must change one thing. P-9: the inference would be secured by an independent line, for example the return current against bath temperature, or pulsed against DC sweeps (P-21).

**Strongest reading.** The response in the CCR is switching-return hysteresis of the kind self-heating produces, seen alike in Mo and NbN; it is an electrothermal effect by the established account. The cryostat comparison, as performed, does not add the evidence the sentence says it does.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01, D-04
- **Basis:** paper: Figs. 1(b), 4(a-d); C-002; C-003; C-004
- **Would settle it:** the matched comparison described under D-01, with NbN measured at one temperature and one current range in both systems.
- **Summary:** An electrothermal origin of the hysteresis is the established reading and fits both films, but the two comparisons offered as its evidence are confounded.

### D-04: NbN in the 14 T system shows no hysteresis or asymmetry

**Claim (verbatim).** "When the same NbN thin film is measured in the 14 T cryogenic system at T = 12 K, the current-direction asymmetry is strongly suppressed, and the response becomes nearly symmetric for positive and negative current sweeps, with no appreciable hysteresis or current-direction asymmetry, as shown in Figure 4 (d)." (Sec. 3.2.4, p. 8)

**Internal evidence.** Fig. 4(d) is one negative-to-positive sweep: smooth, no jump, antisymmetric within about 1 mV (±24 mV at ±3 mA, ±58 mV at ±3.9 mA). Its return half and onset half agree: no hysteresis at 12 K up to 4 mA, as the claim says. What fails is the comparison with Fig. 4(c):

| | CCR, Fig. 4(c) | 14 T system, Fig. 4(d) |
|---|---|---|
| temperature | 10 K | 12 K |
| sweep range | ±20 mA | ±4 mA |
| transition | jump at 11 to 12.5 mA | smooth onset near 2 to 3 mA |
| largest power | 26 mW (20 mA × 1.3 V) | 0.23 mW (3.9 mA × 58 mV) |

In the CCR the hysteresis follows a jump near 12 mA into a state dissipating about 10 mW. The second curve is 2 K warmer and has the gradual onset of a film near its transition; the NbN Tc is not reported.

**Literature.** Hotspot hysteresis is a low-temperature feature [C-004]; a curve is hysteretic when the switching current exceeds the hotspot-sustaining current [C-009].

**Alternatives.** Higher temperature and smaller dissipation, with no change in cooling.

**Standard practice.** P-12, P-17, P-22.

**Strongest reading.** At 12 K up to 4 mA the NbN film has a smooth, non-hysteretic I-V in the 14 T system. That the cryostat, not the temperature, removed the 10 K hysteresis is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: Fig. 4(c), (d) and caption, p. 7; C-004; C-009
- **Would settle it:** the NbN film at 10 K, ±20 mA, both sweep directions, in the 14 T system.
- **Summary:** Fig. 4(d) shows no hysteresis at 12 K up to 4 mA, but the CCR curve is at 10 K with a jump at 12 mA; suppression by the cryostat is not shown.

### D-05: η for NbN falls from 0.84 to zero

**Claim (verbatim).** "for NbN thin film decreases from 0.84 in the CCR to zero in the 14 T cryogenic system" (Sec. 3.2.4, p. 8)

**Internal evidence.** CCR: Fig. 4(c) gives switching between 11.0 and 12.5 mA and return near 1 mA on the forward sweep; (11.5 − 1)/(11.5 + 1) = 0.84. The value reproduces. 14 T system: Fig. 4(d) is one negative-to-positive sweep with no jump, antisymmetric within about 1 mV, so the current at which the film leaves the resistive state on the negative side equals the current at which it enters it on the positive side, whatever voltage criterion is used; Eq. 1 then gives zero. Both numbers stand as values of Eq. 1. They are not values for one condition: 0.84 belongs to 10 K with a jump at 12 mA, zero to 12 K below 4 mA, as the sentences before the claim state (D-04). The fall from one to the other therefore does not measure the effect of the cryostat, and the companion statement, "the diode-like response vanishes entirely in NbN thin film", says more than the two numbers carry. No criterion for a switching current on a smooth curve is given, and no uncertainty (P-3).

**Literature.** Not needed.

**Alternatives.** As for D-04.

**Standard practice.** P-13: both numbers can be recomputed. P-17: the two temperatures differ.

**Strongest reading.** η by Eq. 1 is about 0.84 for NbN in the CCR at 10 K and zero in the 14 T system at 12 K up to 4 mA. The two values are not comparable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 4(c), (d); Eq. 1, p. 8
- **Would settle it:** the measurement named under D-04, which would give both values at one temperature.
- **Summary:** 0.84 and zero both follow from Eq. 1 and Fig. 4(c), (d), but at 10 K and 12 K and different current ranges; the decrease does not isolate the cryostat.

### D-06: NbN shows the same behaviour without the weak-link structure

**Claim (verbatim).** "This interpretation is further supported by NbN, where comparable hysteretic and asymmetric I-V characteristics are observed under conduction-dominated cooling despite the absence of the oxide-mediated weak-link structure proposed for Mo." (Conclusion, pp. 10-11)

**Internal evidence.** The observation holds: Fig. 4(c) shows the NbN film in the CCR switching at 11 to 12.5 mA and returning near 1 mA, for both polarities, the same pattern as Mo. Seeing the same hysteresis in a second, unrelated material is useful evidence that the effect is generic and not special to the Mo film. Two qualifications. "Asymmetric" is again hysteresis (forward switch +11.0 to +12.5 mA; backward switch −11.7 to −12.8 mA). And "the absence of the oxide-mediated weak-link structure" is assumed, not shown: the NbN film is not characterised at all (B-10).

**Literature.** Hysteresis of this kind in ordinary films: [C-002].

**Alternatives.** None for the observation.

**Standard practice.** P-6: as a second material the control works; as a weak-link-free sample it is undocumented.

**Strongest reading.** A second film of a different material shows the same switching-return hysteresis in the CCR, which supports a generic origin. That this film has no weak links is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c); Sec. 3.2.4, p. 7
- **Would settle it:** characterisation of the NbN film (B-10).
- **Summary:** NbN in the CCR does show the same hysteresis as Mo, a useful generic check; the absence of weak links in it is assumed, not shown.

### D-07: NbN measured under identical electrical conditions in both systems

**Claim (verbatim).** "NbN thin-film samples were also measured in both systems under identical electrical conditions to compare the two measurement environments." (Sec. 2, pp. 3-4)

**Internal evidence.** The paper's own Fig. 4 and caption give the conditions: CCR, "T =10 K", current axis to ±20 mA, forward and backward sweeps; 14 T system, "T =12 K", current axis to ±4 mA, forward sweep only. The current range differs fivefold, the temperature by 2 K and the sweep protocol by one direction. Temperature is not an electrical condition; the current range and the sweep protocol are. No other NbN data are shown. The conditions shown are not identical.

**Literature.** Not needed.

**Alternatives.** Identical measurements may exist and not be shown; the paper does not say so.

**Standard practice.** P-12, P-17.

**Strongest reading.** None narrower: the only NbN data shown were taken under different conditions in the two systems.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(c), (d) and caption, p. 7; Sec. 2, pp. 3-4
- **Would settle it:** NbN data at one temperature and one sweep range in both systems.
- **Summary:** The NbN panels differ in temperature (10 K, 12 K), current range (±20 mA, ±4 mA) and sweep directions; the conditions shown are not identical.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (D-03, E-01, F-03, F-04), D-04 (D-03, D-05), D-07 (D-04)
- Registry changes made in this phase: none
