# Review of "Dual Topological Channels in a Programmable Mechanical Metamaterial"

| | |
|---|---|
| Paper | arXiv:2609.30577, v1 (24 Sep 2026) |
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

The paper proposes a rotor chain with two rotors per cell that has a polarization invariant n for its floppy mode and a projected winding number w for a finite-frequency interface state, and reports a vibrometry and hand test on one specimen. The linear model largely holds: an interface state appears in finite chains, and axial stiffness dimerization changes w without changing n. The shared transition of the two invariants is a property of one parameterization, which the abstract does not say, and w is not shown to protect the interface state. The main weakness is experimental: the wall response at 160 rad/s is not identified with the predicted topological state (the state the paper plots is about 20 rad/s lower), and the floppy end rests on a hand test whose video is not available.

**In plain language.** The authors built a chain of linked pendulums meant to be floppy at one end and to trap vibrations at a seam in the middle. The mathematics supports much of the design idea. The measurements do show vibration collecting at the seam, but it is not shown to be the predicted special vibration, and the floppy end was only checked by hand.

## 2. What the paper establishes

- A two-rotor unit cell and its linear stiffness model (A-01); the hinge block adds no winding (A-02); n follows the sign of θ at θ = ±π/3 (A-03).
- A δθ asymmetry opens a finite-frequency gap (B-01, B-02), a wall between opposite δθ holds an interface state in the model (B-05), the transition is the SSH-like ratio condition (B-06), and the ±π/7 boundaries depend on geometry, as the paper says (B-07).
- Both gaps close at θ = 0 in the chosen parameterization (C-01).
- Axial and hinge stiffness dimerization switch w; n is untouched by stiffness dimerization; hinge stiffness lifts the floppy mode (D-01, D-02, D-03, D-05).
- In the linear model, static polarization and finite-frequency invariant can be set independently, for example by θ and axial dimerization at δθ = 0 (F-03).
- Bar widths were scaled to equalize nominal axial stiffness (E-01), and nodal mass was weighed. Recomputation from the printed equations reproduces the bands, the π/7 boundary and the interface state of Figs. 2 and 3 once r_h/r ≈ 1.75 is assumed (methods, Topic 1).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The shared transition comes from the parameterization, not from symmetry alone (C-03, C-02)

With θu,l = (1±δθ)θ, θ = 0 sets both angles to zero, so δθ drops out and both gaps close together. The paper's own special cases separate them: at δθ = 0, θ ≠ 0, the two rotors are equivalent and the finite-frequency gap is closed while the static gap is open; for θu = −θl ≠ 0 (average angle zero) the static gap is closed (Eq. 43) while the finite-frequency couplings stay unequal (Eq. 26, Fig. S6). §2.3 and §3 state the dependence on parameterization, so C-02 is minor; the abstract states the link without it. A gap map over independent (θu, θl) would settle it.

#### I-2: The finite-frequency invariant is not shown to protect the interface state (B-03, F-01)

Discarding the σz term gives a well-defined integer for the off-diagonal part, but the chain is then of Rice-Mele type, where the usual band Zak phase is not quantized [C-006] and end states are not pinned in frequency [C-001]. Reference [29] concerns chiral-symmetric systems and does not support the construction [C-002]. The coexistence of the two channels therefore holds in the linear model, but "topological" for the finite-frequency one is narrower than stated. A disorder study and a named protecting quantity would resolve this.

#### I-3: The measured spectrum does not yet test the model (E-02, E-03, E-07)

The axial stiffness behind the computed curves is not given; the frequency scale corresponds to about 8×10² N/m against about 6×10⁵ N/m from the bar material and dimensions. The 2D-DFT shows two bands of intensity that do not follow the curves in wavenumber, and the quoted RMSE has no extraction procedure. A weak window does appear where the model places the gap, without a δθ = 0 comparison (minor). The stated drive is 20-50 Hz (126-314 rad/s), yet the acoustic branch (88-127 rad/s) and the strongest input-node response (about 99 rad/s) lie below it (minor, pending the drive spectrum). Needed: an independent stiffness measurement, ridge-picked dispersion points and the measured input.

#### I-4: The wall response is not identified as the predicted topological state (E-06, E-05, E-04)

The paper's Fig. 2H puts the θ = π/3 wall state near 140 rad/s (recomputed 139). The experiment reports 160.1 rad/s, just below the optical band, with no distinct peak near 139. For the short wall bar that Fig. 2A appears to draw, the reconstructed model has a second interface state at 158 rad/s, so the observation may well be an interface mode; the paper neither reports that state nor says which one it measured. The localized profile is shown at one frequency only (E-04, minor), and the in-band "extended response" that the text contrasts it with is not shown (E-05).

#### I-5: The floppy-mode half of the experimental claim cannot be checked (E-08, E-09)

The only evidence is Supplementary Video S1, which is not available, and a qualitative description. No image, force or displacement is given, and the chain end is not named. The methods call the test qualitative, but the abstract says the measurements "confirm" the floppy mode and attributes it to vibrometry (E-10, minor), while the methods describe hand actuation and a handheld camera.

## 4. Minor and cosmetic points

- A-04: that n depends only on the sign of θ (§2.2; "at any θ", Table 1) holds only for |θ| below about 0.4π; Fig. S15A shows a second crossing near |θ| ≈ 0.45π, and recomputation shows it moves with δθ.
- B-04: the rule that the phase is topological whenever θ and δθ share a sign is reversed for |θ| < π/7, as Fig. 3A and §2.3 show.
- A-05: Eq. 14g does not follow from Eq. 12.
- D-04: the σz term of supplement S5 depends on q, and Eqs. 34a,b lack a factor of 2; w is unaffected.
- D-06: Eq. 9 rows 3-4 disagree with Eq. 7; y^(0) undefined; S7 heading and Fig. S6 caption have the wrong angle relation.
- E-10: the abstract credits vibrometry with the floppy-mode result.
- F-02: the priority claim rests on the link of I-1.
- F-04: the higher-dimensional extension is a proposal.
- Also: Fig. 2 caption lists a panel K that does not exist; several supplementary captions have panel letters that do not match; "Supplementary Text S10" and "Appendix F" do not exist; the main text cites Figs. S2 and S3 for gap width versus δθ (Fig. S8 shows it); the funding, contributions, competing-interest and data headings are empty.

## 6. References

[8], [21] and [24] support their use (the last from its abstract). [30], a preprint, supports the projected winding in part. [29] does not support it: it treats chiral-symmetric systems. Reference [9] has a corrigendum (record only, not opened [C-008]) and is used only as background. The standard model of a staggered chain, Rice and Mele [C-009], is not cited by the paper; it was not opened. Other references were checked at record level at most.

## 7. Methods

The lattice model is reproducible after the unstated ratio r_h/r is inferred (Topic 1). The frequency scale is not traceable to a measured or material stiffness (Topic 2). The vibrometry approach is appropriate, but drive spectrum, processing and repeats are missing (Topic 3). There is no control specimen and the zero-mode test is qualitative (Topic 4). Data and code are not offered (Topic 5).

## 8. What would settle the open questions

1. Measured drive spectrum and per-node complex response at several frequencies, including near 139 and 160 rad/s, with raw data.
2. The finite-chain mode list for the specimen as built (angles node by node, wall bars), saying which interface state was measured, with the effective stiffness measured independently.
3. A δθ = 0 control chain.
4. Video S1 and force-displacement data at each end.
5. A gap map over independent (θu, θl), and disorder tests of the interface state.

Items 1 and 2 are the smallest set that would decide I-3 and I-4; item 4 decides I-5. There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: common symmetry-controlled critical geometry | established in part |
| E-06: localization is evidence of the predicted topological wall state | established in part |
| E-08: manual test shows the boundary floppy mode | not established |
| E-09: both localizations in the same structure | established in part |
| F-01: two topological channels in one architecture | established in part |
| F-03: static and dynamic response programmed independently | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two rotational degrees of freedom | 1 | Supported | none | High |
| A-02 | Hinge springs do not add to the winding | 2 | Supported | none | Medium |
| A-03 | Sign of θ selects n at θ = ±π/3 | 1 | Supported | none | High |
| A-04 | Polarization independent of δθ | 2 | Contradicted | Minor | High |
| A-05 | Supercell model used for finite chains | 1 | Partially Supported | Minor | Medium |
| B-01 | Asymmetry opens a gap | 2 | Supported | none | High |
| B-02 | σz term is momentum independent | 1 | Supported | none | High |
| B-03 | Projected winding as robust diagnostic | 2 | Partially Supported | Major | Medium |
| B-04 | Topological when θ and δθ share a sign | 2 | Contradicted | Minor | High |
| B-05 | A δθ wall gives an interface state | 2 | Supported | none | Medium |
| B-06 | Ratio crossing sets the transition | 1 | Supported | none | High |
| B-07 | π/7 boundaries are geometry specific | 1 | Supported | none | Medium |
| C-01 | Both gaps close at θ = 0 | 2 | Supported | none | High |
| C-02 | Both invariants detect inversion restoration | 3 | Partially Supported | Minor | Medium |
| C-03 | Common symmetry-controlled critical geometry | 3 | Partially Supported | Major | Medium |
| D-01 | Axial dimerization sets w | 2 | Supported | none | High |
| D-02 | n unaffected by stiffness dimerization | 1 | Supported | none | High |
| D-03 | Hinge stiffness lifts the floppy mode | 2 | Supported | none | Medium |
| D-04 | σz shift is static with hinge stiffness | 1 | Contradicted | Minor | High |
| D-05 | Hinge dimerization switches a second invariant | 2 | Supported | none | Medium |
| D-06 | Bloch compatibility matrix | 1 | Partially Supported | Cosmetic | High |
| E-01 | Bar widths equalize stiffness | 1 | Supported | none | Medium |
| E-02 | Measured spectrum follows predicted branches | 2 | Partially Supported | Major | Medium |
| E-03 | Gap opening captured | 2 | Partially Supported | Minor | Medium |
| E-04 | Localization at the wall in the gap | 2 | Partially Supported | Minor | Medium |
| E-05 | Extended response in the bands | 2 | Unsupported | Major | High |
| E-06 | Evidence of the topological wall state | 2 | Partially Supported | Major | Medium |
| E-07 | Drive band | 1 | Cannot Evaluate | Minor | Medium |
| E-08 | Boundary floppy mode by hand | 1 | Cannot Evaluate | Major | Medium |
| E-09 | Both localizations on one specimen | 2 | Partially Supported | Major | Medium |
| E-10 | Vibrometry credited with the floppy mode | 1 | Contradicted | Minor | High |
| F-01 | Two channels in one architecture | 2 | Partially Supported | Major | Medium |
| F-02 | First symmetry-linked dual channels | 3 | Partially Supported | Minor | Low |
| F-03 | Static and dynamic response programmed independently | 2 | Supported | none | Medium |
| F-04 | Extends to higher dimensions and other waves | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang and Hao, arXiv:2407.00795 | full_text | confirmed |
| C-002 | Mochizuki et al., Phys. Rev. A 102, 062202 | full_text | confirmed |
| C-003 | Kane and Lubensky, Nat. Phys. 10, 39 | full_text | confirmed |
| C-004 | Ma et al., Phys. Rev. Lett. 121, 094301 | full_text | confirmed |
| C-005 | Danawe et al., Phys. Rev. Lett. 129, 204302 | abstract | confirmed |
| C-006 | Hattori and Yamaguchi, arXiv:2310.14204 | full_text | confirmed |
| C-007 | JCGM 100:2008 | none | unverified |
| C-008 | Lubensky et al., corrigendum, Rep. Prog. Phys. 78, 109501 | metadata | unverified |
| C-009 | Rice and Mele, Phys. Rev. Lett. 49, 1455 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Video S1 was not available.
- No raw data or code; values from Figs. 2, 3 and 6 were read from rendered images.
- The model reconstruction assumes r_h/r = 1.75, equal masses and one fitted frequency scale; the stiffness ratio and the wall-state frequencies depend on it.
- Rice and Mele (1982) and the corrigendum to reference [9] were confirmed at record level only. The JCGM guide named as a benchmark could not be reached and is unverified. No verdict rests on these three.
- The priority claim was checked only by a limited web search.
