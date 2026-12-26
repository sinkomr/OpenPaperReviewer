# Review of "Superconductivity on the verge of metal-insulator transition in Cu1-xZnxIr2S4 probed by muSR"

| | |
|---|---|
| Paper | arXiv:2607.04628v1 |
| Notices on the paper | none found (arXiv listing and Crossref record of doi:10.7566/JPSJ.95.083701; the published version was not opened) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transverse-field muSR on polycrystalline Cu1-xZnxIr2S4 (x = 0.3, 0.4) and argues for a fully gapped s-wave superconductor in the dirty limit, then links it to superconductivity in CuIr2S4 under pressure. The central measurement largely holds: the relaxation rate is flat at low temperature, a refit with a textbook dirty-limit s-wave form agrees with the x = 0.3 data, the penetration depth of 1.1 to 1.3 um follows from the fitted widths, and the dirty limit is supported. "Consistent with s-wave" stands; "firmly establish an isotropic" state does not, and x = 0.4 cannot discriminate between gap forms. Two printed equations do not produce the plotted curves. The most serious problem is the closing framework, in which disorder is the primary axis and high Tc appears in cleaner regimes: the cleanest high-pressure regime in the cited study has a lower Tc than the more resistive one.

**In plain language.** Muons were used to measure how magnetic field penetrates a superconductor. The data fit the most ordinary kind of superconductivity, although not precisely enough to rule out every alternative. The broader idea that removing disorder would raise the transition temperature is not shown by the evidence given.

## 2. What the paper establishes

- A superconducting contribution to the muSR linewidth at both compositions, flat below about 0.9 K (C-01, B-04).
- Consistency with fully gapped s-wave pairing (E-01). For x = 0.3 a clean line-node gap is excluded by the flat low-temperature data.
- An effective penetration depth of 1.09 um (x = 0.3) and 1.29 um (x = 0.4), reproduced from Table I (C-06), and a large GL parameter (C-07).
- The dirty limit (E-03), which the penetration depth and coherence length support independently of the quoted resistivity.
- A field dependence at x = 0.3 slower than vortex overlap alone would give with Bc2 = 5.41 T, with no sign of extra suppression (D-01, D-05).
- Accurate statements of the high-pressure Tc values, and of the comparison cases (F-01, D-06, E-05).

![Refits of the x = 0.3 data](figures/refits_x03.png)

*Redrawn for this review from data points digitised from Figs. 2a and 3 of Kojima et al., arXiv:2607.04628v1; the curves are this review's. (a) Eq. (10) as printed against the linear sum that matches the paper's curve (b). (b) Three temperature laws; the "Tc spread" curve averages as in Eq. (7).*

## 3. Main problems

### 3.1 Critical

#### I-1: The disorder framework is not supported by the evidence it cites (F-09, F-10)

The conclusion proposes electronic disorder and the Mott-Ioffe-Regel limit as "the primary axis", with high Tc unmasked in cleaner regimes. No quantity relating disorder to Tc is shown. In the cited study [C-001] the lowest resistance, at 224 GPa, belongs to SC-II with Tc about 7.5 K, while SC-I reaches 18.2 K at higher resistance; where both coexist, one sample state at one pressure has two transition temperatures. The paper itself calls SC-II the lower-Tc phase (p.1) and the cleaner one (p.4). Part of SC-I does show Tc rising as resistance falls (18 to 79 GPa), so disorder may play some role; that is weaker than the proposal. The source's introduction does say, without data, that substitutional disorder limits Tc, and its two coexisting phases may be separate domains. F-09 (Critical) is Unsupported. F-10 (Major) is Partially Supported: higher Tc in pressure-reorganised phases is established, unmasking by cleanliness is not. Both have Medium confidence, because raw cell resistance is not resistivity and the source was read as a preprint. Resolution: Tc against intrinsic resistivity at fixed structure.

### 3.2 Major

#### I-2: The high-pressure link rests on a partial reading of the resistance curves (F-07, F-08, F-05)

The paper says the normal-state resistance drops back to the low-pressure level only in SC-II (p.4). In the source's Fig. 1c a comparably low value is indeed reached only above the SC-II onset, but most of the fall happens within SC-I, which is still present and has its highest Tc at 133 GPa (about 0.5 Ohm) [C-001]. The source measures no suppression of lattice disorder by pressure, and argues that the cubic Zn-substituted phase and the orthorhombic pressure phase probably pair differently. Strong scattering in part of SC-I is plausible; a common origin is a hypothesis.

#### I-3: The mean free path and "kF l < 1" inside the grains (E-07, E-08)

In the dirty limit, resistivity fixes the penetration depth [C-011]. A resistivity of 1e-2 Ohm cm would give lambda of about 6 um; the measured 1.09 um corresponds to about 3e-4 Ohm cm and kF l of about 5 to 9 (calculation; assumes weak-coupling dirty s-wave and full volume fraction). The quoted resistivity is probably raised by grain boundaries (hypothesis). The further statement that disorder lowers Tc from 18 K to 3 K has no evidence; weak non-magnetic disorder leaves the s-wave gap unchanged, although localisation near the transition is outside that treatment [C-011].

#### I-4: "Isotropic" and "smeared out" go beyond the data (E-02, E-04)

Powder muSR with these errors excludes clean line nodes at x = 0.3 but does not bound gap anisotropy; a dirty nodal T^2 form is only mildly disfavoured (chi-squared 34.9 against 31.2 for 20 degrees of freedom), and x = 0.4 does not discriminate. Disorder averages anisotropy of a gap of one sign. A sign-changing gap would instead be suppressed [C-010], so the dirty limit cannot turn unconventional pairing into an s-wave state.

## 4. Minor and cosmetic points

- The inhomogeneity inferred from the departure from the two-fluid T^4 law, which has no microscopic basis [C-010], is not required by the muSR data: a dirty s-wave fit with one Tc of 2.93 K gives 31.2/20 against 28/19 with a spread. The susceptibility suggests some broadening, and no conclusion depends on it (C-03).
- Eq. (7) integrates from Tc = 0 and diverges; the plotted curves and Table I follow sigma^2 = sigma0^2 int_T^inf [1-(T/Tc)^4]^2 P dTc + sigma_n^2 (C-04).
- Curve (b) of Fig. 3 and sigma_c = 0.036 MHz follow a linear sum, not Eq. (10); Eq. (10) as printed gives sigma_c of about 0.048 MHz (D-03).
- The 3 T point lies 0.044 MHz (5.5 times eps_B) above Eq. (9), not about 0.02 MHz (D-04).
- The free-Bc2 fit is satisfactory only if eps_B is added to the errors; the value depends on the formula (D-02).
- The stated inputs give a mean free path of 0.16 to 0.66 nm, not 0.7 to 1.4 nm (E-06).
- SC-II onset: 111.8 GPa (p.1) against 118.8 GPa (p.4) (F-02).
- Tc distribution values are model-dependent, and the x = 0.4 width is not significant (C-05).
- Field dependence was measured for x = 0.3 only (D-07).
- The cited work supports superconductivity from x of 0.25 to 0.3 and at most 3.4 K; it reports phase coexistence below x of about 0.4; hopping conduction is reported below TMI; above it ρ follows the same function inverted (A-02, A-03, A-04).
- sigma_n is fitted, not taken from the earlier study, and is larger at x = 0.4 although there is less Cu (B-03).
- The two-fluid law is presented as the expected form (C-02).
- "Verge of the MI transition" up to 224 GPa and the tenfold resistance hold for part of the range (F-03, F-06).
- Pairing glue and "robust pairing interaction" are speculation or do not follow (E-09, E-10).
- Not evaluable: resistivity increase with Zn (A-05), bulk characterisation (B-01), eps_B (B-05), pressure comparison from [7] (F-04).

## 6. References

[29] supports the pressure and Tc values; it states as motivation, without data, that substitutional disorder limits Tc, and does not show the disorder framework. [27] and [26] (abstracts) support superconductivity from x of 0.25 to 0.3; [27] reports phase coexistence. [12] and [17] (abstracts) place hopping conduction in the insulating phase; [17] relates the metallic-phase resistivity to the same function. [21] covers lower Zn content. [41] and [39] support their use. [40] and [7] could not be read.

## 7. Methods

The Gaussian analysis and the extraction of lambda are sound. The temperature analysis uses an empirical law where microscopic forms are available. The field analysis reaches a robust qualitative result through a printed equation that was not the one plotted. Volume fraction, phase purity, sample transport, data and code are not reported. The disorder estimates were not checked against the measured penetration depth.

## 8. What would settle the open questions

1. Tc against intrinsic (single-crystal or optical) resistivity at fixed structure, for both families. (Resolves the Critical issue, with item 2.)
2. Resistivity, not cell resistance, and structure against pressure from the same runs.
3. Low-temperature XRD, resistivity and muSR volume fraction of the two batches.
4. sigma_s(T) with smaller errors, fitted with isotropic, anisotropic and dirty-nodal forms; a field scan at x = 0.4.
5. Corrected Eqs. (7) and (10), the fit weights, and the data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: consistent with fully gapped s-wave | established |
| E-02: firmly establishes isotropic s-wave | established in part |
| E-03: dirty limit | established |
| E-04: scattering smears out unconventional anisotropy | established in part |
| C-06: penetration depth about 1 um or more | established |
| F-08: potential link with high-pressure phases | established in part |
| F-09: disorder as primary axis | not established |
| F-10: high Tc unmasked in cleaner regimes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | MI transition | 1 | Supported | none | Medium |
| A-02 | Superconducting range and maximum Tc | 1 | Partially Supported | Minor | Medium |
| A-03 | Zn substitution gives a metallic ground state | 1 | Partially Supported | Minor | Medium |
| A-04 | Transport above TMI | 1 | Partially Supported | Minor | Medium |
| A-05 | Zn raises resistivity tenfold | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Bulk characterisation | 1 | Cannot Evaluate | Minor | High |
| B-02 | Gaussian field distribution | 1 | Supported | none | Medium |
| B-03 | Nuclear width from earlier work | 1 | Partially Supported | Minor | Medium |
| B-04 | Spectra fits | 1 | Supported | none | Medium |
| B-05 | Apparatus systematic error | 1 | Cannot Evaluate | Minor | High |
| C-01 | Flat σs at low temperature | 2 | Supported | none | High |
| C-02 | Two-fluid temperature law | 1 | Partially Supported | Minor | High |
| C-03 | Deviation implies inhomogeneity | 2 | Partially Supported | Minor | Medium |
| C-04 | Equation (7) as printed | 1 | Contradicted | Minor | High |
| C-05 | Mean and width of the Tc distribution | 2 | Partially Supported | Minor | Medium |
| C-06 | Penetration depth of about 1 µm or more | 1 | Supported | none | High |
| C-07 | κ and type II | 1 | Supported | none | Medium |
| D-01 | Slower decrease than Eq. (9) | 1 | Supported | none | High |
| D-02 | Free Bc2 fit is satisfactory | 1 | Partially Supported | Minor | High |
| D-03 | Excess-relaxation fit with Eq. (10) | 1 | Contradicted | Minor | High |
| D-04 | Size of the 3 T deviation | 1 | Contradicted | Minor | High |
| D-05 | No field-induced suppression | 2 | Supported | none | Medium |
| D-06 | Nitride contrast case | 1 | Supported | none | High |
| D-07 | Both samples, T and B | 2 | Partially Supported | Minor | High |
| E-01 | Consistent with fully gapped s-wave | 2 | Supported | none | Medium |
| E-02 | Firmly establishes an isotropic s-wave state | 2 | Partially Supported | Major | Medium |
| E-03 | Superconductivity is in the dirty limit | 2 | Supported | none | Medium |
| E-04 | Scattering smears out unconventional anisotropy | 2 | Partially Supported | Major | Medium |
| E-05 | Borocarbide analogue | 1 | Supported | none | Medium |
| E-06 | Mean free path 0.7 to 1.4 nm | 1 | Contradicted | Minor | High |
| E-07 | Zn compounds are in the MIR limit, kFℓ < 1 | 2 | Unsupported | Major | Medium |
| E-08 | Disorder suppresses Tc from 18 K to 3 K | 3 | Unsupported | Major | Medium |
| E-09 | Strong pairing glue | 3 | Unsupported | Minor | High |
| E-10 | Survival shows robust pairing | 2 | Unsupported | Minor | Medium |
| F-01 | High-pressure phases | 1 | Supported | none | High |
| F-02 | SC-II onset | 1 | Contradicted | Cosmetic | High |
| F-03 | Verge of MI transition to 224 GPa | 2 | Partially Supported | Minor | Medium |
| F-04 | Pressure and Zn resistivity | 1 | Cannot Evaluate | Minor | Low |
| F-05 | Pressure removes lattice disorder | 3 | Unsupported | Major | Medium |
| F-06 | SC-I resistance is tenfold higher | 2 | Partially Supported | Minor | Medium |
| F-07 | Resistance drops back only in SC-II | 2 | Partially Supported | Major | Medium |
| F-08 | Potential link with Zn-substituted superconductivity | 3 | Partially Supported | Major | Medium |
| F-09 | Disorder as the primary axis | 3 | Unsupported | Critical | Medium |
| F-10 | High Tc is unmasked in cleaner regimes | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | B. Chen et al., Pressure-induced 18 K superconductivity and two superconducting phases in CuIr2S4, Phys. Rev. Lett. 136, 096505 (2026) | full_text | corrected |
| C-002 | G. Cao et al., Suppression of metal-to-insulator transition and appearance of superconductivity in Cu1-xZnxIr2S4, Phys. Rev. B 64, 214514 (2001) | abstract | confirmed |
| C-003 | H. Suzuki et al., Metal-insulator transition and superconductivity in spinel-type system Cu1-xZnxIr2S4, J. Phys. Soc. Jpn. 68, 2495 (1999) | abstract | confirmed |
| C-004 | A. T. Burkov et al., Anomalous resistivity and thermopower of the spinel-type compounds CuIr2S4 and CuIr2Se4, Phys. Rev. B 61, 10049 (2000) | abstract | confirmed |
| C-005 | K. Yagasaki et al., Hopping conductivity in CuIr2S4 spinel compound: I, J. Phys. Soc. Jpn. 75, 074706 (2006) | abstract | corrected |
| C-006 | K. M. Kojima et al., Magnetic frustration in iridium spinel compound CuIr2S4, Phys. Rev. Lett. 112, 087203 (2014) | full_text | confirmed |
| C-007 | K. Ohishi et al., Anomalous quasiparticle excitations in Y(Ni1-xPtx)2B2C, Physica B 326, 364 (2003) | abstract | confirmed |
| C-008 | M. Hiraishi et al., Anisotropic superconducting order parameter in Li-intercalated layered superconductor LixZrNCl, Phys. Rev. B 81, 014525 (2010) | full_text | confirmed |
| C-009 | E. H. Brandt, Properties of the ideal Ginzburg-Landau vortex lattice, Phys. Rev. B 68, 054506 (2003) | full_text | confirmed |
| C-010 | R. Prozorov and R. W. Giannetta, Magnetic penetration depth in unconventional superconductors, Supercond. Sci. Technol. 19, R41 (2006) | full_text | corrected |
| C-011 | S. Dutta, P. Raychaudhuri, S. S. Mandal, T. V. Ramakrishnan, Superfluid density in conventional superconductors: from clean to strongly disordered, arXiv (2021) | full_text | confirmed |
| C-012 | V. J. Emery and S. A. Kivelson, Superconductivity in bad metals, Phys. Rev. Lett. 74, 3253 (1995) | abstract | confirmed |
| C-013 | P. W. Anderson, Theory of dirty superconductors, J. Phys. Chem. Solids 11, 26 (1959) | metadata | unverified |
| C-014 | G. Oomi et al., Effect of pressure on the metal-insulator transition temperature in thiospinel CuIr2S4, J. Magn. Magn. Mater. 140-144, 157 (1995) | metadata | unverified |

## Appendix C: Limits of this review

- The published journal version was not opened.
- Full texts not reached: [26], [27], [12], [17], [41] (abstracts only); [7], [40] (not read). Searches: OpenAlex and arXiv title search; a repository copy of [12] sits on a host blocked in this session.
- [29], [21], [39] were read as arXiv preprints.
- Refits use digitised points and one nominal error bar per data set; chi-squared values are approximate and no raw spectra were available.
- The figure files embedded in the PDF contain fitting-software panels outside the visible area of Fig. 3; they were not used as evidence for any verdict.
- A web search result list showed a third-party page about this paper; it was not opened.
