# Phase 3: Group B, Power sweeps

### B-01: Plateau and rise

**Check.** All four panels of Fig. 2 show the plateau and the rise, well above the error bars (the AlN TE011 errors are largest but the rise of 8 % is resolved).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** All four traces show a low-power plateau and a smooth rise.

### B-02: TLS behaviour

**Claim (verbatim).** "We demonstrate that both materials exhibit two-level systems (TLS) behavior" (Abstract)

**Internal evidence.** Q0 rises with power in every mode (Fig. 2) and, at low power, rises with temperature from below about 100 mK (Fig. 3), both as expected for resonant TLS absorption. Fits to the two sweeps give compatible QTLS,0 (C-03).

**Literature.** The same decomposition is standard [C-004]; TLS loss in LiNbO3 devices is reported [C-008].

**Alternatives.** Heating would lower, not raise, the low-temperature Q with power once TLS are included; quasiparticles in the walls act only at higher temperature; amplifier compression acts only at the highest powers, not across the rise between -100 and -60 dBm.

**Standard practice.** Loss-based evidence is adequate. The frequency shift does not corroborate it for LiNbO3 (C-09). The abstract does not say that the saturable part is only 10-23 % of the single-photon loss (B-03).

**Strongest reading.** As written, for the mounted crystals: a saturable TLS-like loss is present in both.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3
- **Summary:** Power saturation plus the low-temperature dependence establish a TLS-like loss component in both crystals.

### B-03: TLS model adequacy

**Claim (verbatim).** "At low power, the loss mechanisms are well described by a standard TLS loss model [35, 40]." (Discussion, p. 13)

**Internal evidence.** The share of the single-photon loss carried by the TLS term is Q0(n→0)/QTLS,0 from Tables 1-2: AlN TM010 0.829/3.59 = 23 %; LiNbO3 TM010 1.11/8.52 = 13 %; AlN TE011 0.70/7.2 = 10 %; LiNbO3 TE011 0.468/3.64 = 13 %. The rest is 1/Qother, which the model does not explain.

**Literature.** The model used in [C-004] has the same terms; there the TLS term dominates at single photon. Here it does not.

**Alternatives.** The power-independent part could be piezoelectric conversion, ionic or impurity absorption in the bulk, a damaged subsurface layer, or contact and holder loss. None is tested.

**Standard practice.** Report saturable and non-saturable loss separately (P-16).

**Defence.** p. 5 and Eqs. (3a), (5) state Qother openly, so the fit may be called a standard TLS model. The Discussion (p. 13) then treats the loss as TLS-dominated and prescribes surface treatment, without carrying the share of Qother.

**Strongest reading.** A TLS term plus a larger power-independent term describe Q0(P) at low and intermediate power. 'The loss mechanisms' at low power are mostly not TLS as fitted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables 1, 2; C-004
- **Would settle it:** Report tan δ split into TLS and residual parts, and identify the residual (see E-02).
- **Summary:** The curve fits, but 77-90 % of the single-photon loss is in the unexplained power-independent term, not in TLS.

### B-04: Fit values

**Claim (verbatim).** "Piecewise fit results of the TM010 mode internal quality factor as a function of power data series of the two materials" (Table 1, p. 6; Table 2)

**Internal evidence.** Plateaus and Qother lines in Fig. 2 match Tables 1-2. Table 1 and Suppl. Table 2, the same fits, differ: LiNbO3 QTLS,0 8.52(9) against 8.47(4)e5; Qlog 1.01(1) against 0.98(1)e3; AlN Qother ±0.04 against ±0.01; Q0 ±0.002 against ±0.02 (e5). Qother exceeds neither the last data points: 1.094e5 against 1.082e5 (AlN TM010) and 1.293e5 against 1.267e5 (LiNbO3 TM010).

**Strongest reading.** Values good to a few per cent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Suppl. Table 2
- **Would settle it:** One set of fit values with the covariance method stated.
- **Summary:** The central values describe the curves, but main and supplementary tables disagree in values and uncertainties.

### B-05: Logarithmic formula

**Claim (verbatim).** "the logarithmic channel of dissipation is described by the quality factor Qlog . The full model reads:" (Results, Eqs. (3a,b), p. 5)

**Internal evidence.** As printed, Q0 = Qlog log(P/Pc,log). At P = Pc,log this is zero. At -40 dBm with Table 1 values it gives 2.4e3 (AlN, base 10) against 1.09e5 plotted, and 2.0e3 (LiNbO3) against 1.29e5. The data slopes, 620 and 215 per dB, correspond to 2.7e3 and 0.93e3 per natural e-fold, close to Qlog. The fitted form is therefore evidently Q0 = Q(Pc,log) + Qlog ln(P/Pc,log).

**Strongest reading.** A typographical or formulation error; the fitted straight segments in Fig. 2 are unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3b), Table 1, Fig. 2a,b
- **Would settle it:** The corrected equation, with the logarithm base.
- **Summary:** Eq. (3b) as printed cannot produce the plotted curve.

### B-06: Logarithmic regime

**Claim (verbatim).** "in the TM010 resonances a residual logarithmic increase of Q0 is observed (Fig. 2a, b)." (Results, p. 7; Discussion, p. 13)

**Internal evidence.** Above Pc,log the data leave the TLS + Qother curve and exceed Qother itself, by about 1 % (AlN) and 2 % (LiNbO3), larger than the error bars. The segment has 3 points over 10 dB for AlN and 5 points over 20 dB for LiNbO3, fitted with its own onset and slope. Three points over one decade cannot separate a logarithm from a linear or power law.

**Alternatives.** (i) Residual HEMT compression: Suppl. Note 2 says high-power points were compressed and that the correction fails in some cases, one of them visibly in LiNbO3 TE011 at -40 dBm (A-07). (ii) A second saturable bath with a much higher saturation power. (iii) A power-dependent 'other' loss, for example contact loss. None is excluded.

**Defence.** The one visible correction failure (LiNbO3 TE011, -40 dBm) lowers Q, the opposite sign to the TM excess, and the excess is larger than the error bars. This weakens (i) but does not test the correction on the TM traces.

**Literature.** The logarithmic law of [C-005] is for TLS absorption, which cannot take Q above the non-TLS limit (E-05).

**Standard practice.** More points and decades, and a repeat out of compression (P-6).

**Strongest reading.** At the highest powers, TM010 Q0 keeps rising above the single-saturation fit in both crystals, in data that pass through a compressing amplifier.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b, Suppl. Note 2, p. 5 footnote
- **Would settle it:** Extend the range with the amplifier linear and compare logarithmic with power-law fits.
- **Summary:** An excess above the saturation fit is visible; its logarithmic form and its origin in the sample are not established.

### B-07: TE saturation

**Claim (verbatim).** "While Q0 reaches effective saturation to Qother in the TE011 mode" (Results, p. 7; Introduction, p. 2)

**Internal evidence.** LiNbO3 TE011 flattens at 5.37e4 by -50 dBm (the -40 dBm point falls, attributed to compression). AlN TE011 is 7.60e4 at -60 dBm, below the fitted Qother of 7.79e4 and still rising. Its highest power is below the AlN TM010 logarithmic onset of -50 dBm; the footnote on p. 5 says that level is out of reach. The footnote on p. 7 refers to this.

**Defence.** The footnotes on pp. 5 and 7 state the AlN caveat, but the Introduction (p. 2) and Discussion (p. 13) still state the contrast for both crystals.

**Strongest reading.** The TM/TE contrast is shown for LiNbO3 only. For AlN no comparison exists.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c, p. 5 footnote
- **Would settle it:** AlN TE011 data above -50 dBm.
- **Summary:** Saturation is shown for LiNbO3; AlN TE011 is still rising at its highest power.

### B-08: Contrast with literature

**Claim (verbatim).** "studies conducted on dielectric substrates and thin layers typically do not show saturation to the Qother component of the model at high power [32, 35]." (Results, p. 7)

**Literature.** Crowley et al. define Qother as the channel that limits Qint at the highest microwave powers [C-004]. Read et al. report that sapphire-loaded cavity loss approaches a high-power value asymptotically [C-003]. [35] was not read. Saturation toward a power-independent floor is the usual behaviour, not a peculiarity of these crystals.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-003
- **Would settle it:** A specific cited data set showing no high-power floor.
- **Summary:** The cited Crowley study and a sapphire study both show loss levelling to a power-independent value at high power.

### B-09: Low saturation photon number

**Claim (verbatim).** "saturation of TLS occurs at a relatively low average photon number in the cavity" (Introduction, p. 2; Discussion, p. 13)

**Internal evidence.** Reading Pc from Tables 1-2 against the top axes of Fig. 2 gives critical photon numbers of about 4e4 (LiNbO3 TM010) to 1e7 (AlN TM010), before the 2π of A-05. AlN TE011 is left out: its axis gives about 3e8, but that axis cannot be right (A-06).

**Literature.** These are far above planar-resonator values and below the 3e8-2e9 measured for sapphire wafers in a 3D cavity, which its authors attribute to mode volume [C-003]. 'Low' has no stated comparator.

**Defence.** The sapphire values are higher, so 'low' could be meant against them. The paper names no such comparator, and those samples also include surface loss [C-003], so a lower value would not by itself indicate surface TLS.

**Alternatives.** The threshold field depends on TLS dipole moments and lifetimes, and the photon number needed to reach it depends on mode volume and field distribution. Surface and bulk TLS both saturate.

**Strongest reading.** Saturation is observed; its photon number does not say where the TLS are.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Table 1; C-003
- **Would settle it:** State the comparator, convert Pc to field strength in the crystal, and vary surface participation.
- **Summary:** No reference value is given, and saturation photon number depends on mode volume and coherence times, not on where the TLS are.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-06, B-07, B-09
- Registry changes made in this phase: none
