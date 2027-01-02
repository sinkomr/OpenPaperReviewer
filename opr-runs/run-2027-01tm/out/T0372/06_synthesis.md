# Review of "Tuning the Electronic States of Bi2Se3 Films with Large Spin-Orbit Interaction Using Molecular Heterojunctions"

| | |
|---|---|
| Paper | arXiv:2512.04922v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Hall, magnetoresistance, X-ray, Raman and DFT results on a 14 nm Bi2Se3 film, bare and under C60/MnPc or MnPc/C60 bilayers. The transport changes are clear: the covered pieces differ in carrier density, in opposite directions, and have higher mobility. The central spin-orbit claim holds only in a narrower form. The derived spin-orbit scattering time is shorter under the bilayers, but the spin-orbit length in the paper's own Table 1 (32, 33, 31 nm), and so the fitted spin-orbit field, barely changes. The shorter time follows the larger diffusion coefficient. The inference to changes in Berry curvature or Rashba splitting is not established: neither is measured or quantified. The abstract's lifetimes also disagree with Table 1, and the fits extend well past the range where the model used is valid.

**In plain language.** Coating this material with two kinds of molecules changes how many electrons it has and how easily they move. The paper also says the coating strengthens a relativistic effect that couples an electron's spin to its motion. Its own numbers show that the distance over which the spin is scrambled stays about the same, so a stronger effect has not been shown. Several numbers in the summary do not match the table.

## 2. What the paper establishes

- Layered stacks with little visible mixing, and an ordered Bi2Se3/C60 interface (A-02, A-04; A-01 in part).
- Carrier density 20 % lower (C60 first) and 59 % higher (MnPc first) than the bare piece, and mobility up by 1.89 and 1.38 times (B-01, B-02, B-05). One piece per condition, all from one wafer, molecules grown in vacuum.
- The gated control device does not gain mobility with gate voltage (B-09).
- Weak antilocalisation in all three films (D-01), with no Se-edge magnetic dichroism (C-03).
- A calculated gapless surface cone for the bare slab (E-01).
- Small Raman shifts under the bilayers at 633 nm (F-02), and unchanged linear-polarisation patterns (F-07).
- The cited result on organic overlayers stabilising Bi2Se3 is reported correctly (G-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Changed Berry curvature or Rashba splitting is not established (E-05)

Neither quantity is measured, and none is quantified by calculation (Fig. 3, Table 1). The abstract infers them from a stronger spin-orbit interaction that appears despite a longer mean free path. For n-p, a scattering rate that rises with mobility at fixed spin splitting gives the same observation; for p-n a somewhat larger splitting is possible but rests on an assumed mechanism (I-2). The doubled branches in the -1 V DFT panel (Fig. 3e) are not discussed or linked to the measurements, and do not by themselves show Rashba splitting at the interface. ARPES or quantum-oscillation splitting, or a computed splitting that reproduces the fitted fields, would decide it.

### 3.2 Major

#### I-2: Shorter lifetime is not the same as stronger spin-orbit coupling (D-07, D-06, D-12)

Table 1 gives l_so = 32, 33, 31 nm. Equivalently B_so = ħ/(4eDτ_so) = 0.162, 0.150, 0.173 T: within 8 % of the bare film, and lower for n-p. The factor 1.6-2.0 in 1/τ_so follows the factor 1.74-1.91 in D, which comes from mobility and mean free path. For Dyakonov-Perel relaxation (splitting Ω, 1/τ_so ∝ Ω²τ [C-001 for the field scale]) this means Ω unchanged for n-p and about 1.25 times larger for p-n; the mechanism is not identified in the paper, so this is one reading, not a measurement. Converting ħ/τ_so into an "SOI energy" (2.5 and 4.2 meV; Table values give 2.35 and 3.9) treats a scattering rate as a coupling strength. The abstract's 0.06 and 0.09 ps are 0.085 and 0.107 ps in Table 1. What stands: the derived scattering time is shorter in the covered films.

#### I-3: The fit that yields the lifetimes is not secured (D-03, D-02)

The diffusive digamma form holds for B much smaller than B_tr = ħ/(2el²) [C-001], which is 0.31, 0.10 and 0.12 T here; the data run to ±1 T, and the fitted B_so lies near or above B_tr for the covered films. The fit range is not stated, and one coherent channel is assumed [C-002]. D comes from a formula whose reference is the placeholder "[ref]"; λ and v_F are not given. Table 1 implies λ = 0.74, 0.74, 0.79, almost constant although λ is said to track the spin-orbit strength. Refits below B_tr with a free prefactor, or with a theory valid beyond diffusion, would show how far B_so can be trusted.

#### I-4: Statements in the text that Table 1 contradicts (D-10, D-05)

The abstract gives τ_so = 0.13 ps for the bare film; Table 1 and Sec. IV give 0.173 ps (D-05). The text says the difference in magnetoresistance is due entirely to spin-orbit interaction (D-10). Δρ/ρ scales with sheet resistance: the p-n to bare ratio at 1 T (0.52) is close to the resistivity ratio (0.48). The elastic field B_0 differs threefold (0.64, 0.21, 0.26 T) while B_so hardly changes.

#### I-5: Comparative claims without the comparison (D-08, G-05)

"Comparable to the strongest spin-orbit materials" rests on a few disordered alloys whose values could not be checked in full text, one citation being to a different alloy family [C-016 to C-019]. The conclusion that spin-orbit and scattering fields exceed reported values shows no field values and no literature values.

#### I-6: Cause of the transport changes and role of the diode (B-03, B-04, B-11)

The two stacks differ in which molecule touches Bi2Se3, and no single-layer data are available (a Supplementary table with a C60 comparison was not supplied), so a diode bias is not separated from contact doping. Capping against air can change carrier density and mobility [C-007]; the reference piece's exposure is not stated. The DFT charge at the Bi2Se3 surface is nearly the same for +1, 0 and -1 V and is not compared numerically with the Hall data. Charge transfer remains a reasonable reading of the sign.

#### I-7: Optical control and vibrational evidence (F-06, F-04, F-09)

What is shown is a dependence of 0.2-0.6 cm^-1 phonon shifts on excitation wavelength. No transport or spin-orbit quantity is measured under light. Heating, probe depth and calibration are not excluded. The cited bulk calculation agrees in sign for two modes and hardens A1g(1) [C-004], and softening is not specific to spin-orbit interaction. The circular-polarisation ratio is higher under both stacks (offset 1.75 and 1.77 against 1.68, Fig. 4e), but the amplitudes barely differ and nothing ties the rise to the spin-orbit time.

#### I-8: Order of the MnPc-first interface (A-01)

Lattice-resolved evidence is shown only for Bi2Se3/C60.

## 4. Minor and cosmetic points

- A-03: no MnPc crystalline signature. A-04: Fig. 1 caption letters a-c do not match the panels.
- A-05: no source for ground-state charge transfer from C60 to MnPc.
- B-06: mean free path rises 76 % and 61 %, not "almost 50%". B-07: Table 1 gives 20.5 % (not 26 %), MnPc not CuPc, and no C60-only data. B-08: the gate reproduces the decrease, not the 59 % increase.
- B-10: gated spin-orbit lifetime not shown. B-12: brightness is not evidence of charge. B-13: 2D behaviour follows from phase length, not mean free path. B-14: supplementary fits unavailable.
- C-01, C-02, C-04: XAS differences shown for one stack only; magnetic null limited to Se.
- D-04: the condition for equating momentum and elastic lifetimes appears inverted. D-09: τ_i is 33.5, 32.2, 21.5 ps. D-11: no limit of measurability is defined. D-13: quoted errors are too small for their inputs.
- E-02, E-03: flat bands appear, but hybridisation and bias dependence are not shown.
- F-01: A1g(1) does not soften in the cited work. F-03: MnPc/C60 is p-n, not n-p. F-05: net blue shift only for one stack. F-08: in-plane and out-of-plane labels are swapped for circular light [C-003]. F-10: flake not described.
- E-04: enhanced Berry curvature from flat bands is stated only as a possibility and is not computed.
- G-01: [10] is on Bi2Te3. G-02: [12] reports valence bands. G-04: [27] concerns graphene.
- Printed units: Fig. 2b shows 10^-13 cm^-2 for a density of order 10^13.

## 6. References

Supported as cited: [13], [17], [23], [38]. In part: [10], [22], [27], [43]. Not supporting the use: [12] (valence, not conduction bands), [18]. [44] and [46] support the circular-polarisation rules by mode symbol; the text's words in-plane and out-of-plane are swapped. Not readable in full: [21], [24], [26], [28]-[31]. "[ref]", the source of the diffusion-coefficient formula, is a placeholder.

## 7. Methods

Sound: same-wafer comparison with in-vacuum molecular growth; consistent Hall and resistivity values; several independent probes; XMCD null; averaged Raman spectra; a described DFT setup. Gaps: no replicates or single-layer controls; fit range, channel number and D formula for the antilocalisation analysis; error budget; Raman power and calibration; no data statement.

## 8. What would settle the open questions

1. (Resolves I-1 and I-2) Spin splitting from ARPES or quantum oscillations, or a computed splitting, and τ_so, D, l_so at matched carrier density across a range of mobility.
2. (I-3, I-4) The [ref] formula with λ and v_F; refits below B_tr with free prefactor; one consistent set of values.
3. (I-6) C60-only, MnPc-only and inert-capped pieces, with replicates.
4. (I-7) Transport under illumination; Raman power series and overlayers on a weak-SOI reference.
5. (I-8) Lattice image or diffraction of the Bi2Se3/MnPc interface.
6. (I-5) Fields and lengths tabulated against published values for strong spin-orbit materials.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: ordered interfaces for both stacks | established in part |
| B-01: carrier density down (n-p), up (p-n) | established |
| B-02: improved mobility | established |
| B-03: due to charge transfer and re-hybridisation | established in part |
| D-05: bare-film τ_so of 0.13 ps | established in part |
| D-06: τ_so drops with the bilayers | established in part |
| D-07: strengthened spin-orbit interaction | established in part |
| D-08: comparable to strongest materials | established in part |
| E-05: Berry curvature or Rashba changes | not established |
| F-06: optical control of the coupling | established in part |

## Appendix A: Verdict for every claim

Counts: 12 Supported, 19 Partially Supported, 13 Unsupported, 10 Contradicted, 2 Cannot Evaluate.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ordered interfaces in both stacking orders | 2 | Partially Supported | Major | High |
| A-02 | Little or no interdiffusion | 1 | Supported | none | Medium |
| A-03 | Crystalline order of both films | 1 | Partially Supported | Minor | High |
| A-04 | Triangular crystals on the film surface | 1 | Supported | none | High |
| A-05 | Edge-on growth and charge transfer C60 to MnPc | 2 | Unsupported | Minor | Medium |
| B-01 | Carrier density change by stacking order | 2 | Supported | none | Medium |
| B-02 | Mobility improved by both overlayers | 2 | Supported | none | Medium |
| B-03 | Cause: charge transfer and orbital re-hybridisation | 2 | Partially Supported | Major | Medium |
| B-04 | Diode built-in bias tunes the film | 2 | Unsupported | Major | Medium |
| B-05 | Mobility up to almost a factor 2 | 1 | Supported | none | High |
| B-06 | Mean free path up by almost 50 % | 1 | Contradicted | Minor | High |
| B-07 | C60-only and heterojunction density reductions | 2 | Contradicted | Minor | High |
| B-08 | Gate reproduces the molecular density change | 1 | Partially Supported | Minor | High |
| B-09 | Gate does not raise mobility | 1 | Supported | none | Medium |
| B-10 | Gate does not enhance spin-orbit lifetime | 2 | Cannot Evaluate | Minor | High |
| B-11 | DFT charge redistribution agrees with experiment | 2 | Unsupported | Major | Medium |
| B-12 | Bright interface as evidence of electron transfer | 2 | Unsupported | Minor | High |
| B-13 | Two-dimensional transport | 1 | Partially Supported | Minor | High |
| B-14 | Phonon resistivity unchanged, Debye temperatures lower | 1 | Cannot Evaluate | Minor | High |
| C-01 | L2 enhanced and L3 suppressed | 2 | Partially Supported | Minor | Medium |
| C-02 | Pre-edge hole feature tracks Hall data | 2 | Unsupported | Minor | Medium |
| C-03 | No Se dichroism | 1 | Supported | none | High |
| C-04 | No molecule-induced local moments | 2 | Partially Supported | Minor | Medium |
| D-01 | Positive magnetoresistance is weak antilocalisation | 1 | Supported | none | High |
| D-02 | Diffusion coefficient from a combined theory | 2 | Unsupported | Major | High |
| D-03 | HLN fits determine the lifetimes | 2 | Partially Supported | Major | High |
| D-04 | Momentum lifetime choice | 1 | Unsupported | Minor | Medium |
| D-05 | Bare-film spin-orbit lifetime | 2 | Partially Supported | Major | High |
| D-06 | Lifetime drops with overlayers | 2 | Partially Supported | Major | High |
| D-07 | Strengthened spin-orbit interaction | 3 | Partially Supported | Major | High |
| D-08 | Comparable to the strongest spin-orbit materials | 2 | Partially Supported | Major | Medium |
| D-09 | Same inelastic time in all samples | 1 | Contradicted | Minor | High |
| D-10 | Difference in MR entirely due to SOI | 2 | Contradicted | Major | High |
| D-11 | Lifetimes at the limit of measurability | 2 | Unsupported | Minor | Medium |
| D-12 | SOI energy increased by 2.5 and 4.2 meV | 2 | Unsupported | Major | High |
| D-13 | Table 1 mean free path precision | 1 | Contradicted | Minor | High |
| E-01 | Pristine slab has a gapless Dirac cone | 1 | Supported | none | High |
| E-02 | C60 gives hybridisation and flat bands | 2 | Partially Supported | Minor | Medium |
| E-03 | Bias makes flat bands more pronounced | 2 | Unsupported | Minor | High |
| E-04 | Flat bands enhance SOI and Berry curvature | 3 | Unsupported | Minor | High |
| E-05 | Changes to Berry curvature and/or Rashba splitting | 3 | Unsupported | Critical | Medium |
| F-01 | SOI softens the three main modes | 2 | Contradicted | Minor | Medium |
| F-02 | Softening at 633 nm in both stacks | 2 | Supported | none | Medium |
| F-03 | Stronger effect for the named stack | 1 | Contradicted | Cosmetic | High |
| F-04 | Softening consistent with stronger SOI | 2 | Partially Supported | Major | Medium |
| F-05 | Shift depends on excitation energy | 2 | Partially Supported | Minor | Medium |
| F-06 | Optical control of the coupling | 3 | Partially Supported | Major | Medium |
| F-07 | Linear-polarisation symmetry unchanged | 1 | Supported | none | High |
| F-08 | Circular selection rules | 1 | Contradicted | Minor | High |
| F-09 | Enhanced cross-polarised emission under the diodes | 2 | Partially Supported | Major | Medium |
| F-10 | Film exceeds flake in cross-polarised emission | 2 | Partially Supported | Minor | Medium |
| G-01 | MnPc on Bi2Se3 citation | 1 | Contradicted | Minor | High |
| G-02 | C60 overlayers give conduction bands | 1 | Contradicted | Minor | High |
| G-03 | Organic overlayers stabilise Bi2Se3 | 1 | Supported | none | High |
| G-04 | HLN shown valid for Dirac fermions | 1 | Partially Supported | Minor | High |
| G-05 | Fields larger than reported values | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. E. Golub, Weak antilocalization in high-mobility two-dimensional systems, arXiv (2004) | full_text | corrected |
| C-002 | H. Steinberg, J.-B. Laloë, V. Fatemi, J. S. Moodera, P. Jarillo-Herrero, Electrically tuna | full_text | confirmed |
| C-003 | H. H. Kung et al., Surface vibrational modes of the topological insulator Bi2Se3 observed  | full_text | confirmed |
| C-004 | B. T. Wang and P. Zhang, Phonon spectrum and bonding properties of Bi2Se3: Role of strong  | full_text | confirmed |
| C-005 | P. Sessi, T. Bathon, K. A. Kokh, O. E. Tereshchenko, and M. Bode, Probing the Electronic P | full_text | confirmed |
| C-006 | D. W. Latzke, C. Ojeda-Aristizabal, S. M. Griffin, J. D. Denlinger, J. B. Neaton, A. Zettl | full_text | confirmed |
| C-007 | L. Wu, R. M. Ireland, M. Salehi, B. Cheng, N. Koirala, S. Oh, H. E. Katz, and N. P. Armita | full_text | confirmed |
| C-008 | E. McCann, K. Kechedzhi, V. I. Fal’ko, H. Suzuura, T. Ando, and B. L. Altshuler, Weak- loc | full_text | confirmed |
| C-009 | D. Waas, F. Rücker, M. Knupfer, and B. Büchner, Energy-level alignment at interfaces betwe | full_text | confirmed |
| C-010 | A. L. Ayzner, D. Nordlund, D. H. Kim, Z. N. Bao, and M. F. Toney, Ultrafast Electron Trans | full_text | confirmed |
| C-011 | N. Sai, R. Gearba, A. Dolocan, J. R. Tritsch, W. L. Chan, J. R. Chelikowsky, K. Leung, and | full_text | confirmed |
| C-012 | S. Alotibi et al., Enhanced Spin-Orbit Coupling in Heavy Metals via Molecular Coupling, AC | full_text | confirmed |
| C-013 | E. Lesne et al., Designing spin and orbital sources of Berry curvature at oxide interfaces | full_text | confirmed |
| C-014 | V. Gnezdilov, Y. G. Pashkevich, H. Berger, E. Pomjakushina, K. Conder, and P. Lemmens, Hel | full_text | confirmed |
| C-015 | A. Plewa, A. Kulka, E. Hanc, J. G. Sun, M. Nowak, K. Redel, L. Lu, and J. Molenda, Abnorma | abstract | unverified |
| C-016 | B. J. Hickey, D. Greig, and M. A. Howson, SPIN ORBIT SCATTERING IN AMORPHOUS CUTI ALLOYS,  | abstract | unverified |
| C-017 | A. Sahnoune, J. O. Stromolsen, and H. E. Fischer, INFLUENCE OF SPIN-ORBIT SCATTERING ON TH | abstract | unverified |
| C-018 | A. Sahnoune, J. O. Stromolsen, and A. Zaluska, QUANTUM CORRECTIONS TO THE CONDUCTIVITY IN  | abstract | unverified |
| C-019 | J. B. Bieri, A. Fert, G. Creuzet, and A. Schuhl, WEAK LOCALIZATION IN METALLIC GLASSES .1. | abstract | unverified |
| C-020 | S. Javaid and M. J. Akhtar, Orientation dependant charge transfer at fullerene/Zn- phthalo | abstract | unverified |
| C-021 | S. Hikami, A. I. Larkin, and Y. Nagaoka, SPIN-ORBIT INTERACTION AND MAGNETORESISTANCE IN T | abstract | unverified |
| C-022 | JCGM, Guide to the expression of uncertainty in measurement | none | removed |

## Appendix C: Limits of this review

- Supplementary Fig. S1 and the supplementary table were not available; raw data were not available. The table may hold the C60-only comparison bearing on B-04 and B-07.
- Full text not reached for [21], [24], [26], [28]-[31]: publisher refusals or no open copy (OpenAlex and arXiv title search).
- Several sources were read as preprints only.
- The "LHC" theory could not be identified, so the D formula is unchecked.
- The Dyakonov-Perel scaling used in I-2 is standard theory; no source stating it in that form was opened. The Table 1 argument (unchanged l_so) does not depend on it.
- The record check covered all 55 references; content was checked only for those listed.
