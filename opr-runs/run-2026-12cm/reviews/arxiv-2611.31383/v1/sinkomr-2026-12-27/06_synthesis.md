# Review of "Non-integer high harmonic generation from many-body nonadiabatic gating"

| | |
|---|---|
| Paper | arXiv:2611.31383v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper drives the Mott insulator Sr2CuO3 with intense mid-infrared pulses and finds that its high harmonics move above the integer multiples of the drive photon energy, by up to about 0.27 eV at the 19th harmonic. This observation stands (A-01, A-02). The explanation offered, that many-body dynamics shut emission off on the trailing edge of the pulse and so blueshift it, is a reasonable hypothesis that is not yet established. The most important reason: no many-body calculation in the paper shows any harmonic shifting, and the simulated gating is strong mainly at internal fields above those the experiment reached (D-03, D-04). A conventional competitor, phase modulation of the drive by the photocarriers themselves, is excluded with an optical model that has no free-carrier term, and this review's rough estimate puts it within reach of the observed size (B-01).

**In plain language.** When a very strong infrared laser hits this crystal, the higher-frequency light it gives off comes out at slightly "wrong" colours. That effect is clearly measured. Why it happens is less certain: the proposed explanation has not been shown to produce the shift in the relevant calculation, and a simpler optical effect has not been ruled out.

## 2. What the paper establishes

- Large, field- and order-dependent blueshifts in Sr2CuO3 at 7550 nm, visible directly in the line shapes (A-01, A-02).
- Anisotropy along the Cu–O chains (A-04), and no visible shift in GaAs, InP or Ge at 6885 nm (B-03).
- Long-lived photocarriers created in the field range where the shift appears, with Zener-like field dependence (C-01, C-03).
- A crossover from blueshift to redshift as the drive wavelength shortens from 7550 to 5625 nm (F-01). This is a clear and informative result.
- A Hubbard chain shows progressive truncation of current at strong field, converged between 12 and 16 sites (D-01).
- Level dressing of a three-level excitonic model does not produce harmonic drift (B-07); the nonadiabatic-phase sign rule used is standard (D-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The link from gating to blueshift is not demonstrated (D-03, D-04, G-01)

The abstract states that reflectivity and exact diagonalization support a gate that blueshifts the harmonics. Three gaps separate the evidence from that statement.

1. **No simulated shift.** The exact-diagonalization results are currents, fidelity, doublon density, wavelet maps and yields. The only spectra (Fig. S22b) show no identifiable low odd harmonics, and no peak position is extracted. The blueshift is inferred from the textbook rising-edge phase and two schematics (Figs. 5, S4). A semiconductor Bloch equation model with a gate imposed by hand does blueshift (Fig. S33), at 10000 and 6500 nm.
2. **Field mismatch (derivation).** The model's field follows from its vector potential: A0 = 3 corresponds to 12.6 MV/cm on the chain. The supplement puts the field inside the sample at 0.55 × the vacuum value. The experiment's 45 MV/cm maximum is then about 25 MV/cm internal (A0 ≈ 6). At A0 = 6 the trailing-edge emission is reduced but still present (Figs. 4b, S24). Figure 4c (41.9 MV/cm) corresponds to about 76 MV/cm in vacuum. At 30 MV/cm vacuum (A0 ≈ 4), where HH19 has already moved about 0.2 eV, the simulation recovers 90% fidelity and keeps radiating after the pulse (Fig. S25a). The measured carrier density (about 0.1) agrees with the simulated doublon increase at A0 = 6, which supports this matching. The paper does not say which field the simulation labels mean. The simulation's hopping also appears to be 0.6 eV (from Ω = 0.273 t_h), so its gap is probably larger than the measured one and the matching is approximate.
3. **Earlier emission does not by itself mean blueshift.** The calculation by Ikeda et al. for the same compound at a shorter wavelength shows radiation weight moving earlier while the harmonics redshift [C-001, preprint]. The sign is a balance, which has to be computed.

The reflectivity shows that carriers are made; it does not time the harmonic emission. So the use of the shift as a probe of many-body dynamics (G-01) is also not yet secured.

**What would resolve it.** Harmonic centroids from the many-body calculation at matched internal fields and the experimental wavelengths, compared with Fig. 1d, or a measurement of emission timing.

#### I-2: Free-carrier phase modulation of the drive is not excluded (B-01, B-02)

The paper's propagation calculation uses Lorentz resonances at 1.65–2.37 eV, fitted in the visible and extrapolated to 0.164 eV. It has no Drude term, although the paper itself describes an insulator-to-metal transition with spectral weight moving to low energy. Carriers generated during the pulse lower the refractive index at the drive frequency, which raises the frequency of the field inside the crystal; harmonic order multiplies that change. Plasma blueshift of this kind is established [C-004], also for harmonics in a semiconductor [C-003].

*This review's estimate (calculation with assumed parameters).* ε(ω) = 6.85 − ωp²/[ω(ω + iγ)], ω = 0.164 eV; ħωp = 1.0–2.0 eV; γ = 0.1–1 eV; carriers rise over 50–150 fs; uniform semi-infinite medium, transmitted phase arg[2/(1 + √ε)]. The phase changes by 0.3–1.2 rad, giving 1.3–16 meV of blueshift per harmonic order, about 25–300 meV at HH19. Observed: about 3 (HH5) to 14 meV (HH19) per order.

*Limits of the estimate.* It is most sensitive to γ and the rise time, neither known. It ignores absorption changes during emission, depth profile and the timing of emission relative to carrier generation. A pure drive-phase term gives the same shift per order for all orders, which the data do not, so it cannot be the whole story as written. The reflected drive spectra (Fig. S16) move by no more than about ±1 meV between fields. The same parameters predict a reflected shift of order 1–4 meV, so this limits the term, especially at the upper end, without removing it: reflected and internal phases differ. The semiconductor controls also count against a generic carrier effect, but their carrier densities are not known.

The text's "nanometer-scale skin depth" (p.2) and the model's 8.4–41.6 µm attenuation depth (SI 12.2) also disagree.

**What would resolve it.** Redo Eqs. S4–S10 with a Drude term tied to the measured carrier density, and time-resolve the reflected or transmitted fundamental.

#### I-3: Incompatibility with a single-particle description is not shown (E-02)

The semiconductor Bloch equations give no shift with constant dephasing, which stands. With excitation-induced dephasing the supplement finds that a gate needs a coefficient ħα of 4.4 eV, larger than the band width, and concludes that the effect is irreducibly many-body. The coefficient is as stated (E-01), but the dephasing rate in that run is only about 0.3 eV as read from Fig. S30c (about 0.6 eV from ħα times the plotted density), one to two times the hopping of 0.3 eV. The separation from weak coupling rests on order-of-magnitude estimates, and the model omits the carriers' effect on the drive field (I-2).

**What would resolve it.** Self-consistent drive propagation in the same model, and a calculated scattering rate to compare with ħ/T2(t).

#### I-4: The reason given for the wavelength crossover does not follow from the shift formula (F-02)

The shift in Eq. S20 is (dθ/dI)(dI/dt). At fixed 100 fs pulse duration the envelope's dI/dt does not depend on carrier wavelength: a larger field change per half cycle at longer wavelength is offset by the longer half cycle. The supplement's single-particle calculation (Fig. S20) does show a chirp that grows as photon energy falls, presumably through dθ/dI and carrier dynamics. The balance with the redshift, which decides the crossover, is not calculated at the experimental wavelengths.

**What would resolve it.** Model runs at 7550, 6885, 6200 and 5625 nm that separate the gating, gap and drive-phase contributions.

## 4. Minor and cosmetic points

- No shift carries an uncertainty; the centroid window and background treatment are not given (A-02, Topic 1).
- The low-energy tail is clear for middle orders only, and would arise from other time-dependent phases too (A-03).
- HH5's exponent 4.8 is about perturbative, against "all far below n" (A-05).
- Temperature data exclude a base-lattice-temperature effect only; they state 7700 nm but "identical to Figs. 1" (7550 nm) (B-04).
- Sr2CuO2Cl2 was driven at 7700 nm and shifts less; "same experimental conditions" is loose (B-05).
- The Floquet calculation finds an 11-photon crossing near the top field, so resonance is not excluded as worded (B-06).
- Metallicity and irreversibility are not measured (C-02); the carrier density is model dependent (C-04).
- Emission continues at partial fidelity (D-02); "generic" gating rests on currents at one U (D-06); the order-dependence account is a schematic (D-07).
- The Bloch-equation crossover is at other wavelengths than the experiment (E-03).
- Eq. S20's Ė/E term has no wavelength dependence, contrary to SI 15.1 (F-03).
- Non-integer harmonics from time-varying emitters were known, including single-particle ones (G-02) [C-003, C-006].
- The dephasing coefficients of SI 17.3 are large as stated, but the rates they produce are a few tenths of an eV, and the plotted T2 and density do not quite reproduce them (E-01).
- SI 7 says polarization data up to HH19 are shown in Fig. S8, which stops at HH17.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

[19] and [14] support their uses, read as preprints. [39], [41], [42] support theirs at abstract level. [77] supports its use only for above-gap harmonics. A relevant uncited work on carrier-induced harmonic blueshift in a semiconductor is [C-003], read as its arXiv version.

## 7. Methods

Sound: direct visibility of the shifts, semiconductor and second-compound controls, size convergence, and testing several models. Gaps: uncertainties and processing details, field matching between theory and experiment, a free-carrier term in the optical model, harmonic positions from the many-body calculation, and release of numerical data and code.

## 8. What would settle the open questions

1. Many-body harmonic centroids at matched internal fields (resolves I-1).
2. Drude–Lorentz propagation and time-resolved fundamental phase (resolves I-2). Items 1 and 2 are the smallest set that would decide the mechanism. No finding is Critical.
3. A measurement of harmonic emission time against the drive envelope.
4. SBE with self-consistent drive propagation, stated dephasing rates, and runs at the experimental wavelengths.
5. Uncertainties, centroid procedure and data release.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: blueshifted non-integer HHG in Sr2CuO3 | established |
| A-02: onset 16 MV/cm, 0.27 eV at HH19 | established |
| D-03: data and ED support trailing-edge gating | established in part |
| D-04: gating blueshifts the harmonics | established in part |
| G-01: emission energy is a probe of many-body dynamics | established in part |

For D-04, "in part" means only the conditional statement: a gate of this kind could blueshift. Its attribution to Sr2CuO3 remains a hypothesis.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Blueshifted non-integer harmonics exist | 2 | Supported | none | High |
| A-02 | Onset and size of the shift | 2 | Supported | none | Medium |
| A-03 | Asymmetric line shape | 1 | Partially Supported | Minor | Medium |
| A-04 | Polarization dependence | 1 | Supported | none | High |
| A-05 | Departure from perturbative scaling | 1 | Partially Supported | Minor | High |
| B-01 | Reflected MIR spectrum and propagation model exclude phase modulation | 2 | Unsupported | Major | Medium |
| B-02 | Blueshift is not extrinsic | 2 | Partially Supported | Major | Medium |
| B-03 | Semiconductor controls | 1 | Supported | none | Medium |
| B-04 | Temperature | 1 | Partially Supported | Minor | High |
| B-05 | Second cuprate | 2 | Partially Supported | Minor | High |
| B-06 | Multiphoton resonance excluded | 1 | Partially Supported | Minor | Medium |
| B-07 | Optical Bloch equations give no shift | 1 | Supported | none | Medium |
| C-01 | Persistent suppression above about 16 MV/cm | 1 | Supported | none | High |
| C-02 | Insulator-to-metal transition | 2 | Partially Supported | Minor | High |
| C-03 | Zener-like carrier generation | 1 | Supported | none | Medium |
| C-04 | Carrier density about 0.11 per Cu | 2 | Partially Supported | Minor | Medium |
| D-01 | Trailing-edge current is suppressed at strong field | 1 | Supported | none | High |
| D-02 | Emission needs overlap with the ground state | 2 | Partially Supported | Minor | Medium |
| D-03 | Data and simulations support trailing-edge gating | 2 | Partially Supported | Major | Medium |
| D-04 | The gating is what blueshifts the harmonics | 3 | Partially Supported | Major | Medium |
| D-05 | Nonadiabatic phase gives blue on the rise and red on the fall | 1 | Supported | none | High |
| D-06 | Gating is generic to Mott systems | 2 | Partially Supported | Minor | High |
| D-07 | Order dependence from excursion times | 2 | Partially Supported | Minor | Medium |
| E-01 | Required dephasing coupling exceeds bandwidth | 2 | Partially Supported | Minor | Medium |
| E-02 | Weakly interacting Bloch description is incompatible | 2 | Partially Supported | Major | Medium |
| E-03 | SBE reproduces both shifts and the crossover | 1 | Partially Supported | Minor | High |
| F-01 | Crossover from blueshift to redshift | 2 | Supported | none | High |
| F-02 | Why longer wavelengths favour the blueshift | 2 | Partially Supported | Major | Medium |
| F-03 | Ė/E term implies wavelength dependence | 1 | Contradicted | Minor | High |
| G-01 | Harmonic energy is a sensitive probe of many-body dynamics | 2 | Partially Supported | Major | Medium |
| G-02 | Breakdown of the integer-harmonic rule | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Ikeda, Y. Murakami, D. Sakai, T. Miyamoto, T. Ito, H. Okamoto, High-harmonic generation during ultrafast melting of a Mott insulating state, Nature Photonics (2026) | full_text | confirmed |
| C-002 | R. E. F. Silva, I. V. Blinov, A. N. Rubtsov, O. Smirnova, M. Ivanov, High-harmonic spectroscopy of ultrafast many-body dynamics in strongly correlated systems, Nature Photonics 12, 266 (2018) | full_text | confirmed |
| C-003 | M. R. Shcherbakov et al., Photon acceleration and tunable broadband harmonics generation in nonlinear time-dependent metasurfaces, Nature Communications 10, 1345 (2019) | full_text | confirmed |
| C-004 | W. M. Wood, C. W. Siders, M. C. Downer, Measurement of femtosecond ionization dynamics of atmospheric density gases by spectral blueshifting, Physical Review Letters 67, 3523 (1991) | abstract | confirmed |
| C-005 | H. J. Shin et al., Nonadiabatic blueshift of high-order harmonics from Ar and Ne atoms in an intense femtosecond laser field, Physical Review A 63, 053407 (2001) | abstract | confirmed |
| C-006 | H. J. Shin et al., Generation of Nonadiabatic Blueshift of High Harmonics in an Intense Femtosecond Laser Field, Physical Review Letters 83, 2544 (1999) | abstract | confirmed |
| C-007 | M. Lewenstein, P. Salieres, A. L'Huillier, Phase of the atomic polarization in high-order harmonic generation, Physical Review A 52, 4747 (1995) | abstract | confirmed |
| C-008 | L. Hatch et al., Sub-cycle doublon-holon dynamics in one-dimensional Mott insulators revealed by two-color high-harmonic spectroscopy, arXiv:2609.11858 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- [19], [14] were read as arXiv preprints (relevant passages); [39], [41], [42], [77] and the added source C-004 at abstract level (no open copy of C-004 found). C-003 was read as arXiv:1710.06966v3.
- References given without identifiers were not record-checked.
- No raw data or code; values were read from plots.
- The free-carrier estimate is a simplified model with assumed damping and rise time, not a simulation of the experiment.
- No human has checked this review.
