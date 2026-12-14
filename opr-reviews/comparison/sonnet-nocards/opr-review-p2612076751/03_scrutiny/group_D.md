# Group D: Optical response

### D-01: Kramers-Kronig analysis

**Claim (verbatim).** "The optical conductivity and loss function were obtained from the reflectivity spectra by Kramers-Kronig analysis using the routines developed by Tanner [36]." (Sec. II.A, p. 2)

**Internal evidence.** The measured range is 130-18000 cm^-1. Tanner's paper [36] addresses the high-frequency extrapolation; the low-frequency extrapolation below 130 cm^-1, which matters for the Drude edge (about 230-280 cm^-1) and for sigma_1 below about 400 cm^-1, is not stated. The raw reflectivity is shown in Fig. 4(a). No uncertainties are given for sigma_1 or for the Drude-Lorentz parameters (omega_p, gamma) derived from it; Fig. 5(b) shows error bars for omega_p^scr only. The 130 cm^-1 lower limit also overlaps the two phonon lines at 130-150 cm^-1.

**Literature.** [36] D. B. Tanner, PRB 91, 035123 was opened (arXiv:1411.2061): 'uses extrapolations outside the measured range'; it gives an x-ray-scattering-function method for the high-frequency side [C-007].

**Alternatives.** Low-frequency extrapolation choice changes the Drude weight and scattering rate when the edge is near the lowest measured frequency.

**Standard practice.** State both extrapolations and show the sensitivity of the Drude parameters to them (P-8, P-10).

**Strongest reading.** The conductivity was obtained by standard KK analysis; the low-frequency extrapolation and the uncertainty of the derived Drude parameters are unreported.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A; C-007
- **Would settle it:** The low-frequency extrapolation used and Drude parameters with uncertainties under alternative extrapolations.

### D-02: Screened plasma frequency 230 to 278 cm^-1

**Check.** Fig. 5(b) gives omega_p^scr of about 29 meV at 295 K and 34.5 meV at 5 K; times 8.0655 cm^-1/meV this is 234 and 278 cm^-1, in agreement with the text. The loss-function peaks in the inset of Fig. 4(a) sit at about 230 and 270 cm^-1. Error bars shown in Fig. 5(b) are small compared with the change.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b), Fig. 4(a) inset

### D-03: Plasma-frequency trend differs from GdPtBi

**Check.** Hutt et al. [46] (full text read, C-001) state that the GdPtBi free-carrier mode 'narrows and loses its spectral weight in accordance with decreasing' screened plasma frequency as T goes to 0, i.e. the opposite trend to DyPtSb. Supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 5(b)

### D-04: Single Drude term consistent with hole-dominated Hall

**Check.** Fig. S3(f) shows holes dominating the density at 30-50 K (n_h of 4-8e18, n_e about 1e17), which supports the single-band choice at those temperatures; the 5 K spectrum shown in the inset is fitted with the same single Drude term although the authors report two hole and one electron band there. A second Drude term would be hard to constrain with the data starting at 130 cm^-1; the authors say so. Parameters are not tabulated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(f), Fig. 4(b) inset

### D-05: No clear linear-in-frequency conductivity

**Claim (verbatim).** "the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy." (Abstract; Sec. III.D, p. 6; Fig. 4(b))

**Internal evidence.** The 5 K inset of Fig. 4(b) shows sigma_1 of about 0.12-0.14 x 10^3 S/cm at 130-300 cm^-1 falling to about 0.1 at 1000 cm^-1 and rising steeply above about 2000 cm^-1; the Drude term and a broad Lorentzian (L1) fill the region where GdPtBi shows its linear conductivity (50-800 cm^-1, [46]). The claim is worded as 'no clear' linear behaviour, which is what the plot shows. The measurement window starts at 130 cm^-1, so the region 50-130 cm^-1 where GdPtBi's linearity extends is not covered.

**Literature.** [46] (read, C-001): linear sigma_1 between 50 and 800 cm^-1 at T up to 50 K, with a very small Drude contribution.

**Alternatives.** A linear interband contribution can be hidden by a large Drude term (see D-06).

**Standard practice.** A test for linear sigma_1 should subtract the Drude and phonon terms and examine the residual over the window, and state the lowest frequency reached (P-9, P-10).

**Strongest reading.** The measured sigma_1 does not show a clear linear dependence in 130-2000 cm^-1; the Drude term dominates the low-energy range.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-001

### D-06: Absence of linear sigma_1 implies no three-fold band crossings

**Claim (verbatim).** "The absence of such power-law behavior suggests that DyPtSb lacks the three-fold band crossings present in GdPtBi." (Sec. III.D, p. 6; Sec. V, p. 10)

**Internal evidence.** The paper's own Fig. 5(b) gives a Drude plasma frequency of 150-180 meV (about 1200-1450 cm^-1), about five times the unscreened plasma frequency of GdPtBi (about 300 cm^-1 at 10 K, [46]). Using the Hall net hole density of about 1.5e18 cm^-3 and the Drude weight (my estimate: m* about 0.066 m_e, assuming a parabolic band and the net hole density) puts E_F about 74 meV from the band edge, so 2 E_F is about 1200 cm^-1; for any linear band crossing, Pauli blocking removes interband transitions below 2 E_F, exactly the 50-800 cm^-1 window where [46] saw linearity. The authors' source [46] says explicitly that linear sigma_1 requires '2 mu' to be 'below the measurement frequency window'. The Drude term at 5 K (gamma about 260 cm^-1, edge about 250 cm^-1) also overlies the window. The estimate depends on assumptions, but the order of magnitude shows the optical data cannot exclude crossings once the chemical potential is tens of meV from the node. The paper itself concedes elsewhere that 'Dirac-like contributions cannot be excluded' (D-11) and that GGA places DyPtSb close to band inversion (E-03).

**Literature.** [46] (C-001) finds linearity only because the chemical potential lies within a few tens of meV of the triple points and the Drude weight is very small; the same article shows that the linear conductivity disappears if 2 mu moves into the window.

**Alternatives.** (1) Heavier doping puts E_F deeper in the band and blocks the low-energy transitions; (2) DyPtSb really has no crossing; (3) a trivial narrow-gap band structure. The data do not distinguish (1) from (2) and (3). The authors add the DFT result (E-01), but their own GGA calculation (E-03) finds the opposite band order.

**Standard practice.** Absence of a feature that depends on chemical-potential position is evidence only after the Fermi level is placed relative to the nodes (P-7, P-24).

**Strongest reading.** The data show no linear regime in the accessible window; with a Drude plasma frequency about five times that of GdPtBi, the experiment could not detect triple-point transitions even if present, so it does not show that they are absent.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b), Sec. III.D; C-001
- **Would settle it:** Estimate E_F from Hall density and the Drude weight, subtract the Drude and phonon terms, and calculate sigma_1 from the band structure with Pauli blocking at the estimated E_F.

### D-07: Drude dc conductivity reproduces the transport trend

**Check.** Eq. (3) applied to the plotted values (omega_p = 180 meV, gamma = 260 cm^-1 at 5 K) gives sigma_dc = 6.6e17/4.9e13 = 1.35e4 S/m = 135 S/cm, matching Fig. 5(a) (133 S/cm), so the optical curve is computed correctly. Against transport, Fig. 5(a) shows the optical sigma_dc varying by a factor 1.27 over 5-300 K and the transport sigma_dc by 1.85 (0.119 to 0.22 x 10^3 S/cm), differing by about 26 % at 300 K, and a shallow minimum rather than a clear one at about 35 K in the optical data. Agreement is semi-quantitative only.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(a); own calculation from Eq. (3)

### D-08: Increasing scattering rate on cooling explains sigma_dc(T)

**Claim (verbatim).** "the scattering rate γ ... also increases upon cooling and stabilizes below 35 K. According to Eq. 3, the combined evolution of ωp and γ accounts for the characteristic temperature dependence of σdc and, correspondingly, ρ" (Sec. III.D, p. 7; Fig. 5(b) inset)

**Internal evidence.** Fig. 5(b) inset shows gamma rising from about 150 cm^-1 at 295 K to about 260 cm^-1 below 35 K, a 70 % increase on cooling; omega_p^2 rises by 44 % over the same range (150 to 180 meV). Since sigma_dc(optical) = omega_p^2 eps0/gamma is computed from these two fits, its 'accounting' for the optical conductivity is an identity; the test is the comparison with transport (D-07). A scattering rate that grows on cooling in a degenerate carrier system is the opposite of what the cited Weyl and Dirac comparisons show (TaAs 1/tau falls on cooling, [52]; Cd3As2 gamma 'increase with temperature', [51]). It may signal a fit artefact (a Drude edge close to the lowest measured frequency and the phonon lines) or thermally activated carriers, but the paper gives no explanation.

**Literature.** C-002 (TaAs): scattering rate decreases with decreasing temperature. C-003 (Cd3As2): 'A small increase in scattering rate with temperature'.

**Alternatives.** Fit degeneracy between omega_p and gamma when the Drude edge is near the lowest measured frequency; temperature-dependent mass.

**Standard practice.** Drude parameters should come with uncertainties and a check that the fit does not move when the low-frequency extrapolation is changed (P-3, P-4).

**Strongest reading.** The Drude fits reproduce sigma_dc(T) in direction; the physical meaning of a scattering rate that rises on cooling is not explained, and the Drude parameters carry no uncertainties.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b) inset; C-002; C-003
- **Would settle it:** Drude parameters with uncertainties, and a check of the fit against an alternative low-frequency extrapolation.

### D-09: Plasma frequencies slightly larger than GdPtBi, same order

**Claim (verbatim).** "Their absolute values are slightly larger, but of the same order as those reported for GdPtBi [46], although the temperature evolution differs." (Sec. III.D, p. 7; Fig. 5(b))

**Internal evidence.** Fig. 5(b): omega_p = 150-180 meV, i.e. 1210-1450 cm^-1; omega_p^scr = 29-34.5 meV, i.e. 234-278 cm^-1 (D-02). Their ratio gives eps_inf = (180/34.5)^2 = 27 at 5 K and (150/29)^2 = 27 at 295 K.

**Literature.** [46] (C-001, full text): background dielectric constant 70-100, 'a low unscreened plasma frequency (for example, nu_pl about 300 cm^-1 at 10 K)'; its screened value is 300/sqrt(70-100), i.e. about 30-36 cm^-1. DyPtSb's unscreened frequency is therefore about 4.8 times, and its spectral weight (omega_p^2) about 23 times, that of GdPtBi; the screened value is about 8 times larger.

**Alternatives.** Not applicable.

**Standard practice.** A comparison to another compound should state the values being compared in the same units.

**Strongest reading.** DyPtSb's Drude plasma frequency is about five times (spectral weight about 23 times) that of GdPtBi, 'the same order' only in the loose sense of an order of magnitude; 'slightly larger' is not accurate. The difference matters for D-06.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(b); C-001
- **Would settle it:** State both plasma frequencies in the same units (cm^-1) next to each other.

### D-10: Dirac/Weyl Drude weight scaling and its experimental precedents

**Claim (verbatim).** "The resulting Drude spectral weight is therefore expected to follow WD ∝ ωp2 ∝ T 2 [57–59], as experimentally observed for the well known Dirac semimetal Cd3As2 [51] and the Weyl semimetal TaAs [52]." (Sec. III.D, p. 8)

**Internal evidence.** The premise is stated for a Dirac or Weyl semimetal 'close to charge neutrality'. DyPtSb has a net hole density of about 1.5e18 cm^-3 and is far from neutrality by the paper's own Hall data, so the scaling should not apply to it whether or not it hosts Dirac states.

**Literature.** [51] (Chorsi et al., C-003, full text): Cd3As2 films, 'The Drude weight exhibits a quadratic temperature dependence', as stated. [52] (Xu et al., C-002, full text): the paper reports that Omega_p 'decreases slowly as the temperature is lowered' and that the Drude width (scattering rate) follows T^2; it does not report a T^2 law for the Drude weight, so the TaAs citation fits only in part. [56] (Liu et al., C-004): total carrier density n + p goes as T^3 for a Dirac semimetal at T above the Fermi temperature, in a 20 nm Na3Bi film; applicable only near neutrality. [60] (Rodionov and Syzranov, C-005): the T^2 form holds for a 'sufficiently compensated material'; 'in the case of an uncompensated material the transport is effectively metallic'. [57]-[59] were not opened.

**Alternatives.** Not applicable.

**Standard practice.** A scaling test is valid only in the regime where the cited law applies.

**Strongest reading.** T^2 Drude weight is confirmed for Cd3As2 films [51]; for TaAs [52] the T^2 dependence is that of the scattering rate; the scaling requires near-neutral carriers.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-004; C-005
- **Would settle it:** Cite the TaAs result as a scattering-rate T^2 law, and state the neutrality condition.

### D-11: omega_p decreasing on warming argues against a dominant massless-Dirac contribution

**Claim (verbatim).** "the absence of a Dirac-like optical power law, the opposite trend of ωp, and the multiband Hall response argue against a dominant massless-Dirac contribution." (Sec. III.D, p. 8; Sec. V, p. 10)

**Internal evidence.** The observed trend (omega_p up 20 % on cooling, Fig. 5b) is opposite to the Dirac/Weyl neutral-case scaling (omega_p grows with T). The wording is already hedged ('cannot be excluded', 'argue against a dominant'). Weaknesses: (1) the scaling applies near neutrality only (D-10); in a doped semimetal the Drude weight is temperature independent, so the absence of the scaling is expected, not informative. (2) A 20 % change of omega_p in a system with E_F of tens of meV and kT of at most 25 meV is itself not explained; it may reflect fit uncertainty (no error bars on omega_p). (3) 'Multiband Hall response' does not distinguish a Dirac from a trivial band.

**Literature.** C-005: the T^2 Drude weight is for compensated Weyl material; uncompensated material is 'effectively metallic' (T-independent weight), consistent with weakness (1).

**Alternatives.** A doped, trivial or Dirac-like semimetal with an extrinsic carrier density gives a temperature-independent Drude weight; the data cannot tell these apart.

**Standard practice.** See D-06.

**Strongest reading.** DyPtSb does not show the neutral Dirac/Weyl Drude-weight scaling; this is expected for a doped sample and does not by itself argue against Dirac-like bands.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-005
- **Would settle it:** Show omega_p(T) with uncertainties and compare with a model with finite E_F.

### D-12: SI: 2.4 eV absorption band as the energy gap

**Check.** The main text gives a calculated gap of 27 meV (nonmagnetic, MBJ-GGA; E-01), a zero gap with GGA (E-03), and Fig. 4(b) shows sigma_1 rising from about 2000 cm^-1 (0.25 eV). The SI figure's own DOS inset (nonmagnetic) shows an arrow of about 2.5 eV between occupied and empty features, but that is a peak-to-peak transition energy, not a gap. A peak position of an absorption band is not a gap estimate, and the SI statement contradicts the main-text gap values.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV vs Fig. S6 caption; Fig. 4(b)

### D-13: Optics consistent with bulk transport

**Check.** A plasma edge and Drude response are shown (D-02), and the optical dc conductivity is within 10-26 % of transport over 5-300 K and reproduces the sign of the trend (D-07). Two independent techniques therefore agree in order of magnitude and direction. The agreement of the temperature dependence is weaker (factor 1.27 against 1.85) and the Drude parameters are unreported-uncertainty fits, so 'consistent' holds semi-quantitatively.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a)

## Group D summary

- Verdicts: 4 Supported, 7 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
