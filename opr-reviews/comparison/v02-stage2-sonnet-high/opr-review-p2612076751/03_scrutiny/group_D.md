# Group D: Optical response

Source readings from Fig. 5 are at +-0.003 x 10^3 Ohm^-1 cm^-1 for sigma_dc and +-1 meV for plasma frequencies. Citation ids refer to the files in `04_references/`: C-001 (Hutt et al., ref. [46]), C-002 (Xu et al., [52]), C-003 (Chorsi et al., [51]), C-004 (Liu et al., [56]).

### D-01: plasma edge from 80% to 40%

**Check.** Fig. 4(a): the reflectivity falls from about 0.8 at 130-150 cm^-1 (where two phonon features sit) to 0.38-0.40 near 400 cm^-1 and then stays near 0.4; the edge shifts to higher energy on cooling, and the loss-function peak moves from about 230 to 278 cm^-1 (Fig. 4(a) inset, Fig. 5(b): 28.8 and 34.4 meV, 232 and 277 cm^-1). The statements match the figure. The legend lists "200K" twice (one is presumably 250 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reflectivity edge and loss-function shift match Figs. 4(a) and 5(b).

### D-02: optics shows a Drude response consistent with transport

**Claim (verbatim).** "The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data." (Abstract; Sec. III D)

**Internal evidence.** A plasma edge with temperature-dependent position (D-01) and a Drude term in the Drude-Lorentz fit (inset of Fig. 4(b)) are shown. The consistency with transport is shown in Fig. 5(a): sigma_dc from optics (Eq. 3) is 0.133, 0.129 (minimum near 35-50 K) and 0.162 x 10^3 Ohm^-1 cm^-1 at 5, 35 and 295 K; from transport it is 0.149, 0.119 (minimum at 35 K) and 0.220 at the same temperatures. The shared minimum near 35 K is real; at 295 K the two differ by 26%, and the transport conductivity varies by a factor 1.85 between 35 K and 300 K while the optical one varies by a factor 1.26. The paper states this difference itself (p. 7: the temperature dependence and the minimum "are more pronounced in the transport data, but the overall trend is reproduced by the Drude parameters"), so the numbers here quantify a limitation that is disclosed. As a check, Eq. 3 in cm^-1 units, sigma = omega_p^2/(60 gamma) with omega_p = 1452 cm^-1 (180 meV) and gamma = 260 cm^-1, gives 135 S/cm, matching the plotted 133. The paper also says "The Hall data provide a consistent picture of the dc transport properties" (p. 8), in a sentence that goes on to quote only orders of magnitude (densities of order 10^18 cm^-3, mobilities of order 10^3 cm^2 V^-1 s^-1); Fig. S3(f) shows n_h rising from 1.2 x 10^18 cm^-3 (4 K) to 8 x 10^18 (30 K) and mu_h falling from about 1200 to 150 cm^2 V^-1 s^-1, while omega_p^2 varies by about 4% over 5-35 K (180 to 176.5 meV) and gamma is constant at about 260 cm^-1 (inset of Fig. 5(b)). So the optical Drude parameters and the Hall parameters do not follow each other with temperature. A temperature-dependent optical mass could in principle reconcile them (the paper names it as a possibility on p. 8), but the sevenfold, non-monotonic change of n_h comes from fits that do not reproduce the conductivity (B-09), so the mismatch counts against those fits more than against the optics. Further limits: the spectra begin at 130 cm^-1, close to the screened plasma frequency (about 230-280 cm^-1) and to gamma (260 cm^-1), and overlap two phonons, so the Drude width and weight are constrained from the edge and a tail; the Kramers-Kronig extrapolations are not stated; a single Drude term describes carriers that the Hall fits split into two or three groups with mobilities from 150 to 5500 cm^2 V^-1 s^-1; epsilon_inf is not independent of the broad oscillator L1.

**Literature.** none needed for the comparison; C-001 gives GdPtBi values for the same analysis (D-03).

**Alternatives.** A single-band optical description cannot reproduce a multiband dc response; Fig. 5(a) is then a loose agreement by construction. The defence pass in Phase 7 weighed the authors' reply that agreement within about 10-30% between a Drude extrapolation and a four-probe dc measurement, with the differences stated in the text, is what "consistent" means here; the review has no evidence against that reading.

**Standard practice.** Optical-Drude and dc quantities are compared with the uncertainty of the fit and extrapolation (P-4, P-25, P-26).

**Strongest reading.** A plasma edge and a Drude term are observed; the optical and dc conductivities are of the same order, share a minimum near 35 K and track each other in trend, with differences of up to 26% in magnitude and a factor of about three in temperature dependence that the paper itself states. The agreement is semi-quantitative, which is what "consistent with" can bear; the Hall parameters do not track the Drude weight (B-09 covers the cause).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), 5(b); p. 7
- **Summary:** Edge and Drude term are shown and share a minimum near 35 K with transport; the stated differences in magnitude and temperature dependence leave the agreement semi-quantitative.

### D-03: plasma frequencies compared with GdPtBi

**Claim (verbatim).** "Their absolute values are slightly larger, but of the same order as those reported for GdPtBi [46], although the temperature evolution diﬀers." (p. 7)

**Internal evidence.** For DyPtSb, omega_p = 180 meV = 1452 cm^-1 (5 K) and omega_p^scr = 278 cm^-1 (Fig. 5(b)). In ref. [46] (C-001, full text, p. 2), epsilon_inf is "around 70-100" and the unscreened plasma frequency is about 300 cm^-1 at 10 K, so its screened value is 300/sqrt(70 to 100) = 30-36 cm^-1. At the lowest temperatures the DyPtSb values (5 K) are therefore 4.8 times (unscreened) and 8-9 times (screened) those of GdPtBi (10 K), and the spectral weights (proportional to omega_p^2) differ by a factor 23. The comparison depends on temperature, because in GdPtBi the plasma edge moves strongly with temperature as the carriers are thermally excited (the Hall density in [46] rises from about 6 x 10^17 cm^-3 at low T to above 10^19 cm^-3 at 300 K, and the epsilon_1 zero crossing in its Fig. 2(b) moves up to roughly 250 cm^-1 at 300 K, a rough reading); near room temperature its screened value is then similar to DyPtSb's 230 cm^-1. So "slightly larger, same order" fits neither end well: it understates the low-temperature ratio and is not right at 300 K. The temperature-evolution statement is right: in GdPtBi the mode "narrows and loses its spectral weight" as T goes to 0, the reverse of DyPtSb.

**Literature.** C-001.

**Alternatives.** none (a numerical comparison).

**Standard practice.** Quote the ratio.

**Strongest reading.** At 5-10 K DyPtSb has a plasma frequency several times larger than GdPtBi's (spectral weight about 20 times larger); the two are of similar size near room temperature; the temperature trends are opposite.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 5(b)
- **Would settle it:** a side-by-side table of omega_p, gamma, epsilon_inf for the two compounds.
- **Summary:** Same order of magnitude loosely, but 5-9 times larger at low temperature rather than "slightly", and similar near room temperature; the opposite trend is right.

### D-04: no linear-in-frequency sigma_1

**Claim (verbatim).** "the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy" (Abstract; p. 6)

**Internal evidence.** In the inset of Fig. 4(b) (5 K), sigma_1 falls from about 0.12-0.13 x 10^3 Ohm^-1 cm^-1 at 130 cm^-1 to a flat trough of about 0.045 x 10^3 (+-0.005) near 600-1000 cm^-1 and rises above about 1500 cm^-1 into interband absorption; there is no stretch where it grows linearly with frequency. In GdPtBi, ref. [46] reports an almost perfectly linear rise "from 50 to 800 cm^-1" (about 100 to 650 Ohm^-1 cm^-1 at 10 K), so a linear regime of that size in 130-800 cm^-1 would be visible. Limits: below about 300 cm^-1 the Drude tail and two phonons dominate sigma_1, and the paper does not subtract the Drude term to look at the remaining interband part; "clear" in the abstract carries this caveat.

**Literature.** C-001.

**Alternatives.** The Drude term hides a weak linear interband part (the paper concedes that a Dirac contribution "cannot be excluded").

**Standard practice.** Show sigma_1 minus the Drude part on a log-log axis against the expected power law (P-25).

**Strongest reading.** In 130-800 cm^-1 the 5 K optical conductivity decreases (Drude tail) and then is flat, with no linear regime comparable to GdPtBi's.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-001
- **Summary:** sigma_1 in the 130-1500 cm^-1 window decreases or is flat, so there is no clear linear regime.

### D-05: the absence suggests no three-fold crossings

**Claim (verbatim).** "The absence of such power-law behavior suggests that DyPtSb lacks the three-fold band crossings present in GdPtBi." (p. 6)

**Internal evidence.** The inference runs from the absence in D-04 to the absence of triple points. C-001, the source of the comparison, states the condition under which the linearity appears: "linear-in-frequency σ1 is expected for tilted cones ... if the chemical potential µ is situated at the node. In practice, 2µ ... should be below the measurement frequency window." In GdPtBi the free-carrier contribution is "very small", with unscreened plasma frequency about 300 cm^-1 at 10 K. In DyPtSb the plasma frequency is 1452 cm^-1 at 5 K and the Drude weight about 23 times larger, while the Hall densities are similar in order (about 10^18 cm^-3 here, about 6 x 10^17 in [46]); a much larger Drude weight at a similar density means lighter, faster carriers, which for a linear band means a larger chemical potential. That suggests the Fermi level lies further from any node in DyPtSb than in GdPtBi, but it is an inference, not a measurement: the paper gives no estimate of mu, and with a linear band of velocity near 10^5 m/s a density of 10^18 cm^-3 gives 2 mu of a few hundred cm^-1, inside the measured window. Pauli blocking removes the linear interband part below 2 mu irrespective of whether crossings exist, so where 2 mu falls decides what the absence of linearity can mean. The paper shows neither a calculated sigma_1 for DyPtSb nor an estimate of mu. The paper's own GGA and FM calculations show inverted band order with a Dirac point at E_F (Sec. IV, Fig. S7), so the claim rests on the one MBJGGA nonmagnetic result that gives a trivial order; the same Sec. III D says the comparison "should not be overinterpreted". The conclusion (Sec. V) nevertheless reads the data as showing that DyPtSb "appears to lie in a somewhat different regime".

**Literature.** C-001 (full text): linear sigma_1 is expected if the chemical potential sits at the node, and in practice 2 mu must lie below the measurement window; its GdPtBi sample also shows a very small Drude weight.

**Alternatives.** Doped Fermi level (Pauli blocking), band structure with no triple points, masking by the Drude tail.

**Standard practice.** Calculate sigma_1 from the band structure with a stated chemical potential and compare, as C-001 itself does (P-29).

**Strongest reading.** The absence of linear sigma_1 shows that no Dirac-like interband conductivity is visible at 130 cm^-1 and above in this doped sample; without an estimate of mu it does not show that crossings are absent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 4(b), Fig. 5(b); Sec. IV, Fig. S7
- **Would settle it:** a calculated sigma_1 for DyPtSb at the experimental carrier density, with and without triple points, compared with the Drude-subtracted spectrum.
- **Summary:** The source ties linear sigma_1 to a chemical potential at the node with 2 mu below the window; DyPtSb's mu is not estimated and its Drude weight is far larger, so the absence says little about crossings.

### D-06: Drude weight proportional to T^2 in Dirac and Weyl semimetals

**Claim (verbatim).** "The resulting Drude spectral weight is therefore expected to follow WD ∝ ωp2 ∝ T 2 [57–59], as experimentally observed for the well known Dirac semimetal Cd3 As2 [51] and the Weyl semimetal TaAs [52]." (p. 8)

**Internal evidence.** References only. The preceding sentence takes n(T) proportional to T^3 for a 3D Dirac semimetal near neutrality from [56].

**Literature.** C-004 (Liu et al., full text of the preprint): "the total carrier density goes as n(T) + p(T) ~ T^3" for a 3D Dirac semimetal above T_F: supports. C-003 (Chorsi et al., full text of the preprint): "The Drude weight exhibits a quadratic temperature dependence": supports for Cd3As2. C-002 (Xu et al., full text of the arXiv v1 preprint "Optical Signatures of Weyl Points in TaAs"): the T^2 law is for the Drude width, 1/tau ("The width of the Drude peak decreases upon cooling, following a T^2 temperature dependence"); the plasma frequency "decreases slowly as the temperature is lowered", about 5.0 x 10^3 cm^-1 at 5 K to 6.3 x 10^3 cm^-1 at 300 K (Fig. 3(a), +-0.2 x 10^3), so omega_p^2 changes by a factor of 1.6, not as T^2. The sign of the trend (omega_p increases with temperature) agrees with what the paper uses, but TaAs does not show omega_p^2 proportional to T^2. Refs. [57]-[59] (Weyl theory) were not opened.

**Alternatives.** none (a literature statement).

**Standard practice.** Cite the observable that the source reports.

**Strongest reading.** A T^2 Drude weight is shown for Cd3As2; TaAs shows a weaker increase of omega_p with T and a T^2 scattering rate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-004
- **Would settle it:** the published version of ref. [52] (the preprint's title differs from the one cited).
- **Summary:** Cd3As2 and the T^3 density are supported; for TaAs the T^2 law is for the scattering rate, not the Drude weight.

### D-07: omega_p decreases on warming

**Check.** Fig. 5(b): omega_p falls from 180 meV (5 K) to 150.5 meV (295 K), omega_p^2 by a factor 0.70, with error bars of order 1 meV on omega_p^scr; the screened and unscreened values move together because epsilon_inf stays at 27 +-2. The trend is the opposite of the T^2 increase of the Dirac/Weyl expectation in D-06. The values depend on the single Drude term and on how the broad oscillator L1 shares weight with it, which is not explored.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** omega_p decreases monotonically on warming, as stated; the exact slope depends on the fit decomposition.

### D-08: argues against a massless-Dirac contribution; a low-carrier narrow-gap semimetal description

**Claim (verbatim).** "the absence of a Dirac-like optical power law, the opposite trend of ωp , and the multiband Hall response argue against a dominant massless-Dirac contribution. Therefore, DyPtSb is better described in terms of a low-carrier, narrow-gap semimetal or semiconductor-like state" (p. 8)

**Internal evidence.** The three arguments are D-04, D-07 and B-08, each judged Supported or limited as above; together they weigh against a dominant thermally excited Dirac contribution, and the paper hedges that "Dirac-like contributions cannot be excluded". "Low-carrier" is supported by Hall densities of order 10^18 cm^-3 (B-10). "Narrow-gap" is not measured: no activation gap, no optical gap below 2 eV (D-09), and the calculated gap depends on functional and lattice parameter (E-01). The statement "semimetal or semiconductor-like" is then a restatement of the options.

**Literature.** C-001 supports the contrast with GdPtBi (D-03, D-05).

**Alternatives.** A doped trivial or inverted semimetal.

**Standard practice.** An experimental gap or an activation analysis for a "narrow-gap" label (P-14).

**Strongest reading.** The optical and Hall data do not point to a dominant massless-Dirac contribution; a low-carrier description holds, while "narrow-gap" rests on calculations only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. 5(b), Fig. S3(f); Sec. IV
- **Would settle it:** a measured gap (activation analysis, or optical absorption onset in a lightly doped crystal).
- **Summary:** The case against a dominant Dirac term is reasonable; "narrow-gap" is not measured.

### D-09: absorption band at 2.4 eV as the energy gap

**Claim (verbatim).** "a broad absorption band centered at around 2.4 eV, which serves as an estimate for the energy gap Egap" (Fig. S6 caption, p. 16)

**Internal evidence.** Fig. S6 shows sigma_1(5 K) with a broad maximum of about 6.7 x 10^3 Ohm^-1 cm^-1 near 19500 cm^-1 (2.4 eV, +-0.05 eV), and a density-of-states inset with an arrow labelled "~2.5 eV" drawn from about -1.3 eV to +1.2 eV, which is a peak-to-peak transition and not a gap in that DOS. Three points in the paper contradict reading it as a gap: (i) Fig. 4(b) and its inset show sigma_1 already rising from about 2000 cm^-1 (0.25 eV), so absorption begins far below 2.4 eV; (ii) Sec. IV and the abstract give a calculated gap of 27 meV and call the compound a "narrow-gap semiconductor"; (iii) the reflectivity was measured only to 18000 cm^-1 (2.23 eV, Sec. II A), so the maximum at 19500 cm^-1 lies beyond the measured range, and the spectrum shown to 25000 cm^-1 is not described as extrapolated or from another measurement. A broad interband maximum is a transition energy between bands, not the fundamental gap.

**Literature.** none needed.

**Alternatives.** The label is a loose use of "gap" for the main interband transition energy.

**Standard practice.** State the origin of the data beyond the measured range, and distinguish optical gap from the interband peak (P-25).

**Strongest reading.** The conductivity has a broad maximum near 2.4 eV, probably above the measured range, that marks a main interband transition and not the gap.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6; Fig. 4(b); Sec. IV; Sec. II A
- **Would settle it:** a statement of what sigma_1 above 18000 cm^-1 is, and the absorption onset energy.
- **Summary:** The paper's own spectra and calculations place the absorption onset near 0.25 eV and the gap at 27 meV, not 2.4 eV.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (D-05, D-08, E-08), D-07 (D-08)
- Registry changes made in this phase: none
