# Review of "Beyond Equilibrium Raman Thermometry: Fermi-Level Control of the Anti-Stokes Response in Graphene"

| | |
|---|---|
| Paper | arXiv:2610.10159, v2 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the G-mode anti-Stokes intensity of monolayer graphene, under 633 nm continuous-wave light, falls as the Fermi level is moved away from neutrality while the Stokes intensity stays nearly constant. The central observation holds for electrolyte gating: it appears in four datasets, reverses on returning to neutrality, and a silicon reference stays near 300 K (B-01, B-02, C-02, C-06). The statements built around it are weaker. The back-gate and chemical-doping support is thin, and the figure said to show all methods collapsing omits chemical doping (B-03, B-04). The power response is strongest at neutrality (D-02), though its symmetry depends on a fixed intercept (D-04). The mechanism is not tested, and one step of the argument, that a larger electronic heat capacity lowers a continuous-wave steady-state temperature, does not follow (F-01).

**In plain language.** Shining a laser on graphene, the authors measure light that gained energy from atomic vibrations. That signal gets weaker when extra electrons or holes are added with a voltage, and this is well shown. Why it happens is still open, and some of the wider statements need more data.

## 2. What the paper establishes

- Under electrolyte gating the anti-Stokes G area falls away from neutrality, the Stokes area is nearly constant, and the effect reverses (B-01, B-02). The ratio changes several-fold (C-08).
- The ratio is far above the 300 K value while the Si mode reads about 300 K, so it is not lattice temperature and is unlikely to be an optical-path artifact (C-01 to C-04, C-06).
- The ratio has a gate-dependent component that the data do not assign to a mechanism (G-02); the power dependence alone cannot separate mechanisms, as the paper says (D-05).
- The power slope of the ratio is largest at neutrality and clearly smaller at +/-0.5 V, with or without the fixed intercept (D-02).
- The ratio keeps falling where the Stokes linewidth has saturated (E-01, E-02).
- Method strengths shown: spectral response correction checked by the Si reference (A-03), and a localized droplet that gives a measurable anti-Stokes signal (A-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The cross-platform support is thinner than stated (B-03, B-04)

Electrolyte gating carries the result. The back gate is shown by one spectrum pair (Fig. S4) and pooled ratios that start near 110 meV and scatter widely; chemical doping is one irreversible pair whose doped anti-Stokes peak is not resolved (Fig. S5). Fig. S6, cited for a collapse of all approaches, contains no chemical-doping data, and no plotted back-gate point is at the neutrality reference its caption describes. Resolve with ratios and uncertainties for each platform, including back gating through neutrality.

#### I-2: The mechanism is argued from steps that do not hold as written (F-01, G-01)

A heat capacity sets how fast a temperature changes, not its value under constant illumination; ref. 4 itself sets the steady state by power balance [C-007], and ref. 20 treats transient cooling [C-008]. That carrier density controls the response is shown; that electronic phase space is the important route is a hypothesis. A steady-state rate model, or correlation measurements against gate voltage, would test it.

#### I-3: A probe of coupling and dynamics is not yet demonstrated (G-03)

The ratio responds to gating, but the paper's own comparison shows it does not follow the linewidth, its stated probe of electron-phonon coupling, and no dynamics are measured. The supported statement is that anti-Stokes intensity is a sensitive indicator of gate-dependent non-equilibrium behaviour.

## 4. Minor and cosmetic points

- The C values of 0.5-0.7 (p. 9-10) equal 300 K divided by the apparent temperature. As a multiplicative prefactor on Eq. 2 the ratios need C of about 12-42, and in the form used in ref. 15 (no photon factor, C = 0.85 +/- 0.15 at very low power) about 22-77 [C-003]. The conclusions do not use these values (C-05).
- The power series has no error bars, and at +0.3 and +0.5 V is not monotonic (D-01). Free-intercept refits of the read points give 24 +/- 5 (0 V), 18 +/- 4 (-0.3 V), 8 +/- 8 (+0.3 V), 8 +/- 2 (-0.5 V) and 6 +/- 4 (+0.5 V) W^-1; symmetry and the small plotted errors rest on the fixed intercept (D-04).
- The abstract of the lifetime study [C-012] assigns the shortening in thin layers to the substrate, not to electrons, and the preprint of ref. 35 does not invoke it [C-005]; the full texts may differ (F-05).
- The patterned sample's density, 9.5e12 cm^-2, is about eight times what Eq. 1 implies for its G positions (A-01).
- Eq. 1 is linear, without uncertainty, and applied down to neutrality (A-04). Ref. 28 for it could not be opened.
- The anti-Stokes linewidth is too uncertain to show a Kohn-anomaly trend (B-05).
- No temperature or ratio is given for chemical doping, though the text speaks of cooling under it (C-07).
- 0.0011 should be 0.00093 with Eq. 2 as written (D-03).
- "Matrix element" should be the electron-hole decay rate (E-03). The linewidth argument from ref. 36 is not derived (E-04).
- Fig. 5 is a schematic; the correlated channel is a hypothesis, as the paper says (F-02).
- Ref. 35 is theory, not direct evidence (F-03); the ref. 27 statement could not be checked (F-04).
- "Extend to CW" should be worded as Fermi-level control (G-04); exclusivity of the platform is not tested (G-05).
- In Fig. 2b the panel titles "Stokes" and "anti-Stokes" are swapped. The E_F sign on its top axis appears opposite to the stated V_G convention. Fig. S2 points do not follow a single isostrain line. The data-repository link is a placeholder.

## 6. References

All 38 numbered records match. Refs 8, 16, 26 and 37 support their use. Refs 4, 15, 18, 20, 35 and 36 support it in part. Ref. 38, on its abstract, does not support its use. Ref. 27 could not be judged from its abstract, and ref. 28 was not read. Refs 8, 15, 16, 26, 36, 4, 20 and 35 were read as preprints, so published wording may differ.

## 7. Methods

Sound: response calibration with a Si check; Poisson-weighted line-shape fits; electrolyte replication across four datasets. Gaps: no low-power graphene calibration or interference correction (estimated here at about 1.2 in the ratio, not enough to remove the excess); no uncertainties on ratios; an untested intercept; two Fermi-level or density scales that disagree; device numbers not stated.

## 8. What would settle the open questions

There are no Critical findings. In order of weight:

1. A steady-state model of hot carriers and G phonons against E_F, or photon-correlation data (I-2, I-3).
2. Back-gate ratios through neutrality and several chemical doping levels, all in Fig. S6 (I-1).
3. A power series from well below 1.5 mW at several gate voltages, repeated, with error bars and free-intercept fits (D-04, C-05).
4. A capacitance cross-check of E_F and a stated definition of C.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: anti-Stokes falls, Stokes flat (electrolyte) | established |
| B-02: reversibility | established |
| B-03: same with back gate and chemical doping | established in part |
| C-02: Si reference near 300 K | established |
| C-04: high temperature is not lattice heating | established |
| C-06: departure from equilibrium population | established |
| C-08: several-fold fall of the ratio | established |
| D-02: power response peaks at neutrality | established |
| G-01: important role of electronic phase space | established in part |
| G-02: gate-dependent electronic component | established |
| G-03: probe of coupling and non-equilibrium phonons | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Doping of the patterned sample | 1 | Partially Supported | Minor | Medium |
| A-02 | Anti-Stokes signal detected | 1 | Supported | none | High |
| A-03 | Response calibration | 1 | Supported | none | Medium |
| A-04 | Fermi level from G shift | 1 | Partially Supported | Minor | Medium |
| B-01 | Electrolyte gating: anti-Stokes falls, Stokes flat | 2 | Supported | none | High |
| B-02 | Reversibility | 1 | Supported | none | Medium |
| B-03 | Same effect with back gate and chemical doping | 2 | Partially Supported | Major | High |
| B-04 | All platforms collapse on one trend | 2 | Unsupported | Major | High |
| B-05 | Frequency and width of both branches | 1 | Partially Supported | Minor | High |
| C-01 | Apparent G temperature | 2 | Supported | none | Medium |
| C-02 | Si reference near room temperature | 1 | Supported | none | High |
| C-03 | Optical-path artefact disfavoured | 2 | Supported | none | Medium |
| C-04 | High temperature is not lattice heating | 2 | Supported | none | Medium |
| C-05 | Room-temperature C factor | 2 | Contradicted | Minor | High |
| C-06 | Deviation from equilibrium population | 2 | Supported | none | High |
| C-07 | Cooling would be needed under doping | 1 | Partially Supported | Minor | High |
| C-08 | Several-fold fall of the ratio | 2 | Supported | none | High |
| D-01 | Linear in power at every gate voltage | 2 | Partially Supported | Minor | High |
| D-02 | Power response peaks at neutrality | 2 | Supported | none | Medium |
| D-03 | Value of the thermal intercept | 1 | Contradicted | Minor | High |
| D-04 | Symmetric decrease of slopes | 2 | Partially Supported | Minor | High |
| D-05 | Power dependence does not separate mechanisms | 1 | Supported | none | High |
| E-01 | Single linear trend without a kink | 2 | Supported | none | Medium |
| E-02 | Width has a bilinear crossover | 1 | Supported | none | High |
| E-03 | Ratio does not track the matrix element | 2 | Partially Supported | Minor | Medium |
| E-04 | Linewidth alone would give the opposite trend | 2 | Cannot Evaluate | Minor | Low |
| F-01 | Heat capacity lowers the steady state | 2 | Unsupported | Major | High |
| F-02 | Correlated contribution via phase space | 3 | Unsupported | Minor | Medium |
| F-03 | Where correlation has been seen | 1 | Partially Supported | Minor | Medium |
| F-04 | Earlier monolayer power dependence | 1 | Cannot Evaluate | Minor | Medium |
| F-05 | Cause of short phonon lifetimes | 2 | Unsupported | Minor | Medium |
| F-06 | Lifetime study of gated graphene | 1 | Supported | none | Medium |
| F-07 | Biased graphene temperatures | 1 | Supported | none | High |
| G-01 | Role of electronic phase space | 3 | Partially Supported | Major | Medium |
| G-02 | Carrier-density-dependent component | 2 | Supported | none | Medium |
| G-03 | Probe of coupling and phonon dynamics | 2 | Partially Supported | Major | High |
| G-04 | Extension to CW excitation | 2 | Partially Supported | Minor | Medium |
| G-05 | Microdroplet platform is unique | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al. 2011 (ref 28) | metadata | unverified |
| C-002 | Lazzeri and Mauri 2006 | full_text | confirmed |
| C-003 | Berciaud et al. 2010 | full_text | confirmed |
| C-004 | Ferrante et al. 2018 | full_text | confirmed |
| C-005 | Parra-Murillo et al. 2016 (preprint) | full_text | confirmed |
| C-006 | Guimarães et al. 2020 | full_text | confirmed |
| C-007 | Graham et al. 2013 | full_text | confirmed |
| C-008 | Bistritzer and MacDonald 2009 | full_text | confirmed |
| C-009 | Weigl et al. 2026 | abstract | confirmed |
| C-010 | Kasperczyk et al. 2015 | full_text | confirmed |
| C-011 | Jorio et al. 2015 | abstract | confirmed |
| C-012 | Kang et al. 2010 | abstract | confirmed |
| C-013 | Wu et al. 2012 | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. 28 (source of Eq. 1) was not read; refs 18, 27, 37 and 38 only as abstracts; ref. 5 not read. Several others were read as preprints.
- Values from plots were read by eye (about +/-0.001 in ratio for Fig. 3b, +/-0.0005 for Fig. 4). The -0.3 V, 2.0 mW point is not visible.
- Raw spectra and data were not available. The interference and hot-phonon estimates use assumed optical constants and rates and are order-of-magnitude.
- Literature search for earlier gate-dependent anti-Stokes studies was brief.
