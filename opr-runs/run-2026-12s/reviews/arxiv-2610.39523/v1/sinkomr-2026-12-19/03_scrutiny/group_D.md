# Group D: Thermal interpretation

Sources used in this group: C-005 (Skocpol, Beasley and Tinkham 1974, abstract opened), C-006 ([32] Gurevich and Mints, record only), C-007 ([33] Viña et al., record only), C-008 ([34] Xie, Energy2D, abstract opened in Phase 7), C-001.

Numbers used below (calculations, with the readings of Groups B and C and the paper's own constants): normal-state resistance R_n = 7.5 Ω (Fig. 1a plateau; the Fig. 4a normal branch, 0.15 V at 20 mA, gives 7.5 Ω). CCR: I_sw = 12.1 mA, so I_sw² R_n = (12.1×10⁻³ A)² × 7.5 Ω = 1.1 mW; I_r = 2.0 mA, so I_r² R_n = (2.0×10⁻³ A)² × 7.5 Ω = 30 µW. Heating the film from 4.5 K to Tc = 5.8 K (1.3 K) by 1.1 mW needs a film-to-bath conductance of at most 1.1 mW / 1.3 K ≈ 0.85 mW/K. The 200 µm insulating tape (Fig. 5; k = 0.12 W m⁻¹ K⁻¹ at room temperature, p. 9) over the 6 mm × 4 mm substrate has G = kA/d = 0.12 × 24×10⁻⁶ / 2×10⁻⁴ = 14.4 mW/K, 17 times larger than 0.85 mW/K. So with the paper's own room-temperature constant, self-heating to Tc would not occur; it needs a link at least 17 times worse than that, which is not implausible at 4 K where polymer conductivities are much lower (recollection, not verified).

### D-01: Environment dependence is electrothermal

**Claim (verbatim).** "We attribute this strong dependence on the measurement environment to electrothermal effects arising from current-induced Joule heating and finite thermal relaxation." (Abstract; Sec. 3.2.4)

**Internal evidence.** The data are Fig. 4a–b (Mo) and 4c–d (NbN). The hysteresis is much wider in the CCR (I_r/I_sw 0.17; NbN 0.09) than in the 14 T system (Mo 0.7), as a self-heating hot spot would give with a poorer thermal link (C-005 abstract: hot-spot formation "is the dominant cause of the hysteresis observed in the I-V characteristics at low temperatures"). The order-of-magnitude estimate above shows that the dissipated power at switching (about 1 mW) could heat a film that is poorly linked to the bath. But no measurement tests the thermal origin: no sweep-rate or pulse-length dependence, no I_sw(T) and I_r(T), no power estimate, no variation of the thermal link in one cryostat (for example exchange gas), no temperature of the sample. The threefold lower switching current in the 14 T system (C-01) is not what a better-cooled sample of the same film would show if only the cooling changed. The cited [32] and [33] were not opened (record only; Phase 4).

**Literature.** C-005 supports the general hot-spot picture; [32] and [33] are cited for it (not opened, C-006, C-007).

**Alternatives.** (i) a different sample temperature in the two cryostats (C-01 (i)); (ii) a different film piece, contacts or electronics; (iii) intrinsic hysteresis of weak links (an underdamped Josephson-junction loop has I_r < I_sw as well; the paper's own weak-link proposal gives a reason to expect it); (iv) a different noise environment changing the switching current. The paper excludes none of these by measurement (P-7, P-25).

**Standard practice.** Thermal hysteresis is identified by its dependence on sweep rate, bath temperature and thermal link, with a power balance (P-25). None is given.

**Strongest reading.** The hysteresis of the Mo film's I-V loop is much narrower in the 14 T system than in the CCR, which is what a self-heating origin would produce and is consistent with C-005; the thermal origin is plausible but not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 4a–b; C-005
- **Would settle it:** I-V at several sweep rates and bath temperatures in each system, with the sample temperature and the power at I_sw and I_r, and a measurement in one cryostat with the thermal link changed.
- **Summary:** The narrower loop in the 14 T system is consistent with self-heating; no test excludes other causes.

### D-02: Switching and return in the hot-spot picture

**Claim (verbatim).** "As the current approaches the superconducting-to-resistive switching condition, the emergence of a resistive component leads to a rapid increase in Joule heating, raising the sample temperature and modifying the switching condition. Conversely, during the resistive-to-superconducting transition, residual heating and finite thermal relaxation reduce the switching current." (Abstract)

**Internal evidence.** Qualitative statement of the model. It is consistent with Fig. 4a: a return current about six times smaller than the switching current. The second sentence uses "switching current" for the return current; Sec. 3.2.4 calls it "return transition". The paper gives no quantitative check.

**Literature.** C-005 (abstract): "a simple model of a localized normal hotspot maintained by Joule heating" explains the I-V characteristics, and "the formation of such a hotspot is the dominant cause of the hysteresis". The paper's [32], [33] were not opened.

**Alternatives.** Not needed for a statement of a standard model.

**Standard practice.** As a statement of mechanism it is textbook; the evidence that it operates here is the subject of D-01.

**Strongest reading.** As written, as a description of the model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-005
- **Summary:** The hot-spot description of switching and return is standard (C-005 abstract) and fits the return/switching ratio of Fig. 4a.

### D-03: Joule power is independent of polarity

**Check.** P = I²R is even in I; at equal |I| and R the power is equal. The statement is algebra. (It also implies a response symmetric in polarity, which is what Fig. 4a, 4c show; see B-03.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** P = I²R does not depend on the sign of I.

### D-04: The "asymmetry" arises from sweep history and boundary conditions

**Claim (verbatim).** "Since P=I2R is independent of current polarity, the observed asymmetry is not associated with polarity-dependent Joule heating but with the interplay of thermal relaxation, sweep history, and thermal boundary conditions." (Abstract)

**Internal evidence.** The "observed asymmetry" is the difference between the forward and backward traces (B-03), which depends on the sweep leg by construction. That it is a sweep-history effect is therefore true, and it is hysteresis. That thermal relaxation and boundary conditions are the cause is D-01. The paper names a further cause on p. 8, "any polarity-dependent electrical or thermal asymmetry of the measurement circuit", and does not examine it. Sweep order was not reversed, sweep rate and dwell time are not given, and the effect of the boundary condition was varied only by changing cryostat (C-01, C-02). The sentence also sits oddly with the data: a polarity-independent heating predicts a symmetric response, and the response is symmetric (B-03).

**Literature.** C-001 excludes heating by showing that the result does not depend on sweep order.

**Alternatives.** A circuit asymmetry (offsets, thermoelectric voltage) that the paper itself mentions but does not test, and the causes of D-01.

**Standard practice.** Sweeping in both orders, from zero in each polarity, and at several rates (P-24, P-25). Not done.

**Strongest reading.** The difference between the two sweep legs is a sweep-history effect, consistent with a thermal origin; no polarity asymmetry is present to be explained.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 4a; Sec. 3.2.4, p. 8; C-001
- **Would settle it:** sweeps in both orders, from zero in each polarity, at several rates and dwell times.
- **Summary:** Sweep-leg differences are a history effect; their thermal cause is not tested and the polarity asymmetry is absent.

### D-05: The simulation reproduces the equilibration dynamics

**Claim (verbatim).** "The thermal simulations further reproduce the distinct equilibration dynamics of the two cooling configurations, linking the transport response to the thermalization pathway rather than to nominal cooling capacity alone." (Conclusion, p. 11)

**Internal evidence.** Sec. 3.2.5 and Fig. 6: Energy2D, a layered stack at room-temperature constants (Cu 401, tape 0.12, Si 130, SiO₂ 1.4, Mo 138 W m⁻¹ °C⁻¹), initial gradient between the top and bottom surfaces, temperatures 0 to 50 °C, no Joule source ("No Joule-heating power was used as a source term"), no helium vapour ("does not explicitly model helium-vapor flow or the detailed cryogenic boundary conditions"). The two conditions ("conduction + convection", "conduction") are not the 14 T system and the CCR. T_sample (Fig. 6c, read ±1 °C) levels off near 22 °C after about 2 min with convection and reaches about 21 °C after 4.4 min without it: minutes, where the layers alone relax in far shorter times (silicon, D = k/(ρc) = 130/(2329×700) = 8×10⁻⁵ m²/s, over 0.5 mm: (5×10⁻⁴)²/8×10⁻⁵ ≈ 3 ms; the tape, D = 0.12/(1420×1090) = 7.8×10⁻⁸ m²/s over 0.2 mm: ≈ 0.5 s, both at room temperature), so the minutes in Fig. 6 cannot come from the layer thicknesses and constants listed; the domain size and boundary conditions of the model are not stated and set the time scale, not the sample. Nothing in it is compared with a measured time. The Introduction says the simulation "supports the distinct thermalization"; Sec. 3.2.5 itself calls it "a qualitative representation". The sentence "consistent with the faster thermalization observed experimentally in the 14 T configurations" refers to a measurement that was not made.

**Literature.** [34] is the Energy2D teaching package (abstract opened in Phase 7, C-008: "a new educational simulation tool called Energy2D"); [35]–[37] supply room-temperature or 15 K–RT constants (not opened).

**Alternatives.** Not applicable.

**Standard practice.** A thermal model uses constants and interfaces valid at 4 K, the heat source and a time scale comparable with the sweep (P-28).

**Strongest reading.** A generic Energy2D calculation shows that adding a convective path speeds up equilibration, which is expected; it does not model either cryostat, so it neither reproduces dynamics nor links the transport response to them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Sec. 3.2.5, p. 9 (no Joule source; no helium model); Fig. 6; Conclusion, p. 11
- **Would settle it:** a model with 4 K constants, the Joule source at the measured power, and the interface conductances, compared with a measured heating or relaxation time.
- **Summary:** The model has no Joule source, room-temperature constants and no helium; it does not reproduce either cryostat.

### D-06: Nominal cooling capacity of the CCR

**Check.** The statement is a datasheet value without a source ("1-1.5 W at 4.2 K" for the RDK-101D). I could not open a manufacturer's datasheet in this run (the host was not reachable), so I cannot say whether the figure is right; a search-result summary gave a much smaller capacity for that model, but I did not open it and draw nothing from it. The paper itself says the nominal capacity is not the controlling quantity (p. 8), so the claim affects no conclusion.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** the manufacturer's capacity map for the cold head and compressor used.
- **Summary:** The datasheet value was not opened; it affects no conclusion.

### D-07: Suppression plus NbN indicates electrothermal influence

**Claim (verbatim).** "The suppression of the asymmetry under improved thermalization, together with similar behavior observed in NbN reference films, indicates that the apparent diode-like response is strongly influenced by electrothermal effects." (Abstract)

**Internal evidence.** The Mo result is C-01 (a narrower hysteresis loop in the 14 T system, with a threefold different switching current); the NbN result is C-06 (a hysteretic loop in the CCR) and C-09 (a smooth curve at a different temperature and range in the 14 T system). The "diode-like response" being explained is the hysteresis of a point-symmetric loop (B-03, C-05, C-07). The NbN film's hysteresis in one cryostat is in line with generic self-heating, but the NbN 14 T trace is not comparable (C-09, C-10) and the film is uncharacterized (C-08). "Strongly influenced" is a statement about the Mo hysteresis and D-01.

**Literature.** C-005 for the generality of thermal hysteresis in films.

**Alternatives.** As D-01.

**Standard practice.** P-6, P-12, P-26, P-27.

**Strongest reading.** The hysteresis of the loops differs between the cryostats for Mo in a way that fits a thermal origin; NbN in the CCR shows the same kind of hysteresis; the NbN comparison between cryostats is not like for like; the response being explained is hysteresis, not a diode effect.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03, C-09
- **Basis:** paper: Fig. 4a–d; C-005
- **Would settle it:** as D-01, plus a characterized NbN film measured in both systems at one reduced temperature.
- **Summary:** Mo hysteresis changes with the cryostat as self-heating predicts; the NbN comparison is not like for like and no diode response exists.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01 (E-03, F-01, F-02), D-07 (F-01)
- Registry changes made in this phase: none
