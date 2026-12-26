# Review of "Orbital-selective oxygen holes in cuprate ladders beyond the Zhang-Rice paradigm"

| | |
|---|---|
| Paper | arXiv:2608.10228v1 |
| Notices on the paper | none found (abstract page, https://arxiv.org/abs/2608.10228v1) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a resonant soft X-ray reflection at (0, 1, 0.1435) in Sr14Cu24O41 and neutron results on Sr2.5Ca11.5Cu24O41, and concludes that ladder holes sit in π-type 2p orbitals of rung oxygen, not in Zhang-Rice singlets. The reflection, its maximum near 528.4 eV for E∥c, and its temperature dependence are worthwhile observations. The orbital and site conclusion is not established. The main reason is that polarization selects an orbital direction shared by all oxygen sites, and the step to the rung site is an elimination that ordinary resonant-scattering effects and published absorption analyses do not support (though they assume σ-type holes). The phonon and magnetic arguments offered as independent support do not test the assignment.

**In plain language.** The authors saw a new regular pattern in a copper-oxide crystal with X-rays. They say it shows that the positive charges sit in an unusual place on particular oxygen atoms. The data show the pattern, but not where the charges are or which orbital they use. The other measurements brought in as support do not settle it either.

## 2. What the paper establishes

- A reflection at (0, 1, 0.1435), sharp along c, seen in both polarizations (A-01, A-02 in part).
- At 528.4 eV it is much stronger for E∥c than for E∥a; at 528.85 eV the two are comparable (B-03, B-08). Geometry does not produce this excess (B-09 in part).
- At the Cu L edge the profile is dominated by the ligand-hole satellite (B-12).
- The fitted low-energy component falls faster on warming than the others, a behaviour also visible as a change of shape in the raw E∥c profiles (C-01; C-02 in part).
- The absorption spectra and lattice constants agree with earlier work (B-01, B-02, A-07).
- Structured neutron intensity near 85 meV, with clear vertical bands (D-03 in part).
- The published magnetic observations are reported accurately (E-01, E-02, E-03).

Method done well: both polarizations are shown at both edges, the temperature series is dense, and the magnetic model is labelled heuristic in the text.

## 3. Main problems


### 3.1 Critical

#### I-1: The evidence does not locate the holes on the rung oxygen or in a π orbital (B-04, F-05, F-06, F-13, B-10, A-05)

E∥c excites the c-oriented 2p orbital on every oxygen site (Fig. 1a), so polarization fixes a direction and not a site. The site is then chosen by elimination: three crystallographic sites, three energies. That step assumes each fitted component is one site and that a resonance of charge order peaks where that site absorbs. Resonant scattering adds amplitudes before squaring, is divided by absorption, and can follow shifts of transition energies [C-012], [C-013]; none of this is modelled. A published reanalysis of the same compound's absorption fits rung-oxygen weight in E∥a [C-002], but its model assumes σ-type orbitals, so it does not test rung p_c. The priority and reassessment statements (F-06, F-13) rest on this assignment.

**Would resolve it:** absorption-corrected profiles fitted with site-resolved scattering tensors, a second reflection, or a site-selective probe such as 17O NMR.

#### I-2: The exclusion of σ-bonded holes runs against the paper's own cited source (B-11, F-11, B-07)

Page 9 says the 528.4 eV channel accounts for essentially all ladder holes. Ref. [37], cited for the hole count, finds about one ladder hole per formula unit in c-oriented orbitals on the leg oxygens [C-001]. The leg oxygen sits between two Cu along c, so that orbital is σ. Page 7 of the paper gives the same leg assignment for the ladder prepeak. A later reanalysis fits more ladder holes, in Zhang-Rice orbitals [C-002]. Both analyses assume σ-type orbitals, so the source alone cannot exclude rung p_c; the conflict is with the paper's own leg assignment and fitted 529.5 eV component. The wavevector does not count holes by site, and the RSXS intensity is not calibrated to a hole number. The paper's Cu L-edge profile, on the ligand-hole satellite, also indicates σ-hybridized holes take part (B-12, B-13). XAS assignments depend on a fitting model, so confidence is Medium.

**Would resolve it:** a quantitative upper bound on leg-oxygen σ holes.

#### I-3: The phonon does not show an orbital-selective effect or a link to the charge order (D-07, D-08, D-05, D-06, D-01, D-02, D-10, D-03, D-11)

Three independent points. (1) The O(2)-O(1) bond is 1.91 Å along a and 1.97 Å along c (a/6, c_L/2). Its direction cosines are 0.70 and 0.72, so two-centre rules give p_x and p_z nearly equal overlap (l² = 0.48, n² = 0.52); the argument that only p_z can couple diagonally fails. (2) The inverse Fourier transform of an intensity is an autocorrelation: it holds relative vectors and cannot place a mode on a particular oxygen. (3) The charge order was measured at x = 0 and the phonon at x = 11.5, and the paper reports that the phonon is unchanged while the order melts. No hole-free control is shown, and published work finds that Ca substitution changes the hole distribution and order [C-001], [C-005]. The 85 meV structure itself is visible; its vertical bands are clear, but its diagonal bands are faint (D-03) and the simulation resembles the data only qualitatively, with no alternative model compared (D-11).

**Would resolve it:** the same slice on a hole-free ladder, a lattice-dynamics model with competing sites, and force constants computed for p_x and p_z holes.

#### I-4: The magnetic anomalies are not explained (E-10, E-04, E-05, E-06, E-07, E-09)

The two red curves of Fig. 5b reach zero energy at L_L = 0.5, although the paper reports a spin gap and the undoped ladder is a gapped rung-singlet system with J_leg = 186 and J_rung = 124 meV [C-014]. No exchange values or signs are given. The preprint of the data source reports one triplon dispersion with a kink and excess width, and no splitting into two branches [C-007]; Fig. 5b does not show two resolved branches. Setting J_diag to zero next to the hole is the hypothesis itself, so the overlay does not test it. No calculation addresses the absence of incommensurability.

**Would resolve it:** S(q,ω) from a gapped, multi-orbital or DMRG calculation with stated parameters, compared with constant-wavevector cuts.


### 3.2 Major

#### I-5: A shifted resonance does not show a new environment or a failure of the three-band model (B-06, F-10)

The resonance maximum sits about 0.3 eV below the absorption maximum (528.7 eV). Coherent line shapes, absorption and energy-shift modulations can all produce such a shift [C-012], [C-013], and the three-band model was not used to calculate a profile.

**Would resolve it:** the energy calibration, and a calculated resonance profile.

#### I-6: The decomposition and its temperature dependence carry less than is drawn from them (B-15, C-02)

The 10 K profiles show one maximum per polarization with a shoulder, not three distinct peaks, and the Gaussian sum has no stated widths or residuals. The E∥c profile does change shape on warming, so two contributions behave differently. That says nothing about which site or orbital either one is.

**Would resolve it:** fit residuals, alternative fits and a coherent-amplitude fit.

#### I-7: The time-resolved work does not corroborate the assignment (F-08)

The preprint of Ref. [34] centres its mode on its charge order at (0, 1, 0.2) r.l.u., not 0.1435, although its plotted mode energies look roughly symmetric about 0.15. Its 528.45 eV peak lies above its chain peak and is assigned to the ladder Zhang-Rice singlet [C-009]; this paper's 528.4 eV lies below the chain peak, so the matching energies reflect different calibrations. The published version was not opened.

**Would resolve it:** a time-resolved measurement at (0, 1, 0.1435) on a common energy calibration.

## 4. Minor and cosmetic points

- **B-05** (Contradicted): At 528.4 eV the E∥c absorption is about 0.66 of peak height above baseline (0.088; baseline 0.066, peak 0.099), not below half; at 528.3 eV, the figure's guide line, it is about 0.45. The displacement from the maximum stands.
- **E-08** (Cannot Evaluate): Evidence is in the missing supplement.
- **A-02** (Partially Supported): Long correlation length is shown, but '100 unit cells' depends on an unstated definition and H is not shown.
- **A-03** (Partially Supported): The position matches ten chain cells better than the quoted supercell argument; the paper does not say so.
- **A-04** (Partially Supported): Different wavevector is established; 'fundamentally distinct' and the missing L_L = 0.2 scan are not.
- **A-06** (Unsupported): Satellites are not shown, and 0.43 coincides with a known structural reflection.
- **B-09** (Partially Supported): The factors are not similar, though the difference works against the observed contrast.
- **C-03** (Cannot Evaluate): Evidence is in the missing supplement.
- **D-04** (Unsupported): Diagonal fringes do not require a diagonal crystal symmetry or an anomaly.
- **D-09** (Cannot Evaluate): Evidence is in the missing supplement.
- **F-02** (Partially Supported): Ref. [17] reports the conflict with the ZRS model, Ref. [10] disputes it; 'directly contradicts' overstates a debated point.
- **F-03** (Cannot Evaluate): Sources not read.
- **F-04** (Partially Supported): A model proposal for planes is presented as a demonstration.
- **F-07** (Unsupported): The magnetic step takes the orbital picture as its input.
- **F-09** (Cannot Evaluate): Unavailable source.
- **F-12** (Unsupported): Lattice locking by this mechanism is not tested.
- **F-14** (Unsupported): Speculation with no supporting data.
- Chain and ladder prepeak energies are given as 528.7/529.3 eV (p. 7) and 528.9/529.5 eV (pp. 8-10). The dashed line and difference maximum of Fig. 2a are at 528.3 eV; the text says 528.4 eV.

## 6. References

- [37] supports the leg-oxygen assignment of the ladder prepeak and contradicts the use made of it to exclude σ holes [C-001].
- [32] and [33] support the description of the earlier reflections [C-003], [C-004].
- [12] (preprint) supports the absence of incommensurability; it does not report a two-branch splitting [C-007].
- [34] (preprint) states its wavevector as L = 0.2 and assigns its 528.45 eV peak to Zhang-Rice states; it does not corroborate as F-08 says [C-009].
- [10] concludes that the Zhang-Rice singlet stays relevant, against the sentence it is cited in [C-010]; [17], cited alongside, does report a breakdown of that picture in overdoped planes [C-015].
- [13] supports the statement made [C-008]; [46] and [48] support narrower statements [C-016], [C-011].
- Not read: [14]-[16], [36], [40], [47].

## 7. Methods

- **Resonant scattering:** no absorption correction, amplitude model or uncertainties; dense temperature series and two polarizations are sound.
- **Assignment:** by elimination, at odds with published absorption analyses.
- **Reflection:** not indexed in the composite superspace; its match to ten chain cells (L_c = 0.1002) and the known L_L = 0.2 reflection are not discussed.
- **Neutron phonon:** single energy slice, no control, model only in the SI.
- **Magnetic model:** gapless, without stated parameters.
- **Sample consistency:** the probes use different compositions.
- **Availability:** no data or code statement; the SI was not available.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical findings.

1. A site-selective test of where ladder holes sit (17O NMR or quantitative polarized XAS with an upper bound on leg σ weight).
2. Absorption-corrected resonance profiles fitted coherently with site-resolved scattering tensors, at this and at least one other reflection.
3. Calculations of the observables (RSXS profile, force constants, S(q,ω)) with holes in O(2) p_z and in the alternatives.
4. Wide L scans, including 0.2, and superspace indexing of the reflection.
5. Phonon slices on a hole-free ladder, and both probes on one composition.
6. The supplementary material and reduced data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-05: ladder holes are in O(2) 2pz, not Zhang-Rice states | not established |
| B-04: RSXS identifies the O(2) 2pz resonance | not established |
| F-11: the σ-bonded singlet is excluded | contradicted |
| D-08: the charge order produces a diagonal stretching phonon | not established |
| E-10: it explains the magnetic anomalies | not established |
| F-06: first direct evidence of a pπ hole channel | not established |
| F-13: the findings motivate reassessing pairing and copper-centric models | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Reflection observed | 1 | Supported | none | High |
| A-02 | Correlation length | 1 | Partially Supported | Minor | Medium |
| A-03 | Supercell association | 1 | Partially Supported | Minor | Medium |
| A-04 | Distinct from Refs 32, 33 | 2 | Partially Supported | Minor | High |
| A-05 | Both subsystems order | 3 | Partially Supported | Major | Medium |
| A-06 | Harmonics confirm order | 2 | Unsupported | Minor | Medium |
| A-07 | Lattice constants | 1 | Supported | none | High |
| B-01 | XAS matches literature | 1 | Supported | none | High |
| B-02 | Literature assignment | 1 | Supported | none | High |
| B-03 | Polarization contrast at 528.4 eV | 1 | Supported | none | High |
| B-04 | RSXS identifies O(2) 2pz | 3 | Unsupported | Critical | Medium |
| B-05 | 528.4 eV is below half maximum | 1 | Contradicted | Minor | High |
| B-06 | Distinct local environment | 3 | Unsupported | Major | Medium |
| B-07 | Invisible to XAS | 2 | Unsupported | Major | Medium |
| B-08 | Only in E∥c | 1 | Supported | none | High |
| B-09 | Contrast not geometric | 1 | Partially Supported | Minor | Medium |
| B-10 | Only remaining assignment | 3 | Unsupported | Major | Medium |
| B-11 | No σ-bonded holes left | 3 | Contradicted | Critical | Medium |
| B-12 | Cu L-edge resonance | 1 | Supported | none | High |
| B-13 | Consistent with σ oxygen states | 2 | Supported | none | Medium |
| B-14 | Cu polarization is geometric | 1 | Supported | none | Medium |
| B-15 | Three-peak decomposition | 2 | Unsupported | Major | Medium |
| C-01 | Temperature dependence | 1 | Supported | none | High |
| C-02 | Separate origin of 528.4 eV | 3 | Partially Supported | Major | Medium |
| C-03 | Phonon independent of temperature | 2 | Cannot Evaluate | Minor | Low |
| D-01 | Hole-induced localized phonon | 3 | Unsupported | Major | Medium |
| D-02 | Same physics at x = 11.5 | 2 | Unsupported | Major | Medium |
| D-03 | Stripes at 85 meV | 2 | Partially Supported | Major | Medium |
| D-04 | Diagonal stripes are striking | 2 | Unsupported | Minor | Medium |
| D-05 | Mode centre at O(2) | 3 | Contradicted | Major | High |
| D-06 | Satellites mean O-O stretching | 2 | Partially Supported | Major | Medium |
| D-07 | Only O(2) 2pz can couple diagonally | 3 | Contradicted | Critical | High |
| D-08 | Charge order produces the phonon | 3 | Unsupported | Critical | Medium |
| D-09 | Mode above other branches | 2 | Cannot Evaluate | Minor | Low |
| D-10 | Stiffened O-O force constant | 3 | Unsupported | Major | Medium |
| D-11 | Simulation reproduces stripes | 2 | Partially Supported | Major | Medium |
| E-01 | No incommensurate fluctuations | 2 | Supported | none | High |
| E-02 | RIXS suppression | 2 | Supported | none | High |
| E-03 | Pairing interpretation | 1 | Supported | none | High |
| E-04 | Holes decoupled from spins | 3 | Unsupported | Major | Medium |
| E-05 | Splitting magnon branch | 2 | Unsupported | Major | Medium |
| E-06 | Low weight between branches | 3 | Unsupported | Major | Medium |
| E-07 | Binary model reproduces dispersion | 3 | Unsupported | Major | High |
| E-08 | Insensitive to hole density | 2 | Cannot Evaluate | Minor | Low |
| E-09 | Corroborating magnetic evidence | 3 | Unsupported | Major | High |
| E-10 | Explains magnetic anomalies | 3 | Unsupported | Critical | Medium |
| F-01 | Holes go to oxygen | 1 | Supported | none | High |
| F-02 | XAS saturation contradicts ZRS | 2 | Partially Supported | Minor | Medium |
| F-03 | Early calculations favour pπ | 1 | Cannot Evaluate | Minor | Low |
| F-04 | Dynamic Hubbard model | 2 | Partially Supported | Minor | High |
| F-05 | Holes in O(2) π orbitals | 3 | Unsupported | Critical | Medium |
| F-06 | First direct evidence | 3 | Unsupported | Critical | Medium |
| F-07 | Data-guided interpretation | 1 | Unsupported | Minor | Medium |
| F-08 | Agreement with time-resolved work | 2 | Partially Supported | Major | Medium |
| F-09 | Structural pinning | 2 | Cannot Evaluate | Minor | Low |
| F-10 | No counterpart in three-band model | 3 | Unsupported | Major | Medium |
| F-11 | Excludes σ singlet | 3 | Contradicted | Critical | Medium |
| F-12 | Lattice-locked order | 2 | Unsupported | Minor | Medium |
| F-13 | Motivates reassessment | 3 | Unsupported | Critical | Medium |
| F-14 | Pressure dependence | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nücker et al., Hole distribution in (Sr,Ca,Y,La)14Cu24O41 ladder compounds studied by x-ray absorption spectroscopy, Phys. Rev. B 62, 14384 (2000) | full_text | confirmed |
| C-002 | Rusydi et al., Experimental evidence of paired hole states in model high-Tc compounds, arXiv:cond-mat/0604101 (2006) | full_text | corrected |
| C-003 | Abbamonte et al., Crystallization of charge holes in the spin ladder of Sr14Cu24O41, Nature 431, 1078 (2004) | full_text | confirmed |
| C-004 | Rusydi et al., Strain Amplification of the 4kF Chain Instability in Sr14Cu24O41, Phys. Rev. Lett. 100, 036403 (2008) | full_text | confirmed |
| C-005 | Rusydi et al., Quantum melting of the hole crystal in the spin ladder of Sr14-xCaxCu24O41, Phys. Rev. Lett. 97, 016403 (2006) | full_text | confirmed |
| C-006 | Zimmermann et al., Structural modulations in Sr14Cu24O41 and their relation to charge ordering, Phys. Rev. B 73, 115121 (2006) | full_text | confirmed |
| C-007 | Scheie et al., Cooper-pair localization in the magnetic dynamics of a cuprate ladder, arXiv:2501.10296 (2025) | full_text | confirmed |
| C-008 | Padma et al., Beyond-Hubbard pairing in a cuprate ladder, Phys. Rev. X 15, 021049 (2025) | full_text | confirmed |
| C-009 | Padma et al., A light-induced charge order mode in a metastable cuprate ladder, arXiv:2510.24686 (2025) | full_text | corrected |
| C-010 | Chen et al., Doping evolution of the oxygen K-edge x-ray absorption spectra of cuprate superconductors using a three-orbital Hubbard model, Phys. Rev. B 87, 165144 (2013) | full_text | confirmed |
| C-011 | Hirsch, Effect of orbital relaxation on the band structure of cuprate superconductors and implications for the superconductivity mechanism, Phys. Rev. B 90, 184515 (2014) | full_text | confirmed |
| C-012 | Achkar et al., Distinct Charge Orders in the Planes and Chains of Ortho-III-Ordered YBa2Cu3O6+d Superconductors Identified by Resonant Elastic X-ray Scattering, arXiv:1207.3667 (2012) | full_text | confirmed |
| C-013 | Achkar et al., Orbital symmetry of charge density wave order in La1.875Ba0.125CuO4 and YBa2Cu3O6.67, arXiv:1409.6787 (2014) | full_text | confirmed |
| C-014 | Notbohm et al., One- and Two-Triplon Spectra of a Cuprate Ladder, Phys. Rev. Lett. 98, 027403 (2007) | full_text | confirmed |
| C-015 | Peets et al., X-ray absorption spectra reveal the inapplicability of the single-band Hubbard model to overdoped cuprate superconductors, Phys. Rev. Lett. 103, 087402 (2009) | full_text | corrected |
| C-016 | Aligia, Calculation of the four-spin cyclic exchange in cuprates, Phys. Rev. B 98, 125118 (2018) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary information was not available (no arXiv ancillary files, no published version found).
- Most sources were read as preprints, including those behind B-11, E-05 and F-08.
- No raw data. Values read from figures carry the stated reading uncertainty; the correlation-length and geometry estimates are the review's own.
- The Slater-Koster, Patterson and spin-wave arguments are textbook reasoning applied by the review, not calculations for this material.
- References [14]-[16], [36], [40] were not read.
- No person has checked this review.
