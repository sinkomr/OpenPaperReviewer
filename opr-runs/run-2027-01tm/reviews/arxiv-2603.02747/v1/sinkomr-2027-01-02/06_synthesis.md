# Review of "Coherent magnetic excitations in a topological Kondo semimetal"

| | |
|---|---|
| Paper | arXiv:2603.02747v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports time-of-flight inelastic neutron scattering on CeNiSn and argues from DFT+U/RPA and DFT+DMFT that the excitations are interband transitions of topological heavy bands in a Kondo insulating state. The mapping of dispersive, temperature-dependent magnetic excitations over a wide momentum range stands. The spin gap holds only in weaker form: the plotted temperature contrast is largely thermal population. The origin in renormalised bands is only suggested, because the calculation uses bands without spin-orbit coupling and a chosen energy scale and disagrees with the paper's own Fig. 2 at (0 1 L). The conclusion that CeNiSn is a Kondo insulator is contradicted by the paper's own calculation and by cited transport work. The main reason is that the chain from spectra to topology is never tested: nothing measured depends on the topological index.

**In plain language.** The researchers fired neutrons at a crystal and saw clear patterns of magnetic motion that appear when it is very cold. Those measurements are valuable. The further claim that they reveal an exotic "topological insulator" does not follow from them, and the material is known to conduct like a metal. The drop in signal at low energies is also much smaller once an ordinary effect of temperature is allowed for.

## 2. What the paper establishes

- Dispersive magnetic excitations over an extended momentum range that weaken on warming (B-06), with stripes at K = 0.5 and 1.5 near 4 meV (B-04), maxima at (0 1 0) and (0 0 1) near 2 meV (B-02, B-03), and dispersion along K and L (B-07, B-08, B-11).
- A finite low-energy response at 0.3 K (C-04).
- Within DFT+DMFT, f states that become coherent on cooling (E-01). Background claims A-01, A-02, A-04 and A-05 are supported.
- Methods done well: isotope-substituted crystals, wide energy and momentum coverage at three temperatures, and unsubtracted maps shown alongside the difference maps.

## 3. Main problems

### 3.1 Critical

#### I-1: The spectra do not show topology (F-01, F-03)

The invariant comes from DMFT; the calculation compared with data is DFT+U without spin-orbit coupling, whose bands the paper says are metallic with crossings that spin-orbit coupling removes (p. 7). The link is an unshown "quite similar" (p. 7); the DMFT susceptibility is in Fig. S7, not supplied, and peaks near 7 meV. No measured feature would differ if the index were trivial, and surface states were not probed. A predicted spectral signature that separates topological from trivial bands, and its observation, would be needed.

#### I-2: "Kondo insulator" (F-02)

The title says semimetal. The introduction says the best samples are metallic; the 12 K calculation has no full gap and a closed indirect gap (pp. 6-7); in Fig. 4D bands cross the zero line. Specific heat and transport to 35 mK find a metal [C-001, C-002]. The abstract's "identification of a Kondo insulator" does not stand. What the model supports is narrower: a semimetal with a direct gap and a nontrivial index.

### 3.2 Major

#### I-3: The heavy-band origin is suggested, not established (D-06, D-01, D-05)

The calculated bands are divided by 60, attributed to [39]; that work fits about 40 for CeCu2Si2 and states no common value [C-006]. The Methods call 60 comparable to DMFT (p. 10) but give no DMFT value, so the energy match is in effect an input. At (0 1 L) the data have a weak feature near 3 meV and little at 4 meV (Fig. 2C), while the calculation is strong and flat at 4 meV (Fig. 2G): the measured drop from (0 0.5 L) is at least fourfold, the calculated one about 1.2. Fig. 2E does have a maximum at (0 0.5 0) and more low-energy weight toward the zone centre, but no separate 2 meV peak (D-03, D-04). Local antiferromagnetic or spin-liquid explanations named in the introduction are not tested. Heavy-band transitions remain a plausible source. A calculation with spin-orbit coupling and a stated, non-fitted renormalisation, compared on common cuts with a competing model, would resolve it.

#### I-4: The spin gap and the temperature comparison (C-01, C-02)

Fig. 3 compares intensity, which by detailed balance includes 1/(1 - exp(-E/kT)) [C-007]. At 0.5 meV an unchanged chi'' looks 4.5 times stronger at 23 K than at 0.3 K. Applying the factor to the digitised points of all six panels, the 12 K/0.3 K ratio at 0.7-1.5 meV is 1.5-1.8 (raw 2.3-2.7), and at 0.12-0.7 meV 0.6-0.9 (raw 1.8-2.8). So a partial suppression near 1 meV survives at all six wavevectors, with none below. This assumes a small constant background; subtracting 0.01 (the inset shows about 0.005) gives 2.1-2.8 and 0.8-1.4, and a larger background would restore depletion at low energy. At 0.3 K alone the spectra are also lower near 1 meV than at higher energy at several wavevectors (Fig. 3), which supports a partial gap. A related, minor issue affects Fig. 2A-D: 23 K data are subtracted from 0.3 K data, negative differences appear as uniform zero, and real 23 K magnetic signal is removed (B-10). chi'' with a measured background would settle it.

![Fig. 3 as plotted and after the thermal factor](figures/fig3_bose.png)

*Compare the black squares with the others: far below them in intensity (top), close to or above them below 0.7 meV after the thermal factor (bottom). Redrawn from Fig. 3 of Zheng et al., arXiv:2603.02747v1; digitised by this review, error bars and points below 0.12 meV omitted.*

#### I-5: Topological insulating state in the model (E-06)

Within one DFT+DMFT set-up at 12 K, the N-band manifold has strong index 1 along the plotted planes. The state has no gap at the Fermi level, the invariant used is formulated for insulators [C-009], and robustness to U and double counting is not shown. The narrower statement, a model topological semimetal, stands.

## 4. Minor and cosmetic points

- (1;000) needs ky planes for the middle index; only kx and kz are shown [C-008] (E-05).
- Direct gap shown only on a path; Fig. 4D has no energy axis (E-04).
- No calculation supports a gap opening below 12 K; an earlier neutron paper quotes a 20 K coherence temperature, not 9 K (E-02) [C-004].
- After thermal correction, 12 K shows no depletion relative to 23 K (E-08).
- 7 meV against 4-5 meV measured (E-03).
- U is given for "Sn(3d)", a filled core shell (recalled, not checked) (E-09).
- Figs. 2A-D are 0.3 K minus 23 K differences, not spectral weights, and hide negative values (B-10).
- The agreements with Fig. 2E are qualitative: no shift of the peak to 2 meV and no separate zone-centre mode (D-03, D-04).
- Dispersion is still visible at 12 K (B-09); intensity along H is not momentum independent (B-14).
- The "still lacking" statement needs a narrower scope (A-03).
- Not evaluable for want of Figs. S1-S8: B-01, B-05, B-12, B-13, C-03, D-02, E-07.
- Methods wording: "Chern number" and "quantum anomalous Hall" where a Z2 index is meant; Im Sigma called negligible while -14 meV is quoted at 12 K.

## 6. References

[19], [20], [32], [33], [34] support their uses (abstracts only, except [20]). [28]-[30] were read as background to E-06. [39] does not support "a factor of 60, as commonly considered". [41] supports the method for insulators, applied here to a semimetallic state. [3] supports the background. [38] and [40] were not read.

## 7. Methods

The measurement and its coverage are strong. The weak points are the temperature comparison without thermal correction or stated background (Topic 2), a theory comparison with a chosen scale and no spin-orbit coupling (Topic 3), incomplete topology checks (Topic 4) and an absent supplement (Topic 5).

## 8. What would settle the open questions

1. Bose-corrected chi''(Q,E) at 0.3, 12, 23 K with a measured background (smallest set, with 2 and 3).
2. Susceptibility with spin-orbit coupling and a justified renormalisation, overlaid on cuts including (0 1 L), against a local-moment model.
3. An observable that differs between topological and trivial bands; or drop the spectroscopic-topology and insulator claims.
4. ky Wilson loops, three-dimensional gap, U and double-counting scan.
5. Supplementary figures and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: momentum-dependent magnetic excitations | established |
| C-01: spin gap in the coherent state | established in part |
| D-06: excitations arise from renormalised heavy bands | established in part |
| E-06: DMFT shows a topological Kondo insulating state | established in part |
| F-01: INS probes topological heavy bands | not established |
| F-02: identification of a Kondo insulator | contradicted |
| F-03: topological state manifest in spectroscopy | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | the best samples were eventually shown to be metallic at… | 1 | Supported | none | High |
| A-02 | at low temperatures magnetic excitations accompanied by a… | 1 | Supported | none | Medium |
| A-03 | both experimental and theoretical probes of the nature of… | 2 | Partially Supported | Minor | Medium |
| A-04 | These renormalized bands can host non-trivial topologies… | 1 | Supported | none | High |
| A-05 | In Kondo insulators the many-body Kondo lattice effect… | 1 | Supported | none | High |
| B-01 | The intensities were normalized to absolute units by… | 1 | Cannot Evaluate | Minor | High |
| B-02 | With an energy integration range of 1.5 - 2.5 meV, the… | 1 | Supported | none | Medium |
| B-03 | There is also additional magnetic scattering in this energy… | 2 | Supported | none | Medium |
| B-04 | At higher energies in the range 3.5 - 4.5 meV, strong… | 1 | Supported | none | High |
| B-05 | at intermediate energy ranges (2.5 - 3.5 meV; Fig. S2),… | 2 | Cannot Evaluate | Minor | High |
| B-06 | The INS response exhibits momentum-dependent magnetic… | 2 | Supported | none | High |
| B-07 | along (0 K 0), the strongest intensity is at around 4 meV… | 1 | Supported | none | High |
| B-08 | along (0 0.5 L), the excitations initially move upwards in… | 1 | Supported | none | High |
| B-09 | At 12 K the Q-dependence of the magnetic excitations is not… | 1 | Partially Supported | Minor | Medium |
| B-10 | obtained by subtracting the 23 K data from that at 0.3… | 2 | Partially Supported | Minor | High |
| B-11 | along (0 K 0) the excitation has maximum energy and… | 1 | Supported | none | Medium |
| B-12 | there is a second weaker branch that decreases more rapidly… | 2 | Cannot Evaluate | Minor | High |
| B-13 | the excitation along (0 0.5 L) splits into two… | 2 | Cannot Evaluate | Minor | Medium |
| B-14 | there is little discernable momentum dependence along (H… | 1 | Partially Supported | Minor | Medium |
| C-01 | At 0.3 K, it can also be seen that the scattering intensity… | 2 | Partially Supported | Major | Medium |
| C-02 | all show a depletion of the intensity at low energies at… | 2 | Partially Supported | Major | Medium |
| C-03 | although this is less pronounced for Q ∥ a∗ ; Fig.… | 2 | Cannot Evaluate | Minor | High |
| C-04 | the persistence of a quasielastic contribution at the… | 1 | Supported | none | Medium |
| D-01 | taking into account an effective mass renormalization of a… | 2 | Unsupported | Major | Medium |
| D-02 | using a band-independent renormalization factor Z = 1/60,… | 2 | Cannot Evaluate | Minor | High |
| D-03 | namely there is a maximum intensity at (0 0.5 0), which… | 2 | Partially Supported | Minor | Medium |
| D-04 | At the zone center there is an increase in intensity, in… | 2 | Partially Supported | Minor | Medium |
| D-05 | the calculated dynamical susceptibility lacks… | 2 | Partially Supported | Major | Medium |
| D-06 | electronic structure calculations corroborate as arising… | 3 | Partially Supported | Major | Medium |
| E-01 | At high temperatures (290 K), the Ce-4f orbitals form local… | 1 | Supported | none | Medium |
| E-02 | the temperature is still above the Kondo-coherence… | 2 | Unsupported | Minor | Medium |
| E-03 | the strongest intensity being at around 7 meV, close to… | 2 | Partially Supported | Minor | Medium |
| E-04 | This exhibits a gap between the N -th and (N + 1)-th states… | 2 | Partially Supported | Minor | Medium |
| E-05 | Thus, the complete Z2 invariant is… | 3 | Partially Supported | Minor | High |
| E-06 | Dynamical-mean field theory demonstrates that this… | 3 | Partially Supported | Major | Medium |
| E-07 | Such band crossings are lifted when spin-orbit coupling is… | 2 | Cannot Evaluate | Minor | High |
| E-08 | The DMFT calculations at 12 K still lack the full opening… | 2 | Unsupported | Minor | Medium |
| E-09 | we assigned U values of 7.0 eV for Ce(4f ), 5.1 eV for… | 1 | Unsupported | Minor | Medium |
| F-01 | hence the INS probes bulk excitations of heavy topological… | 3 | Unsupported | Critical | Medium |
| F-02 | This identification of a Kondo insulator addresses the… | 3 | Contradicted | Critical | High |
| F-03 | demonstrates the manifestation of a topological many-body… | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Izawa et al., Metallic ground state of CeNiSn, Phys. Rev. B 59, 2599 (1999) | abstract | confirmed |
| C-002 | T. Terashima et al., Resistivity, Hall effect, and Shubnikov-de Haas oscillations in CeNiSn, Phys. Rev. B 66, 075127 (2002) | full_text | confirmed |
| C-003 | T. J. Sato et al., Neutron scattering study of antiferromagnetic correlations in the Kondo semiconductor CeNiSn, J. Phys.: Condens. Matter 7, 8009 (1995) | abstract | confirmed |
| C-004 | H. Kadowaki et al., Quasi-One-Dimensional Antiferromagnetic Correlation in the Kondo Semiconductor CeNiSn, J. Phys. Soc. Jpn. 63, 2074 (1994) | abstract | confirmed |
| C-005 | T. E. Mason et al., Spin gap and antiferromagnetic correlations in the Kondo insulator CeNiSn, Phys. Rev. Lett. 69, 490 (1992) | abstract | confirmed |
| C-006 | Y. Song et al., High-energy magnetic excitations from heavy quasiparticles in CeCu2Si2, npj Quantum Materials 6, 60 (2021) | full_text | confirmed |
| C-007 | G. Xu, Z. Xu, J. M. Tranquada, Absolute cross-section normalization of magnetic neutron scattering data, Rev. Sci. Instrum. 84, 083906 (2013) | full_text | confirmed |
| C-008 | L. Fu, C. L. Kane, E. J. Mele, Topological insulators in three dimensions, Phys. Rev. Lett. 98, 106803 (2007) | full_text | confirmed |
| C-009 | Z. Wang, S.-C. Zhang, Simplified topological invariants for interacting insulators, Phys. Rev. X 2, 031008 (2012) | full_text | confirmed |
| C-010 | M. Dzero, J. Xia, V. Galitski, P. Coleman, Topological Kondo Insulators, Annu. Rev. Condens. Matter Phys. 7, 249 (2016) | full_text | confirmed |
| C-011 | T. Takabatake et al., Magnetoresistance and Hall effect in the Kondo-lattice system CeNiSn with an anisotropic energy gap, J. Magn. Magn. Mater. 108, 155 (1992) | metadata | unverified |
| C-012 | S. Raymond et al., Low energy excitations in CeNiSn, J. Magn. Magn. Mater. 190, 245 (1998) | metadata | unverified |
| C-013 | P.-Y. Chang, O. Erten, P. Coleman, Möbius Kondo insulators, Nature Physics 13, 794 (2017) | full_text | confirmed |
| C-014 | T. Yoshida, A. Daido, N. Kawakami, Y. Yanase, Efficient method to compute Z4-indices with glide symmetry and applications to the Möbius materials CeNiSn and UCoGe, Phys. Rev. B 99, 235105 (2019) | full_text | confirmed |
| C-015 | T.-S. Nam et al., Topological bulk band structures of the hourglass and Dirac nodal-loop types in Ce Kondo systems: CeNiSn, CeRhAs, and CeRhSb, Phys. Rev. B 99, 125115 (2019) | abstract | confirmed |

## Appendix C: Limits of this review

- Figs. S1-S8 were not supplied; no ancillary files and no published version was found listed.
- C-001, C-003, C-004, C-005 and C-015 were read as abstracts only; two repository copies were refused by the network proxy. C-011 ([40]) and C-012 ([38]) were not read.
- Sources read on arXiv were not compared with their published versions.
- Values from Fig. 3 were digitised from the vector graphics; values from Figs. 1, 2 are read from colour scales (about ±10-15% of full scale). The background in Fig. 3 is unknown.
- No raw data, input files or code were available; no calculation was rerun.
