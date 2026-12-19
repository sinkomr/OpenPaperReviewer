# Review of "Field-induced shift and broadening of the superconducting transition in strained epitaxial V/Pd bilayers"

| | |
|---|---|
| Paper | arXiv:2612.17190, v1 (10 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: 10 sources the review relies on were confirmed from their full text (1) or abstract (9); 6 remain unverified (one, the Master's thesis [1], could not be reached at all; the publisher sites of APS and Elsevier could not be reached from this session, so several references were checked from abstracts or records only). The paper's AI-use disclosure names the same model that produced this review; see Appendix C.

## 1. Summary

The paper measures the resistive transition of two Pd-capped epitaxial V films (122 and 90 Å) on MgO(001) in perpendicular field. Its observations hold up well: both films have nearly the same extrapolated resistive Hc2(0) and ξ(0) (B-06, B-07); after a field-to-temperature shift, the low-resistance halves of the 122 Å transitions coincide within about 20 mK (C-01), while those of the 90 Å film widen fourfold (C-04), a difference resolved well above the data's step size and checked against interpolation choices. The numerical analysis is internally consistent: every derived quantity this review recomputed (ξ(0), D, WHH curvature, AL widths, Pearl length, vortex energies, Cooper-limit Tc, η, Tc0, the elastic c, the pressure estimate) agrees with the paper. Two interpretive headlines are stated more firmly in the abstract than the evidence allows. The attribution of the 90 Å tail broadening to thermally activated vortex motion (D-04) rests on data taken at 1 mA, a drive at which the film is already nonlinear in zero field and at which, by the paper's own numbers, the work done per vortex spacing is comparable to the effective barrier; a slope–Tc correlation, which the paper says cannot be excluded, would also broaden the tail. And the statement that the Pd proximity effect "would account for" the Tc of the thicker film (F-05) uses a coupling factor fitted to that same film. The single most important reason: the mechanism claims need field-dependent data at lower current, and an independent handle on the cap coupling, neither of which is in the paper.

**In plain language.** The authors made two very thin vanadium films with a palladium cover and watched how a magnetic field changes the temperature at which they lose all electrical resistance. In the thicker film, the field simply moves the transition to lower temperature; in the thinner film, it also smears out the last stage of the transition. The measurements and arithmetic are solid. The explanations offered (moving magnetic vortices for the smearing, the palladium cover for the low transition temperature) are reasonable but not yet proven, because the measurements were done at one fairly large current and the palladium effect was fitted rather than predicted.

## 2. What the paper establishes

- **Equal upper critical fields, different field response.** B-07 and C-08: the two films have resistive Hc2(0) estimates equal within 2–4% under either extrapolation, and ξ(0) ≈ 22 nm (B-06), yet differ in how the field affects the tail. Methods done well: both GL and WHH extrapolations are given, the criterion dependence of S is shown (Table II), and the 122 Å data follow the linear form down to t = 0.6, which this review confirmed against a numerical WHH curve (B-05).
- **Common-shift test.** C-01 to C-07. The test (Eq. 3) uses an independently fitted slope, states its own resolution (about 50 mK and 16 mK in T* per field step), repeats the widths with two interpolations, and derives a bound on a slope–Tc correlation (S4). The 122 Å coincidence (C-01) and the 90 Å fourfold widening (C-04) are both established; so is the statement that a slope–Tc correlation cannot be excluded in the 90 Å film (C-07).
- **Field-dependent apparent activation energies at 1 mA.** D-01, D-02, D-06, D-08, D-09: the apparent U0 falls from 319 to 140 K with field and is robust to the fit window; a shift-only baseline built from measured data at four reference fields is a well-designed control that removes the trivial T² effect on Arrhenius slopes. The estimated vortex-energy scale of the 90 Å film is at least 4 times smaller than that of the 122 Å film (D-09, D-10).
- **Fluctuations and BKT cannot explain the rounding above Tc** (E-01 to E-04), and the onsets lie 0.35–0.72 K and 0.08–0.28 K above Tc.
- **Tc suppression analysis.** F-01 to F-03, F-06 to F-09, F-11 to F-13: fluctuations and homogeneous disorder account for at most about 1%; a Cooper-limit model with bulk Tc0 needs η ≈ 0.32 and 0.43; a single η cannot describe both films; the 90 Å film lies 0.3–0.6 K below a thickness-independent coupling (F-07); a hydrostatic volume effect is an order of magnitude too small (F-09, coefficient confirmed in C-003); and transport cannot separate a stronger coupling from a lower Tc of the V layer (F-13). The paper states this last limit itself.
- **Structure.** The 90 Å film's c exceeds the coherent elastic prediction by 0.021 Å while the 122 Å film matches it (A-02, A-03), and RRR falls monotonically with the excess expansion across all five films (A-05). The paper's own caution about sample-to-sample scatter is appropriate.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**The vortex-creep interpretation of the 90 Å tail (D-03, D-04).** The abstract says the broadened tail is "consistent with thermally activated vortex motion". What is shown (Fig. 4, S5) is that at 1 mA the tail broadens with field beyond a uniform shift of Tc with a single slope, with an approximately Arrhenius form. Three points limit the step from there to thermally activated vortex motion:
1. Approximate Arrhenius linearity over 3–6 points does not discriminate: the shift-only curves in Fig. 4(a), which contain no vortex motion, are also nearly straight (D-01).
2. The shift-only baseline assumes one slope S for the whole film. Sec. III B and S4 state that a slope varying with local Tc "cannot be excluded in the 90 Å film"; such a correlation would broaden the tail with no added dissipation (C-07, D-03).
3. All field data are at 1 mA. In zero field the tail is already nonlinear (a ≈ 2, Fig. 5). Using the paper's own U = U0(1 − t) form, the barrier at the fitted temperatures is about 8–16 K at 10 mT and 12–16 K at 40 mT, while the work done by the current over one vortex spacing is about 16 K and 8 K (S1, S5; calculation in D-04). The drive is thus comparable to the barrier itself, not only several times kBT as the paper notes, which points toward current-assisted depinning; a critical current that falls with field would broaden the tail at fixed current. The paper says the comparison "holds at 1 mA" and that persistence at low current "cannot be established"; the abstract does not carry that qualification.
What would resolve it: the same field scans and Arrhenius fits at 0.01–0.1 mA, with V(I) curves in field.

**The proximity account of the 122 Å Tc (F-05).** The abstract says the Pd proximity effect "would account for the Tc of the thicker film" if uncapped V had bulk Tc. The account uses Eq. (7) with η fitted to that film; with one free parameter and one data point, any Tc between 1.0 K and 5.4 K would be accounted for. The qualitative reasons for η < 1 (dV/ξS = 0.86; interface resistance, supported in Ref. [17], C-001) are sound, but η ≈ 1/3 is not predicted. The conclusions state the accurate form ("with about one third of the Cooper-limit coupling"); the abstract drops it. What would resolve it: a reference film without the Pd cap (or with an insulating cap or varied Pd thickness), or a measured interface resistance fed into a Usadel calculation.

## 4. Minor and cosmetic points

- B-02: sheet resistances from unpatterned films differ by 18–30% between contact rows; Table II quotes R□ = 9.98 Ω without an uncertainty. Ratios between films are robust.
- A-04: Laue fringes show coherence through the thickness, not in-plane lock to the substrate; the in-plane parameter was not measured. This does not weaken A-03 (partial relaxation would only increase the excess).
- A-07: the hydrogen result comes from a Master's thesis that could not be reached, on a different (73 Å) film, without a stated detection limit.
- A-03: no uncertainty or calibration is given for c; the excess corresponds to roughly 0.45° in 2θ (reviewer estimate assuming Cu Kα), so it is unlikely to be an alignment artefact.
- E-05: the attribution of the rounding above Tc to higher-Tc regions is, as the paper says, tentative; the Maki-Thompson term is not estimated.
- F-10: the preference for a tetragonal or interface origin of a lattice contribution has no evidence specific to V.
- G-03: the electrode conclusion rests on 1 mA data; junction electrodes operate at much lower current.
- G-05: "decreases faster than predicted for the proximity effect of the cap alone" conflicts with Sec. IV, where a thickness-dependent cap coupling describes the data equally well; "for a thickness-independent coupling" is what is shown.
- F-03: the γ of V in Ref. [50] (9.82 mJ mol⁻¹ K⁻²) differs from the Kittel value used (9.26); η for the 122 Å film would be about 0.34 instead of 0.32. No conclusion changes.
- Thermometry, settling time and the field-step protocol are not described (Topic 8).
- Data and code are available only on request.
- Cosmetic: the Supplemental Material title omits "strained" from the main title.

## 6. References

- Ref. [17] (Fominov and Feigel'man, C-001, full text): supports in part. It shows that interface resistance weakens the proximity suppression and that the Cooper limit averages the pairing; it assumes thin layers and does not address dV ≈ ξS.
- Ref. [10] (Ishizuka et al., C-003, abstract): supports the 0.1 K/GPa coefficient.
- Ref. [50] (Radebaugh and Keesom, C-005, abstract): supports bulk Tc = 5.4 K (5.379 K measured, 5.414 K intrinsic).
- Ref. [51] (Bolef et al., C-004, abstract): supports in part; the abstract gives 4.2 K constants that yield the same elastic c within 0.001 Å; the room-temperature values used were not read.
- Ref. [15] (de Gennes, C-013): could not access beyond a generic summary; the Cooper-limit averaging is confirmed through C-001.
- Ref. [41] (Feigel'man et al., C-010): could not access beyond the record; the plastic-creep prefactor is therefore unverified (D-06 remains an order-of-magnitude statement).
- Ref. [1] (Master's thesis, C-009): could not be reached; it is the sole source of the Laue-oscillation, scatter-in-c and NRA statements.
- The 49 references with identifiers all matched their Crossref records; none carries a correction or retraction notice.

## 7. Methods

- Transport geometry (Topic 1): described and cross-checked with a second contact row; absolute R□ uncertain by 20–30%.
- Drive current (Topic 2): the main gap; field data at a single 1 mA drive in a regime the paper itself recognizes as nonlinear.
- Common-shift test (Topic 3): sound and well controlled.
- Arrhenius fitting and shift-only baseline (Topic 4): sound comparison, residuals not shown, baseline assumes one slope.
- Structural characterization (Topic 5): c without uncertainty, scans not shown, in-plane not measured, key data in an unreachable thesis.
- Proximity modelling (Topic 6): calculations correct, model dependence shown; η fitted, not predicted.
- Replication (Topic 7): one film per thickness; the paper says so.
- Thermometry (Topic 8): not described.
- Availability (Topic 9): supplement complete; data and code on request.

## 8. What would settle the open questions

1. Field scans and Arrhenius analysis of the 90 Å film at 0.01–0.1 mA, with V(I) in field (D-03, D-04, G-03). Smallest set for the Major findings, together with item 2.
2. A reference film without the Pd cap, or with an insulating cap or varied Pd thickness, at 90 and 122 Å; or a measured V/Pd interface resistance with a Usadel calculation (F-05, F-07, G-05).
3. A reciprocal-space map giving the in-plane parameter, and the XRD scans with uncertainties for c (A-03, A-04).
4. NRA on the 90 and 122 Å films with a detection limit (A-07).
5. Van der Pauw or patterned-bar sheet resistance (B-02).
6. An estimate of the Maki-Thompson term from the magnetoresistance above Tc (E-05).
7. Replicate films at each thickness (F-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: 90 Å film's c exceeds the elastic prediction | established |
| B-07: nearly the same extrapolated resistive Hc2 | established |
| C-01: 122 Å lower halves coincide after the shift | established |
| C-04: 90 Å lower half widens with field | established |
| C-08: field affects the two films differently | established |
| D-01: tail approximately Arrhenius | established |
| D-04: consistent with thermally activated vortex motion | established in part |
| D-10: higher R□ and lower Tc, hence softer vortex lattice | established |
| F-05: proximity effect accounts for Tc of the thicker film | established in part |
| F-07: additional suppression of Tc in the thinner film | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The cubic V lattice grows rotated by 45° about the surface normal, so … | 1 | Supported | none | High |
| A-02 | For a film that is fully strained to the substrate and deforms elastic… | 1 | Supported | none | High |
| A-03 | The 122 Å film has this value within 0.002 Å [Table I and Fig. 1(b)], … | 2 | Supported | none | Medium |
| A-04 | the Laue oscillations of the V(002) reflection, clear up to 122 Å and … | 2 | Partially Supported | Minor | Medium |
| A-05 | The residual resistance ratio decreases monotonically with the excess … | 2 | Supported | none | High |
| A-06 | The excess expansion is accompanied by stronger electron scattering. | 2 | Supported | none | Medium |
| A-07 | no hydrogen was found by nuclear reaction analysis in a 73 Å film of t… | 1 | Cannot Evaluate | Minor | Low |
| B-01 | The resistance was measured in a Quantum Design PPMS DynaCool with the… | 1 | Supported | none | High |
| B-02 | Sheet resistances R□ = F R are obtained with geometric factors F calcu… | 1 | Partially Supported | Minor | High |
| B-03 | Only the 122 and 90 Å films become superconducting above 1.9 K, the lo… | 1 | Supported | none | High |
| B-04 | The transition temperature Tc is the temperature-axis intercept of a l… | 1 | Supported | none | High |
| B-05 | The 122 Å data follow the linear GL form down to t = T/Tc = 0.6. For a… | 2 | Supported | none | High |
| B-06 | Both films have ξ(0) ≈ 22 nm, the amplitude of the GL coherence length… | 1 | Supported | none | High |
| B-07 | The two films have nearly the same extrapolated resistive upper critic… | 1 | Supported | none | High |
| B-08 | The mean free path is therefore short, and we use the dirty-limit rela… | 1 | Supported | none | Medium |
| C-01 | In the 122 Å film, the lower halves of all curves approximately coinci… | 2 | Supported | none | High |
| C-02 | The upper half of the transition widens from 29 to 223 mK with increas… | 1 | Supported | none | High |
| C-03 | as expected for flux flow [23]. | 1 | Supported | none | Medium |
| C-04 | In the 90 Å film [Fig. 3(b)], the upper half widens from 33 to 59 mK. … | 2 | Supported | none | High |
| C-05 | The lower half of this transition cannot be described by a common shif… | 2 | Supported | none | High |
| C-06 | In the 122 Å film, the near coincidence of the lower halves is consist… | 2 | Supported | none | Medium |
| C-07 | Spatial variations of the local slope can also broaden the tail if the… | 2 | Supported | none | High |
| C-08 | The field affects the two films differently, although they have nearly… | 2 | Supported | none | High |
| D-01 | In Fig. 4(a), ln R is approximately linear in 1/T. The fitted points s… | 2 | Supported | none | Medium |
| D-02 | U0/kB decreases from 319 K at 5 mT to 140 K at 45 mT [Fig. 4(b)]. U0 c… | 1 | Supported | none | High |
| D-03 | Between 10 and 45 mT, the apparent activation energy obtained from Eq.… | 2 | Partially Supported | Major | Medium |
| D-04 | The temperature and field dependence of this tail are consistent with … | 2 | Partially Supported | Major | Medium |
| D-05 | Because the vortex spacing, a0 ≈ (Φ0/B)1/2 = 0.64–0.20 µm between 5 an… | 1 | Supported | none | Medium |
| D-06 | For the 90 Å film, the estimated barrier, 70–200 K, is of the same ord… | 2 | Supported | none | Medium |
| D-07 | In zero field, the response of the 90 Å film at this current is nonlin… | 1 | Supported | none | Medium |
| D-08 | In a field, a hop over one vortex spacing at 1 mA gains 8–23 K, severa… | 1 | Supported | none | High |
| D-09 | Because of its lower sheet resistance and higher Tc, the 122 Å film ha… | 1 | Supported | none | High |
| D-10 | This film has a higher sheet resistance and a lower transition tempera… | 2 | Supported | none | Medium |
| D-11 | which agrees with the weak field-induced broadening of its tail [Fig. … | 2 | Supported | none | Medium |
| E-01 | With the sheet resistances of Table II, AL fluctuations lower the resi… | 1 | Supported | none | High |
| E-02 | The Berezinskii-Kosterlitz-Thouless transition, which broadens the res… | 1 | Supported | none | Medium |
| E-03 | Between 10 mK above Tc and R ≈ Rn, its median ratio to σAL is about 40… | 1 | Supported | none | Medium |
| E-04 | Extrapolating the 99% line, we obtain an onset at 3.66 K in the 122 Å … | 1 | Supported | none | High |
| E-05 | We attribute the rounding to regions whose Tc lies up to several tenth… | 2 | Partially Supported | Minor | Medium |
| F-01 | The measured Tc lies 41% (122 Å) and 61% (90 Å) below the bulk value o… | 1 | Supported | none | High |
| F-02 | Neither fluctuations nor homogeneous disorder can account for this. Fl… | 1 | Supported | none | Medium |
| F-03 | With η = 1 and bulk values, Tc0 = 5.4 K and NPd/NV = 0.96 ... the Tc c… | 1 | Supported | none | High |
| F-04 | A reduced coupling is expected for two reasons. The V layer is not muc… | 2 | Supported | none | Medium |
| F-05 | If the uncapped V had the bulk Tc, the proximity effect of the Pd cap … | 2 | Partially Supported | Major | Medium |
| F-06 | The two films cannot be described with a single coupling factor. With … | 2 | Supported | none | High |
| F-07 | The thinner film has an additional suppression of Tc | 2 | Supported | none | Medium |
| F-08 | With η = 0.32 for both films, the measured Tc of the 90 Å film corresp… | 1 | Supported | none | High |
| F-09 | From the pressure dependence of Tc in bulk V [10], we estimate a chang… | 1 | Supported | none | High |
| F-10 | The response to biaxial strain can differ from the hydrostatic one, an… | 2 | Unsupported | Minor | Medium |
| F-11 | The higher sheet resistance of the 90 Å film comes mostly from a highe… | 1 | Supported | none | Medium |
| F-12 | We find no sign of a stronger coupling to the Pd in the effective dens… | 2 | Supported | none | Medium |
| F-13 | The extra suppression is described equally well by a stronger coupling… | 1 | Supported | none | High |
| G-01 | Its bulk superconducting gap is several times that of aluminum, so few… | 1 | Supported | none | Medium |
| G-02 | Josephson tunneling has been demonstrated in epitaxial Au/V heterostru… | 1 | Supported | none | High |
| G-03 | For thin V electrodes, the onset of dissipation cannot be inferred fro… | 2 | Partially Supported | Minor | Medium |
| G-04 | For junction electrodes, the Tc of the 122 Å film remains more than tw… | 1 | Supported | none | High |
| G-05 | whereas the Tc of thinner V layers decreases faster than predicted for… | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ya. V. Fominov and M. V. Feigel'man, Superconductive properties of thin dirty superconduct… | full_text | confirmed |
| C-002 | P. Wei, F. Katmis, C.-Z. Chang and J. S. Moodera, Induced superconductivity and engineered… | abstract | confirmed |
| C-003 | M. Ishizuka, M. Iketani and S. Endo, Pressure effect on superconductivity of vanadium at m… | abstract | confirmed |
| C-004 | D. I. Bolef, R. E. Smith and J. G. Miller, Elastic properties of vanadium. I. Temperature … | abstract | confirmed |
| C-005 | R. Radebaugh and P. H. Keesom, Low-temperature thermodynamic properties of vanadium. I. Su… | abstract | confirmed |
| C-006 | M. R. Beasley, J. E. Mooij and T. P. Orlando, Possibility of vortex-antivortex pair dissoc… | abstract | confirmed |
| C-007 | K. R. Biagi, V. G. Kogan and J. R. Clem, Perpendicular upper critical field of superconduc… | abstract | confirmed |
| C-008 | S. Caprara, M. Grilli, L. Benfatto and C. Castellani, Effective medium theory for supercon… | abstract | confirmed |
| C-009 | S. Backlund, Growth and study of epitaxial V thin films, Master's thesis, Uppsala Universi… | none | unverified |
| C-010 | M. V. Feigel'man, V. B. Geshkenbein and A. I. Larkin, Pinning and creep in layered superco… | metadata | unverified |
| C-011 | A. M. Finkel'stein, Suppression of superconductivity in homogeneously disordered systems, … | metadata | unverified |
| C-012 | P. H. Kes, J. Aarts, J. van den Berg, C. J. van der Beek and J. A. Mydosh, Thermally assis… | metadata | unverified |
| C-013 | P. G. de Gennes, Boundary effects in superconductors, Rev. Mod. Phys. 36, 225 (1964) | abstract | unverified |
| C-014 | D. S. Fisher, Flux-lattice melting in thin-film superconductors, Phys. Rev. B 22, 1190 (19… | abstract | confirmed |
| C-015 | J. Bardeen and M. J. Stephen, Theory of the motion of vortices in superconductors, Phys. R… | abstract | confirmed |
| C-016 | L. G. Aslamasov and A. I. Larkin, The influence of fluctuation pairing of electrons on the… | metadata | unverified |

## Appendix C: Limits of this review

- Ref. [1], a Master's thesis that holds the XRD, Laue-oscillation, sample-scatter and NRA data, could not be reached (its repository host was blocked in this session). A-07 is Cannot Evaluate for that reason.
- The APS and Elsevier publisher sites could not be reached from this session. References [10], [15], [41], [50], [51] and others were checked from abstracts (via OpenAlex or Semantic Scholar) or from Crossref records only; only Ref. [17] (arXiv) was read in full. Statements resting on [41], [18], [43], [15] and [22] remain unverified.
- Raw data and analysis code were not available (on request only); all values were read from the figures, tables and supplement. Values read from log-scale plots are approximate.
- The estimate in D-04 comparing the drive with the effective barrier is this review's, built on the paper's own U0(1 − t) form, and inherits its approximations.
- No sub-agent tool was available in this run, so all phases, including Phase 7, were done in a single context; the verification was therefore not independent of the reasoning that produced the review.
- The paper's AI-use disclosure (p. 8) states that Claude Opus 5.5 was used for the analysis code, fits, figures and text revision. This review was produced by the same model. Shared blind spots between the analysis and the review cannot be excluded; a human expert check is advisable. No text addressed to reviewers or AI systems was found in the paper.
- Phase 5 topics and checklist cards cover the techniques used; there is no card for vortex-creep analysis or proximity modelling, and the two ad hoc items (P-55, P-56) rest partly on an unverified benchmark (C-012).
