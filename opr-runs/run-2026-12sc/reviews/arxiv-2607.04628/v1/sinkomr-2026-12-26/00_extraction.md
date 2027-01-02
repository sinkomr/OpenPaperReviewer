# Phase 0: Extraction

## 1. Bibliographic header

- Title: Superconductivity on the verge of metal-insulator transition in Cu1-xZnxIr2S4 probed by muSR
- Authors (as printed): Kenji M. Kojima, Masanori Miyazaki, Masatoshi Hiraishi, Akihiro Koda, Ryosuke Kadono, Christoper Baines, Yoshinori Tsuchiya, Hiroyuki S. Suzuki, Hideaki Kitazawa
- Identifier: arXiv:2607.04628, version v1 (6 Jul 2026), public. The listing gives journal reference J. Phys. Soc. Jpn. 95, 083701 (2026), DOI 10.7566/JPSJ.95.083701. The published version was not opened (publisher returned HTTP 403). v1 is the version reviewed.
- Notices: none on the arXiv listing (https://arxiv.org/abs/2607.04628v1); the Crossref record of the DOI lists no update or relation.
- Scope check: experimental paper with new TF-muSR and susceptibility data.

## 2. Abstract (verbatim, from the PDF)

The thiospinel CuIr2 S4 undergoes a metal-insulator transition below ≈230 K, which is suppressed by substitution of Cu with Zn (Cu1−x Znx Ir2 S4 ) to induce superconductivity for 0.2 . x . 0.8. We show that the temperature/ﬁeld dependence of superﬂuid density in samples with x = 0.3 and 0.4 (Tc ≈ 3 K and 2.5 K) investigated by muon spin rotation and relaxation (µ SR) is consistent with a fully gapped s-wave pairing. Meanwhile, the relatively high resistivity (10−3 –10−2 Ω cm) in their normal state suggests that the superconductivity is in the “dirty limit” where the mean free path is much shorter than the coherence length (ℓ ≪ ξ0 ). This indicates that the potential anisotropy associated with unconventional pairing mechanisms expected under the strong electron correlations is smeared out by the electron scattering. Based on these observations, we discuss potential link between the Zn substitution-induced superconductivity and that recently discovered in CuIr2 S4 under high pressure (> 18 GPa) where the existence of strong electron scattering is also suggested.

The arXiv listing's abstract has the same content, with TeX markup.

## 3. Figures, tables, equations (PDF page numbers)

- Fig. 1 (p.2): TF-muSR asymmetry, x=0.3, 20 mT, 19 mK and 3.6 K, two time windows, with fits of Eqs. (1),(3). No residuals or chi-squared.
- Eqs. (1)-(4) (p.2): precession signal; field-distribution convolution; Gaussian envelope with sigma^2 = sigma_s^2 + sigma_n^2; sigma_s = c0 gamma_mu Phi0 / lambda^2, c0 = 0.0607.
- Eq. (5) (p.2): sigma_s = sigma0 [1-(T/Tc)^4]. Tc = 2.9(2) K (x=0.3), 2.6(1) K (x=0.4), "from specific heat and resistance measurements" (not shown).
- Fig. 2a (p.3): sigma(T), x=0.3, 20 mT, 23 points to 4.0 K (digitised from the embedded image; error bars about +-0.0014 MHz). Low-T level 0.163 MHz; baseline sigma_n 0.136 MHz. Inset chi(T) above 1.85 K, ZFC still rising in magnitude at 1.9 K; FC signal small.
- Fig. 2b (p.3): sigma(T), x=0.4, 20 mT (13 points) and 0.1 T (15 points), errors about +-0.0025 MHz. Low-T level 0.172 MHz; baseline 0.160 MHz. Several 0.1 T points lie below the baseline (0.151 MHz at 2.6 K). Inset chi(T).
- Eqs. (6)-(7) (p.3): Gaussian distribution P(Tc) (mean T0, s.d. Td); sigma^2 = {integral_0^inf sigma0 [1-(T/Tc)^4] P(Tc) dTc}^2 + sigma_n^2.
- Table I (p.3): x=0.3: sigma0 0.090(2) MHz, sigma_n 0.136(1) MHz, T0 2.64(8) K, Td 0.57(13) K, lambda 1.09(2) um. x=0.4: 0.064(6), 0.160(2), 2.18(30), 0.68(46), 1.29(4).
- Text (p.3): Bc2(0) = 5.41(3) T (x=0.3, specific heat, not shown); xi_GL = 7.80(4) nm; kappa about 140; systematic error eps_B about 0.008 MHz.
- Eqs. (8)-(10) (p.3): sigma_s^2(B) = sigma^2(0.1 K;B) - sigma^2(4 K;B); Brandt form f(b) = (1-b) sqrt[(1+3.9(1-b)^2)/4.9]; sigma_s = sqrt[(sigma0^2 - sigma_c^2) f^2 + sigma_c^2].
- Fig. 3 (p.4): sigma_s(B), x=0.3, 8 fields. Digitised (B in T, sigma_s in MHz, +-error): (0.02, 0.0914, 0.0019), (0.10, 0.0906, 0.0022), (0.50, 0.0823, 0.0024), (1.0, 0.0630, 0.0025), (1.5, 0.0695, 0.0026), (2.0, 0.0640, 0.0026), (2.5, 0.0415, 0.0026), (3.0, 0.0682, 0.0034). Curves (a) Eq. (9), Bc2 free = 10.0(6) T; (b) Eq. (10), sigma_c = 0.036(4) MHz; (c) Eq. (9), Bc2 = 5.41 T.

Digitisation: data points and curves were located by colour in the images embedded in the PDF, with axis calibration from tick labels; reading uncertainty about 0.0003 MHz (Fig. 2), 0.0005 MHz (Fig. 3), 0.01 K.

## 4. Methods

- Samples: polycrystalline Cu1-xZnxIr2S4, sealed quartz ampoule; preparation per Ref. [27]. Abstract, introduction, results and conclusion all name x = 0.3 and 0.4. Data shown: x=0.3 (Figs. 1, 2a, 3), x=0.4 (Fig. 2b).
- Bulk characterisation: "magnetic susceptibility, specific heats, and powder x-ray diffraction" (p.2); only susceptibility (insets) is shown.
- muSR: LTF spectrometer (PSI, piM3) and DR spectrometer (TRIUMF, M15); TF with spin nearly perpendicular to beam; field cooled. x=0.3 at PSI, x=0.4 at TRIUMF (Fig. 2 caption).
- Analysis: Gaussian envelope fit; sigma(T) fitted with Eqs. (6)-(7); sigma_s(B) with Eqs. (8)-(10).
- Unstated: sample masses and number of batches; resistivity of the samples studied; phase fractions from XRD; muSR counting statistics and fit chi-squared; asymmetry calibration and background (holder) fraction; superconducting volume fraction; field calibration; how error bars and parameter uncertainties were obtained.

## 5. Supplementary material

None supplied, none referred to, no arXiv ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Where | Tier |
|---|---|---|---|
| H1 | sigma_s(T,B) for x=0.3, 0.4 is consistent with fully gapped s-wave pairing | Abstract | 2 |
| H2 | TF-muSR firmly establishes / revealed an isotropic, fully gapped s-wave state | p.4, p.4-5 | 2 |
| H3 | Normal-state resistivity implies the dirty limit (l << xi0) | Abstract, conclusion | 2 |
| H4 | Scattering smears out the anisotropy expected of unconventional pairing | Abstract, p.4 | 2 |
| H5 | lambda >= about 1 um | p.3-4 | 1 |
| H6 | Potential link with high-pressure superconductivity, where strong scattering is also suggested | Abstract | 3 |
| H7 | Unified framework: disorder and the MIR limit are the primary axis; high Tc is unmasked in cleaner regimes | p.5 conclusion | 3 |

## 8. Open questions

- Q-1 (p.3): Eq. (7) integrates from Tc = 0, where 1-(T/Tc)^4 diverges. What lower limit and what average were used?
- Q-2 (p.3): Is curve (b) of Fig. 3 the function of Eq. (10)?
- Q-3 (p.3): Is the 3 T deviation from Eq. (9) 0.02 MHz, as stated, or larger, as plotted?
- Q-4 (p.2-3): Would a BCS s-wave temperature dependence remove the need for a Tc distribution?
- Q-5 (p.2): Are x=0.3 and 0.4 single phase at low temperature?
- Q-6 (p.3): Why is sigma_n larger at x=0.4 (0.160) than at x=0.3 (0.136), with fewer Cu nuclei?
- Q-7 (p.1, p.4): 111.8 GPa or 118.8 GPa for the onset of SC-II?
- Q-8 (p.5): SC-II is described as cleaner and as the lower-Tc phase. How does that fit "disorder masks high Tc"?
- Q-9 (p.4): Do the quoted l = 0.7-1.4 nm follow from rho = 1e-3 Ohm cm and v_F = 0.5-1e6 m/s?
- Q-10 (p.2): Did the earlier zero/longitudinal-field studies cover x = 0.3 and 0.4?

No text addressed to a reviewer or an AI system was found.
