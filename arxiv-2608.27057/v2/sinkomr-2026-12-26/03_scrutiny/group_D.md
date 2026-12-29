# Group D: Thermal interpretation

### D-01: Series resistances and summed conductances

**Claim (verbatim).** "The total thermal conductance Gtotal is governed by three thermal resistances in series" (Sec. IV)

**Internal evidence.** For series elements 1/G = Σ 1/Gi. Eq. 5 uses G = ΣGi. With the series form for a T^3 and a T^2 element, tau = (c3 T^3 + c1 T)(1/(a T^3) + 1/(b T^2)) = c3/a + c3 T/b + c1/(a T^2) + c1/(b T), which still needs c1 > 0 to decrease.

**Literature.** Savin et al. also treat glue and Kapitza resistances as series [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Model equations consistent with the text (P-8).

**Strongest reading.** A lumped tau = C/G model holds; the composition of G should be the series sum.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 5; C-005
- **Would settle it:** Rewrite Eq. 5 with series resistances.
- **Summary:** Eq. 5 adds conductances, which is the parallel rule, not series.

### D-02: Condition for falling time constant

**Claim (verbatim).** "or (ii) T 3 thermal conductance channels (g3 T 3 , incorporating bulk substrate transport GSi,ph and interface Kapitza conductance GKapitza ) provide a sufficiently strong temperature dependence" (Sec. IV.a)

**Internal evidence.** Eq. 6: dτ/dT = [c3 g2 T^2 − c1 (2 g3 T + g2)] / [T^2 (g3 T + g2)^2]. With c1 = 0 the numerator is c3 g2 T^2 ≥ 0, so tau cannot fall for any g3. Route (ii) is therefore not an alternative to route (i): within this model a falling tau requires a linear heat capacity c1 > 0. A larger g3 only makes it easier for a given c1. I re-derived Eq. 6 and it is correct.

**Literature.** No outside source needed.

**Alternatives.** Without c1, a falling tau would need a conductance rising faster than T^3 (for example a different transport regime).

**Standard practice.** Follows from the algebra (P-8).

**Strongest reading.** The observed decrease, in this model, is evidence that a linear-in-T heat capacity is significant. Route (i) of the same sentence already names that term, and tau = C/G still gives G rising relative to C (D-03), so no conclusion depends on route (ii).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 5 and 6
- **Would settle it:** State that c1 > 0 is necessary, or give a model in which conductance alone suffices.
- **Summary:** With no linear heat capacity, Eq. 6 is never negative, whatever the T^3 conductance.

### D-03: Conductance rises with temperature

**Claim (verbatim).** "elevated temperatures increase net thermal conductance" (Abstract)

**Internal evidence.** A falling tau = C/G with C not falling implies G rising. G itself is not extracted, although P/ΔT during the pulse plateau would give it.

**Literature.** Kapitza and phonon conductances scale as T^3 [C-005].

**Alternatives.** Falling tau alone shows that G/C rises.

**Standard practice.** A direct G(T) from steady-state heating would confirm it (optional).

**Strongest reading.** Net conductance rises with temperature, faster than heat capacity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Eq. 5; C-005
- **Summary:** Phonon conductances rise steeply with temperature, consistent with faster cooling.

### D-04: Substrate-limited and Kapitza-limited regimes

**Claim (verbatim).** "two distinct regimes: a substrate-limited regime at 100 mK, where cooling rates vary with heater distance, and a Kapitza boundary-limited regime at 400 mK" (Abstract; Sec. IV.b, c)

**Internal evidence.** The paper gives G_Si,ph ∝ T^3 (G.i) and G_Kapitza ∝ T^3 (G.ii). Their ratio is then independent of temperature, so "substrate thermal conductance increases sufficiently that global Kapitza boundary resistance takes over" does not follow. No values of g_n are fitted or estimated.

**Literature.** Savin et al. write both the lateral substrate conductance and the Kapitza conductance as proportional to T^3; only an amorphous glue layer adds T^2 [C-005].

**Alternatives.** (1) A shorter fraction of the decay captured near the heater (C-03). (2) A parallel or series T-linear or T^2 element (electrons, epoxy) that changes with T. (3) Differences between devices (A-03). (4) A temperature-dependent phonon mean free path, which would contradict the assumed G_Si ∝ T^3 and is not argued.

**Standard practice.** Estimate or measure the lateral and boundary conductances (P-12).

**Strongest reading.** Cooling is distance-dependent at 100 mK and about uniform at 400 mK; which resistance limits it is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV (G.i, G.ii); C-005
- **Would settle it:** Steady-state ΔT at the three thermometers against power and base temperature, fitted to a lateral-plus-boundary thermal network; or two die-attach variants.
- **Summary:** Both named conductances scale as T^3 in the paper, so their ratio cannot switch between 100 and 400 mK.

### D-05: Isothermal chip at 400 mK

**Claim (verbatim).** "causing the chip to relax as a single isothermal system." (Sec. IV.c)

**Internal evidence.** At 400 mK base, the highest-power Tmax is about 800, 600 and 575 mK at the three distances (Fig. 4b), so the chip is far from isothermal at pulse end. No 400 mK traces are shown. Traces in Fig. 3 (base unstated) do converge after about 26 µs.

**Literature.** Not applicable.

**Alternatives.** Equal late-tail tau is expected for any network at late times if one mode dominates, without spatial uniformity of T.

**Standard practice.** Show the three traces at 400 mK.

**Strongest reading.** The late-time decay constant is the same at all three places.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Overlay the 400 mK traces from the three thermometers.
- **Summary:** Equal time constants are shown; isothermality at 400 mK is not.

### D-06: Why near-heater cooling is faster

**Claim (verbatim).** "Dissipating this additional stored energy through the substrate-limited transport channel takes longer, increasing the cooling time." (Sec. IV.d)

**Internal evidence.** For dT/dt = −(T − Tb)/τ, τ is independent of the amplitude. In Fig. 4b at 100 mK, τ at 1.6 mm falls then rises with Tmax and at 2.5 mm is flat to falling, so more energy does not lengthen it there.

**Literature.** Not applicable.

**Alternatives.** Non-linear C(T) and G(T) could give an amplitude dependence, but then the sign follows from C/G, not from the amount of energy.

**Standard practice.** An argument from C(T)/G(T) or a thermal network.

**Strongest reading.** At equal Tmax, far thermometers show longer τ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 4, Fig. 4b
- **Would settle it:** A thermal-network calculation reproducing Fig. 4b.
- **Summary:** In the paper's exponential model the time constant does not depend on the stored energy.

### D-07: Independence of peak temperature at 400 mK

**Claim (verbatim).** "At 400 mK, higher overall thermal conductance dissipates this heat rapidly, rendering τcooling independent of Tmax ." (Sec. IV.d)

**Internal evidence.** At 0.2 mm τ rises from about 70 to 80 µs with Tmax; the other two scatter between 67 and 83 µs.

**Literature.** Not applicable.

**Alternatives.** The rise may be real amplitude dependence at the near thermometer.

**Standard practice.** Uncertainties on τ.

**Strongest reading.** Dependence on Tmax is weak, within about 15%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Error bars on τ.
- **Summary:** Roughly flat at 1.6 and 2.5 mm; rises from about 70 to 80 µs at 0.2 mm.

### D-08: Isolation of the contributions

**Claim (verbatim).** "These measurements isolate the dominant contributions of interface boundary resistance and spatial phonon scattering" (Sec. I)

**Internal evidence.** Eqs. 5 and 6 are never fitted to Fig. 4. The attribution is qualitative.

**Literature.** Not applicable.

**Alternatives.** Fit window, electronic heat capacity, epoxy and device differences are all open.

**Standard practice.** A quantitative decomposition (P-12).

**Strongest reading.** The data contain distance and temperature trends that a model could later decompose.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV, Eq. 5
- **Would settle it:** Fit a thermal network to the full transients and report each conductance with uncertainty.
- **Summary:** No contribution is separated: no c_n or g_n is fitted or estimated.

### D-09: Published TiN recombination times

**Claim (verbatim).** "reported QP recombination times in TiN thin films are substantially faster (< 100 µs) [43], than our measured recovery times (∼ 75−150 µs)." (Sec. IV)

**Internal evidence.** The measured recovery times are 75 to 150 µs; the longest (105 to 150 µs) are at 100 mK.

**Literature.** Coumou et al. (ALD TiN, Tc 1.5 to 3.6 K) report pulse response times up to 100 µs [C-003]. In their Fig. 5 the times near 100 µs occur only below T/Tc of about 0.04. Read by eye, they are about 15 to 35 µs near T/Tc = 0.09 (100 mK for a 1.1 K film) and about 3 µs near 0.22, the end of the data. At matched reduced temperature the cited films are therefore much faster than those measured here. Leduc et al. give maximum lifetimes of 100 µs for TiN with Tc = 1.1 K and 200 µs for Tc = 0.8 K [C-004], which is not substantially faster than 75 to 150 µs.

**Alternatives.** At the cold end, quasiparticle relaxation in this lower-Tc film could account for part of the measured times.

**Standard practice.** Test the alternative with a measurement (P-5).

**Strongest reading.** The cited films relax much faster than this chip over the same range of T/Tc, but maximum lifetimes reported for TiN with this film's Tc reach the measured values, so the comparison does not exclude quasiparticle relaxation near 100 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; C-004; paper: Sec. IV, Fig. 4a
- **Would settle it:** Measure the resonator relaxation after a direct pair-breaking or readout-power pulse on this chip.
- **Summary:** Holds for the cited higher-Tc films at matched T/Tc; TiN with Tc near 1.1 K is reported to reach 100 µs.

### D-10: No exponential signature

**Claim (verbatim).** "indicating either that the measured temperature window (100−400 mK) is too narrow or intrinsic superconductor recovery is not the rate-limiting bottleneck." (Sec. IV)

**Internal evidence.** With Δ ≈ 1.76 × 1.1 K = 1.94 K, exp(Δ/kBT) changes by exp(19.4 − 4.85) ≈ 2e6 between 100 and 400 mK, so the window is wide. But lifetimes in disordered TiN saturate and depend weakly on T.

**Literature.** Coumou et al. found relaxation times that do not follow the Kaplan exponential law and saturate at the lowest temperatures, though they still fall several-fold between T/Tc of about 0.09 and 0.22 [C-003].

**Alternatives.** Saturated quasiparticle relaxation in a lower-Tc film would give no exponential signature.

**Standard practice.** Test directly.

**Strongest reading.** The data exclude thermal-equilibrium exponential recombination as the limit, not saturated quasiparticle relaxation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-003
- **Would settle it:** As for D-09.
- **Summary:** The window is not narrow for an exponential law, and measured TiN lifetimes need not follow that law.

### D-11: Rate-limiting step

**Claim (verbatim).** "substrate thermal conductance and Kapitza interface resistance are the rate-limiting bottleneck for thermal relaxation." (Sec. IV)

**Internal evidence.** The sentence follows from D-09 and D-10. The distance dependence at 100 mK shows that transport across the chip affects the late tail there, which a local property of one film would not do unless the three devices differ (A-03).

**Literature.** At reduced temperatures matching the warmer part of the window, TiN relaxation in higher-Tc films takes a few µs [C-003]. Maximum lifetimes of about 100 µs are reported for Tc = 1.1 K [C-004].

**Alternatives.** Quasiparticle relaxation near 100 mK; electronic heat capacity of metal; epoxy.

**Standard practice.** Quantify conductances (P-12).

**Strongest reading.** Thermal processes plausibly set much of the late-tail time (distance dependence at 100 mK; short published quasiparticle times at higher T/Tc). That substrate and Kapitza resistances in particular are the bottleneck is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Fig. 4a; C-003; C-004
- **Would settle it:** Compare τ from a thermometer of different film or volume at the same position.
- **Summary:** Thermal transport plausibly matters, but no conductance is quantified and quasiparticles are not excluded near 100 mK.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
