# Group E: Optical response

### E-01: Plasma edge in reflectivity

**Check.** Fig. 4(a) shows R of about 0.8 near 130-200 cm^-1 falling to about 0.4 by 400 cm^-1 and flat afterwards, with phonon structure near 140 cm^-1. The lowest measured frequency (130 cm^-1) is where the edge starts, so the low-frequency side of the edge, which fixes the Drude parameters, is only partly measured; the paper does not say what extrapolation below 130 cm^-1 enters the Kramers-Kronig analysis. The observation itself is fine.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)

### E-02: Screened plasma frequency

**Check.** Fig. 5(b) gives omega_p^scr of 29 meV at 295 K and 34.5 meV at 5 K; with 1 meV = 8.066 cm^-1 these are 234 and 278 cm^-1, matching the text. The ratio omega_p/omega_p^scr is 5.2 at both ends, so the implied eps_inf is about 27 at all temperatures. Error bars of about 0.3 meV are shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(b)

### E-03: Single Drude term

**Check.** Hole-dominated Hall at high temperature is consistent with Fig. 2(d). Below 50 K the paper's own Hall analysis finds an electron band with mobility three to ten times higher than the hole band (S3f), so a single Drude term returns effective, mixed omega_p and gamma there. A single term is a reasonable first model; the paper says so. No fit with two Drude terms is shown, so the low-temperature gamma (which rises on cooling, E-06) is not tested against that alternative.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. S3(f), Fig. 4(b) inset

### E-04: Optics consistent with transport

**Claim (verbatim).** "The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data." (Abstract; Sec. III.D, p. 6-8; Fig. 4, Fig. 5)

**Internal evidence.** Recomputation. omega_p = 180 meV (1452 cm^-1) at 5 K and gamma about 260 cm^-1 give sigma_dc = eps0 omega_p^2 / gamma = 6.6e17/4.9e13 = 1.35e4 S/m (135 S/cm), matching the plotted optical value (0.133e3 ohm^-1 cm^-1). At 295 K the optical value is 0.162e3 against 0.220e3 from transport (26% lower); at 100-150 K 0.13-0.14e3 against 0.15-0.18e3; at 35 K 0.129e3 against 0.119e3; at 5 K 0.133e3 against 0.149e3 (Fig. 5a). The optical conductivity varies by 26% over 35-295 K, the transport conductivity by a factor of 1.85. The Drude parameters come from a fit that also includes a broad L1 oscillator centred in the infrared, and the lowest measured frequency (130 cm^-1) is below gamma, so the Drude term is constrained from one side only; no uncertainty on gamma is shown, and gamma rises by 70% on cooling, unusual for a metal, without comment. The plasma-edge shift is clearly measured (E-02).

**Literature.** Reference [6] is cited later for the same comparison (E-06).

**Alternatives.** The optical Drude term describes an average over carriers of different mobility, and its extrapolation to zero frequency differs from dc transport if several carriers or a low-frequency feature are present; the transport minimum at 35 K may include CEF and magnetic scattering the single Drude term cannot contain.

**Standard practice.** Optical and dc conductivity of the same crystal normally agree within about 10-20%; quantitative agreement or a stated reason for the gap, with fit uncertainties, is expected (P-4, P-14).

**Strongest reading.** A temperature-dependent plasma edge and a Drude term were measured; the Drude dc conductivity follows the trend of the transport conductivity above 35 K in sign, with 26% lower values at room temperature and a much smaller temperature variation.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), Fig. 5(b)
- **Would settle it:** Drude-Lorentz fits with uncertainties, a two-Drude alternative, and optical data below 130 cm^-1.

### E-05: Trend of sigma_dc

**Claim (verbatim).** "the characteristic minimum of the static conductivity at 35 K are more pronounced in the transport data, but the overall trend is reproduced by the Drude" (Sec. III.D, p. 7; Fig. 5(a))

**Internal evidence.** Fig. 5(a): transport sigma_dc is 0.149 (5 K), 0.119 (35 K), 0.151 (100 K), 0.205 (200 K), 0.22 (300 K) in units of 10^3 ohm^-1 cm^-1; optical is 0.133, 0.129, 0.132, 0.146, 0.162. Both rise from 35 K to 300 K (optical +26%, transport +85%) and both are flat or slightly higher below 35 K, so the sign of the trend is reproduced and the amplitude is not; the paper acknowledges that the minimum is "more pronounced in the transport data". The low-temperature rise below 35 K is 25% in transport and 3% in the optical value.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Quantitative comparison with uncertainties (P-4).

**Strongest reading.** The direction of the temperature dependence of sigma_dc above 35 K is reproduced; its size is under-reproduced by a factor of about three, as the authors state.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a)
- **Would settle it:** not applicable

### E-06: Scattering rate and HoPdBi

**Claim (verbatim).** "the scattering rate γ ... also increases upon cooling and stabilizes below 35 K. According to Eq. 3, the combined evolution of ωp and γ accounts for the characteristic temperature dependence of σdc and, correspondingly, ρ, in agreement with the transport data and with similar behavior reported for HoPdBi [6]." (Sec. III.D, p. 7; Fig. 5(b) inset)

**Internal evidence.** Using omega_p^2 and gamma from Fig. 5(b): omega_p^2 rises by 44% on cooling (150 to 180 meV, squared), gamma by 70% (about 150 to 260 cm^-1), so sigma_dc = omega_p^2/gamma falls by about 15% on cooling over 295-35 K in the optical model, and is flat below 35 K. The transport conductivity falls by 46% over the same range and then rises by 25% below 35 K, which the optical parameters do not reproduce. The paper does not explain why gamma rises on cooling.

**Literature.** [6] (C-007, full text) reports resistivity with "two parallel conducting channels of semiconducting and metallic character" for HoPdBi; it contains no optical measurement, no plasma frequency and no scattering rate (a word search for plasma, Drude and optical returned nothing). So "similar behavior reported for HoPdBi" holds for the shape of rho(T), not for the Drude parameters the sentence discusses.

**Alternatives.** A multi-carrier or magnetic-scattering contribution to the temperature dependence that a single Drude term cannot capture.

**Standard practice.** State what physical process makes gamma increase on cooling, or fit with two terms (P-14).

**Strongest reading.** The combined change of omega_p^2 and gamma reproduces the fall of sigma_dc on cooling above 35 K in sign and not the low-temperature upturn; the HoPdBi source supports the resistivity shape only.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), Fig. 5(b) inset; C-007
- **Would settle it:** An explanation or independent check of the rising gamma, and two-Drude fits.

### E-07: Comparison with GdPtBi values

**Claim (verbatim).** "Their absolute values are slightly larger, but of the same order as those reported for GdPtBi [46], although the temperature evolution differs." (Sec. III.D, p. 7; Fig. 5(b))

**Internal evidence.** DyPtSb: omega_p = 180 meV (1452 cm^-1) and omega_p^scr = 34.5 meV (278 cm^-1) at 5 K, eps_inf about 27.

**Literature.** [46] (C-002, full text) states for GdPtBi "the background dielectric constant eps_inf is rather high, around 70-100" and "a low unscreened plasma frequency ... (for example, nu_pl of about 300 cm^-1 at 10 K)". Dividing by sqrt(70-100) puts the screened value near 30-36 cm^-1. So at the lowest temperatures DyPtSb's unscreened plasma frequency is about 4.8 times larger (about 23 times in omega_p^2, the spectral weight), and its screened value 8-9 times larger. The paper's phrase "slightly larger" does not describe that ratio. The value at 300 K, where the GdPtBi Drude weight is larger, is not in the text of [46] that was read, so a comparison at the other end of the temperature range could be closer. The paper does not say at which temperature it compares.

**Alternatives.** A comparison at 295 K rather than at low temperature.

**Standard practice.** State the temperature and the quantity (screened or unscreened) being compared (P-14).

**Strongest reading.** Same order of magnitude in a loose sense; at the lowest temperatures DyPtSb's plasma frequency is about five times GdPtBi's, which is not slightly larger.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-002
- **Would settle it:** not applicable

### E-08: No linear sigma_1

**Claim (verbatim).** "the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy" (Abstract; Sec. III.D, p. 6; Fig. 4(b))

**Internal evidence.** The 5 K sigma_1 in the Fig. 4(b) inset falls from about 0.18e3 at 130 cm^-1, is flat at 0.12-0.15e3 between roughly 400 and 2000 cm^-1 and then rises steeply. There is no clear linear rise in the measured window. The statement is hedged ("clear", "at low energy") and is true of the data as plotted. The flat region is a sum of a Drude tail and the broad L1 oscillator (inset), not a separately resolved background.

**Literature.** [46] (C-002, full text): the GdPtBi linearity was found "over a broad range from 50 to 800 cm^-1 for T <= 50 K" with data from 20 cm^-1; the DyPtSb data start at 130 cm^-1, so the lowest part of the benchmark window is not accessible here (see E-09).

**Alternatives.** The linear term is present and masked by the Drude tail (gamma about 260 cm^-1) and L1; Pauli blocking at a finite chemical potential removes linear interband absorption below 2 mu (abstract of C-016).

**Standard practice.** A direct test fits a linear term plus Drude plus phonons and reports its amplitude and uncertainty (P-25).

**Strongest reading.** No clear linear-in-frequency conductivity is seen in the measured 130-2000 cm^-1 window at 5 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b) inset; C-002

### E-09: Absence of three-fold crossings

**Claim (verbatim).** "The absence of such power-law behavior suggests that DyPtSb lacks the three-fold band crossings present in GdPtBi." (Sec. III.D, p. 6)

**Internal evidence.** The inference is from an absence in a window that differs from the comparator's. For GdPtBi the linearity is read between 50 and 800 cm^-1 with data from 20 cm^-1 and a Drude mode that narrows at low T (C-002). In DyPtSb the lowest measured frequency is 130 cm^-1, the Drude width is about 260 cm^-1 and a broad L1 oscillator is added for the low-energy region (Sec. III.D). A linear interband term of the GdPtBi kind would be partly absorbed by L1 and the Drude tail, and no fit with a linear term is shown. The paper's own calculations do not exclude crossings: GGA gives a zero-gap inverted structure (F-03) and the FM MBJ bands are partially inverted (F-04); MBJGGA gives trivial order only for the non-magnetic phase (F-02), a calculation and not a measurement.

**Literature.** [46] (C-002) attributes the GdPtBi linearity to transitions near triple points, with band-structure calculations; [58] (C-016, abstract): the interband background is linear "in the clean limit", shifts or loses its linear form for a gapped phase, and the Drude spectral weight follows T^2 "at low temperature and/or small chemical potential".

**Alternatives.** Triple points or Dirac-like crossings are present but the linear regime is masked by the Drude tail and by L1, or lies below 130 cm^-1, or is blocked by the chemical potential.

**Standard practice.** Optical data down to about 20 cm^-1, a fit with an explicit linear term, and the calculated interband conductivity compared with the measured (P-25).

**Strongest reading.** No linear-in-frequency interband conductivity is resolved above 130 cm^-1; that DyPtSb lacks three-fold crossings is not established by this window.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Sec. III.D, Sec. IV; C-002; C-016
- **Would settle it:** Reflectivity down to about 20 cm^-1 and a fit including a linear interband term.

### E-10: Plasma frequency trend

**Claim (verbatim).** "In contrast, DyPtSb does not exhibit this characteristic Dirac/Weyl-semimetal scaling, since ωp decreases upon warming." (Sec. III.D, p. 8; Fig. 5(b))

**Internal evidence.** Fig. 5(b) shows omega_p falling from 180 meV at 5 K to 150 meV at 295 K, so the literal statement holds: omega_p does not increase with T. The Drude weight W_D proportional to omega_p^2 falls by 31% over the range instead of rising. omega_p comes from a fit in which the broad L1 oscillator trades spectral weight with the Drude term, and no fit uncertainty on omega_p beyond the plotted error bars is shown.

**Literature.** [52] (C-005, abstract): in TaAs "the weight of the Drude peak decreases upon cooling, following a T^2 temperature dependence". [56] (C-006, full text): n(T) + p(T) proportional to T^3 in Na3Bi films for T above the Fermi temperature. [58] (C-016, abstract): the intraband weight changes from T^2 ... at low temperature and/or small chemical potential; [59] (C-017, abstract) emphasizes the approach to charge neutrality. The law is therefore the thermally-activated, small-chemical-potential regime. The paper itself states the condition ("close to charge neutrality") but does not test it: a hole system of about 10^18 cm^-3 is degenerate and would not follow the law even if the crossings existed.

**Alternatives.** A doped sample with constant carrier density and a temperature-dependent optical mass or Drude-L1 weight trade-off.

**Standard practice.** Compare with the T^2 law only if the chemical potential is small compared with kT over the range; estimate mu from the carrier density (P-14).

**Strongest reading.** omega_p decreases on warming (true); because the law applies near charge neutrality, this does not discriminate Dirac from non-Dirac carriers in this doped crystal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-005; C-016

### E-11: Not a dominant Dirac system

**Claim (verbatim).** "the absence of a Dirac-like optical power law, the opposite trend of ωp, and the multiband Hall response argue against a dominant massless-Dirac contribution. Therefore, DyPtSb is better described in terms of a low-carrier, narrow-gap semimetal or semiconductor-like state" (Sec. III.D, p. 8)

**Internal evidence.** The three arguments are, in order, E-08 (a window-limited absence), E-10 (a test that does not discriminate in a doped sample) and a multiband Hall response (C-02, which says nothing about whether any band is massless Dirac). The paper hedges them ("argue against a dominant"). The conclusion "semimetal or semiconductor-like" does not choose between two different states, and the calculation gives a 27 meV gap for the non-magnetic phase and zero gap for GGA (F-02, F-03). The numbers do support a small effective mass for the carriers: omega_p = 150-180 meV with n = (1-3.4)e18 cm^-3 gives m*/m_e of 0.04-0.2.

**Literature.** [60] (C-015, abstract) treats Weyl-semimetal conductivity with donor and acceptor impurities and finds a Drude-like form with T^2 weight in a compensated regime; its abstract says nothing about a "temperature-dependent optical mass" renormalizing the Drude weight, the use made of it here (the abstract does not settle the point; full text was not opened).

**Alternatives.** A narrow-gap semiconductor, a semimetal with parabolic bands, or a Dirac-like system whose signatures are masked.

**Standard practice.** Direct spectroscopic or ARPES determination of the band dispersion near E_F would decide (P-27).

**Strongest reading.** A dominant massless-Dirac response is not seen above 130 cm^-1; the low-energy state is not further identified.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. 5(b), Sec. IV; C-015
- **Would settle it:** not applicable

### E-12: Predicted optical responses [53, 54]

**Claim (verbatim).** "Comparable optical responses, resembling the measured spectra of DyPtSb, ... have been predicted for related, narrow-gap half-Heusler compounds [53, 54]." (Sec. III.D, p. 6-7)

**Internal evidence.** No comparison figure or number is given in the paper.

**Literature.** [53] (C-012, abstract only): calculations (GGA, FP-LAPW) for TiCoSb, ZrCoSb, HfCoSb, with "optically non-metallic behavior" and an "optical band gap being around 1 eV"; these are not narrow-gap in the sense of the 27 meV used here and an intrinsic semiconductor calculation has no free-carrier Drude edge. [54] (C-013, abstract only): LiSnAl and LiSiIn with gaps 0.095 and 0.228 eV (GGA) and 0.52 and 0.59 eV (HSE06), "strong low-energy absorption"; again intrinsic semiconductors. Neither abstract describes a plasma edge or Drude response like the measured spectra. Full texts were not reachable, so this rests on abstracts. The paper itself adds that "the comparison should not be overinterpreted" because the calculated structure depends on the functional, which softens the claim but leaves it unsupported by the sources.

**Alternatives.** Not applicable.

**Standard practice.** A citation of a prediction should state which feature of the calculated spectra resembles which feature of the measured ones.

**Strongest reading.** Optical spectra of some half-Heusler semiconductors have been calculated; resemblance to the measured DyPtSb spectra with a plasma edge is not shown by the sources as far as their abstracts say.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III.D, no comparison shown; C-012; C-013
- **Would settle it:** Overlay of the calculated sigma_1 of [53], [54] on the measured spectra.

### E-13: Gap label in Fig. S6

**Check.** The main text gives the calculated gap as 27 meV (non-magnetic MBJGGA) or zero (GGA), and Fig. 4(b) shows sigma_1 rising from about 2000 cm^-1 (0.25 eV); an absorption band centred at 2.4 eV is an interband peak, not a gap. Reflectivity was measured only to 18000 cm^-1 (2.23 eV), yet sigma_1 is drawn to 25000 cm^-1 and its maximum (about 19500 cm^-1) lies beyond the measured range, so the band position rests on the Kramers-Kronig extrapolation. The label "Egap" conflicts with the paper's narrow-gap description.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. S6, Fig. 4(b), Sec. IV

## Group E summary

- Verdicts: 4 Supported, 7 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-08
- Registry changes made in this phase: none
