# Review of "Current induced magneto-optical Kerr effect as a probe of Dirac carriers in Bi1-xSbx alloy"

| | |
|---|---|
| Paper | arXiv:2605.14975v1 (listing gives Phys. Rev. B 113, L180406; the published text was not opened) |
| Notices on the paper | none found (arXiv listing and Crossref record, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports current-induced Kerr signals in ~60 nm Bi1-xSbx films at four compositions and claims that their scaling with transport parameters shows Dirac electrons generate the spin current. The measurements of a large signal in Bi, falling about 30-fold by x = 0.28 and roughly 10^4 times that of Pt per unit current density, hold, as does the empirical µ^2 scaling. The mechanism claim does not. The free-electron comparison holds carrier density fixed although the measured density varies about 17-fold. When this review applies the paper's own ρ^2 factor to parabolic bands with the measured density and mobility, some scattering cases (intrinsic Elliott-Yafet or skew DP) come out about as close to the data on all three exponents as the Dirac model does, and for those cases the two band models give the same factor (E-02). The numerical calculation also rests on a spin diffusion length that is never varied (D-02).

**In plain language.** The authors shine a laser on bismuth-antimony films while passing current and see the light's polarization turn, much more than in ordinary metals. That observation looks solid. The further step, that this shows a special "Dirac" kind of electron is responsible, is not shown, because the simpler alternative was not given the same measured inputs.

## 2. What the paper establishes

- The Kerr signal per unit current density is largest in pure Bi and falls with Sb content across x = 0–0.28, with two devices per composition and no overlap between compositions (B-02).
- It exceeds the Pt and thick-V values of the earlier measurement by about four orders of magnitude (B-03).
- It follows µ^2.0±0.2 (one standard error) along the alloy series (C-02), and resistivity ranks metals, these films and InGaAs correctly, within factors of 2–4 of an extrapolated line (C-04; the InGaAs source was not opened).
- The signal rises with resistivity with the stated exponent 1.7±0.6; refits of the read points give 1.56 (against ρxx) and 1.75 (against ρ̄) (C-01).
- The line scan across the Bi wire rules out a significant Oersted-field contribution (B-04). The films are several optical depths thick (A-02).
- Transport trends are shown (A-03, A-05). The nearly constant σs agrees with an earlier calculation (D-05). The paper states that it cannot separate intrinsic from skew scattering or DP from Elliott-Yafet (D-08), and a free-electron σo ∝ 1/τ scaling does not fit (D-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The data do not discriminate Dirac from parabolic carriers (E-02, E-03)

The abstract contrasts the observed exponents with "ρ2 and µc−2" for free electrons. The µ^-2 follows from setting α = 0 so that τ and n are independent, then reading τ ∝ µ at fixed n (Table II, Eq. 4). The measured n runs from about 4e18 to 6e19 cm^-3 (Fig. 2b), and ρ rises with µ (Fig. 2f). The ρ^2 "contrast" is not one either: the Dirac intrinsic DP case gives exactly ρ^2 (Fig. 5a).

Calculation by this review (assumptions: signal ∝ σs ls ρxx^2; parabolic bands with fixed mass; σs constant or ∝ µ; ls ∝ n^(1/3) for DP or n^(1/3)µ for EY; optical factor fixed; per-device values read from Figs. 2 and 4):

| exponent of signal vs | nc | µ | ρxx |
|---|---|---|---|
| measured (±1 s.e.) | −1.19 ± 0.12 | 2.04 ± 0.20 | 1.55 ± 0.51 |
| parabolic, intrinsic EY or skew DP | −1.31 | 1.82 | 2.11 |
| parabolic, intrinsic, ls constant | −1.12 | 1.33 | 2.00 |
| parabolic, intrinsic DP | −0.78 | 0.82 | 1.51 |
| Dirac, α = −0.2, intrinsic EY or skew DP | −1.13 | 2.12 | 2.43 |
| Dirac, α = −0.2, intrinsic DP | −0.93 | 1.75 | 2.00 |

With a suitable choice of scattering case, both band models come within about 1–2 standard errors. Not every parabolic case does: intrinsic DP, the paper's own choice, reaches only 0.82 in µ. With the same per-film inputs, the Dirac model for intrinsic EY or skew DP gives signal ∝ µ n^(1/3) ρ^2 (from Eq. 3), identical to the parabolic factor. The sign of the µ exponent changes once the measured density replaces a fixed one. A fixed-density free-electron model does disagree with the data, but it already fails the transport data alone (Table I), so it says nothing about band dispersion. Therefore "current induced MOKE serves as an effective means to characterize the nature of spin current" and the title's "probe of Dirac carriers" are not established. What would resolve it: evaluate both models on each film's measured n, µ, ρ and optics, and vary one transport parameter at fixed composition (disorder or doping series).

### 3.2 Major

#### I-2: The Dirac parameterization is fitted and conditional (A-06, A-07, E-01)

ρ rising with µ is read as a Dirac signature (A-06), but any series where n falls faster than µ rises gives it. The fitted α (−0.20, −0.32) is called close to the Dirac value −1/3; in the cited theory [C-003] that value holds when impurity density equals carrier density, while fixed charged impurities give +2/3 and short-range or phonon scattering −2/3. At α = −1/3, or −0.32 at the other end of the paper's range, no choice of β, δ fits all three exponents; at α ≈ −0.2 some do (E-01). Resolve with temperature-dependent transport that identifies the scattering, and exponent uncertainties.

#### I-3: The model calculation rests on an unvaried diffusion length (D-02)

Every calculated magnitude uses ls = 18 nm, a fit value from an optical (photocurrent) study of other Bi films [C-007]; a study of sputtered BiSb reports about 2.3 nm [C-004]. Only lo is varied. Since the optically sampled accumulation scales roughly as ls^2 for short ls, the shorter value would lower the calculation by more than an order of magnitude (estimate, not computed). The paper itself notes that the spin-plus-orbital total is still below the alloy data (by up to about 3.5×); at nominal lengths ηK is also far off. Until ls is measured or swept, the statement that the metal model "can also account" for these films is conditional. Resolve with an ls measurement or sweep and a separate θK, ηK comparison.

#### I-4: The origin of the Kerr signal is assumed (B-05, B-06)

The only stated test against a non-spin origin, unchanged sign under s and p polarization, shows no data. Even as stated it indicates only that the opposite-sign (intrinsic electro-optic) part does not dominate [C-008]. There is no thickness series or other test of spin accumulation; orbital accumulation has comparable weight in the paper's own Appendix. Resolve with s/p data and thickness dependence.

## 4. Minor and cosmetic points

- The ρ exponent is 1.7±0.6 in the abstract, 1.6 in Fig. 4b and about 1.54 in Fig. 5; the abstract's value matches a fit against the film value ρ̄ (C-01). The two x = 0.20 devices differ 2.7-fold in ρxx but agree in signal within 3%; without the low-ρ one the exponent is 2.4±0.5.

![Signal against resistivity, redrawn with the x = 0.20 pair marked](figures/rho_pair.png)

*What to look at: the two filled points (x = 0.20, one film) have the same signal at resistivities 2.7 times apart; the dashed line is the fit with all points. Redrawn by this review from values read off Figs. 2a and 4 of Miyazaki et al., arXiv:2605.14975v1.*

- The Appendix says ls was determined by transport measurements; the cited work fits it to photocurrent data [C-007] (D-03). p. 3 words it correctly.
- Justifying a constant ls by DP relaxation needs broken inversion symmetry [C-009], which bulk Bi-Sb lacks on average; the exponent analysis also covers Elliott-Yafet (D-04).
- x = 0.12 and 0.20 lie in the window the literature calls semiconducting, not semimetallic (A-01).
- At α = −1/3, Table I gives ρ ∝ nc^(−1/3), not nc^(−1) as written on p. 4 (A-08).
- nc does not follow one exponential (A-04); two-carrier fits are not shown (A-09).
- Current linearity is shown for one Bi device only (B-01).
- The ρ log-log fit is much looser than the nc and µ fits (C-03).
- Ref. 5 reproduces Pt and V only after adjusting parameters (D-01); "more than one order smaller than transition metals" does not hold for V's spin channel (D-06).
- Bi |ηK/θK| is about 0.28 in Fig. 6 and 0.57 in Figs. 3 and 7; the current density of Fig. 6 is not given.
- Typos: "semi-metalic", "Briilouin", "the the", "SiO@" (p. 7).
- The PDF's text layer contains non-rendered lines that look like plotting-script notes inside the figure files. They may be worth removing, and it is worth checking that quoted numbers and plots come from the same analysis version. No verdict rests on them.

## 6. References

Refs. 21, 32 and 16 support their use. Refs. 5, 35, 23, 47 and 27 support it in part: ref. 5 needed adjusted parameters, ref. 35's α = −1/3 is conditional, ref. 23 reports a short spin diffusion length and a semiconducting window. Ref. 33 supports 18 nm only as an optical-model fit. Ref. 1 (InGaAs) could not be opened. Ref. 23 has a correction (2026) rescaling spin Hall values; it does not affect the statements used here.

## 7. Methods

Sound: MBE co-evaporation series with two devices per composition, balanced lock-in MOKE, current-linear response, line scan, ellipsometry-based optics, correct Table II algebra, lo sensitivity. Gaps: no composition or structure data; no raw Hall curves; ρTa assumption (the seed carries about 25% of the Bi-device current); optical calibration not described; exponent uncertainties are single standard errors from eight points on four films; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) evaluate Dirac and parabolic models on the same measured per-film inputs; (2) a series that changes n or τ at fixed composition, which separates the predictions.

Then: (3) thickness dependence to fix ls and test accumulation; (4) show s and p data; (5) joint exponent fit with intervals and an account of the x = 0.20 pair; (6) XRD, composition, morphology and raw transport data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: largest in Bi, falls with x | established |
| B-03: ~4 orders above transition metals | established |
| C-01: ρ^1.7±0.6 | established, with the stated wide uncertainty |
| C-02: µ^2.0±0.2 | established |
| C-04: ρ partly accounts for class differences | established |
| E-01: exponents accounted for by Dirac electrons | established in part |
| E-02: contrast with free-electron scaling | not established |
| E-03: MOKE characterizes the spin current | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Alloys are semimetallic | 1 | Partially Supported | Minor | High |
| A-02 | Film much thicker than optical depth | 1 | Supported | none | High |
| A-03 | Film resistivity falls with x | 1 | Supported | none | High |
| A-04 | nc exponential and µ linear in x | 1 | Partially Supported | Minor | Medium |
| A-05 | Resistivity change driven by nc | 1 | Supported | none | High |
| A-06 | Scalings reflect Dirac character | 2 | Unsupported | Major | High |
| A-07 | Fitted α close to the Dirac value | 2 | Partially Supported | Major | High |
| A-08 | Stated ρ–nc relation at α = −1/3 | 1 | Contradicted | Minor | High |
| A-09 | Two-carrier extraction of nc and µ | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Linearity implies no heating | 1 | Partially Supported | Minor | Medium |
| B-02 | Largest in Bi and falls with x | 2 | Supported | none | High |
| B-03 | Four orders above transition metals | 2 | Supported | none | High |
| B-04 | Negligible Oersted contribution | 1 | Supported | none | High |
| B-05 | s/p test of electro-optic effect | 2 | Cannot Evaluate | Major | High |
| B-06 | Signal is SHE spin accumulation | 2 | Unsupported | Major | Medium |
| C-01 | Resistivity exponent | 2 | Supported | none | Medium |
| C-02 | Mobility exponent | 2 | Supported | none | High |
| C-03 | Log-log fits describe the data | 1 | Partially Supported | Minor | High |
| C-04 | Resistivity accounts for class differences | 2 | Supported | none | Medium |
| D-01 | Ref. 5 model reproduces metal MOKE | 1 | Partially Supported | Minor | High |
| D-02 | Calculation reproduces the x trend | 2 | Partially Supported | Major | High |
| D-03 | Spin diffusion length source | 2 | Contradicted | Minor | Medium |
| D-04 | 18 nm consistent with DP relaxation | 2 | Unsupported | Minor | Medium |
| D-05 | Nearly constant σs(0) | 1 | Supported | none | High |
| D-06 | Small derivative compared with metals | 1 | Partially Supported | Minor | High |
| D-07 | Orbital scaling ruled out | 1 | Supported | none | Medium |
| D-08 | Mechanism cannot be determined | 1 | Supported | none | High |
| E-01 | Exponents accounted for by Dirac electrons | 2 | Partially Supported | Major | High |
| E-02 | Data contrast Dirac with free electrons | 3 | Unsupported | Critical | High |
| E-03 | MOKE characterizes the spin current | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Marui et al. 2023 | full_text | confirmed |
| C-002 | Chi et al. 2022 | full_text | confirmed |
| C-003 | Das Sarma et al. 2015 | full_text | confirmed |
| C-004 | Chi et al. 2020 | full_text | confirmed |
| C-005 | Erratum to Chi et al. 2020 | full_text | confirmed |
| C-006 | Sahin and Flatte 2015 | full_text | confirmed |
| C-007 | Hirose et al. 2021 | full_text | confirmed |
| C-008 | Mahfouzi et al. 2025 | full_text | confirmed |
| C-009 | Zutic et al. 2004 | full_text | confirmed |
| C-010 | Teo et al. 2008 | full_text | confirmed |
| C-011 | Kim et al. 2016 | full_text | confirmed |
| C-012 | Kato et al. 2004 | metadata | unverified |

## Appendix C: Limits of this review

- The published PRB version was not opened; the review is of arXiv v1.
- Cited works were read as arXiv versions (C-005 as the PubMed Central page). Ref. 1 was not opened (publisher 403; no open copy found), so the InGaAs comparison is unverified.
- Refs. 25, 26, 41 and other background references were not read.
- All data values were read from the figures (about ±0.03 decade on log axes); the refits and parabolic-band estimates inherit that error and the stated assumptions. The parabolic estimate holds the optical factor fixed and was not run through the transfer-matrix model.
- The tight-binding and optical calculations were not reproduced. The effect of ls = 2.3 nm is an order-of-magnitude argument, not a computation.
- Phase 7 re-read Figs. 2 and 4 from the embedded images; refitted exponents moved by 0.01 and parabolic-band exponents by up to 0.08.
