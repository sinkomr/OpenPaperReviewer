# Review of "Extinction spectroscopy of a single colloidal perovskite quantum dot coupled to a tunable microcavity"

| | |
|---|---|
| Paper | arXiv:2611.37628v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resonant transmission spectra of one CsPbBr3 quantum dot in a vibrating open fibre microcavity at 10 K. The central observation stands: a dip appears for each line of the exciton doublet, visible in raw spectra, reproducible, with mean unpolarised depth up to 9.5% and 7.1%. The couplings derived from the dip areas agree with the group's earlier emission analysis within about 20% in g at six of eight modes (31% and 45% higher at the other two). The main weakness is the explanation of the trend with mode volume. The cavity loss rate falls as the cavity lengthens almost as fast as the coupling strength, so the mode-volume change alone predicts about a 10% change in cooperativity between the end modes, while extinction changes by a factor of 1.6. The observed trend therefore does not by itself show the expected cavity-QED scaling.

**In plain language.** A single tiny crystal placed between two mirrors blocks a measurable few per cent of the light passing through, and the paper shows this convincingly. It blocks more when the mirrors are closer together. The paper's reason for that is only part of the story, because moving the mirrors also changes other things that should nearly cancel the effect.

## 2. What the paper establishes

- A resonant extinction dip from each fine-structure line of one colloidal dot (C-01, B-01), with depths that recompute from the plotted data (C-02, C-03).
- A simple measurement scheme that uses cavity vibrations and a broadband source; the reviewer's simulation of the paper's model supports the Gaussian reference for moderate offsets (B-02, B-05), and the Lorentzian dip formula is correct (B-04, B-06).
- Extinction is higher at the smallest mode volume than at the largest (D-01).
- A coupling of about 37 ueV and a cooperativity of about 0.2 at the smallest volume (D-04), consistent in scale and trend with emission-based values (D-06; 37 ueV here against about 31.5 ueV from emission at the same mode), so that transmission serves as a quantitative probe at that level (F-01).
- The linewidth arithmetic is right, and X1 is narrower in extinction than in free-space emission (E-01, E-02).
- The priority statement, within its qualifiers (A-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mode-volume dependence is not explained by coupling scaling alone (D-02, D-03)

The dip depth is set by C = 4g^2/[kappa(gamma+gamma*)], not by g alone. g^2 should scale as 1/V. In this cavity kappa scales as 1/p, which the plotted values confirm: Fig. 4b is reproduced to within about 2% at all eight modes from the data of Figs. 3 and S5 with kappa = 106 x 15/p ueV (the paper says kappa was measured per mode but does not list it, so this is inferred). With the paper's mode volumes, and mode orders from ref. [17], C should then change by only 10% from p = 26 to p = 15. The data give a factor of 2.2 in C and 1.6 in extinction. Equivalently, g^2 rises about fourfold while 1/V rises 1.9-fold, so a straight-line fit of g^2 against lambda^3/V has an intercept of -555 ueV^2 instead of passing through zero. The trend also rests on the two end modes: the six in between are flat within error.

![Implied cooperativity against inverse mode volume, with the scaling prediction](figures/cooperativity_vs_volume.png)

*Black: C computed from the g^2 values read from Fig. 4b of Cagnon-Trouche et al., arXiv:2611.37628 (CC BY 4.0), with kappa = 106 x 15/p ueV and linewidth 250 ueV. Red: expected scaling. Redrawn by the reviewer; mode orders from ref. [17].*

The dips and the coupling values are not in doubt. What needs narrowing is the statement that the increase is the signature of, and follows from, the cQED scaling with mode volume. Possible reasons for the steeper rise (position or alignment changing with cavity length, error in V, a low value from the single spectrum at p = 26) are not tested. A table of kappa and V per mode with the predicted C overlaid, and more spectra at long cavity, would resolve it. The earlier emission data also rise faster than 1/V, so the cause may lie in the cavity and not in the extinction method.

## 4. Minor and cosmetic points

- Fig. S6 states the dip depth varies by under 0.2 points out to 6 meV offset; Eq. (S7) with the caption's parameters gives 11.4% to 10.4% (B-07). The figure's legend (11.3% to 11.1%) is reproduced only with a constant background that the paper does not state. The offset-independence statement holds to about 2% only up to about 3 meV (F-02).
- The text derives g from the weak-coupling Eq. (4), but Fig. 4b uses the full area relation; Eq. (4) gives 35.6 ueV where 37 is quoted (D-05).
- Q = 25 000-50 000 does not match kappa = 106 ueV at p = 15, which gives 22 500 (B-03).
- The charge explanation for the narrower extinction lines is untested and only X1 differs significantly (E-03).
- "Spectral diffusion contributes little" drops the +-50 ueV on the reference linewidth, and no spectrometer resolution is given (E-04).
- The 262 and 242 ueV values are averages over spectra, not over modes as worded (E-01).
- Fig. 4b shows the emission values without their uncertainties (D-06).
- Two imported values could not be checked: quantum yield up to 80% (A-05) and 50% indistinguishability (A-07).
- Worth citing: Kukura et al. 2009, non-resonant extinction of single colloidal dots [C-017].
- One raw point in Fig. 2a lies deeper than any point in Fig. 2c, as read from the rendered figure; worth a check (C-02).

## 6. References

Ref. [17] supports the values taken from it, but the paper omits their uncertainties [C-001]. The near-unity and 10% extinction citations support their use. Refs. [10] and [12] could not be read far enough to check the quoted numbers.

## 7. Methods

Sound: raw dips shown before processing, same-spectrum reference, correct input-output algebra, repeated spectra at p = 15. Gaps: kappa(p), V(p), spectrometer resolution and fit ranges not given; no systematic uncertainty on g; no power series or detuned-cavity null; no data or code statement.

## 8. What would settle the open questions

1. (Smallest set for the Major issue) Tabulate p, V and measured kappa; overlay the predicted C(p) on the measured extinction.
2. Repeat spectra at p = 26 and at intermediate modes, with position re-optimised at each.
3. State the spectrometer resolution and deconvolve or bound its effect on widths and depths.
4. Show emission uncertainties in Fig. 4b and give an uncertainty budget for g.
5. Release the Fig. S6 simulation and the fitting code.
6. A power series to show the probe is in the linear regime.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Priority for a colloidal dot | established |
| C-01: A dip for each fine-structure line | established |
| D-01: Extinction grows as mode volume falls | established |
| D-02: Growth attributed to enhanced coupling | established in part |
| D-06: Agreement with emission-based couplings | established |
| F-01: Extinction as a quantitative cQED probe | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Free-space extinction limit | 1 | Supported | none | High |
| A-02 | Tight-focus extinction of order 10% | 1 | Supported | none | High |
| A-03 | Near-unity extinction with cavities | 1 | Supported | none | High |
| A-04 | Priority for a colloidal dot | 2 | Supported | none | Medium |
| A-05 | Quantum yield up to about 80% | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Limited blinking | 1 | Supported | none | Medium |
| A-07 | 50% indistinguishability | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Cross-polarised doublet | 1 | Supported | none | High |
| B-02 | Vibrations sweep the cavity across the lines | 1 | Supported | none | High |
| B-03 | Stated finesse and Q range | 1 | Partially Supported | Minor | High |
| B-04 | Dips halved without polarisation analysis | 1 | Supported | none | Medium |
| B-05 | Gaussian reference | 1 | Supported | none | Medium |
| B-06 | Lorentzian dip with cooperativity | 1 | Supported | none | High |
| B-07 | Offset independence in the full model | 2 | Contradicted | Minor | High |
| C-01 | A dip for each fine-structure line | 2 | Supported | none | High |
| C-02 | Depths at p = 15 | 1 | Supported | none | High |
| C-03 | Reproducibility at p = 15 | 1 | Supported | none | High |
| D-01 | Extinction grows as mode volume falls | 2 | Supported | none | Medium |
| D-02 | Growth attributed to enhanced coupling | 2 | Partially Supported | Major | High |
| D-03 | g squared linear in inverse mode volume | 2 | Partially Supported | Major | Medium |
| D-04 | Coupling and cooperativity at smallest volume | 2 | Supported | none | Medium |
| D-05 | Which expression gives g | 1 | Partially Supported | Minor | High |
| D-06 | Agreement with emission-based couplings | 2 | Supported | none | Medium |
| E-01 | Corrected extinction linewidths | 1 | Supported | none | Medium |
| E-02 | X1 narrower than in PL | 2 | Supported | none | Medium |
| E-03 | Why extinction lines are narrower | 2 | Partially Supported | Minor | Medium |
| E-04 | Little spectral diffusion in extinction | 2 | Partially Supported | Minor | Medium |
| F-01 | Extinction as a quantitative cQED probe | 2 | Supported | none | Medium |
| F-02 | No cavity stabilisation needed | 2 | Partially Supported | Minor | High |
| F-03 | Cavity makes a weak extinction measurable | 1 | Supported | none | Medium |
| F-04 | Far from near-unity regime | 1 | Supported | none | High |
| F-05 | Larger dots raise cooperativity | 1 | Supported | none | Medium |
| F-06 | Cooling would reduce dephasing | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Z. Said et al., Cavity Quantum Electrodynamics with Single Perovskite Quantum Dots: Assessing Rabi Coupling Strength, Pure Dephasing, and Spectral Diffusion, Nano Letters 26, 4815-4821 (2026) | full_text | confirmed |
| C-002 | A. N. Vamivakas et al., Strong extinction of a far-field laser beam by a single quantum dot, Nano Letters 7, 2892 (2007) | full_text | confirmed |
| C-003 | M. K. Tey et al., Strong interaction between light and a single trapped atom without the need for a cavity, Nature Physics 4, 924 (2008) | full_text | confirmed |
| C-004 | M. Pototschnig et al., Controlling the phase of a light beam with a single molecule, Phys. Rev. Lett. 107, 063001 (2011) | full_text | confirmed |
| C-005 | D. Wang et al., Turning a molecule into a coherent two-level quantum system, Nature Physics 15, 483 (2019) | full_text | confirmed |
| C-006 | N. Tomm et al., Realization of a coherent and efficient one-dimensional atom, Phys. Rev. Lett. 133, 083602 (2024) | full_text | confirmed |
| C-007 | N. Codreanu et al., Above-unity coherent cooperativity of tin-vacancy centers in diamond photonic crystal cavities, Phys. Rev. X 16, 021060 (2026) | abstract | confirmed |
| C-008 | K. Köster et al., High-cooperativity coupling and spin-resolved extinction of tin-vacancy centers in a diamond-like microcavity, PRX Quantum 7, 043055 (2026) | abstract | confirmed |
| C-009 | A. Auffèves et al., Controlling the dynamics of a coupled atom-cavity system by pure dephasing, Phys. Rev. B 81, 245419 (2010) | full_text | confirmed |
| C-010 | C. W. Gardiner and M. J. Collett, Input and output in damped quantum systems, Phys. Rev. A 31, 3761 (1985) | abstract | confirmed |
| C-011 | C. G. Gruber et al., High-throughput in situ sizing and quantum yield determination of individual perovskite nanocrystals, Nature Materials 25, 1344 (2026) | abstract | unverified |
| C-012 | A. E. K. Kaplan et al., Hong-Ou-Mandel interference in colloidal CsPbBr3 perovskite nanocrystals, Nature Photonics 17, 775 (2023) | metadata | unverified |
| C-013 | C. Zhu et al., Single-photon superradiance in individual caesium lead halide quantum dots, Nature 626, 535 (2024) | full_text | confirmed |
| C-014 | S. C. Boehme et al., Single-photon superabsorption in CsPbBr3 perovskite quantum dots, Nature Photonics 19, 864 (2025) | full_text | confirmed |
| C-015 | W. Sun et al., Elastic phonon scattering dominates dephasing in weakly confined cesium lead bromide nanocrystals at cryogenic temperatures, Nano Letters 23, 2615 (2023) | abstract | confirmed |
| C-016 | M.-R. Amara et al., Spectral fingerprint of quantum confinement in single CsPbBr3 nanocrystals, Nano Letters 23, 3607 (2023) | abstract | confirmed |
| C-017 | P. Kukura et al., Imaging a single quantum dot when it is dark, Nano Letters 9, 926 (2009) | full_text | confirmed |
| C-018 | G. Zumofen et al., Perfect reflection of light by an oscillating dipole, Phys. Rev. Lett. 101, 180404 (2008) | abstract | confirmed |
| C-019 | G. Rainò et al., Single cesium lead halide perovskite nanocrystals at low temperature, ACS Nano 10, 2485 (2016) | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. [17] was read as arXiv:2503.20411v1; its published text was not opened. The mode orders assigned to the plotted points come from its Fig. S14.
- Refs. [10] (abstract only) and [12] (record only) were not verified. Refs. [13]-[16], [21]-[23] and [27] were checked for existence only; no claim registered here turns on their content.
- Fig. 3 and Fig. S5 values were extracted from the vector figures; Fig. 4b values were read from the image (about +-15 ueV^2). No raw data or code were available.
- The simulations and recomputations are the reviewer's, using the paper's equations and stated parameters.
- The literature search for earlier single-colloidal-dot transmission measurements was not exhaustive.
