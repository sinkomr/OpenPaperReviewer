# Group B: Magnetization

### B-01: FM onset near 240 K

**Check.** Fig. 2a and its inset show a sharp change near 240 K, and Fig. 2b shows a ferromagnetic loop at 200 K. No single-layer LCMO is measured, but assigning a 240 K onset to LCMO rather than SrIrO3 is the established reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A clear magnetic onset near 240 K.

### B-02: Curie-like paramagnet

**Claim (verbatim).** "the observed linear behavior of χ−1 (T ) suggests Curie-like PM state." (Sec. III B, p. 4)

**Internal evidence.** Fig. 2a inset: χ⁻¹ goes from about 5.45 to 5.85 × 10⁷ Oe/emu between 240 and 300 K, and the red line passes about 5.0 × 10⁷ at 150 K. Calculation: slope (5.85-5.0)/150 K gives an intercept θ = 150 - 5.0/0.0057 ≈ -700 K (roughly -900 to -600 K for ±0.1 × 10⁷ reading error). A paramagnet that orders ferromagnetically near 240 K should have positive θ near that value.

**Literature.** Curie-Weiss behaviour above Tc is expected for manganites; the data do not show it.

**Alternatives.** A large temperature-independent positive background (holder, substrate or impurities) added to a small LCMO moment would give a nearly flat χ⁻¹. Order-of-magnitude estimate, assuming a film volume of about 1.5 × 10⁻⁷ cm³ inferred from the 200 K saturation moment: LCMO with C ≈ 2.6 emu K/mol, θ ≈ 240 K gives about 2 × 10⁻⁷ emu at 300 K and 1 kOe, against 1.7 × 10⁻⁵ emu measured. Short-range order could raise the estimate several times, not a hundredfold.

**Standard practice.** M(T) should be background-corrected and normalised to film volume, and C and θ reported (P-9, P-19). The paper says C and θ 'cannot be precisely determined' but still draws the conclusion.

**Strongest reading.** Above 240 K the raw moment is small and varies weakly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a inset, 2b
- **Would settle it:** M(T) of a bare substrate from the same batch, subtracted, then a Curie-Weiss fit with volume-normalised units.
- **Summary:** The line implies θ of order -700 K; the baseline is probably not the film.

### B-03: ZFC peak and bifurcation

**Check.** Fig. 2a shows M_ZFC flattening to a broad maximum near 40 K (falling only about 3 % to 5 K) while M_FC keeps rising; the curves separate visibly from higher temperature. 'Peak' and 'wide' are generous but the features are there. Film attribution is judged in B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ZFC maximum and ZFC-FC splitting are visible.

### B-04: SrIrO3 ordering at 42 K

**Claim (verbatim).** "Magnetic measurements show an unusual development of magnetic ordering in SrIrO3 around 42 K" (Abstract)

**Internal evidence.** The only magnetic evidence is the broad M_ZFC maximum and FC upturn of the whole chip (LCMO + SIO + STO), at one field, in emu, with no background subtraction stated. SQUID has no layer selectivity. No single LCMO, single SIO or bare substrate curve is shown.

**Literature.** The cited SrIrO3 film study from this group found weak ferromagnetism below about 20 K in a 40 nm film, not 42 K [C-007]. In LSMO/SrIrO3 bilayers the Ir moment seen by XMCD is small (about 0.05 µB/Ir reported earlier) and SrIrO3 itself is treated as paramagnetic [C-006]. Superlattice studies show a substrate-impurity upturn below 50 K [C-005].

**Alternatives.** (i) Domain-wall pinning or anisotropy in the ultrathin LCMO, which by itself produces ZFC-FC splitting and a ZFC maximum: not tested. (ii) Paramagnetic or ferromagnetic impurities in the substrate: a low-T upturn from substrate impurities is reported [C-005], and SrTiO3 substrate surfaces can be ferromagnetic at room temperature [C-010]. Not tested. (iii) Adsorbed or trapped oxygen in the magnetometer, a hypothesis recalled and not verified: not tested. (iv) SIO ordering: possible, not isolated.

**Standard practice.** A layer-resolved probe (Ir L-edge XMCD) or at least single-layer and substrate controls (P-4, P-5, P-19).

**Defence.** Sec. IV (p. 7) adds that a 47 K resistive anomaly and the asymmetric MR accompany the 42 K feature. Coincidence in temperature does not assign it to a layer.

**Strongest reading.** The chip has a magnetic anomaly near 40 K of undetermined origin; that observation is B-03. No narrower form of 'SrIrO3 orders' is established by it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-005, C-006, C-007
- **Would settle it:** Ir L2,3 XMCD against temperature, or identical M(T) on single LCMO, single SIO and bare STO.
- **Summary:** The anomaly is not attributed to any layer by a measurement.

### B-05: Saturation field at 200 K

**Claim (verbatim).** "M (H) at 200 K (region R2) shows an initial steep rise, then reaches its saturation at H ∼ 2.5 kOe." (Sec. III B, p. 4)

**Internal evidence.** Marker positions taken from the vector data of Fig. 7 give M at 2.5 kOe of about 82 % of the plateau, about 90 % at 5 kOe and 96 % at 10 kOe.

**Literature.** No outside source needed.

**Alternatives.** None.

**Standard practice.** Consistency check P-15.

**Strongest reading.** A knee near 2 to 3 kOe, with saturation reached only above about 10 kOe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 7
- **Would settle it:** State the field at which M reaches, say, 95 % of saturation.
- **Summary:** M is about 82 % saturated at 2.5 kOe.

### B-06: Coercive fields

**Claim (verbatim).** "There is also a slight increase of Hc (∼ 160 Oe) at low temperature (upper inset in Fig. 2(b))." (Sec. III B, p. 4)

**Internal evidence.** Fig. 2b as printed has only the Arrott-plot inset. The upper inset named in the text and caption is absent, and ±50 kOe scale cannot show 30 or 160 Oe.

**Literature.** No outside source needed.

**Alternatives.** Remanent field in a superconducting magnet can be of the order of the 30 Oe quoted at 200 K (recalled, not verified).

**Standard practice.** Show the low-field loops and state the field calibration (P-3).

**Strongest reading.** Nothing can be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b and caption
- **Would settle it:** The missing inset, with a field-offset check.
- **Summary:** The figure that carries the values is not in the paper.

### B-07: Slow rise at 5 K

**Claim (verbatim).** "its slow increase is likely due to magnetization of SIO layer as well as Mn-Ir AFM coupling at interface." (Sec. III B, p. 4)

**Internal evidence.** Fig. 2b: at 5 K a steep rise to roughly 0.7 × 10⁻⁴ emu is followed by a slow rise to about 1.1 × 10⁻⁴ emu at 40-50 kOe. The substrate term was removed by taking the whole high-field slope as substrate (p. 4). The slow part (about 4 × 10⁻⁵ emu) is not quantified, and no element or layer separation is made.

**Literature.** A low-temperature magnetisation upturn from magnetic impurities in SrTiO3 substrates has been reported in iridate superlattice work [C-005]; the expected Ir moment at manganite interfaces is small [C-006].

**Alternatives.** (i) Paramagnetic impurities in the substrate, which follow a Brillouin curve at 5 K and are not removed by a linear subtraction. (ii) Temperature dependence of the LCMO moment and hard-axis or canted rotation. (iii) Interface LCMO spins, canted or held by coupling. None is tested. Ir by itself is too small for the slow part: 0.05 µB/Ir [C-006] against about 3.7 µB per Mn, with similar site numbers, is about 1 % of the moment. The claim's coupling term could involve Mn spins, which this estimate does not exclude.

**Defence.** The wording is hedged ("likely"), and SrIrO3 can add a paramagnetic moment at low temperature [C-006]. The conclusion (p. 8) nevertheless says field-dependent data substantiate the coupling.

**Standard practice.** Substrate measured separately at 5 K; layer-resolved magnetometry (P-4, P-19).

**Strongest reading.** The 5 K moment is larger and saturates later than at 200 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-005, C-006
- **Would settle it:** M(H) at 5 K of the bare substrate and of a single LCMO film; Mn and Ir XMCD loops.
- **Summary:** The slow rise is not assigned to any layer and is too large to be Ir alone.

### B-08: Ferromagnetic exchange dominates

**Check.** The high-field Arrott fits in Fig. 2b inset have positive intercepts at 5 and 200 K, and the loops are ferromagnetic. The H/M axis label (10⁻⁸ Oe/emu) should be 10⁸ Oe/emu, and the 5 K plot stops near half the measured field range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A spontaneous moment is evident; the axis exponent is wrong.

### B-09: Mn-Ir antiferromagnetic coupling

**Claim (verbatim).** "The ordering of both layers further leads to an AFM coupling between Mn-Ir in close vicinity of interface, which is further substantiated by field-dependent magnetic measurements." (Conclusion, p. 8; Abstract)

**Internal evidence.** The evidence is that M_ZFC falls slightly below 42 K and that M(H) rises slowly at 5 K. No Ir-sensitive measurement, no field-cooled loop shift and no negative-moment or compensation feature is shown; M_FC rises below 42 K.

**Literature.** Antiparallel Ir-Mn moments at LSMO/SrIrO3 interfaces have been reported from XMCD [C-006], so the coupling is plausible in such systems; that does not show it here.

**Alternatives.** A falling M_ZFC comes from domain pinning as readily as from antiferromagnetic coupling; slow approach to saturation is covered in B-07.

**Standard practice.** Element-resolved XMCD or an exchange-bias loop shift after field cooling (P-20) [C-002].

**Defence.** The falling M_ZFC and slow 5 K rise (Sec. III B) fit the coupling reported elsewhere [C-006]; they fit other causes equally.

**Strongest reading.** Nothing in these data distinguishes antiferromagnetic, ferromagnetic or no Mn-Ir coupling; only literature makes it plausible.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2a, 2b; C-002, C-006
- **Would settle it:** Mn and Ir L-edge XMCD loops at 5 K.
- **Summary:** No measurement here is sensitive to the sign of an Mn-Ir coupling.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04, B-09
- Registry changes made in this phase: none
