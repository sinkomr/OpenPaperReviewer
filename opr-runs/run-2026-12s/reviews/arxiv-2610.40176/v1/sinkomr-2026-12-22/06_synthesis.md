# Review of "Cage-related crystal-field effects in the paramagnetic range of PrB6"

| | |
|---|---|
| Paper | arXiv:2610.40176, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports new heat-capacity, susceptibility and thermal-expansion data on PrB6 and argues that the Γ5 crystal-field triplet is split dynamically by the motion of Pr inside its boron cage. The data support two clear observations: the magnetic entropy just above TN is close to R ln 2 rather than R ln 3, and the thermal expansion is strongly enhanced below about 20 K compared with LaB6. The susceptibility falls a few percent below the crystal-field plus mean-field curve. What the paper does not establish is that a cage splitting, rather than short-range magnetic or quadrupolar correlations, causes these. The arguments against correlations are weak, and one of the paper's own cited sources reports PrB6 magnetic fluctuations persisting to about 3TN.

**In plain language.** The measurements show that PrB6 behaves oddly well above the temperature where its magnetism orders. The authors suggest this is because the praseodymium atom moves around inside its cage. That is a reasonable idea, but another ordinary explanation (the magnetic moments starting to line up locally before they order) has not been ruled out.

## 2. What the paper establishes

- **Entropy deficit (C-04).** Smag = 5.85 J/(K mol) just above TN against R ln 2 = 5.76 and R ln 3 = 9.13. The reviewer checked that this survives anchoring the curve from above and changing the phonon parameter (about 5.9-6.5 J/(K mol); 6.8 with the baseline that overshoots the data).
- **Expansion anomaly (E-01)**, measured with a LaB6 reference in the same cell, raw derivatives shown.
- **Latent heats (B-02, B-03)** with the raw pulses shown and the weakness of the T* value stated.
- **Lattice model (B-01, C-01, C-02).** The reviewer's own summation of Eqs. 3-6 reproduces the Fig. 1 baselines and the 10.9 and 11.5 meV estimates; a CEF calculation reproduces the curves of Figs. 4 and 5.
- **Grueneisen values (E-03)** and the negligible role of excited CEF levels below 50 K (F-04); the distributed-field model as a possibility (F-08); the CeB6 precedent (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Short-range correlations are not excluded, so the cage splitting is not identified (F-01, F-03, F-06, D-02, D-03)

The paper infers a splitting of Γ5 from reduced entropy and susceptibility. Antiferromagnetic or quadrupolar short-range correlations would reduce both, and θ = -31.5 K is 4.7 times TN. The argument that correlations are too short-ranged to act above 3TN rests on a 15 Å length in Pr0.8Ce0.2B6; the same passage of that source says 11B NMR had detected fluctuations in PrB6 up to about 3TN (C-002). The paper also notes that a first-order transition brings no critical divergence and that the anomalies develop together; neither excludes short-range correlations. The 2016 neutron study cited for a broadened ground state analyses its data in terms of short-range correlation domains (abstract only, C-001). The susceptibility departure starts near 14-15 K, not 20 K, reaches about 9 percent at TN, and contradicts the single-ion mean-field model, not a magnetic Γ5 ground state. **Resolve:** entropy and χ per Pr in dilute Pr(x)La(1-x)B6 (a single-ion cage effect survives dilution, correlations do not), or diffuse neutron scattering in PrB6 from TN to 30 K.

#### I-2: "Consistent with the centrifugal Jahn-Teller effect" has no predicted sign or size (F-02)

No calculation for PrB6 is given and the CeB6 model cannot produce an expansion anomaly (p. 24). The theory paper cited as the mechanism's basis states that the sign and magnitude of the coupling to volume strain cannot be guessed (C-003); it expects an anomaly for a large enough coupling, which allows the observation without testing the mechanism. The observation is that the lattice contracts on cooling more than LaB6 does, so the needed sign should be stated and derived. **Resolve:** a predicted α(T) from the extended model.

#### I-3: GdB6 is not a null for correlation effects (F-07)

GdB6 α decreases smoothly on cooling, as the paper says, but is 5, 3 and 2.5 times LaB6 at about 15, 30 and 39 K (Figs. 6, 8). Its excess at 30 K (about 1.7e-6 K^-1) is larger than PrB6's excess at 10 K (about 6e-7) and comparable with it at 7.5 K (about 2e-6). Exchange, magnetoelastic coupling, rattling energy and orbital moment all differ, and the GdB6 sample is not described. **Resolve:** dilution in Pr(x)La(1-x)B6, or an estimate of correlation striction for PrB6 from pressure data.

#### I-4: The entropy above about 20 K depends on a baseline tuned on the same data (C-03, C-05, C-06)

ħω0 = 12.1 meV is chosen so the baseline does not overshoot the PrB6 data above 25 K. The baseline entropy between 6.8 and 30 K is 2.15, 2.44 and 2.78 J/(K mol) for 12.1, 11.5 and 10.9 meV (reviewer's calculation; the last overshoots the data). So agreement with the CEF scheme above 30 K is largely by construction, and "in excess of 30 K" is not resolved: the curve levels off near 20-25 K and stays 0.3 J/(K mol) short of R ln 3. **Resolve:** Smag over a range of ħω0, or an independent phonon determination.

## 4. Minor and cosmetic points

- A-02: the abstract of Ref. 16 reads the low-energy response as short-range correlation, which the introduction does not mention.
- B-04: L*/T* = 1.2/4.7 = 0.26 ± 0.09, not 0.27 ± 0.07 J/(K mol); Fig. 3 shows 0.24.
- E-02: "three orders of magnitude" is about two (70-130) just above TN; LaB6 α is noise there.
- D-01: agreement with Ref. 17 could not be checked (source not reached).
- T* = 4.7 K differs from 3.9 K quoted on p. 5 and from about 4.2-4.5 K in Refs. 29, 9 (C-002, C-007); not discussed.
- p. 9 says "CeB6 magnetic entropy" where PrB6 is meant; Fig. 2 caption labels both heats Qe; Fig. 1 inset has no vertical labels; p. 13 gives γe units without K^2.
- No data or code availability statement; no uncertainty on χ1 or α.

## 6. References

Ref. 13 and Ref. 28 support their use. Ref. 2 supports the mechanism qualitatively but fixes no sign for the volume effect. Ref. 29 is quoted correctly for the 15 Å length, but its own report of PrB6 fluctuations up to about 3TN does not support setting correlations aside. Ref. 16 (abstract only) reads the data differently from the paper's use. Ref. 12, the source of the level scheme, was not read, nor were Refs. 14, 15 and 17.

## 7. Methods

Sound: matched Cu-Be reference and LaB6 control in dilatometry; raw derivatives and raw heat pulses shown; a transparent, reproducible phonon model; susceptibility matching the CEF curve from 17 to 120 K. Gaps: baseline sensitivity not shown; no error basis for latent heats beyond an estimate; no uncertainty on χ1 while the effect is under 9 percent; one crystal; GdB6 as an uncontrolled comparison.

## 8. What would settle the open questions

1. Dilution series Pr(x)La(1-x)B6: entropy, χ and α per Pr (I-1, I-3).
2. A quantitative distributed-CEF prediction of Smag, χ and α, including sign, set against a short-range-correlation estimate (I-1, I-2).
3. Diffuse or quasielastic neutron scattering versus Q and T in PrB6 (I-1).
4. Baseline sensitivity band for Smag (I-4).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: detailed determination of the magnetic entropy | established in part |
| C-04: doublet-like entropy just above TN | established |
| C-05: more than 30 K needed to reach R ln 3 | established in part |
| D-03: susceptibility as further evidence of splitting | established in part |
| E-01: large expansion anomaly below 20 K | established |
| F-01: data strongly suggest a dynamical splitting | established in part |
| F-02: consistent with centrifugal Jahn-Teller effect | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CeB6 entropy precedent | 1 | Supported | | High |
| A-02 | Quasi-elastic width shows broadened ground state | 2 | Partially Supported | Minor | Medium |
| B-01 | LaB6 is not a direct background | 1 | Supported | | High |
| B-02 | LN = 3.3 J/mol | 2 | Supported | | Medium |
| B-03 | L* = 1.2 J/mol | 2 | Supported | | Medium |
| B-04 | ΔS* = 0.27 ± 0.07 | 1 | Contradicted | Minor | High |
| C-01 | LaB6 fit parameters | 1 | Supported | | High |
| C-02 | INS-based ħω0 estimates | 1 | Supported | | High |
| C-03 | Detailed entropy determination | 2 | Partially Supported | Major | Medium |
| C-04 | Doublet-like entropy above TN | 2 | Supported | | High |
| C-05 | Over 30 K needed for R ln 3 | 2 | Partially Supported | Major | Medium |
| C-06 | Consistent with CEF above 30 K | 2 | Partially Supported | Major | Medium |
| D-01 | Agrees with Ref. 17 | 1 | Cannot Evaluate | Minor | Low |
| D-02 | Departure contradicts magnetic Γ5 | 2 | Partially Supported | Major | High |
| D-03 | Non-magnetic-like χ as evidence | 3 | Partially Supported | Major | High |
| E-01 | Large expansion anomaly | 1 | Supported | | High |
| E-02 | Three orders of magnitude | 1 | Partially Supported | Minor | High |
| E-03 | Grueneisen parameters | 2 | Supported | | Medium |
| F-01 | Dynamical splitting | 3 | Partially Supported | Major | Medium |
| F-02 | Centrifugal Jahn-Teller | 3 | Partially Supported | Major | Medium |
| F-03 | Correlations too short-ranged | 2 | Unsupported | Major | Medium |
| F-04 | CEF levels cannot cause anomaly | 1 | Supported | | Medium |
| F-05 | GdB6 resembles LaB6 | 2 | Supported | | Medium |
| F-06 | Hard to ascribe to correlations | 2 | Unsupported | Major | Medium |
| F-07 | GdB6 favours CEF origin | 2 | Unsupported | Major | Medium |
| F-08 | Distributed-CEF model could account | 2 | Supported | | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lazukov et al., Phys. Met. Metallogr. 117, 460 (2016), doi:10.1134/S0031918X16050136 | abstract | confirmed |
| C-002 | Mignot et al., Phys. Rev. B 78, 014415 (2008), doi:10.1103/PhysRevB.78.014415, read at https://arxiv.org/pdf/0807.3689 | full text | confirmed |
| C-003 | Amara, Phys. Rev. B 99, 174405 (2019), doi:10.1103/PhysRevB.99.174405, https://arxiv.org/pdf/1812.08722 | full text | confirmed |
| C-004 | Amara et al., Phys. Rev. B 101, 094411 (2020), doi:10.1103/PhysRevB.101.094411, https://arxiv.org/pdf/1907.05775 | full text | confirmed |
| C-005 | Amara et al., J. Phys.: Condens. Matter 37, 205404 (2025), doi:10.1088/1361-648X/adcbfb | full text | confirmed |
| C-006 | Burlet et al., J. Phys. Colloques 49, C8-459 (1988), doi:10.1051/jphyscol:19888211 ("PrB6 orders at TN=6.9 K in an incommensurate double-k structure. At TIC= 3.9 K a lock-in transition…") | abstract | confirmed |
| C-007 | Walker et al., Phys. Rev. B 79, 054402 (2009), doi:10.1103/PhysRevB.79.054402 ("a structural distortion associated with the incommensurate to commensurate magnetic phase transition at T=4.5 K") | abstract | confirmed |
| C-008 | Kuechler et al., Rev. Sci. Instrum. 83, 095102 (2012), doi:10.1063/1.4748864 ("We describe the design, construction, calibration, and two different applications of a miniature capacitance dilatometer.") | abstract | confirmed |
| C-009 | Loewenhaupt and Prager, Z. Phys. B 62, 195 (1986), doi:10.1007/BF01323430 | metadata | unverified |
| C-010 | Morin, Kunii, Kasuya, J. Magn. Magn. Mater. 96, 145 (1991), doi:10.1016/0304-8853(91)90622-H | metadata | unverified |
| C-011 | Lashley et al., Cryogenics 43, 369 (2003), doi:10.1016/S0011-2275(03)00092-4 (checklist benchmark) | metadata | unverified |

## Appendix C: Limits of this review

- Full texts not reached: Refs. 9, 12, 14, 15, 16, 17, 19; several publisher and repository hosts were blocked by the session's network settings. Ref. 16 and Ref. 9, 19 were read as abstracts only.
- Refs. 5, 30, 31 were not confirmed by the record check.
- No raw data are available; plotted values were read by eye from 300-600 dpi renders.
- The reviewer's numerical checks (phonon sum, CEF diagonalisation) use the paper's parameters and do not test the input literature values.
- No person has checked this review.
