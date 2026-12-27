# Phase 3: Scrutiny, Group D: Optical response and carrier dynamics

### D-01: Screened plasma frequency 230 to 278 cm^-1

**Claim (verbatim).** "The value of ωpscr changes from approximately 230 cm−1 at 295 K to around 278 cm−1 at 5 K." (Sec. III.D, p. 6; Fig. 4(a) inset, Fig. 5(b))

**Internal evidence.** Fig. 5(b) gives omega_p^scr of 28.9 meV at 295 K and 34.5 meV at 5 K, which are 233 and 278 cm^-1; the text agrees. These come from the loss-function peak (inset of Fig. 4(a)) in data whose lowest frequency is 130 cm^-1, so the edge sits at about twice the low-frequency limit. No uncertainty is given and the Kramers-Kronig extrapolations are not stated (P-31). The ratio omega_p/omega_p^scr is about 5.2 at both 5 K and 295 K, i.e. an implied epsilon_infinity of about 27.

**Literature.** The Kramers-Kronig routine [C-020] and fitting package [C-021] are standard; neither is a check of this value.

**Alternatives.** Phonon and Drude overlap near 130-150 cm^-1 can shift the loss peak; the Drude-Lorentz fit and the loss-function peak are two routes to the same number, and only the peak is reported.

**Standard practice.** A fit table with epsilon_infinity, uncertainties and the extrapolations used.

**Strongest reading.** The quoted edge positions are internally consistent and measured within the stated range; the precision is unstated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); paper: Fig. 4(a) inset

### D-02: Opposite trend to GdPtBi

**Check.** In the cited GdPtBi paper the plasma edge narrows and the free-carrier mode "loses its spectral weight in accordance with decreasing" screened plasma frequency toward low temperature [C-001]; DyPtSb's edge moves up on cooling. The comparison of trends is correct.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: Two phonons near 130-150 cm^-1

**Check.** Fig. 4(b) shows two weak modes. The GdPtBi paper reports two infrared-active modes at about 140 and 115 cm^-1, in agreement with group analysis [C-001]; the NiTiSn calculation gives two infrared modes at 181 and 237 cm^-1 [C-012], so the number of modes is general and the frequencies scale with mass. Ref. [45] was not opened (metadata only). "In agreement" holds for the number and rough range.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Optics "consistent with" transport

**Claim (verbatim).** "The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data." (Abstract; Sec. III.D, p. 7; Figs. 4, 5(a))

**Internal evidence.** Fig. 5(a) shows optical sigma_dc from Eq. (3) nearly flat at about 0.13 to 0.16e3 S/cm, against the transport value of about 0.12 to 0.22e3 S/cm with a minimum at 35 K that the optical value reproduces only weakly; the paper itself says the variation "is more pronounced in the transport data". Differences run from about 8% (35 K) to 28% (200-250 K), and the transport value rises by a factor of 1.85 from 35 K to 295 K against 1.27 for the optical value. Eq. (3) does reproduce the plotted optical points from the Fig. 5(b) values (135 against 133 S/cm at 5 K, 159 against 162 S/cm at 295 K; 07_verification, calculation 5). Optical n/m* corresponds to n of about 2.3e19 cm^-3 times m*/m_e: m* is about 0.1 m_e for the Hall density of 2.5e18; optical mobility is about 340 against about 590 cm^2/Vs from the measured conductivity and the Hall density. One Drude term is used at all temperatures although the Hall analysis needs three bands at 2 K; there is no fit table and the Drude-phonon region lies at the low-frequency limit.

**Literature.** The Drude-Lorentz relation and its dc limit are textbook [C-021]; the comparison itself is internal.

**Alternatives.** Same order and similar trend is reproduced by many scaling choices; agreement within tens of per cent is easy to reach with a single Drude term on a spectrum with a Lorentz term (L1) that absorbs part of the weight.

**Standard practice.** Standard practice tabulates fit parameters with epsilon_infinity and uncertainties, and compares optical and dc conductivity with error bars (P-3, P-32).

**Strongest reading.** Optical and dc conductivity are of the same order and share an overall decrease below 100 K; they do not agree quantitatively, and the temperature dependence of the optical value is much weaker (factor 1.27 against 1.85).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a); paper: Sec. III.D, p. 7
- **Would settle it:** Drude-Lorentz parameter table with uncertainties and a two-Drude-term fit compared with sigma_dc(T).

### D-05: Eq. (3) and HoPdBi [6]

**Check.** Eq. (3), sigma_dc = omega_p^2 epsilon_0/gamma, is the dc limit of the fitted Drude term, so it follows from the fit and cannot test it independently. Ref. [6] reports a resistivity maximum near 40 K and metallic-like behaviour below, from transport; it contains no optical plasma frequency or scattering rate, so "similar behavior ... for HoPdBi" holds for rho(T) only [C-011].

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High

### D-06: Plasma frequencies "slightly larger, but of the same order" as GdPtBi

**Claim (verbatim).** "Their absolute values are slightly larger, but of the same order as those reported for GdPtBi [46], although the temperature evolution differs." (Sec. III.D, p. 7)

**Internal evidence.** Fig. 5(b) gives unscreened omega_p of about 150 to 180 meV (1210 to 1450 cm^-1) and screened 29 to 35 meV (233 to 278 cm^-1). The GdPtBi paper gives an unscreened plasma frequency of about 300 cm^-1 at 10 K and a background dielectric constant of 70-100, so the screened value is about 30 cm^-1 [C-001]. DyPtSb's unscreened value is therefore about 4 to 5 times, and its screened value about 6.5 to 9 times (233 to 278 cm^-1 against about 30 to 36 cm^-1), that of GdPtBi; the implied epsilon_infinity is about 27 against 70-100.

**Literature.** [C-001] (full text read) reports the numbers above for a Bi-flux-grown GdPtBi crystal in the paramagnetic state.

**Alternatives.** None needed; the comparison is arithmetic.

**Standard practice.** Comparison of plasma frequencies needs both values, the common definition (angular frequency, cm^-1 or meV) and the temperature (P-16).

**Strongest reading.** DyPtSb's plasma frequencies are several times larger than GdPtBi's; they are of the same order of magnitude only in a loose sense, and "slightly" is not accurate.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 5(b)
- **Would settle it:** State the GdPtBi values used and the unit conversions in the paper.

### D-07: No clear linear-in-frequency sigma_1 at low energy

**Claim (verbatim).** "the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy." (Abstract; Sec. III.D, p. 6-7; Fig. 4(b))

**Internal evidence.** Fig. 4(b) shows sigma_1 low and nearly flat from the lowest measured 130 cm^-1 to about 2000 cm^-1, with two weak phonons, then a sharp rise. As an observation this is shown. The measured window starts at 130 cm^-1 (16 meV) and the Drude tail plus two phonons overlap its first 30 cm^-1; the comparison GdPtBi data span 50 to 800 cm^-1 [C-001].

**Literature.** [C-001]: linear sigma_1 between 50 and 800 cm^-1 for T up to 50 K in GdPtBi, whose carrier density is very low. [C-024]: in n-doped Cd3As2 (about 6e17 cm^-3) the interband power law begins only above about 2000 cm^-1 because of Pauli blocking.

**Alternatives.** Pauli blocking in a doped sample (see D-08) and a Drude-phonon overlap would both hide a linear term.

**Standard practice.** A careful statement fits or subtracts the Drude and phonon terms and states the Pauli-blocking threshold (P-33).

**Strongest reading.** Within 130-2000 cm^-1 no linear-in-frequency sigma_1 is visible.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-001; C-024

### D-08: No power law implies no three-fold crossings

**Claim (verbatim).** "The absence of such power-law behavior suggests that DyPtSb lacks the three-fold band crossings present in GdPtBi." (Sec. III.D, p. 6)

**Internal evidence.** The inference passes from an absent optical feature to a statement about the band structure. For degenerate carriers the interband linear conductivity starts at 2E_F: for the Hall density of 1.2e18 cm^-3 and a Fermi velocity of 1e5 m/s (the GdPtBi value [C-001]) 2E_F is about 350 cm^-1, and for 1e6 m/s about 3500 cm^-1 (07_verification, calculation 7); with the GdPtBi velocity the onset would lie inside the window where the paper sees a flat sigma_1 and the null would be informative, but with a larger velocity it lies above the window. The DyPtSb velocity is not given and the paper does not use its own calculations to estimate it. The paper does not discuss Pauli blocking, and its own T-dependent plasma-frequency test assumes near charge neutrality while the Hall density is degenerate.

**Literature.** [C-024] reports that in n-doped Cd3As2 the power-law conductivity starts at about 2000 cm^-1 (about 2E_F), well above the low-energy window; [C-001] finds the linear regime in a GdPtBi crystal with very low carrier density.

**Alternatives.** Pauli blocking by degenerate doping, interband weight in the L1 oscillator, and Drude tail subtraction.

**Standard practice.** See P-33: quantitative test with Pauli-blocking threshold and Drude subtraction.

**Strongest reading.** No linear sigma_1 was seen from 130 to 2000 cm^-1; that is evidence against linear bands only if E_F is small, which the Hall density does not show.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-024; C-001; paper: Fig. 4(b); paper: Sec. III.D, p. 6
- **Would settle it:** Estimate E_F from Hall densities and DFT velocities, and test sigma_1 above 2E_F after subtracting Drude and phonon terms.

### D-09: T^2 Drude weight in Dirac/Weyl semimetals, cited to [51], [52], [56]-[59]

**Claim (verbatim).** "thermal excitation of electron-hole pairs yields n(T ) ∝ T 3 [56]. The resulting Drude spectral weight is therefore expected to follow WD ∝ ωp2 ∝ T 2 [57–59], as experimentally observed for the well known Dirac semimetal Cd3 As2 [51] and the Weyl semimetal TaAs [52]." (Sec. III.D, p. 8)

**Internal evidence.** The argument has three links: n proportional to T^3 [56]; Drude weight proportional to n/m*, so T^2 [57-59]; observed in Cd3As2 [51] and TaAs [52]. Arithmetic: n/m* proportional to T^3/T = T^2, correct.

**Literature.** [C-004] (Na3Bi thin film) states the total carrier density goes as T^3 for T above the Fermi temperature. [C-005], [C-007]: Drude spectral weight rises as mu^2 plus a T^2 term and increases as T^2 at large T. [C-006]: Drude weight goes as T^3/2 at charge neutrality in a special case. [C-003]: Cd3As2 films show a quadratic temperature dependence of the Drude weight (80-400 K). [C-002] (TaAs): the Drude width, not the plasma frequency, follows T^2; the plasma frequency "decreases slowly" on cooling.

**Alternatives.** A temperature-dependent chemical potential in a doped material gives a different law; the paper acknowledges this.

**Standard practice.** Citing a scaling law needs the regime of the sources (charge neutrality or T above the Fermi temperature).

**Strongest reading.** The T^2 Drude-weight law is supported by [C-003] and the theory sources in the large-T regime; [C-002] reports T^2 for the scattering rate and not for the Drude weight.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003; C-004; C-005; C-006; C-007
- **Would settle it:** Replace the TaAs citation with a source reporting plasma-frequency scaling, or state the scattering-rate result.

### D-10: DyPtSb does not follow T^2 scaling

**Check.** Fig. 5(b) shows omega_p rising on cooling from about 150 meV (295 K) to 180 meV (5 K), the opposite of omega_p^2 rising as T^2. No power-law fit is shown. The test is for carriers near charge neutrality; with Hall densities near 1e18 cm^-3 the carriers are degenerate (D-08), so the missing scaling does not discriminate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-11: DyPtSb is a low-carrier narrow-gap semimetal or semiconductor-like state

**Claim (verbatim).** "DyPtSb is better described in terms of a low-carrier, narrow-gap semimetal or semiconductor-like state, consistent with theoretical optical results for Li- and Sb-based half-Heusler compounds [53, 54] and with the electronic structure calculations in Sec. IV." (Sec. III.D, p. 8)

**Internal evidence.** The three stated reasons are the missing optical power law (D-08), the opposite omega_p trend (D-10) and the multiband Hall response (B-09); none discriminates against doped Dirac-like carriers, and the paper adds that Dirac-like contributions "cannot be excluded". The positive part (low carrier density, metallic-like Drude response) is supported by Hall n of order 1e18 cm^-3 and Fig. 4. The narrow-gap part is a calculation result that depends on the functional (E-01). [53] and [54] are abstract-level only (D-12).

**Literature.** [C-016], [C-017]: abstracts of the cited calculations describe intrinsic semiconductors; neither describes a doped Drude metal.

**Alternatives.** A doped Dirac-like or Weyl-like system with E_F well above the nodes, or a narrow-gap semimetal with the same Drude response.

**Standard practice.** A classification needs a measured gap or optical onset and carrier-dependent behaviour.

**Strongest reading.** Low carrier density and a Drude response are shown; "narrow-gap semiconductor-like" is not established by the experiments.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D, p. 8; C-016; C-017; paper: Fig. S3(f)
- **Would settle it:** Activation gap from rho(T) or optical onset, and an E_F estimate from optics.

### D-12: Optical responses predicted for [53] and [54]

**Check.** Only abstracts were read. [53] (MCoSb, FP-LAPW) reports optically non-metallic compounds with an optical gap near 1 eV [C-016]; [54] (LiSnAl, LiSiIn) reports intrinsic semiconductors with narrow indirect gaps of 0.1-0.6 eV [C-017]. Neither abstract mentions a Drude term or plasma edge, which are the main features of the DyPtSb spectra, so "comparable ... resembling the measured spectra" is doubtful; the abstracts do not settle whether the full papers show a resemblance.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** Open the full text of [53] and [54] and compare their calculated sigma_1 with Fig. 4(b).

## Group D summary

- Verdicts: 5 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-08
- Registry changes made in this phase: none
