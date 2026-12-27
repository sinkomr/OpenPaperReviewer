# Review of "Divergence between long- and short-wavelength magnon damping in spinel ferrites"

| | |
|---|---|
| Paper | arXiv:2609.19112, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares one Li0.5Fe2.5O4 (LFO) film and one Al-substituted Li0.5Al1.0Fe1.5O4 (LAFO) film by FMR and Fe L3 RIXS. It reports similar, very low GHz damping, but a softer and much broader magnetic feature at large momentum in LAFO, and concludes that non-magnetic substitution degrades short-wavelength magnon lifetimes. The raw data show the central contrast: both films have low FMR damping, and near the zone boundary the LAFO feature is several times broader than LFO's. What is not isolated is that Al alone causes this, or that all of the width is magnon lifetime: the films differ in thickness and substrate, and the single-oscillator fit is not tested against alternatives. Two specific statements conflict with the paper's own figures: the LAFO mode is called overdamped, and the calculation is said to describe the degree of softening.

**In plain language.** Magnetic waves can lose energy at different rates depending on their wavelength. These measurements show that a film with aluminium added looks as good as the plain film for long waves but much less sharp for very short ones. Whether aluminium itself is the reason still needs a more controlled comparison.

## 2. What the paper establishes

- Both films have GHz Gilbert damping below 1e-3 (A-01), about a third or less of a reported bulk value (A-03), with no worsening in the Al-substituted film (A-04).
- A dispersing magnetic excitation is identified in both films from resonance and momentum-resolved RIXS with about 17 meV resolution and raw spectra shown (B-01, B-05, C-01).
- Its zone-edge energy is lower in LAFO, about 89 against 123 meV (C-10).
- LFO's fitted damping is a few meV, consistent with its width (C-05, D-02); the LAFO feature is far broader (D-03).
- A film with very low FMR damping can show a broad high-momentum magnetic response (D-06).
- Smaller points that stand: B-02, B-07, E-03, E-07.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The short-wavelength contrast is not isolated to Al or to lifetime (D-01, D-07)

One 14 nm LFO film on MgGa2O4 is compared with one 33 nm LAFO film on MgAl2O4, with different strain. The LAFO line is fitted with one damped oscillator in a window that also holds phonon features; unresolved modes or large-scale inhomogeneity are not excluded (the two calculated branches at X, 7 meV apart, would alone add little). The broadening itself is clear in Fig. 4(a). 'Can dramatically alter' needs only one example, but one that isolates the substituent; "virtually indistinguishable" long-wavelength properties is shown only for damping, while the 15 GHz resonance fields differ by 340 Oe (Fig. 1(b)). Resolution: thickness-matched films at several Al contents, and disorder-averaged fits.

#### I-2: The calculation does not reproduce the size of the softening (C-11)

Read from Fig. 3(c),(d), the calculated acoustic energy at X falls from 117 to 60 meV (57 meV, 49 %); the measured values fall from 123 to 89 meV (34 meV, 28 %). The measured LAFO energy is about 1.5 times the calculated one. Taking the lowest calculated LFO branch at X (105 meV) the fall is 45 meV, still larger than measured. The calculation gives the direction of the change and LFO's large-momentum energy, not "the degree of softening". The exchange constants cannot be assessed without the supplement (C-08, C-09). Resolution: a disorder-resolved calculated spectrum compared with the data.

## 4. Minor and cosmetic points

- C-04: LAFO is called overdamped (γ > ε), but γ/ε is about 1.2, 0.8, 0.6, 0.27 and 0.26 from low to high momentum (Figs. 3(d), 4(b)). Only the lowest point exceeds 1, and that fit misses the data; near the zone boundary the mode is underdamped. State the regime per momentum. The related argument that the peak position estimates ε better (C-03) does not follow for this line shape.
- A-02: the legend αg (6.42, 4.78 e-4) do not follow from the drawn lines for a half width with g = 2 (about 7.3 and 5.5 e-4); they match a peak-to-peak conversion. An unweighted fit to points read from the plot gives 6.3 ± 0.4 and 5.5 ± 0.2. The ±0.01e-4 is implausibly small.
- C-02: the Fig. 3 caption's 1 r.l.u. ≈ 0.186 Å-1 should be about 0.75 Å-1.
- E-04: references [56] and [57] are swapped, and the YIG study reports widths of about 0.3-4 meV with no magnon-phonon broadening, not 5-10 meV.
- D-05: the cited BLS paper's abstract covers LAFO, not LFO.
- D-04: LFO's width is 30-50 % above resolution, not essentially limited by it.
- B-03, B-06: the α′ and δ′ values in the text differ from the Fig. 2 markers (about 52 and 76 meV); 89 meV is a zone-boundary fit value.
- B-04: broadening on substitution does not show which sites a phonon involves.
- C-06, C-07: LFO is near linear only to about 0.5 Å-1; no quadratic region is measured; the lowest magnon point coincides with the β phonon.
- E-01: probed wavelengths are about 1-4 unit cells, against an assumed disorder length of "a few to several tens".
- E-05: the magnon-phonon overlap idea has no density-of-states evidence.
- A-05, A-06, C-08, C-09, E-06: evidence only in a supplement that is not posted. E-02: cited antisite evidence could not be read in full.
- Scattering angles for the momentum series and LFO polarization are not stated; LAFO switches from π to σ between momenta.
- References [23] and [26] are the same article.

## 5. Concerns raised at intake

None (standard review; the question could not be asked).

## 6. References

[25] supports the bulk comparison (abstract). [22] supports low damping with Al (abstract); its antisite content could not be checked. [24] supports the LAFO part only (abstract). [57] supports manganite widths up to about 10 meV; [56] does not support the YIG statement (both read as arXiv versions). [55] gives a k² dependence. [30] was not accessed.

## 7. Methods

FMR and RIXS designs suit the question and raw spectra are shown. Gaps: damping conversion and uncertainty; an unmatched single pair of films; unstated geometry and mixed polarization; a single-oscillator LAFO fit without robustness tests; calculation inputs, characterization and data not yet available.

## 8. What would settle the open questions

1. (Smallest set for the Major issues) Thickness- and strain-matched films at two or more Al contents, measured at identical momenta and polarization.
2. Refit LAFO with both calculated branches and a disorder-broadened model; tabulate ε, γ and intervals.
3. A calculated spectral function for a disordered cell, compared quantitatively.
4. Release the FMR linewidth table, fit convention and g.
5. Post the supplement and raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Both films have low Gilbert damping | established |
| A-04: Al substitution does not degrade long-wavelength damping | established |
| C-10: Measured acoustic branch softens from 123 to 89 meV | established |
| D-01: Al substitution shortens high-q magnon lifetimes | established in part |
| D-06: Low zone-centre damping need not extend to finite momentum | established |
| D-07: Non-magnetic substituents alter short- but not long-wavelength behaviour | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Both films have low Gilbert damping | 1 | Supported | none | High |
| A-02 | Values of the two Gilbert damping constants | 1 | Partially Supported | Minor | Medium |
| A-03 | Both films below bulk LFO damping | 1 | Supported | none | Medium |
| A-04 | Al substitution does not degrade long-wavelength damping | 2 | Supported | none | Medium |
| A-05 | Similar strain and static magnetic properties | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Crystalline quality of both films | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Mode δ is magnetic | 1 | Supported | none | High |
| B-02 | α and β are optical phonons | 1 | Supported | none | Medium |
| B-03 | Broad α′ peak near 44 meV in LAFO | 1 | Partially Supported | Minor | Medium |
| B-04 | α′ associated with octahedral sites | 2 | Unsupported | Minor | Medium |
| B-05 | δ′ resembles δ in resonance and polarization | 1 | Supported | none | Medium |
| B-06 | δ′ at 89 meV | 1 | Partially Supported | Minor | High |
| B-07 | ζ possibly a two-magnon excitation | 1 | Supported | none | Medium |
| C-01 | δ and δ′ disperse | 1 | Supported | none | High |
| C-02 | Reciprocal lattice unit in the caption | 1 | Contradicted | Cosmetic | High |
| C-03 | Peak position as estimator of mode energy | 2 | Unsupported | Minor | High |
| C-04 | LAFO mode is overdamped | 2 | Contradicted | Minor | High |
| C-05 | LFO fitted γ matches width minus resolution | 1 | Supported | none | High |
| C-06 | LFO dispersion linear over the measured range | 1 | Partially Supported | Minor | Medium |
| C-07 | Quadratic and linear regimes seen experimentally | 2 | Partially Supported | Minor | High |
| C-08 | Calculated LFO exchange constants | 2 | Cannot Evaluate | Minor | Medium |
| C-09 | Al suppresses JO-O but not JO-T | 2 | Cannot Evaluate | Minor | Medium |
| C-10 | Measured acoustic branch softens from 123 to 89 meV | 2 | Supported | none | Medium |
| C-11 | Calculations describe the large-q energy and the softening | 2 | Contradicted | Major | High |
| D-01 | Al substitution shortens high-q magnon lifetimes | 2 | Partially Supported | Major | Medium |
| D-02 | LFO γ constant at 6.2 meV | 2 | Supported | none | Medium |
| D-03 | LAFO damping 30 ± 9 meV from FWHM/2 | 2 | Supported | none | Medium |
| D-04 | LFO resolution limited, LAFO not | 1 | Partially Supported | Minor | High |
| D-05 | FMR and BLS show narrow lines in both films | 1 | Partially Supported | Minor | Medium |
| D-06 | Low zone-centre damping need not extend to finite momentum | 2 | Supported | none | Medium |
| D-07 | Non-magnetic substituents alter short- but not long-wavelength behaviour | 2 | Partially Supported | Major | Medium |
| E-01 | Disorder length scale matches RIXS wavelengths | 2 | Unsupported | Minor | Medium |
| E-02 | Prior work suggests Al/Li antisites | 1 | Cannot Evaluate | Minor | Low |
| E-03 | Magnon-phonon damping suppressed at long wavelength | 1 | Supported | none | Medium |
| E-04 | Neutron linewidths in manganites and YIG are 5-10 meV | 1 | Contradicted | Minor | High |
| E-05 | Bandwidth reduction aligns magnon and phonon states | 2 | Unsupported | Minor | Medium |
| E-06 | Oxygen phonons do not differ | 1 | Cannot Evaluate | Minor | Medium |
| E-07 | RIXS reaches momenta beyond optical and microwave probes | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. O'Mahoney et al., Aluminum substitution in low damping epitaxial lithium ferrite films, Applied Physics Letters 123 (2023) | abstract | confirmed |
| C-002 | S. S. Kalarickal et al., Ferromagnetic resonance linewidth in metallic thin films: Comparison of measurement methods, Journal of Applied Physics 99 (2006) | abstract | corrected |
| C-003 | N. Pachauri et al., Study of structural and ferromagnetic resonance properties of spinel lithium ferrite (LiFe5O8) single crystals, Journal of Applied Physics 117, 233907 (2015) | abstract | confirmed |
| C-004 | X. Y. Zheng et al., Ultra-low magnetic damping in epitaxial Li0.5Fe2.5O4 thin films, Applied Physics Letters 117, 092407 (2020) | full_text | confirmed |
| C-005 | L. J. P. Ament et al., Resonant inelastic x-ray scattering studies of elementary excitations, Reviews of Modern Physics 83, 705 (2011) | abstract | corrected |
| C-006 | J. Lamsal and W. Montfrooij, Extracting paramagnon excitations from resonant inelastic x-ray scattering experiments, Physical Review B 93, 214513 (2016) | abstract | corrected |
| C-007 | J. Tong et al., Direct Observation of Tunable Magnons in Epitaxial Lithium Aluminum Ferrite Thin Films, Nano Letters 26, 3073 (2026) | abstract | confirmed |
| C-008 | E. P. Naiden, Neutron diffraction by lithium ferrite-aluminates, Soviet Physics Journal 11, 68 (1968) | metadata | unverified |
| C-009 | S. Streib et al., Magnon-phonon interactions in magnetic insulators, Physical Review B 99, 184442 (2019) | full_text | confirmed |
| C-010 | L. M. Woods, Magnon-phonon effects in ferromagnetic manganites, Physical Review B 65, 014409 (2001) | abstract | confirmed |
| C-011 | P. Dai et al., Magnon damping by magnon-phonon coupling in manganese perovskites, Physical Review B 61, 9553 (2000) | full_text | confirmed |
| C-012 | H. Man et al., Direct observation of magnon-phonon coupling in yttrium iron garnet, Physical Review B 96, 100406 (2017) | full_text | confirmed |
| C-013 | X. Y. Zheng et al., Author Correction: Ultra-thin lithium aluminate spinel ferrite films with perpendicular magnetic anisotropy and low damping, Nature Communications (2024) | full_text | confirmed |
| C-014 | X. Han et al., Publisher's Note: Magnonics: Materials, physics, and devices, Applied Physics Letters (2024) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material [32] is not posted; claims resting only on it are Cannot Evaluate.
- Values from figures were read by eye from rendered panels (about ±2 meV, ±0.1 Oe for fit lines); no raw data were available.
- [30] (record only) and the content of the publisher's note on [3] were not read; several sources were read as abstracts only, and three as arXiv versions.
- The reference-list record lookup for [17] failed (rate limit).
- No person has checked this review.
