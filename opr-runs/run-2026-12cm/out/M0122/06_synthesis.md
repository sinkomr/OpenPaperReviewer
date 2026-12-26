# Review of "Bond-resolved lattice dynamics across the α→ω→β structural transitions of zirconium probed by EXAFS"

| | |
|---|---|
| Paper | arXiv:2612.29825, v1 |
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

The paper reports Zr K-edge EXAFS from 10 to 295 K at ambient pressure and from 2 to 50 GPa at 295 K, and reads three kinds of bond dynamics from it: softening and a local precursor in α, a flat bond stiffness in ω and stiffening in β. The ambient-pressure Einstein temperatures and the measured pressure trends of the first-shell disorder hold up, including the rise of σ² in α above 6 GPa and its fall in β. The interpretation as bond softening, and the flat ω "stiffness", are weaker than written: at a single temperature σ² cannot be split into static and thermal parts, and the paper itself proposes static-like disorder near the transition. The 2.3% bond-length anomaly comes from one spectrum fitted with a model the text says does not describe the distribution fully. The conclusion that the machine-learned potential reproduces phase stability conflicts with the paper's own simulation results.

**In plain language.** The authors squeezed zirconium and watched how far neighbouring atoms sit from each other and how much those distances jitter. The measurements show clear changes as the metal changes crystal form. Whether the extra jitter just before the first change means weaker bonds, or a patchy, partly rearranged solid, is not settled by these data. One computer model is described as getting the sequence of crystal forms right, but the paper's own numbers show it does not.

## 2. What the paper establishes

- Ambient pressure: both shells follow correlated Einstein curves over eleven temperatures (B-01), with a ratio-method cross-check (B-02, to within a few kelvin) and the 295 K reference point on the curve (B-04). A temperature series analysed two ways is a sound measurement.
- The spectra change abruptly at the two transitions, consistent with published diffraction (A-02, A-03).
- The first-shell σ² rises in α above 6 GPa, stays flat or rises in ω and falls in β (D-05, F-06), and the ratio method, which needs no structural model, shows the α amplitude anomaly (C-06) and the ω trend (D-07).
- Fits with the geometry fixed to the equation of state and with a free distance agree except near the α→ω transition (D-08), and the low-pressure DAC data agree with the ambient value (D-01).
- The MACE-MPA-0 molecular dynamics gives σ² of the right size: within about 35% after the one-point scaling and 40% without it (E-05).
- The EAM potential describes the ambient temperature dependence to 14-20% (E-01); MACE-MPA-0 does not reproduce the ω trend (E-07) and does reproduce the direction of the β stiffening (E-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: One temperature cannot separate softening from disorder (D-02, D-03, D-04)

The paper converts each 295 K σ² into an Einstein temperature. That assigns all of σ² to vibration. The same text calls the α distribution "broader than Gaussian or multimodal" and proposes nanoscale displaced regions. The vibrational part is normally singled out by temperature dependence [C-008]. The α softening, the γE = −1.9(6) and the conclusion that ω bonds do not stiffen all depend on the static part not changing.

Scale (this review's estimate, Einstein relation with μ = 45.61 u): normal stiffening of ω with γ = 2.1 would take σ² from 0.0080 to 0.0062 Å² by 31.6 GPa; 0.0087 Å² is measured. A static contribution growing by 0.0025 Å² would hide normal stiffening. For α, a refit of the plotted points gives γ = −1.89 ± 0.37 with all four and −1.3 ± 0.5 without the 13.8 GPa point. A softening Raman mode in α-Zr reported in 1997 [C-004] makes some real softening plausible; it does not fix its size. What would resolve it: σ²(T) at fixed pressure near 10-14 GPa and in ω.

#### I-2: The precursor and the 2.3% bond anomaly (A-04, C-04, F-01)

The longer bond, the larger σ² and the negative ratio intercept at 13.8 GPa are real departures from a compressed α lattice. Three things limit the reading as a single-phase precursor. The linear combination that "cannot" fit the spectrum (R = 0.20) gives no limit on how much ω is present. The 2.3% is from a one-shift fit to a distribution the text says is not Gaussian, and its ±0.16% is statistical. Earlier work on 99.9+ Zr in neon found the transition at 11 GPa [C-003], so 13.8 GPa may be inside the transition for this sample, whose purity is not stated. Simple α+ω mixing is an unlikely source of the full 2.3% (the ω mean first-shell distance is close to the α one; C-04), which points towards a disordered state, though a one-shift fit to a mixture need not return the true mean. In the authors' favour, diffraction in quasi-hydrostatic conditions puts α→ω at 17 GPa [C-001]. What would resolve it: a detection limit for ω, a fit with cumulants or two distances, XRD and EXAFS on one loading with fine pressure steps, and a second sample.

#### I-3: The β second-shell comparison (D-06)

γ ≈ 3.5 is given without uncertainty. A fit to the four plotted points gives 3.3 ± 1.6, against 1.8 ± 0.7 for the first shell. The second-shell σ² falls further in absolute terms, but the difference is only about one standard error, so "decreases even faster" is not established.

#### I-4: What the machine-learned potential reproduces (E-04, E-06, E-10)

The Conclusions say MACE-MPA-0 "reproduces the phase stability". Section III E says its enthalpies keep ω below β to 50 GPa, so the potential lacks the drive for the ω→β transition that is observed at about 35 GPa. (It favours ω over α above about 10 GPa, which is near observed onsets, though above the 2-3 GPa equilibrium boundary the paper quotes.) What is shown is that the three structures survive 2-ps MD runs; the σ² rescaling cannot affect stability. The size of σ² is reproduced reasonably (E-05). The "sign of the α softening" comes from a +7% MD change with no statistical error, while harmonic phonons of the same potential give −22%. Free-energy boundaries and MD error bars would settle these.

#### I-5: The EAM result cannot be checked (E-03)

The imaginary phonons and Monte Carlo collapse are only in the Supplemental Material, which was not available.

## 4. Minor and cosmetic points

- B-02: the ratio and FEFF values of the first-shell θE differ by 6 K with 1-2 K errors.
- B-03: third cumulant not shown.
- C-01: |δRloc| < 0.02% is tighter than the ±0.12% error bars in Fig. 4c.
- C-03: positive skew shortens apparent distances and cannot give the positive β offset; the perpendicular MSRD is not discussed.
- C-05: 9% in volume is compared with 1% in length; the lattice length change is 3.2%.
- E-02: MACE/1.93 is about 20% below the data at 10-40 K (Fig. 3a), so it does not describe the full temperature dependence.
- E-09, F-03: enthalpies and phonons not available.
- F-02, F-04: hypotheses without a test.
- F-05: the soft-shear assignment is consistent with, not shown by, the second-shell σ².
- F-07: Raman phonon data under pressure [C-004] exist and are not cited.
- F-09: an erratum to the EOS source appeared in May 2026 [C-010, record only; content not seen]. Check whether the parameters used changed.
- F-10: the statement attributed to Ref. [4] could not be checked from its abstract.
- F-12: the Fig. 1b legend says "Ref. 2" where the caption gives Ref. [4].
- Not stated: sample purity, pressure uncertainty, MD cell size.

## 6. References

Refs. [8] and [25] support their use in part (the MSRD treatment; softening in a related model); [4] supports the transition pressures but its EOS parameters and one attributed statement could not be read; [6] supports the onset and millisecond kinetics; [7] supports the bcc mechanism at ambient pressure and 1300 K; [9] was read as an abstract only; [5] could not be opened.

## 7. Methods

Sound: the ambient temperature series, the two independent analyses, the paired EOS-fixed and free-distance fits, neon medium and glitch-free anvils as described. Gaps: static against thermal disorder, the fit model near the transition, purity and replication, simulation corrections and errors, and the missing supplement.

## 8. What would settle the open questions

1. σ²(T) at two or more temperatures at fixed pressure in α near 10-14 GPa and in ω (smallest set for I-1).
2. XRD plus EXAFS on one loading with fine steps from 8 to 16 GPa, unloading, known purity (I-2).
3. Detection limit for ω; two-distance or cumulant fits (I-2).
4. Free-energy phase boundaries and MD uncertainties for MACE-MPA-0 (I-4).
5. Uncertainty on the second-shell γ (I-3).
6. Supplement with fitted tables and EAM phonons (I-5); check of the EOS against the erratum.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: ω not detected at 13.8 GPa | established in part |
| B-01: ambient Einstein temperatures | established |
| C-04: 2.3% longer first-shell bond | established in part |
| D-02: α bonds soften above 6 GPa | established in part |
| D-04: ω stiffness pressure independent | established in part |
| D-05: β first shell stiffens | established |
| D-06: β second shell γ ≈ 3.5 | established in part |
| E-03: EAM fails for ω and β | not established |
| E-04: MACE keeps all three structures | established in part |
| E-05: MACE σ² magnitude | established |
| E-06: MACE sign of softening | established in part |
| E-07: MACE misses ω trend | established |
| F-01: local precursor before α→ω | established in part |
| F-06: distinct bond-level fingerprints | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | thermal damping of first shell | 1 | Supported |  | High |
| A-02 | bcc peak appears | 1 | Supported |  | High |
| A-03 | ω fraction and ω-β bracket | 1 | Supported |  | Medium |
| A-04 | ω not detected at 13.8 GPa | 2 | Partially Supported | Major | Medium |
| B-01 | ambient Einstein temperatures | 2 | Supported |  | High |
| B-02 | ratio-method cross-check | 1 | Partially Supported | Minor | High |
| B-03 | third cumulant | 1 | Cannot Evaluate | Minor | Low |
| B-04 | 295 K foil on the curve | 1 | Supported |  | Medium |
| C-01 | local and lattice volume agree | 1 | Partially Supported | Minor | High |
| C-02 | offsets in ω and β | 1 | Supported |  | Medium |
| C-03 | origin of the offsets | 1 | Unsupported | Minor | Medium |
| C-04 | 2.3% longer first-shell bond | 3 | Partially Supported | Major | Medium |
| C-05 | 9% volume against 1% bond | 1 | Partially Supported | Minor | High |
| C-06 | ratio-method intercept | 2 | Supported |  | Medium |
| D-01 | DAC against ambient value | 1 | Supported |  | High |
| D-02 | α bonds soften above 6 GPa | 2 | Partially Supported | Major | Medium |
| D-03 | negative α bond Grüneisen | 2 | Partially Supported | Major | Medium |
| D-04 | ω stiffness pressure independent | 2 | Partially Supported | Major | Medium |
| D-05 | β first shell stiffens | 2 | Supported |  | Medium |
| D-06 | β second shell γ ≈ 3.5 | 2 | Partially Supported | Major | Medium |
| D-07 | ratio-method ω trend | 1 | Supported |  | Medium |
| D-08 | fit variants agree | 1 | Supported |  | High |
| E-01 | EAM at ambient pressure | 1 | Supported |  | High |
| E-02 | one factor for MACE | 2 | Partially Supported | Minor | High |
| E-03 | EAM fails for ω and β | 2 | Cannot Evaluate | Major | Low |
| E-04 | MACE keeps all three structures | 2 | Partially Supported | Major | High |
| E-10 | MACE reproduces phase stability | 2 | Contradicted | Major | Medium |
| E-05 | MACE σ² magnitude | 2 | Supported |  | Medium |
| E-06 | MACE sign of softening | 2 | Partially Supported | Major | Medium |
| E-07 | MACE misses ω trend | 1 | Supported |  | Medium |
| E-08 | MD β stiffening | 1 | Supported |  | Medium |
| E-09 | MACE enthalpies | 1 | Cannot Evaluate | Minor | Low |
| F-01 | local precursor before α→ω | 3 | Partially Supported | Major | Medium |
| F-02 | precursor explains scatter | 2 | Unsupported | Minor | Medium |
| F-03 | MACE phonons support precursor | 2 | Cannot Evaluate | Minor | Low |
| F-04 | mode softening explains ω | 2 | Unsupported | Minor | Medium |
| F-05 | second shell and soft shear | 1 | Partially Supported | Minor | Medium |
| F-06 | distinct bond-level fingerprints | 2 | Supported |  | Medium |
| F-07 | prior data only structural | 1 | Partially Supported | Minor | Medium |
| F-08 | onset range from literature | 1 | Supported |  | Medium |
| F-09 | EOS anchoring | 1 | Partially Supported | Minor | Medium |
| F-10 | TDEP prediction in Ref. 4 | 1 | Cannot Evaluate | Minor | Low |
| F-11 | applicable to other metals | 1 | Supported |  | Medium |
| F-12 | legend cites wrong reference | 1 | Contradicted | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Anzellini, F. Bottin, J. Bouchet, A. Dewaele, Phase transitions and equation of state of zirconium under high pressure, Phys. Rev. B 102, 184105 (2020) | abstract | confirmed |
| C-002 | J. Zhang et al., Experimental constraints on the phase diagram of elemental zirconium, J. Phys. Chem. Solids 66, 1213 (2005) | metadata | unverified |
| C-003 | A. Dewaele et al., The α→ω phase transformation in zirconium followed with ms-scale time-resolved X-ray absorption spectroscopy, High Press. Res. 36, 237 (2016) | abstract | confirmed |
| C-004 | H. Olijnyk, A. P. Jephcoat, Effect of pressure on Raman phonons in zirconium metal, Phys. Rev. B 56, 10751 (1997) | abstract | confirmed |
| C-005 | O. Hellman, I. A. Abrikosov, S. I. Simak, Lattice dynamics of anharmonic solids from first principles, Phys. Rev. B 84, 180301(R) (2011) | full_text | confirmed |
| C-006 | B. Deng et al., Systematic softening in universal machine learning interatomic potentials, npj Comput. Mater. 11, 9 (2025) | full_text | confirmed |
| C-007 | G. Dalba, P. Fornasini, EXAFS Debye-Waller factor and thermal vibrations of crystals, J. Synchrotron Rad. 4, 243 (1997) | abstract | corrected |
| C-008 | P. Fornasini, R. Grisenti, On EXAFS Debye-Waller factor and recent advances, J. Synchrotron Rad. 22, 1242 (2015) | abstract | confirmed |
| C-009 | M. I. Mendelev, G. J. Ackland, Development of an interatomic potential for the simulation of phase transformations in zirconium, Philos. Mag. Lett. 87, 349 (2007) | abstract | confirmed |
| C-010 | S. Anzellini, F. Bottin, J. Bouchet, A. Dewaele, Erratum: Phase transitions and equation of state of zirconium under high pressure, Phys. Rev. B 113, 179901 (2026) | metadata | unverified |
| C-011 | I. Batatia et al., A foundation model for atomistic materials chemistry, arXiv:2401.00096 (2023) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material was not available (placeholder URL, no ancillary files); five claims are Cannot Evaluate.
- Refs. [4], [6], [8], [9], the EAM paper and the Raman paper were read as abstracts only; publisher pages refused access and no open copy was found. Ref. [5] and the erratum to [4] were not read.
- Preprint versions were read for Refs. [7] and [25].
- Values from figures were read by eye from 300 dpi renders.
- No data or code were available to refit spectra. The α+ω mean-distance estimate is a geometric one with fixed c/a.
