# Review of "Cascading LO-phonon-mediated resonant energy transfer from excitons to Eu3+ for ultrahigh color purity red luminescence in europium-doped GaN"

| | |
|---|---|
| Paper | arXiv:2611.33891v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports photoluminescence (PL) from Eu-doped GaN grown by molecular beam epitaxy and argues that a Eu-related bound exciton (BX3, 3.478 eV) steps down through longitudinal-optical (LO) phonon states until its fifth, at 3.019 eV, excites the Eu 5D3 level. The measurements show narrow red Eu emission, excitation of it by exciton-energy and sub-gap light, and features spaced by 92 meV below the band edge. They do not show the proposed mechanism. The most important reason: with the paper's own Huang-Rhys factor (0.023) the features called the second to fifth phonon replicas are about ten thousand times too strong to be replicas of BX3, and the likelier reading is a separate band starting near 3.29 eV, also visible in the undoped control, such as the known donor-acceptor band of GaN. The excitation spectrum said to match those replicas one-to-one (Fig. 3e) is smooth where the replicas are.

**In plain language.** The authors grew a material that glows red and propose how energy gets from the crystal to the light-emitting europium atoms, rung by rung down a ladder of vibrations. The red glow is real. The evidence for the ladder is not there: one graph meant to show it is flat where it should have bumps, and the "rungs" are far brighter than the paper's own numbers allow.

## 2. What the paper establishes

- Eu-doped films show narrow 4f emission dominated near 622 nm at room temperature, with host luminescence strongly suppressed (D-01, D-02, D-10).
- A new strong line at 3.478 eV appears at 5 K in the doped film and not in the undoped control, which was grown with the same structure (C-01).
- Features spaced by 91-93 meV run from 3.39 to 3.02 eV (C-03), and those at 3.29-3.02 eV quench more slowly with temperature than BX3 (C-09).
- Both 5D0 detection windows share a slow decay component near 252 µs (D-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The 92 meV features are not shown to be replicas of BX3 (C-04, C-10)

S = 0.023 (p. 10) with Poisson statistics, which the paper invokes, gives I2/I1 = 0.012 and a summed 2-5 phonon weight of 2.7e-4 of the zero-phonon line. Fig. 3d shows "2LO" about 7 times taller than "1LO", and Fig. 3b gives (2-5LO)/BX = 2.7 at 5 K. The 2LO-4LO peaks share broad shoulders that 1LO lacks, and the undoped control, with no BX3, shows broad peaks at the same 3.29, 3.20 and 3.11 eV. GaN has a known ultraviolet donor-acceptor or e-A band near 3.27-3.3 eV with its own replicas [C-001] [C-002]. If the 3.294 eV peak starts such a band, its different temperature dependence (Fig. 3b) needs no Eu: the "non-equilibrium phonon emission" reading loses its support. Power- and time-resolved PL at 5 K would decide.

#### I-2: The excitation spectrum does not reproduce the replicas (C-06, C-07)

In Fig. 3e the 5 K PL has peaks near 376, 387, 398.5 and 411 nm; the PLE is a featureless plateau there. "Nearly perfect overlap" and "one-to-one correspondence" are not in the plotted data, so neither is the exclusion of defect-mediated excitation. A smooth sub-gap excitation band is what defect or tail absorption would give.

#### I-3: The 5LO-to-5D3 resonance and the cascade are not established (C-05, C-11, E-01)

No 5D3 level is measured in GaN:Eu. A free-ion table puts it at 3.024 eV [C-003]; the paper's own 470.5 and 543.0 nm PLE peaks lie 31 meV below their free-ion values, which would put 5D3 near 2.99 eV (my estimate, uncertain by some tens of meV). The cited source for 3.019 eV [C-005] could not be read. 7F0→5D3 is nominally forbidden [C-003]. A phonon replica is light emitted as the exciton disappears, not a lower state the exciton waits in. No decay or rise time of the transfer step is measured. The claim to settle the long-standing question falls with the mechanism.

#### I-4: A single dominant Eu site is not demonstrated (D-06)

Two transitions from one level (5D0) share a lifetime for any one centre, so equal values show at most that the centres dominating each window have similar lifetimes; they do not count centres. In Fig. 5a,b some narrow lines collapse across the plotted family while neighbours survive (620.7 against 620.0 nm; 663.7 against 662.8 nm). A single J = 0 emitting level should keep nearly fixed line ratios, so at least two centres with different quenching are the simpler reading. This assumes the unlabelled colours are the temperatures of Fig. 3a; a power series would equally call for explanation. The paper says Suppl. Fig. S5 (not supplied) shows consistent splitting. Site-selective excitation spectroscopy would settle it; OMVPE GaN:Eu is known to hold several sites [C-007].

### 3.2 Major

#### I-5: BX3 is not tied to Eu (C-02)

One doped film against one control. The line lies 13 meV below FXA (free exciton at 3.478 eV unstrained [C-011]), where an acceptor-bound exciton could also sit (recollection, unverified). A concentration series at 5 K would test it.

#### I-6: Sub-gap excitation is misread (B-04)

Excitation below the zero-phonon line by n phonons needs n thermal phonons (about 1e-93 per state at 5 K for n = 1), yet the plateau persists at 5 K. It is therefore not absorption by bound-exciton polaron states.

#### I-7: The defect model does not follow (D-11, A-04)

Line counts exclude one ideal C3v site but cannot separate low symmetry from several centres (I-4). The oxygen-containing model is excluded by SIMS for which no data or detection limit is shown; the only mode described (O2- primary beam, positive ions) is poorly suited to bounding oxygen.

#### I-8: "Ultrahigh color purity" is not quantified (D-03)

No CIE coordinates, purity value or linewidth is given. The narrower statement, that sharp red Eu lines dominate, stands.

## 4. Minor and cosmetic points

- A-01, A-03: XRD and SIMS evidence is only in supplementary figures that were not supplied.
- A-02: EDS cannot show lattice incorporation, and its Eu signal does not fit the stated 0.08 % of Ga sites: I estimate Eu Lα/Ga Kα near 1.6e-3; Fig. 1c shows about 1. The estimate could be off several-fold, not several-hundred-fold.
- B-02: the near-UV hump in the lightly doped film is not shown to be exciton replicas, so "Eu doping enhances coupling" is not supported.
- D-08: a 168 µs radiative 5D1 lifetime conflicts with the ~2 µs 5D1→5D0 time the paper cites as the main channel, and with the 0.90 µs rise at 5D0.
- B-01: host suppression alone does not show transfer efficiency; a small band-edge peak remains at 9.6e19 cm^-3.
- B-03: the loss of the PLE exciton peak with temperature may be partly broadening.
- C-08: Fig. 3b gives a 1LO/zero-phonon ratio near 0.032, not 0.023; ref. 62 concerns quantum dots.
- C-12: the role of a 4f electron in the bound exciton is asserted only.
- D-04: relaxation from 5D3 is inferred, not observed.
- D-07: the fast-decay amplitude is not a calibrated non-radiative fraction.
- D-09: 622 nm exceeds other 5D0 lines by about 9, not more than 10.
- Fig. 3c data top is flat at BX3 (possible saturation); Fig. 4 caption gives a 2 nm window, methods 1 nm; Fig. 5 has no legend or temperatures.
- Ref. 39 (lattice thermal conductivity) and refs 56, 57 (Er in Si) look loosely matched to their sentences (not read).

## 6. References

The OMVPE study that found no excitonic role [C-004] is reported fairly. Peng et al. [C-008] supports excitation at the exciton energy. Mitchell et al. 2014 [C-006] supports VN-containing sites and also describes donor-acceptor-assisted excitation, which the paper does not test. The source of 3.019 eV [C-005] could not be read. The Lee 2004 abstract [C-009] neither shows nor excludes the proposal cited. Callsen et al. [C-010] concerns quantum dots.

## 7. Methods

Sound: undoped controls with identical layer structure; a doping series; temperature dependence from 5 to 300 K; PLE and decay curves shown directly. Gaps: no power- or time-resolved data on the near-UV features; no site-selective spectroscopy; no uncertainties on fits or integrals; composition data partly unshown or inconsistent; detailed optics from one doped film; supplement not supplied.

## 8. What would settle the open questions

The first three form the smallest set bearing on the Critical findings.

1. Excitation-power and time-resolved PL at 5 K of the 3.39-3.02 eV features (I-1).
2. PLE with stated resolution across 365-420 nm, and location of 5D3 in this host (I-2, I-3).
3. Combined excitation-emission spectroscopy with per-site decays and rise times (I-3, I-4).
4. BX3 intensity against Eu concentration (I-5).
5. Cs+ negative-ion SIMS for oxygen; raw EDS and a SIMS cross-check (I-7, A-02).
6. CIE coordinates from a response-corrected spectrum (I-8).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: Eu stabilizes BX3 at 3.478 eV | established in part |
| C-04: strong coupling, seven replicas | contradicted |
| C-05: BX3+5LO matches 5D3 | not established |
| C-06: PLE and PL replicas correspond | contradicted |
| C-07: excitation only via polaron states | not established |
| C-10: non-equilibrium phonons, directional transfer | not established |
| C-11: cascade transfer mechanism | not established |
| D-03: ultrahigh colour purity | established in part |
| D-06: single dominant site | not established |
| D-11: reduced symmetry, off-axis EuGa-VN | established in part |
| E-01: mechanism settles the debate | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | crystal quality, no precipitates | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | EDS shows lattice incorporation | 1 | Unsupported | Minor | Medium |
| A-03 | Eu flux dependence and saturation | 1 | Cannot Evaluate | Minor | High |
| A-04 | oxygen below detection, O model excluded | 2 | Unsupported | Major | Medium |
| B-01 | host emission suppression means transfer | 1 | Partially Supported | Minor | High |
| B-02 | Eu enhances exciton-LO coupling | 2 | Unsupported | Minor | Medium |
| B-03 | exciton-mediated transfer from PLE peak | 2 | Partially Supported | Minor | Medium |
| B-04 | sub-gap PLE band is BX-nLO polarons | 3 | Contradicted | Major | High |
| C-01 | BX3 dominates doped band edge | 1 | Supported | none | Medium |
| C-02 | Eu stabilizes a distinct BX3 | 2 | Partially Supported | Major | Medium |
| C-03 | 92 meV spacing | 1 | Supported | none | High |
| C-04 | strong coupling, seven replicas of BX3 | 3 | Contradicted | Critical | High |
| C-05 | BX3+5LO matches 5D3 at 3.019 eV | 3 | Unsupported | Critical | Medium |
| C-06 | PLE overlaps PL replicas one-to-one | 3 | Contradicted | Critical | High |
| C-07 | excitation exclusively via polaron states | 3 | Unsupported | Critical | High |
| C-08 | S = 0.023 and 0.016 | 1 | Partially Supported | Minor | Medium |
| C-09 | 2nd-5th features grow relative to BX | 1 | Supported | none | High |
| C-10 | non-equilibrium phonon emission, directional transfer | 3 | Unsupported | Critical | High |
| C-11 | cascade BX3 → 5LO → 5D3 | 3 | Unsupported | Critical | High |
| C-12 | 4f electron joins the bound exciton | 3 | Unsupported | Minor | Medium |
| D-01 | bright red RT emission, host suppressed | 1 | Supported | none | High |
| D-02 | 80% in two red lines | 1 | Supported | none | Medium |
| D-03 | ultrahigh colour purity | 2 | Partially Supported | Major | High |
| D-04 | relaxation to 5D0, 622 nm emission | 1 | Partially Supported | Minor | Medium |
| D-05 | slow 5D0 time 252 µs | 1 | Supported | none | Medium |
| D-06 | single dominant Eu site | 2 | Unsupported | Critical | Medium |
| D-07 | fast component marks minority site | 2 | Unsupported | Minor | Medium |
| D-08 | slow 634 nm decay is radiative 5D1 | 2 | Unsupported | Minor | Medium |
| D-09 | 7F2 exceeds other 5D0 lines by over 10× | 1 | Contradicted | Minor | Medium |
| D-10 | five maxima in 5D0→7F2 | 1 | Supported | none | High |
| D-11 | reduced symmetry, off-axis EuGa-VN | 2 | Partially Supported | Major | High |
| E-01 | mechanism settles the long-standing debate | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu, Huang, Yi, Fu, Yuan, Wang, Li, Zhang, Analysis of Photoluminescence Thermal Quenching: Guidance for the Design of Highly Effective p-type Doping of Nitrides, Scientific Reports 6, 32033 (2016) (doi:10.1038/srep32033) | full_text | confirmed |
| C-002 | Parida, Patsha, Bera, Dhara, Spectroscopic investigation of native defects induced electron-phonon coupling in GaN nanowires, arXiv:1705.05662 (2017) (arXiv:1705.05662) | full_text | confirmed |
| C-003 | Hovhannesyan, Boudon, Lepers, Transition intensities of trivalent lanthanide ions in solids: Revisiting the Judd-Ofelt theory, arXiv:2106.02502 (2021) (arXiv:2106.02502) | full_text | confirmed |
| C-004 | Nakayama, Nakamura, Takeuchi, Koizumi, Fujiwara, Unique properties of photoluminescence excitation spectra in a Eu-doped GaN epitaxial film, Applied Physics Letters 106, 012102 (2015) (doi:10.1063/1.4905309) | abstract | confirmed |
| C-005 | Binnemans, Interpretation of europium(III) spectra, Coordination Chemistry Reviews 295, 1-45 (2015) (doi:10.1016/j.ccr.2015.02.015) | metadata | unverified |
| C-006 | Mitchell, Poplawsky, Lee, Koizumi, Fujiwara, Dierolf, The role of donor-acceptor pairs in the excitation of Eu-ions in GaN:Eu epitaxial layers, Journal of Applied Physics 115, 204501 (2014) (doi:10.1063/1.4879253) | abstract | confirmed |
| C-007 | Woodward, Poplawsky, Mitchell, Nishikawa, Fujiwara, Dierolf, Excitation of Eu3+ in gallium nitride epitaxial layers: Majority versus trap defect center, Applied Physics Letters 98, 011102 (2011) (doi:10.1063/1.3533806) | abstract | confirmed |
| C-008 | Peng, Lee, Everitt, Lee, Steckl, Zavada, Effect of optical excitation energy on the red luminescence of Eu3+ in GaN, Applied Physics Letters 86, 051110 (2005) (doi:10.1063/1.1861132) | abstract | confirmed |
| C-009 | Lee, Everitt, Lee, Steckl, Zavada, Temperature dependence of energy transfer mechanisms in Eu-doped GaN, Journal of Applied Physics 95, 7717-7724 (2004) (doi:10.1063/1.1738529) | abstract | confirmed |
| C-010 | Callsen, Pahn, Kalinowski et al., Analysis of the exciton-LO-phonon coupling in single wurtzite GaN quantum dots, Physical Review B 92, 235439 (2015) (doi:10.1103/PhysRevB.92.235439) | abstract | confirmed |
| C-011 | Lähnemann, Jahn, Brandt, Flissikowski, Dogan, Grahn, Luminescence associated with stacking faults in GaN, arXiv:1405.1261 (2014) (arXiv:1405.1261) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1, S2, S5 were not supplied or available.
- Binnemans (C-005) was not read; several publisher and repository hosts were blocked. Other journal sources marked "abstract" were read as abstracts only.
- The donor-acceptor band assignment in I-1 is an alternative explanation, not a demonstrated identification.
- Plot readings are from rendered figures (about ±15% on log axes).
- The EDS and 5D3-shift figures are estimates with stated assumptions.
- Background references were checked by record only, some not at all.
