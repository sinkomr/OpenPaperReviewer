# Group D: Hall effect

### D-01: Sign of R0

**Claim (verbatim).** "is found to be positive over the entire measured temperature range, indicating that holes are the majority charge carriers." (Sec. II E)

**Internal evidence.** No R0 values or densities are listed or plotted. The text gives the extraction (high-field extrapolation, Eq. 4) for T ≥ 100 K only, and Fig. 7c shows ρxy negative over the whole field range at 20 K.

**Literature.** None cited for this statement.

**Alternatives.** A multiband metal can have a net positive high-field slope with comparable electron and hole densities; a single-carrier reading of R0 does not give a majority carrier.

**Standard practice.** Listing R0(T) with uncertainties and a two-band test at low T (P-2, P-15).

**Strongest reading.** The high-field Hall slope is positive where it was extracted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II E, Fig. 7a,c
- **Would settle it:** A table of R0(T) and a two-band fit below 100 K.
- **Summary:** R0 is not shown, and carrier majority does not follow from one slope.

### D-02: Skew-scattering-dominated AHE

**Claim (verbatim).** "The scaling analysis indicates that the AHE in MnP is primarily dominated by skew scattering, but also includes a very small contributions from the sidejump mechanism and the Berry-curvature-induced intrinsic mechanism" (Sec. II E, Abstract)

**Internal evidence.** Eq. 4 writes ρ_AHE = R_s µ0M, yet Eq. 5 and Fig. 7b scale ρ_AHE itself against ρxx although M at 5 T falls from about 1.07 µB/f.u. at 100 K to 0.8 at 260 K and lower toward TC (Fig. 3e). The last points of Fig. 7b turn down and leave the fit line. Refitting the digitized points with the same three-term form (the points are at 100-240 K in 20 K steps and 250-280 K in 10 K steps, by matching ρxx to Fig. 5b). Without M: for the nine points up to 250 K, b ≈ 1×10⁻⁵ and the ρxx² term is 3-5 % of the signal; with all twelve, b comes out negative and the fit is poor (rms 0.018 µΩ cm). With ρ_AHE divided by M the split reverses for the nine points: the ρxx² share is 55-64 % using M at 5 T and 62-71 % using M extrapolated to zero field, which matches how ρ_AHE itself was obtained (rms about 0.005 µΩ cm per µB). For all twelve points the share is 56-69 % with the extrapolated M (b = (1.8 ± 0.2)×10⁻⁴ per µB, rms 0.010) and 27-38 % with M at 5 T (rms 0.014). Dividing by M reduces but does not fully remove the turn-down. The split therefore depends strongly on the M used and on the points included; the values of M were read from Fig. 3e and interpolated.

**Literature.** Tian et al. introduced the form of Eq. 5 in Fe films and found the phonon skew coefficient a″ ≈ 0, with b the intrinsic term [C-002]. A dominant α″ρxxT "phonon skew" term is therefore contrary to the work that established this analysis, and b does not contain side jump in their decomposition.

**Alternatives.** The nearly linear ρ_AHE(ρxx) is explained by an intrinsic ρxx² term multiplied by a magnetisation that falls as ρxx rises. The paper does not exclude this.

**Standard practice.** Scale ρ_AHE/M (or the anomalous Hall conductivity per M) and vary ρ0 independently of temperature before separating skew terms (P-14).

**Defence.** The authors can reply that skew scattering is expected in a clean crystal (refs. 48, 49) and that the three-term fit is excellent up to about 250 K. The fit quality cannot choose the mechanism when the quantity fitted omits the factor M that Eq. 4 puts in it, and low residual resistivity does not make phonon skew scattering large at 100-280 K.

**Strongest reading.** An anomalous Hall signal that grows with ρxx between 100 and about 250 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eqs. 4-5, Figs. 3e, 7b; C-002
- **Would settle it:** Refit ρ_AHE/M(T, H) against ρxx with M measured on the Hall crystal, ideally with crystals of different ρ0.
- **Summary:** The scaling omits M(T); including it moves a large part, often more than half, of the signal into the ρxx² term.

### D-03: Fitted AHE coefficients

**Claim (verbatim).** "the fitting yields the parameters α′ = −0.552, α′′ = 0.0102, and b = 2.108 × 10−5 (µΩ)−1 cm−1" (Sec. II E)

**Internal evidence.** α′ρ0 + α″(ρxx − ρ0) + bρxx² with the quoted values reproduces the points up to ρxx ≈ 45 µΩ cm. At ρxx = 49.7 and 52.1 it gives 0.48 and 0.51 µΩ cm against plotted 0.43 and 0.40, up to 28 % off, although the text states the analysis for 100-330 K. No uncertainties are given; α′ is the intercept divided by ρ0, an extrapolation from ρxx ≥ 12 µΩ cm.

**Literature.** Form as in Tian et al. [C-002].

**Alternatives.** The parameters describe ρ_AHE without M (see D-02).

**Standard practice.** Report the fitted range and uncertainties (P-2).

**Strongest reading.** The values fit the lower part of Fig. 7b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7b
- **Would settle it:** A stated fit range, M normalisation and parameter uncertainties.
- **Summary:** The quoted parameters miss the highest points by up to 28 % and carry no uncertainties.

### D-04: Hall data depart from Eq. 4

**Check.** Fig. 7c,d show clear departures from single-carrier OHE plus AHE at 20-70 K, including a sharp dip at the FM1-FAN boundary at 60 K where ρxx changes by only about 2 %. The departure is established for this baseline; that it is an added anomalous term rather than a failing ordinary term is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c,d
- **Would settle it:** Two-band treatment of the ordinary term.
- **Summary:** The baseline fails, but the baseline includes a single-carrier ordinary term that is not tested.

### D-05: Topological Hall effect in FAN

**Claim (verbatim).** "From Fig. 7 (e), it is evident that the THE signal appears only in the FAN phase for 50K< T <100K" (Sec. II F, Abstract)

**Internal evidence.** Between 50 and 90 K, ρxy falls below the baseline within a field window that tracks the FAN phase, with a sharp onset at 60 K; the excess is about 10⁻² µΩ cm (Fig. 7c,e). The baseline takes a field-independent R0 and one S_H form; how R0 and S_H were fixed below 100 K, and their uncertainty, is not given.

**Literature.** Shiomi et al. identified a Hall anomaly in the fan phase of MnP and attributed it to scalar spin chirality, supported by Co doping [C-003]; the paper says this is consistent with that report.

**Alternatives.** A change of band structure or mobility at the metamagnetic transitions, or multiband ordinary Hall effect, would also give a residual. At 60 K the small change of ρxx argues against a large mobility change, but no test is made.

**Standard practice.** Show the residual for other baselines and fit windows; try a two-band ordinary term (P-7, P-15).

**Strongest reading.** An excess Hall signal in the FAN window, consistent with an earlier report of a topological Hall effect there.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c-e; C-003
- **Would settle it:** Baselines with multiband ordinary Hall terms and stated fit windows, with the residual shown to survive.
- **Summary:** The anomaly is seen and matches earlier work, but its size and origin rest on one untested baseline.

### D-06: Topological Hall effect in SCR

**Claim (verbatim).** "and both in SCR and FAN for T≤50 K" (Sec. II F, Abstract (THE in the SCR phase))

**Internal evidence.** At 20 K the data lie below the baseline below about 0.8 T (Fig. 7c); the signal of about 2×10⁻³ µΩ cm in Fig. 7e continues to about 4.5 T, mostly in the FAN window. In the screw window it is small and the baseline itself changes abruptly at the transition.

**Literature.** Shiomi et al. identified the anomaly only in the fan phase [C-003]. Yamazaki et al. found the screw planes tilted alternately by ±θ (θ ≈ 2°) and said the fan-phase Hall result agrees with it [C-004]; they do not state a net scalar chirality for the screw phase.

**Alternatives.** Low-temperature ρxx changes by hundreds of percent with field (Fig. 6a), so S_H ρxx²M and a single-carrier R0 are least reliable here; multiband ordinary Hall effect can produce a residual of this size. Nothing excludes it.

**Standard practice.** A screw-phase claim needs the residual shown against its uncertainty and against alternative baselines (P-7, P-15).

**Strongest reading.** An excess Hall signal relative to the chosen baseline exists below the SCR-FAN field at low T; its topological origin is not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Fig. 7c,e; C-003, C-004
- **Would settle it:** Two-band plus AHE analysis at low T with residual uncertainties, on the screw window alone.
- **Summary:** Only an excess over a fragile baseline is shown in the screw phase.

### D-07: Origin of the screw-phase signal

**Check.** Offered as "might". The cone phase belongs to H∥[001]; the field here is 40-50° away from that axis and no cone state was measured. No chirality estimate is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II F; C-004
- **Would settle it:** Neutron data or a chirality estimate for H∥[101].
- **Summary:** A hedged proposal with no measurement or estimate.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
