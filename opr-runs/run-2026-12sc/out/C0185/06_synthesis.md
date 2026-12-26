# Review of "Strain-enhanced superconductivity in RuO2 thin films: Joint experimental and theoretical studies"

| | |
|---|---|
| Paper | arXiv:2610.21163v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistive superconductivity near 1.95 K in 20 and 30 nm RuO2 (110) films and uses DFT and the McMillan-Allen-Dynes formula to attribute it to [001]-compression softening of a phonon near R. The measurement holds and matches independent groups, and the calculated direction of the strain effect (flat bands up, softer mode, larger λ) agrees with earlier calculations. The quantitative theory is much less secure. Stability of the strained cells and the values of λ come from calculations with 0.68 eV electronic broadening and no convergence test, whereas two earlier studies with 20 meV broadening, but coarser phonon grids, found imaginary modes. The Tc agreement rests on a µ* chosen with the data in view and is within about 40%. Fig. 8(a) also plots experimental Tc values near 2.5 K that contradict the paper's own 1.97 K.

**In plain language.** Thin films of a normally non-superconducting oxide become superconducting when squeezed by the crystal they are grown on; the paper's measurements show this. Its computer calculations point the same way as earlier ones. The claim that the calculations are now free of a known instability and match experiment well is not yet demonstrated. One summary graph shows measured temperatures that differ from the paper's own table.

## 2. What the paper establishes

- Zero-resistance transitions near 1.95 K in 20 and 30 nm films, none above about 1.6 K at 3, 8 and 45 nm (A-05, A-06, A-07, A-08, A-12). This replicates earlier work.
- Partial strain relaxation by 20 nm, from measured spacings (A-03). Thickness fringes match nominal thickness for the three films shown.
- In the calculations: bulk lattice constants within 0.2% (B-01); flat d bands move toward EF with [001] compression in both orientations while N(EF) barely changes (B-03, B-07); a low mode at R softens roughly in proportion to strain, with larger λ and Tc (C-04, C-05, C-06); strained films stay above bulk for any equal µ* from 0.10 to 0.30 (D-07).
- The three cited earlier calculations did find imaginary modes, as the paper says (C-02). The bulk null result and the hedged disorder explanation are sound (D-05, D-09), as is the symmetry-breaking citation (E-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Stability and coupling strengths are not shown to be converged (C-01, D-01)

Along the plotted paths the frequencies are real, and the lowest mode at R stays well above zero. But the figures (Figs. 4, 5, S3) start at 0 meV and show only a path, the q grid is 4x4x6, and occupations are broadened by 0.05 Ry = 0.68 eV (0.06 Ry at 3 nm). That is larger than the 0.2-0.45 eV separating the flat bands from EF in strained films. The smearing used for the coupling sums is not stated and no convergence test appears. Ruf et al. [C-001] and Wadehra et al. [C-003] used 20 meV and found imaginary modes; Uchida et al. also found negative frequencies [C-002]. At -4.7% [001] strain Ruf's λ is 1.97, against 0.95 for the matching 3 nm cell here. The authors could answer that their 4x4x6 q grid is denser than the earlier 2x2x3 and 3x3x3 grids, so interpolation may explain the earlier modes. That too is untested. That the broadening hides the instabilities is a hypothesis; it would be falsified if the authors' cells stay stable at 20 meV with dense grids. To resolve: show the zone-wide minimum frequency, λ and ω_log against smearing and grids.

#### I-2: "Agree well" with experiment overstates the comparison (D-02)

| Film | Calculated (K) | Measured (K) | Difference | µ* that would match |
|---|---|---|---|---|
| 30 nm (110) | 1.28 | 1.97 | -35% | 0.23 |
| 20 nm (110) | 2.77 | 1.97 | +41% | 0.27 |
| 28 nm (100) | 0.83 | 0.97 | -14% | 0.24 |

The µ* column is computed by this review from Eq. (3) and Table V. The calculation predicts a 20/30 nm ratio of 2.2; the measurement gives about 1.0. The 17 nm (100) film is off by a factor of 2 but lies outside the stated thickness range. What is established is that, with µ* = 0.25, calculated values have the measured size.

#### I-3: "Phonon-mediated" and "other thin films" are not tested (E-03)

No measurement probes the pairing mechanism, strain is not varied independently of thickness and disorder, and no other material is studied. Strain-induced superconductivity in RuO2 was already known [C-001; C-002].

## 4. Minor and cosmetic points

- **D-03 (correct this first).** Fig. 8(a) plots "Exp. [This work]" at about 2.53 K (30 nm) and 2.45 K (20 nm); Table V, the text and Fig. 1(b) give about 1.97 K. It is rated Minor because correcting the figure leaves the stated numbers standing. Fig. 8(b) omits the source's superconducting 46 nm film [C-003].

![Fig. 8(a): experimental points near 2.5 K](figures/fig8a.png)

*Compare the blue 20 and 30 nm points with 1.97 K in Table V. From Fig. 8(a) of M. ud din et al., arXiv:2610.21163v1; cropped.*

- **C-03.** The paper says relaxing c′ and internal positions is needed to avoid imaginary modes, and shows no test. Ruf et al. relaxed both and still had imaginary zone-boundary modes [C-001], as did Wadehra et al. in a (100) cell relaxed along [100] [C-003]. So relaxation alone is not enough; compare the same cell with and without it at matched settings.
- **B-02.** Table II's c′ for the 3 and 20 nm films appear swapped (20 nm differs from measurement by 0.77%, not "less than 0.6%"). Check which structures were computed.
- **D-04.** Table V lists ε[001] = 1.914% for both (100) films; Table III gives 2.24% and 2.89%.
- **A-02.** The 3 nm strain from Table I is -4.5%, not -4.7%.
- **B-04.** Flat bands reach about 0.2-0.3 eV below EF in (110) films, not "about 0.5 eV".
- **B-05.** The measured B1g value is not in the cited Raman paper [C-005].
- **B-06.** Calculated oxygen-mode peaks sit several meV below the neutron data; the neutron paper favoured LDA over a gradient functional [C-006].
- **C-07.** The antibonding explanation has no bonding analysis (Unsupported as a causal account).
- **D-06, D-08.** The bulk bound only requires µ* above about 0.215; q-resolved coupling is not shown.
- **A-01, A-04, A-09, A-10, A-11, D-10, E-01.** Crystallinity wording, unshown reflectivity, base temperature, unmeasured relaxation above 30 nm, the dome as a strain "signature", the coherence-length inference, and substrate citations ([21] reports no superconductivity test [C-008]).
- Wording: "inset of Fig. 2 (b)" means Fig. 1(b); "Table III" is cited for the 0.97 K value; supplemental URL in [39] is incomplete; growth and transport conditions are not given.

## 6. References

[18], [19], [7], [22] support their use. [23] supports the values and imaginary modes but Fig. 8(b) is incomplete. [18] and [23] show that relaxation alone does not remove imaginary modes (C-03). [41] and [42] support part of their use. [21] does not support it (preprint read). [20] could not be judged from its abstract.

## 7. Methods

Relaxation procedure and Eq. (3) arithmetic are sound, as is the demonstration of zero resistance. Gaps: convergence of phonons and coupling (the main one), choice of µ*, strain bookkeeping, Fig. 8, XRD details and uncertainties, transport conditions, and no data or input files.

## 8. What would settle the open questions

1. **(Resolves I-1.)** Zone-wide minimum frequency, λ and ω_log for bulk, 20 and 30 nm cells with smearing from 0.68 eV to 20 meV and denser k and q grids.
2. The same cell with and without relaxation at those settings (C-03).
3. A µ* fixed independently, with a stated uncertainty, compared with all films (I-2).
4. Corrected Fig. 8 and Tables II and V, and the input structures.
5. Transport below 0.4 K, field dependence, and lattice data for the 45 nm film.
6. A mechanism probe (isotope or gap measurement) and strain varied at fixed thickness (I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: Tc about 2.0 K in 20 and 30 nm films | established |
| B-03: compression pushes flat bands toward EF | established |
| C-01: all films dynamically stable | established in part |
| C-04: softening raises λ and Tc | established |
| C-06: near-linear rise with strain | established |
| D-02: calculated Tc agrees well for t ≥ 20 nm | established in part |
| E-03: strain as a route to tune phonon-mediated superconductivity | established in part |

B-03, C-04 and C-06 are established as results of the calculation.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fringes and film crystallinity | 1 | Partially Supported | Minor | High |
| A-02 | Strain of the 3 nm film | 1 | Partially Supported | Minor | High |
| A-03 | Partial relaxation at 20 nm | 1 | Supported | none | High |
| A-04 | Film thickness check | 1 | Partially Supported | Minor | Medium |
| A-05 | Superconductivity in 20 and 30 nm films | 2 | Supported | none | High |
| A-06 | Transport values for the 20 nm film | 1 | Supported | none | Medium |
| A-07 | Onset temperature | 1 | Supported | none | High |
| A-08 | Resistivity versus thickness | 1 | Supported | none | High |
| A-09 | Thickness of maximum Tc | 1 | Partially Supported | Minor | High |
| A-10 | Cause of suppression at both ends | 2 | Partially Supported | Minor | Medium |
| A-11 | Non-monotonic Tc as a signature of strain | 2 | Partially Supported | Minor | Medium |
| A-12 | No superconductivity in ultrathin films | 1 | Supported | none | High |
| B-01 | Bulk lattice constants | 1 | Supported | none | High |
| B-02 | Calculated against measured c′ | 1 | Contradicted | Minor | High |
| B-03 | Flat-band shift with strain | 2 | Supported | none | High |
| B-04 | Distance of the flat bands from EF | 1 | Partially Supported | Minor | High |
| B-05 | Raman frequencies | 1 | Partially Supported | Minor | High |
| B-06 | Validation against neutron data | 2 | Partially Supported | Minor | Medium |
| B-07 | N(EF) in strained films | 1 | Supported | none | High |
| C-01 | Dynamical stability of the strained films | 2 | Partially Supported | Major | Medium |
| C-02 | Earlier calculations found imaginary modes | 2 | Supported | none | Medium |
| C-03 | Structural optimization as the cure for imaginary modes | 2 | Unsupported | Minor | Medium |
| C-04 | Softening, coupling and calculated Tc | 2 | Supported | none | Medium |
| C-05 | Softening against strain | 2 | Supported | none | High |
| C-06 | Near-linear rise with strain | 2 | Supported | none | Medium |
| C-07 | Antibonding origin of the softening | 2 | Unsupported | Minor | Medium |
| D-01 | Values of λ | 2 | Partially Supported | Major | Medium |
| D-02 | Calculated against measured Tc | 2 | Partially Supported | Major | Medium |
| D-03 | Experimental points in Fig. 8 | 1 | Contradicted | Minor | High |
| D-04 | (100) strain values in Table V | 1 | Contradicted | Minor | High |
| D-05 | Bulk RuO2 reference | 1 | Supported | none | Medium |
| D-06 | Choice of µ* | 2 | Partially Supported | Minor | High |
| D-07 | Robustness to µ* | 2 | Supported | none | High |
| D-08 | Coupling rather than density of states | 2 | Partially Supported | Minor | Medium |
| D-09 | Disorder in ultrathin films | 2 | Supported | none | Medium |
| D-10 | Coherence length and dimensionality | 2 | Partially Supported | Minor | Medium |
| E-01 | Non-superconducting films on other substrates | 1 | Partially Supported | Minor | Medium |
| E-02 | Symmetry-breaking link | 1 | Supported | none | High |
| E-03 | Strain tuning as a general route | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. P. Ruf et al., Strain-stabilized superconductivity, Nature Communications 12, 59 (2021) | full_text | confirmed |
| C-002 | M. Uchida et al., Superconductivity in uniquely strained RuO2 films, Physical Review Letters 125, 147001 (2020) | full_text | confirmed |
| C-003 | N. Wadehra et al., Strain-induced superconductivity in RuO2(100) thin-films, Communications Materials 6, 135 (2025) | full_text | confirmed |
| C-004 | J. J. Lin et al., Low temperature electrical transport properties of RuO2 and IrO2 single crystals, Journal of Physics: Condensed Matter 16, 8035 (2004) | abstract | confirmed |
| C-005 | Y. M. Chen et al., Raman scattering characterization of well-aligned RuO2 nanocrystals grown on sapphire substrates, New Journal of Physics 9, 130 (2007) | full_text | confirmed |
| C-006 | K. P. Bohnen et al., Lattice dynamics of RuO2: Theory and experiment, Physical Review B 75, 092301 (2007) | abstract | confirmed |
| C-007 | C. A. Occhialini et al., Strain-modulated anisotropic electronic structure in superconducting RuO2 films, Physical Review Materials 6, 084802 (2022) | full_text | confirmed |
| C-008 | W. Nunn et al., Solid-source metal-organic molecular beam epitaxy of epitaxial RuO2, APL Materials 9, 091113 (2021) | full_text | confirmed |
| C-009 | Z. Fatima et al., Systematic application of extremely large strain to rutile-type RuO2 (100) epitaxial thin films on substrates with large lattice mismatches, Crystal Growth & Design (2021) | abstract | confirmed |

## Appendix C: Limits of this review

- Published version (Phys. Rev. B 114, 194516, as listed on arXiv) not opened; it may differ from v1.
- [18], [19], [21], [22] read as arXiv preprints. [7], [42], [20] read as abstracts only.
- No exhaustive search for earlier stable-phonon calculations of strained RuO2.
- No DFT was rerun. The smearing explanation is untested. The X-ray wavelength used for the fringe check is inferred.
- No raw data or input files were available.
