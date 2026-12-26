# Group B: DC and AC magnetism

### B-01: no ZFC/FC splitting

**Check.** Fig. 1(a) shows overlapping ZFC and FC curves with no anomaly from 2 to 300 K at 5 kOe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a)
- **Summary:** ZFC and FC curves coincide with no anomaly above 2 K.

### B-02: Curie-Weiss parameters

**Check.** Text gives ∼3.8 µB and ≈−45 K; the panel prints 3.79 µB and −46 K. χ0 and uncertainties are not given. The same compound fitted over 150-300 K gave 3.89 µB and −38.6 K [C-001], so the values depend on the window by several kelvin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(a); C-001
- **Would settle it:** χ0, uncertainties and a fit-window study.
- **Summary:** Values are fit-window dependent (−38.6 K in the earlier study) and quoted without χ0 or uncertainties.

### B-03: strong antiferromagnetic exchange

**Claim (verbatim).** "indicating strong antiferromagnetic exchange" (p.3; abstract)

**Internal evidence.** The only evidence is ΘW ≈ −45 K from a 200-300 K fit. The paper itself attributes the departure from Curie-Weiss below 200 K to the Pr3+ crystal field. Most of the moment is Pr: sqrt(3.79² − 3.58²) = 1.2 µB is left for Ir.

**Literature.** PrZnAl11O19, where Pr3+ is the only magnetic ion, gives θCW = −44 K from a fit above 200 K and −8.9 K from a fit below 15 K [C-006]. So a high-temperature Weiss temperature of this size can arise in a Pr3+ compound without Ir and overstates the low-temperature coupling scale. [C-001] treats Pr3+ here as a paramagnetic background.

**Alternatives.** Crystal-field depopulation of the Pr3+ J = 4 multiplet gives a negative Weiss intercept in the absence of any exchange. Nothing in the paper subtracts it, for example with a La analogue or a crystal-field model.

**Standard practice.** Separating single-ion from exchange contributions (P-8, P-3).

**Authors' best reply.** The fit starts above the ~200 K deviation (p.3), M(H) and the Arrott plots show no ferromagnetic part (pp.3-4), and the x = 0 and 0.5 compounds order antiferromagnetically (p.2). This supports an antiferromagnetic sign, not "strong": the sister compounds carry a different Ir valence.

**Strongest reading.** Antiferromagnetic exchange, of unmeasured strength, is consistent with the negative Weiss intercept and with the ordering in this family.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp.2-3; C-006; C-001
- **Would settle it:** χ(T) of LaSrMgIrO6 (same Ir5+ lattice without 4f moments), or a crystal-field fit to the Pr contribution.
- **Summary:** An antiferromagnetic sign is reasonable, but ΘW from a Pr3+ compound mixes crystal-field and exchange effects, so "strong" exchange is not established.

### B-04: no peak in ac susceptibility

**Check.** Fig. 1(b) shows a smooth rise and saturation from 4 K to 0.05 K with no cusp.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b)
- **Summary:** No cusp appears in χ′ down to 0.05 K.

### B-05: no frequency dispersion

**Check.** The curves at 0.05-0.2 K run from about 0.2400 (0.5 kHz) to 0.2375 (10 kHz) at 3 Oe, ordered by frequency. That is about 30% of the whole change between 4 K and 0.05 K (0.2315 to 0.2400). There is no shifting peak, so glassiness is not indicated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(b)
- **Would settle it:** Absolute units, empty-holder background and χ″.
- **Summary:** No shifting peak, but a monotonic frequency-dependent offset is visible and comparable to the temperature variation; its origin is not discussed.

### B-06: saturation as evidence of fluctuations and low-energy excitations

**Claim (verbatim).** "the χ′ tends to nearly saturate below ∼0.5 K with a large value, reflecting evidence of spin-fluctuations down to 0.05 K and substantial low-energy excitations" (p.3)

**Internal evidence.** Fig. 1(b) is in arbitrary units, so 'large value' cannot be assessed. χ′ rises only by 0.2355/0.2315 = 1.7% from 4 K to 2 K, whereas the DC curve at 5 kOe with the quoted T^-0.185 law rises by 2^0.185 = 14% over the same interval. A temperature-independent offset (holder or instrument background) may dominate the ac signal; the paper does not mention one.

**Literature.** A similar saturation is read as low-energy excitations in PrZnAl11O19 [C-006]. A Pr3+ compound with a non-magnetic crystal-field ground state is a Van Vleck paramagnet [C-005], whose susceptibility also levels off.

**Alternatives.** Van Vleck susceptibility; an uncorrected background; a gapped singlet state plus background. None is excluded.

**Standard practice.** Absolute units, background measurement, χ″ (P-3, P-4).

**Severity.** Fluctuations down to 50 mK are shown independently by LF-µSR (p.5), so no conclusion falls if this argument is dropped.

**Strongest reading.** χ′ shows no ordering feature and levels off below about 0.5 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b,c); C-005
- **Would settle it:** Calibrated χ′ and χ″ with the background removed, compared with DC χ in the overlapping range.
- **Summary:** Saturation in an uncalibrated signal does not distinguish low-energy spin excitations from Van Vleck or background contributions.

### B-07: frustration index 900 and QSL candidacy

**Claim (verbatim).** "strong magnetic frustration (frustration index, f = ΘW/Tmin ≈ 900 >> 1), and hence, promising QSL candidacy in this system" (p.3)

**Internal evidence.** 900 = 45 K / 0.05 K is arithmetically right.

**Literature.** The numerator is a high-temperature Weiss temperature that in Pr3+ compounds reflects the crystal field [C-006]. The earlier study reported f > 20 from data to 1.85 K [C-001].

**Alternatives.** A singlet crystal-field ground state gives no order at any temperature without frustration [C-005].

**Standard practice.** Frustration index requires an exchange temperature (P-8).

**Strongest reading.** No order is seen down to 0.05 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: p.3; C-006; C-005
- **Would settle it:** An exchange scale measured independently of the Pr crystal field.
- **Summary:** The index divides a crystal-field-contaminated ΘW by the base temperature, so it does not measure frustration.

### B-08: power laws in χ(T)

**Check.** Fig. 1(c) draws straight lines over about 2-4.5 K and 4.5-10 K, each less than half a decade, with no goodness of fit. The curvature of the data is continuous.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** A logarithmic-derivative plot d ln χ / d ln T.
- **Summary:** The data are sub-Curie; distinct power-law regions are not demonstrated over such narrow windows.

### B-09: no ferromagnetic component

**Check.** M(H) loops at ±60 kOe pass through the origin with no visible hysteresis (Fig. 1(d)); the Arrott plot is in Fig. S4(b), and [C-001] reports the same negative intercept.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d); C-001
- **Summary:** No hysteresis or spontaneous moment is visible.

### B-10: similar power laws argue against impurities

**Claim (verbatim).** "The similarity in the low-temperature power-law behaviors of χ(T ) and M (H) argues against extrinsic paramagnetic impurities to be at the origin of the low-T magnetic response" (p.4)

**Internal evidence.** The exponents are 0.185 for χ(T) at 5 kOe (0.04 at 50 kOe) and αm = 0.13 for M(H) at 2 K; 'similarity' is not given a criterion, and no impurity model is compared.

**Literature.** Power laws in χ and M are expected for broad distributions of local moments or couplings, including random-singlet states [C-003].

**Alternatives.** A fraction of weakly coupled or defect moments, or the random Pr/Sr environment, produces sub-Curie power laws. Nothing excludes this.

**Standard practice.** An impurity estimate or Brillouin-plus-intrinsic decomposition (P-3).

**Strongest reading.** A small ideal free-spin Curie tail does not dominate the low-temperature response.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d); C-003
- **Would settle it:** A local-probe static susceptibility, such as a transverse-field µSR or NMR shift, compared with bulk χ.
- **Summary:** Power-law χ and M do not separate intrinsic response from disorder-induced moments.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
