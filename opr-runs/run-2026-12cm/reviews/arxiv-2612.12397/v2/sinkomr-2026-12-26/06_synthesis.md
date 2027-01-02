# Review of "Two-Dimensional Nonequilibrium Spin Dynamics at Strong Spin-Orbit Bi/Bi2O3 Interfaces"

| | |
|---|---|
| Paper | arXiv:2612.12397v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports continuous-wave X-band absorption from oxidized bismuth hopper crystals and reads it as two interfacial spin phenomena: a heavily overdamped ferromagnetic resonance and a sweep-rate-dependent depinning transition in a two-dimensional universality class. The traces do show a forward-scan low-field minimum that moves to higher field at faster sweeps, and the plotted power law B_min ∝ V^0.73 can be reproduced from the figure. The larger conclusions are not established. The single most important reason is that the microscopic reading rests on comparisons and estimates that do not hold: the theoretical exponent 3/4 is not that of the named two-dimensional classes, the linewidth does not follow from the paper's own equation, and no control excludes the magnet or the bulk bismuth as the source.

**In plain language.** The authors measured how oxidized bismuth crystals absorb microwaves while a magnetic field is swept. They saw a small dip that depends on how fast and in which direction the field moves. The paper does not yet show that this comes from magnetism in the thin oxide boundary and not from the instrument or the metal itself.

## 2. What the paper establishes

- A forward-scan spectrum with a low-field feature and a smooth rise flattening toward 7000 G (B-01).
- Forward traces have a low-field minimum that the backward traces shown do not (B-05).
- The minimum moves to higher field at faster sweeps (C-01), and the 15 plotted points follow B_min = 0.581 V^0.734; a refit of the digitized figure gives 0.736 ± 0.019 (one sigma) and R² 0.992 (C-03).
- B_min/V is 0.16-0.22 s at the three fastest rates (C-06, in part).
- The algebra of Eq. (3), the Lorentzian-derivative formula and the lock-in lag product are correct (C-11, D-02, A-02).
- The instrument settings are stated, and the backward-scan comparison and rate series are useful tests to have made.

## 3. Main problems

### 3.1 Critical

#### I-1: Orientation data are not shown, and invariance would not localize the signal (B-02, B-03)

No spectrum at a second angle appears. Even if the signal is invariant, an isotropic bulk paramagnet, a polycrystal or a background from the resonator would also be invariant, so invariance does not place the spins at an interface or make them two-dimensional. Needed: overlaid angle series with noise level and empty-rod spectrum, and oxide-stripped or unoxidized crystals.

#### I-2: The theoretical exponent and the universality claim (C-04, C-05)

The text assigns zν = 1/3, hence β = 3/4, to "Model A / quenched Edwards-Wilkinson depinning". These are two different classes. For 2D depinning, simulations tabulated by Le Doussal, Wiese and Chauve (arXiv:cond-mat/0205108) give z = 1.56 ± 0.06 and ν = 0.77 ± 0.04, so β = 1/(1+zν) = 0.45 ± 0.02. For 2D Ising Model A, z = 2.1665 (arXiv:cond-mat/9601059) and ν = 1 (recalled) give 0.32. The cited works that were searched (Bray, Zurek, Polkovnikov) do not give 3/4 for this problem (the values near 0.75 in Bray and Polkovnikov are other exponents, as are the 2D roughness exponent, 0.753, and the velocity exponent, 0.64); Hohenberg and Halperin was read only as an abstract. The measured 0.73 therefore does not confirm a 2D universality class. One exponent from one geometry could not identify a class in any case.

#### I-3: Instrumental and ordinary origins of the low-field signal are not excluded (C-09, A-03)

Only the lock-in time constant is considered. In Fig. 2 (digitized) the backward trace stays above the forward one by 0.09-0.11 gridline units from 200 to 700 G, about five times the noise; at the trace slope this equals about 14 G along the field axis, as large as the quoted dip field. A magnet that lags its set field by about 7 G would give this sign, though a constant lag alone would not make a local minimum. Only the forward sweep starts from rest at 0 G, and the minimum falls about 0.16-0.57 s after that start, so a start-up transient is also possible. These are hypotheses, not demonstrated causes; a standard sample (DPPH) measured in both directions at all rates would test them. No depinning threshold, scaling collapse, magnetometry or control sample is reported, and magnetic hysteresis or metallic-bismuth response are also untested.

#### I-4: The high-field wing is not shown to be a resonance, and the linewidth and damping do not follow (D-01, D-03, D-04, D-05)

The wing is a monotonic rise with no resonance field, and no ferromagnetism is measured. With the paper's inputs (B_infl ≳ 7000 G, B_res > 10^4 G) Eq. (5) gives ΔB ≳ sqrt(3) × 3000 G ≈ 5200 G, not 1.1×10^4 G; the latter needs B_res ≳ 13 350 G. B_res > 10^4 G is itself not derived. A single Lorentzian with B_res = 13 350 G and ΔB = 11 000 G would give a zero-field derivative 0.61 of the 7000 G value, while Fig. 1 has about zero. Broad resonances in metals need both rotating field components and a metallic line shape (arXiv:1808.05436). A free two-component fit to Fig. 1 does prefer a width near 1.0×10^4 G, but with a resonance near 500 G and a misfit of about 2 % of full scale, so it supports neither the paper's B_res nor a resonance. So α ≳ 3.1 and the damping time are not established; for scale, spin pumping into a Cu/Bi2O3 interface gives permalloy damping of 0.014 (arXiv:1601.04292).

An ordinary alternative is the field dependence of the microwave loss of the bulk bismuth, which has large room-temperature magnetoresistance (Yang et al., Science 284, 1335, abstract). The shape B/sqrt(B² + (3500 G)²) fits Fig. 1 to 0.6 % of full scale, better than a two-sided Lorentzian derivative, with or without a dispersive part (about 2 %). This is suggestive only; the anisotropy of single-crystal bismuth would have to be reconciled with the reported invariance.

#### I-5: The microscopic mechanism is not tested (E-03, E-02)

No measurement detects oxygen vacancies, Rashba splitting, exchange interactions, ferromagnetism or pinning anisotropy, and none varies the oxide. The cited interface experiment used Cu/Bi2O3.

### 3.2 Major

#### I-6: The relaxation time holds only for the fastest sweeps (C-06, C-08)

The paper evaluates τ = B_min/V at B_min = 10-15 G (Sec. III), and its Eq. (3) ansatz makes τ depend on field, so 0.18-0.21 s is right there. The abstract and conclusions give it without that condition: in the paper's own Fig. 4, B_min/V falls from 0.57 s at 1 G/s to 0.16 s at 63 G/s (0.22 s at 70 G/s), as V^-0.27 requires. A time this much longer than T1 does not by itself show cooperative or two-dimensional patch dynamics.

#### I-7: The wing is compared over only 0-700 G, and not identically there (B-04)

No backward trace above 700 G is shown. Within 0-700 G the traces agree to about 2 % of the rise but with a systematic offset.

#### I-8: The dip field is not a characteristic value (B-06)

Figs. 3 and 4 put it between 0.6 and 15 G depending on rate, and Fig. 2 reads about 21 ± 8 G. Each value needs its sweep rate.

## 4. Minor and cosmetic points

- Sweep rates are stated as 1-200 G/s; Fig. 4 ends near 70 G/s (A-04).
- The lag is said to vanish at 1 G/s; Fig. 4 has B_min = 0.57 G there (C-02).
- "Eight to ten orders" slower than T1 is 5.3 to 8.3 orders (C-07).
- Oxide phase and thickness are not measured (A-01).
- The explanation of the missing backward dip and the temperature-invariance statement are untested (C-10, C-12).
- Reference [5] could not be read (E-01); [10] was not found as printed and [9] has a different title (E-04); [4] concerns Cu/Bi2O3 (E-05).
- Figs. 1-3 have no y-axis labels; Fig. 3 has no legend or rates.
- The smallest B_min values are below the 1 G modulation amplitude.
- Subscripts in Eq. (3) and in "V_β" are mistypeset.

## 6. References

[4] supports its use only in part (Cu, not Bi, is the metal). [8] and [9] support LFMA as a low-field probe, from abstracts; neither abstract mentions sweep rate. [10] could not be located: the printed volume and page hold an unrelated article. [13] and [14] do not give the exponent attributed to them; [12] was read only as an abstract. [5] and [15] could not be read.

## 7. Methods

Settings for the spectrometer are reported, which is sound. Missing are: background and control spectra; a field-lag test; the rule for locating B_min and its uncertainty; any structural, chemical or magnetic characterization; the number of crystals; y-axis units; deposited data.

## 8. What would settle the open questions

The smallest set that would resolve the Critical findings is items 1-3.

1. Repeat the direction and rate series on a standard sample, the empty rod and unoxidized bismuth, with an independent field reading and scans through negative fields.
2. Extend the field (or use higher frequency) until the absorption derivative turns over, forward and backward, and fit a metallic line shape.
3. Magnetometry and XPS/XRD on the measured crystals, with oxide removal and regrowth.
4. Publish the angle series and the table of rates and B_min with repeats.
5. A field-step measurement of the absorption against time to define a relaxation time.
6. Temperature dependence, and a prediction from a named model with its published exponents.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: orientation independence | not established |
| B-03: quasi-2D interfacial confinement | not established |
| B-04: nonhysteretic wing | established in part |
| B-05: dip only on forward scan | established |
| B-06: B_min ≈ 10-15 G | established in part |
| C-03: power law, β = 0.73 | established |
| C-04: theoretical β = 3/4 | contradicted |
| C-05: 2D universality confirmed | not established |
| C-06: τ ≈ 0.18-0.21 s | established in part |
| C-09: depinning transition | not established |
| D-01: broad FMR | not established |
| D-03: ΔB ≳ 1.1×10^4 G | contradicted |
| D-04: α > 1 | not established |
| E-03: Rashba and vacancy spins govern both | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | conformal Bi2O3 overlayer | 1 | Partially Supported | Minor | Medium |
| A-02 | lock-in lag estimate | 1 | Supported | none | High |
| A-03 | artifacts excluded | 3 | Unsupported | Major | High |
| A-04 | rates 1-200 G/s | 1 | Contradicted | Minor | High |
| B-01 | spectrum shape | 1 | Supported | none | High |
| B-02 | orientation independence | 2 | Unsupported | Critical | High |
| B-03 | quasi-2D confinement | 3 | Unsupported | Critical | High |
| B-04 | nonhysteretic wing | 2 | Partially Supported | Major | High |
| B-05 | forward-only dip | 2 | Supported | none | Medium |
| B-06 | B_min 10-15 G | 2 | Partially Supported | Major | High |
| C-01 | dip shifts with rate | 2 | Supported | none | High |
| C-02 | lag vanishes at 1 G/s | 2 | Contradicted | Minor | High |
| C-03 | power-law fit | 2 | Supported | none | High |
| C-04 | theory β = 3/4 | 2 | Contradicted | Critical | High |
| C-05 | 2D universality | 3 | Unsupported | Critical | High |
| C-06 | τ 0.18-0.21 s | 3 | Partially Supported | Major | High |
| C-07 | 8-10 orders vs T1 | 1 | Contradicted | Minor | High |
| C-08 | cooperative patches | 3 | Unsupported | Major | High |
| C-09 | depinning transition | 3 | Unsupported | Critical | High |
| C-10 | backward-scan explanation | 2 | Unsupported | Minor | Medium |
| C-11 | Eq. (3) | 1 | Supported | none | High |
| C-12 | temperature invariance | 2 | Unsupported | Minor | Medium |
| D-01 | wing is FMR | 3 | Unsupported | Critical | High |
| D-02 | Lorentzian formula | 1 | Supported | none | High |
| D-03 | ΔB ≳ 1.1×10^4 G | 3 | Contradicted | Critical | High |
| D-04 | α > 1 | 3 | Unsupported | Critical | High |
| D-05 | damping time | 3 | Unsupported | Major | High |
| E-01 | RTFM from [5] | 2 | Cannot Evaluate | Minor | Low |
| E-02 | oxygen vacancies | 2 | Unsupported | Major | High |
| E-03 | Rashba and vacancies govern | 3 | Unsupported | Critical | High |
| E-04 | LFMA references | 1 | Partially Supported | Minor | Medium |
| E-05 | Rashba to Bi electrons | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Le Doussal, K. J. Wiese, P. Chauve, 2-loop functional renormalization group theory of the depinning transition, Phys. Rev. B 66, 174201 (2002) | full_text | confirmed |
| C-002 | M. P. Nightingale, H. W. J. Blöte, The dynamic exponent of the two-dimensional Ising model and Monte Carlo computation of the sub-dominant eigenvalue of the stochastic matrix, Phys. Rev. Lett. 76, 4548 (1996) | full_text | confirmed |
| C-003 | A. J. Bray, Theory of phase-ordering kinetics, Adv. Phys. 43, 357 (1994) | full_text | confirmed |
| C-004 | A. Polkovnikov, Universal adiabatic dynamics in the vicinity of a quantum critical point, Phys. Rev. B 72, 161201 (2005) | full_text | confirmed |
| C-005 | W. H. Zurek, Cosmological experiments in condensed matter systems, Phys. Rep. 276, 177 (1996) | full_text | confirmed |
| C-006 | P. C. Hohenberg, B. I. Halperin, Theory of dynamic critical phenomena, Rev. Mod. Phys. 49, 435 (1977) | abstract | confirmed |
| C-007 | S. Karube, K. Kondou, Y. Otani, Experimental observation of spin-to-charge current conversion at non-magnetic metal/Bi2O3 interfaces, Appl. Phys. Express 9, 033001 (2016) | full_text | confirmed |
| C-008 | D. C. Johnston, Dysonian electron-spin-resonance spectra of local magnetic moments in metals, arXiv (2018) | full_text | confirmed |
| C-009 | F. Y. Yang, K. Liu, K. Hong, D. H. Reich, P. C. Searson, C. L. Chien, Large magnetoresistance of electrodeposited single-crystal bismuth thin films, Science 284, 1335 (1999) | abstract | confirmed |
| C-010 | R. R. Rakhimov, H. R. Ries, D. E. Jones, L. B. Glebov, L. N. Glebova, Microwave response near zero magnetic field in transition-metal-doped silicate glasses, Appl. Phys. Lett. 76, 751 (2000) | abstract | confirmed |
| C-011 | H. Montiel, G. Alvarez, I. Betancourt, R. Zamorano, R. Valenzuela, Correlations between low-field microwave absorption and magnetoimpedance in Co-based amorphous ribbons, Appl. Phys. Lett. 86, 072503 (2005) | abstract | confirmed |
| C-012 | M. Gafurov, T. Biktagirov, G. Mamin, S. Orlinskii, A DFT, X- and W-band EPR and ENDOR study of nitrogen-centered species in (nano)hydroxyapatite, Appl. Magn. Reson. 45, 1189 (2014) | metadata | unverified |
| C-013 | Iu. G. Morozov, O. V. Belousova, M. V. Kuznetsov, Room-temperature ferromagnetism in Bi-Bi2O3 nanocomposite particles, J. Mater. Sci.: Mater. Electron. 35, 1651 (2024) | metadata | unverified |
| C-014 | J. M. D. Coey, M. Venkatesan, C. B. Fitzgerald, Donor impurity band exchange in dilute ferromagnetic oxides, Nat. Mater. 4, 173 (2005) | metadata | unverified |
| C-015 | G. A. Milan et al., Bismuth crystals: preparation and measurement of thermal and electrical properties, J. Chem. Educ. 90, 1675 (2013) | abstract | confirmed |
| C-016 | A. Rosso, A. K. Hartmann, W. Krauth, Depinning of elastic manifolds, Phys. Rev. E 67, 021602 (2003) | full_text | confirmed |
| C-017 | A. Manchon, H. C. Koo, J. Nitta, S. M. Frolov, R. A. Duine, New perspectives for Rashba spin-orbit coupling, Nat. Mater. 14, 871 (2015) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data; values from figures were digitized from embedded images, and Figs. 1-3 have no y units.
- [5] and [15] were not read; [12] only as abstract; Tsai et al. (second part of [4]) not opened; [1], [3], [6], [7] checked only as records; [2] only searched for a Bi/Bi2O3 case.
- The open copy of [8] was blocked by the session's network settings.
- Preprint versions were read for [13], [14] and the review's own theory sources.
- The bismuth resistivity used for the skin depth and the 2D Ising ν = 1 are recalled, not checked.
