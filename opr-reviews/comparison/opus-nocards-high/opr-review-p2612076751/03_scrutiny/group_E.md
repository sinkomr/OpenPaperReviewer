# Group E: Optical response

Re-read before this group: Sec. II (optics methods), Sec. III.D, Figs. 4 and 5 (rendered at 300 dpi), SI S5 and Fig. S6.

Values read from Fig. 5 and reviewer calculations:

| T (K) | omega_p (meV) | omega_p^scr (meV) | gamma (cm^-1) | sigma_dc optics (10^3 S/cm) | sigma_dc transport (10^3 S/cm) |
|---|---|---|---|---|---|
| 5 | 180.5 | 34.4 | 262 | 0.133 | 0.149 |
| 35 | 176.5 | 33.7 | 262 | 0.128 | 0.119 |
| 100 | 170.5 | 32.6 | 238 | 0.132 | 0.151 |
| 200 | 161 | 30.9 | 190 | 0.146 | 0.205 |
| 295 | 150.5 | 28.7 | 155 | 0.162 | 0.220 |

- Eq. 3 recomputed: at 5 K, omega_p = 180 meV (2.73 x 10^14 rad/s) and gamma = 262 cm^-1 (4.9 x 10^13 s^-1) give sigma_dc = eps0 omega_p^2/gamma = 0.135 x 10^3 S/cm; at 295 K, 0.158 x 10^3 S/cm. Both match the plotted optical points, so Fig. 5(a) is internally consistent with Fig. 5(b).
- eps_inf = (omega_p/omega_p^scr)^2 = 27.5 at 5 K and 27.5 at 295 K.
- omega_p^scr in cm^-1: 28.7 meV = 231 cm^-1 and 34.4 meV = 277 cm^-1, matching the text's 230 and 278 cm^-1.
- omega_p in cm^-1: 180 meV = 1450 cm^-1 at 5 K.
- The measured range is 130-18000 cm^-1 (0.02-2.23 eV, Sec. II); gamma (155-262 cm^-1) is at the low edge of the window, so the Drude term is constrained mainly by the reflectivity edge and the low-frequency extrapolation, which is not described (P-12).

### E-01: Plasma edge and its temperature shift

**Check.** Fig. 4(a) shows R falling from about 0.8 at 130 cm^-1 to about 0.38 at 300-350 cm^-1, with the minimum moving from about 300 to about 350 cm^-1 on cooling, and the MIR level slightly lower at 5 K than at 295 K. The loss-function peak in the inset moves from about 230 to about 275 cm^-1. As described. The legend lists "200K" twice (P-18, cosmetic).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Two phonon modes at 130-150 cm^-1

**Check.** Two sharp features near 130 and 150 cm^-1 are visible in R and sigma_1 (Fig. 4, inset of 4(b): P1, P2). GdPtBi shows its infrared-active phonons in the same region [C-001]. The lower mode sits at the edge of the measured window, so its parameters are not well constrained, which does not affect the claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: omega_p^scr increases on cooling, unlike GdPtBi

**Check.** The values (230 to 278 cm^-1) agree with Fig. 5(b) and the loss function (calculations above). In GdPtBi the Drude mode "loses its spectral weight in accordance with decreasing νpl^scr at T → 0" [C-001], so the opposite trend in DyPtSb is a real difference. Error bars are given only for omega_p^scr (P-3).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: Plasma edge and Drude response consistent with transport

**Claim (verbatim).** "The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data." (Abstract)

**Internal evidence.** The plasma edge (E-01) and a Drude term are plainly present. The optical sigma_dc from Eq. 3 lies between 0.128 and 0.162 x 10^3 S/cm and the transport values between 0.119 and 0.22 x 10^3 S/cm; at 5-50 K they agree within about 10%, both have a shallow minimum near 35 K, and both rise on warming. Eq. 3 is applied correctly (recomputed above). Above 100 K transport rises more steeply (0.22 against 0.16 at 295 K, a 35% difference), which the text acknowledges ("more pronounced in the transport data"). Whether the same crystal was used for optics and transport is not stated (P-20, Q-14); optics probes a polished surface and gives the in-plane average, as does transport in a cubic crystal.

**Literature.** For GdPtBi the same consistency check is made, with similar quality [C-001].

**Alternatives.** Not needed for the claim as stated: agreement at the 10-35% level between an infrared Drude extrapolation and dc transport is normal.

**Standard practice.** Report Drude parameter uncertainties and the low-frequency extrapolation (P-3, P-12); optional for this claim.

**Strongest reading.** Infrared reflectivity shows a temperature-dependent plasma edge and a Drude term whose dc limit agrees with transport within about 10% below 50 K and within about 35% at room temperature.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(a), 5(a),(b)

### E-05: omega_p and gamma together account for the T dependence of sigma_dc, as in HoPdBi

**Claim (verbatim).** "According to Eq. 3, the combined evolution of ωp and γ accounts for the characteristic temperature dependence of σdc and, correspondingly, ρ, in agreement with the transport data and with similar behavior reported for HoPdBi [6]." (Sec. III.D)

**Internal evidence.** Eq. 3 reproduces the optical sigma_dc from the plotted omega_p and gamma (by construction). It reproduces the transport sigma_dc only qualitatively: from 35 to 295 K the transport conductivity rises by 85% and the optical one by 27%; below 35 K transport rises by 25% to 5 K and optics by 4%. Because gamma rises on cooling and stabilizes below 35 K, the minimum in the optical sigma_dc is very shallow (0.128 against 0.129-0.133 at neighbouring points), within any plausible fit uncertainty, which is not given (P-3).

**Literature.** [C-003] (ref. [6], HoPdBi) contains resistivity, magnetoresistance and heat capacity but no optical data, so "similar behavior reported for HoPdBi" can refer only to the shape of rho(T), not to the evolution of omega_p and gamma.

**Alternatives.** The steeper transport rise above 100 K could come from thermally activated carriers across the narrow gap that the single Drude term (with the window starting at 130 cm^-1) does not capture, or from a second carrier type (C-03).

**Standard practice.** Fit uncertainties on omega_p and gamma, and a two-Drude test (P-3, P-8). Optional for this claim.

**Strongest reading.** omega_p and gamma reproduce the trend of sigma_dc(T) qualitatively; the magnitude of the temperature dependence in transport is not reproduced, and the HoPdBi comparison is to resistivity only.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(a),(b); C-003
- **Would settle it:** a two-component Drude fit with uncertainties, compared with transport at each temperature.

### E-06: Plasma frequencies "slightly larger, but of the same order" as GdPtBi

**Claim (verbatim).** "Their absolute values are slightly larger, but of the same order as those reported for GdPtBi [46], although the temperature evolution differs." (Sec. III.D)

**Internal evidence.** DyPtSb: omega_p = 150-180 meV (1210-1450 cm^-1) and omega_p^scr = 29-34 meV (231-277 cm^-1), eps_inf about 27.5 (Fig. 5(b)).

**Literature.** GdPtBi: the edge in R is at the screened plasma frequency, eps_inf is "rather high, around 70 – 100", which "leads to a low unscreened plasma frequency", "νpl ≈ 300 cm−1 at 10 K" [C-001]. So omega_p(DyPtSb)/omega_p(GdPtBi) is about 1450/300 = 4.8 at low temperature, and omega_p^scr(GdPtBi) = 300/sqrt(70-100) = 30-36 cm^-1, about 8-9 times smaller than 277 cm^-1 in DyPtSb. In Drude weight (omega_p^2) the ratio is about 23.

**Alternatives.** If the authors compared their unscreened omega_p in meV with GdPtBi values in different units, a unit slip would explain it; either way the stated comparison is not what the sources give.

**Standard practice.** Compare like with like, in the same units.

**Strongest reading.** The plasma frequencies of DyPtSb are about five times (unscreened) and eight to nine times (screened) larger than in GdPtBi, implying a much larger Drude weight.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-001
- **Would settle it:** a table of omega_p and omega_p^scr for both compounds in the same units.

### E-07: No clear linear-in-frequency sigma_1 at low energy

**Claim (verbatim).** "In contrast to the characteristic feature of three-dimensional Dirac and Weyl semimetals, the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy." (Abstract)

**Internal evidence.** In Fig. 4(b) and its inset, sigma_1 at 5 K falls from about 0.12 x 10^3 S/cm at 130 cm^-1 (Drude tail and phonons) to a nearly flat level of about 0.07-0.08 x 10^3 S/cm from about 500 to 1500 cm^-1, then rises steeply above 2000 cm^-1. There is no extended range in which sigma_1 grows linearly with frequency, as in GdPtBi (50-800 cm^-1). As an observation about the measured spectrum the claim holds. The flat region is the sum of the falling Drude tail and the rising L1 oscillator (inset), so the absence of linearity in the total does not by itself exclude a linear interband part hidden under the Drude term (E-08).

**Literature.** The linear sigma_1 in GdPtBi is between 50 and 800 cm^-1 below 50 K [C-001]; the low-frequency limit of 130 cm^-1 here leaves most of that range accessible.

**Alternatives.** Not applicable to the observation.

**Standard practice.** A plot of sigma_1 with the Drude term subtracted would make the statement more robust (optional).

**Strongest reading.** The measured sigma_1 of DyPtSb shows no linear-in-frequency range between 130 and 2000 cm^-1.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b) and inset; C-001

### E-08: Absence of linear sigma_1 indicates no three-fold crossings

**Claim (verbatim).** "the optical data of DyPtSb does not provide evidence for a Dirac-like, linear-in-frequency optical conductivity ... suggests that DyPtSb lacks the three-fold band crossings present in GdPtBi." (Sec. III.D)

**Internal evidence.** The first half restates E-07 and holds. The inference to "lacks the three-fold band crossings" does not follow from optics alone: the low-frequency sigma_1 is dominated by a Drude term with omega_p^2 about 23 times that of GdPtBi (E-06), which can mask an interband contribution of the size seen in GdPtBi (about 0.05-0.3 x 10^3 S/cm over 50-800 cm^-1), and the unexplained L1 oscillator centred near 1000 cm^-1 carries interband weight in the very range in question. The paper's own calculations disagree on the band order (F-04, F-05, F-06).

**Literature.** In GdPtBi the linear sigma_1 required the chemical potential within about plus or minus 30 meV of the triple point [C-001]; Pauli blocking suppresses interband absorption below 2|mu|. With about 10^18 cm^-3 holes, mu may lie well away from any crossing, so a linear sigma_1 is not expected even if crossings exist.

**Alternatives.** (i) Crossings present but mu too far from them; (ii) a linear part masked by the Drude term; (iii) no crossings. Only (iii) is the paper's reading; nothing excludes (i) or (ii).

**Standard practice.** Estimate mu from the carrier density and band structure, and model the expected interband sigma_1 for the calculated bands (P-8).

**Strongest reading.** The optics do not show the linear sigma_1 seen in GdPtBi; this is consistent with, but does not demonstrate, the absence of three-fold crossings near the Fermi level.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b) inset; Fig. 5(b); C-001
- **Would settle it:** a calculated interband sigma_1 for the DFT bands at the measured carrier density, compared with the Drude-subtracted spectrum.

### E-09: No Dirac/Weyl T^2 scaling of the Drude weight

**Claim (verbatim).** "In a three-dimensional Dirac or Weyl semimetal (m∗ ∝ T) close to charge neutrality, thermal excitation of electron-hole pairs yields n(T) ∝ T^3 [56]. ... as experimentally observed for ... TaAs [52]. In contrast, DyPtSb does not exhibit this ... scaling, since ωp decreases upon warming." (Sec. III.D)

**Internal evidence.** omega_p decreases from 180 to 150 meV on warming (Fig. 5(b)), so W_D does not grow as T^2; this observation is correct.

**Literature.** The T^3 law for n holds in the regime T > T_F [C-002] ("total carrier density goes as n(T)+p(T) ∼ T 3" for T > T_F). With n of order 10^18 cm^-3 (C-04) and Dirac velocities of 1-5 x 10^5 m/s, a Dirac T_F would be about 200-1000 K (reviewer estimate), so the system is degenerate over most of the measured range and no T^2 scaling is expected even for a Dirac material. For TaAs, [C-009] reports that "Ωp decreases slowly as the temperature is lowered" and finds the T^2 dependence in the Drude scattering rate, not in the spectral weight; the citation does not support "as experimentally observed for ... TaAs". Ref. [51] (Cd3As2) was not checked.

**Alternatives.** The absence of T^2 scaling is expected for any doped system, Dirac or not; it does not discriminate.

**Standard practice.** Compare T with T_F before invoking intrinsic scaling (P-8).

**Strongest reading.** omega_p decreases on warming, which is not the intrinsic Dirac T^2 law; given the carrier density, that law is not expected to apply, so the observation does not argue against Dirac bands.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-002; C-009
- **Would settle it:** an estimate of T_F from the measured carrier density and the calculated band velocities.

### E-10: Absorption band at 2.4 eV as an estimate of the energy gap

**Claim (verbatim).** "Real part of the optical conductivity σ1 at 5 K with a broad absorption band centered at around 2.4 eV, which serves as an estimate for the energy gap Egap." (Fig. S6 caption)

**Internal evidence.** The measurement covers 130-18000 cm^-1, i.e. up to 2.23 eV (Sec. II). In Fig. S6 the noisy measured curve ends near 17800 cm^-1, on the rising side; the maximum near 19500 cm^-1 (2.4 eV) and the decrease to 25000 cm^-1 lie in the smooth extension, which can only be the high-frequency extrapolation or the Drude-Lorentz model. The peak position is therefore not measured. The caption also calls it "the energy gap", and the inset gives "Egap ≈ 2.5 eV", while Sec. IV gives a band gap of 27 meV (MBJ, nonmagnetic) and sigma_1 rises from about 2000 cm^-1 (0.25 eV) in Fig. 4(b). A 2.4 eV transition between DOS peaks is not the gap (P-16).

**Literature.** Not needed.

**Alternatives.** If "Egap" means a characteristic interband energy between DOS maxima, the label is wrong but the comparison with the DOS inset could be meaningful; the peak position is still outside the data.

**Standard practice.** Mark the measured range and the extrapolation separately; use distinct names for the band gap and for interband peak energies.

**Strongest reading.** sigma_1 rises steeply up to the end of the measured range at 2.23 eV; a maximum near 2.4 eV is suggested by the extrapolation only, and it is not an estimate of the band gap.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, optics methods; Fig. S6; Sec. IV, p. 8; Fig. 4(b)
- **Would settle it:** reflectivity or ellipsometry data up to at least 3 eV.

## Group E summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-07 and E-08 (F-10, G-03), E-04 (G-01)
- Registry changes made in this phase: none
