# Review of "Remote magnon sensing detects the universal phase stiffness jump in Bi$_2$Sr$_2$CaCu$_2$O$_{8+δ}$"

| | |
|---|---|
| Paper | arXiv:2610.08934, version v1 (6 Oct 2026), including the supplementary information appended to the PDF |
| Notices on the paper | none found on the arXiv landing page (https://arxiv.org/abs/2610.08934v1, opened 2026-12-17); no journal reference, correction or retraction is listed |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial (two outside sources, C-007 and C-008, remain unverified: the original of Efetov was not reached and the abstract of Blatter et al. (RMP) does not address the statements it is cited for) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper puts a CrSBr antiferromagnet on a 187 nm flake of underdoped Bi2Sr2CaCu2O8+δ (BSCCO, Tc = 62 K) and shows with a pump-probe optical method that magnon wavepackets travel up to 30 to 45% faster below about Tc, in two devices, with a bare-CrSBr reference and a 10 nm hBN spacer. A model of the magnon coupling to Meissner screening currents converts the velocity into a penetration depth and a layer phase stiffness ρs. Under an in-plane field of 0.3 to 0.4 T the stiffness falls from about 40 to 50 K to zero within 1 to 2.5 K near Tc, and the authors say the height of this step agrees with the universal Berezinskii-Kosterlitz-Thouless (BKT) jump 2T/π to within 10%, which they take to demonstrate a parallel-field-induced BKT transition in a bulk cuprate. The velocity enhancement and its link to superconductivity are well established, and the model-to-stiffness inversion is reproducible from the supplement. What is not established is the stated precision and the interpretation: no uncertainty or independent check supports the absolute stiffness, a 1% velocity systematic changes ρs by about 7%, the stiffness is not shown at zero or low field, and a published theoretical argument cited by the paper holds that such a transition cannot occur. The most important reason is that the headline comparison with 2T/π is made at the 10% level on data without error bars.

**In plain language.** The authors show that magnetic waves in a layered magnet move faster when the magnet sits on a superconductor that is cold enough to superconduct, and they use the speed as a ruler for how rigid the superconducting state is. That the speed changes with superconductivity is convincingly shown. The claim that the ruler is accurate to 10%, and that it reveals a long-predicted two-dimensional melting transition induced by a magnetic field, goes further than the data allow: the numbers have no stated error, and key control measurements at weak or zero field are missing.

## 2. What the paper establishes

- **A large, controlled velocity enhancement (A-02, A-03, B-01).** On one flake, the arrival of the wavepacket is earlier on BSCCO than on bare CrSBr, with a velocity near 8.7 km/s against 6.5 km/s at 3 K and 0.3 T (Fig. 1e; recomputed from the plot). At 0.25 T the heterostructure velocity falls from about 8.35 km/s at 10 K to the bare value of 5.5 km/s a few K above 62 K, while the bare flake is flat from 10 to 83 K (Fig. 2d). The effect is reproduced with and without a 10 nm hBN spacer (Fig. 2e, f).
- **Origin in superconductivity and not in Cooper-pair tunnelling (B-03, B-04).** The onset at Tc, the flat bare reference and the spacer insensitivity tie the effect to the superconducting state and exclude a coupling that needs contact within about a nanometre.
- **A model that is internally consistent and reproducible (C-02, C-03, C-06, C-08).** The dispersion of Eq. 3 has the structure of a published derivation, is dimensionally consistent and, with the stated inputs, reproduces v0 and the inversion curve of Fig. S3c within about 0.15 km/s in my own calculation; the conversion of Eq. 6 is a correct layer stiffness and agrees with the standard jump condition.
- **A method with contactless, all-optical, micrometre-scale operation (A-07, C-09).**
- **Sharpening of the velocity step with in-plane field (D-01, D-05).** In two devices the velocity step across Tc becomes sharper between 0.15 and 0.4 T, with a transition of about 1 to 2 K at 0.3 to 0.4 T.
- **Well-done parts of the methods.** The in-situ comparison of heterostructure and bare flake on one flake, the alternating-position protocol against galvo hysteresis, the 25-repeat average, and a derivation of the validity criterion of the correlation estimator (Topic 2).

## 3. Main problems

### 3.1 Critical

No Critical finding. Every headline claim that is not fully supported stands in a narrower form that its evidence supports.

### 3.2 Major

#### I-1: The absolute phase stiffness has no uncertainty or independent check, so a comparison at the 10% level is not supported (C-01, D-03)

The stiffness is obtained by measuring ⟨v_g⟩ = Δs/τmax, treating it as the model's averaged group velocity, and inverting Fig. S3c with v0 and ω0 from the bare flake, L and h from atomic force microscopy and d = 1.54 nm (SI Secs. 3 to 6). I reproduced this chain from Eqs. S96, S129 and S130 (work/R0011/chk2.py, chk3.py), so the inversion is sound as arithmetic. Its sensitivity is high: a 1% change in the heterostructure velocity changes ρs by about 7%, 3% in the bare velocity by about 18%, 10% in the beam width by about 15%, 5% in h or L by about 2 to 4%, and doubling d doubles ρs. Fig. S2b shows that the correlation estimator departs from the averaged velocity by up to 6.5%, and the SI worked example uses v_meas as ⟨v_g⟩ without that ratio. A 10% tolerance on the jump height therefore needs a velocity systematic below about 1.5%, and the paper gives no budget and no error bars (Fig. 4b, d). No independent measurement of λL on this flake is shown; the precedent that the method extends checked its λL against nano-SQUID data, in a ferromagnet/conventional-superconductor system at about 3 GHz [C-001]. The extracted 1/λL² ≈ 10 µm⁻² (λL ≈ 310 nm) at 46 K is shorter than the λL,ab ≈ 400 nm reported for crystals of higher Tc at 0.5Tc [C-002]; samples and methods differ, so this is a question and not an error. Read from Fig. 4b, d the step height is 40 to 46 K against (2/π)T = 38.5 to 39.5 K: of the right order, and compatible with agreement at 10%, but not shown to be. The measurement is at about 26 GHz whereas the universal jump is a static result, and vortex dynamics at finite frequency [C-009, abstract only: it treats the oscillatory response of a film near the transition but does not state the rounding] and inhomogeneity and finite size [C-010] are known to affect the transition. Resolution: an independent λL(T) on the same flake, a propagated uncertainty budget, error bars, and a defined step height.

#### I-2: A parallel-field-induced BKT transition is consistent with the data but not demonstrated (E-01)

The paper shows a stiffness step in two devices at 0.3 to 0.4 T and a velocity step that sharpens with field from 0.15 to 0.4 T. It does not show ρs at zero field or below 0.3 T, so a change of the stiffness induced by the field is not itself shown; it does not measure interlayer coherence through the transition; it does not state the field alignment with the layers; and it shows no second signature of a BKT transition. A rounded three-dimensional transition in a 187 nm flake, a field-dependent change of the probe, or vortex-lattice dynamics at 26 GHz would produce a similar fall of ρs, and nothing in the paper excludes them. The field scale is compared only through B* = Φ0/(2πγd²) = 0.198 T (recomputed) for γ = 700, against a crossover near 0.3 T; B* scales as 1/γ, γ is not measured on this crystal, and the source cited for it reports γ ≈ 600 at 0.5Tc for a different doping with γ decreasing with temperature [C-002], so the comparison has little discriminating power (E-02, Minor). The opposing theory that the paper cites says the decoupled phase "is impossible" [C-003]; the paper says the question "remains an open question" and then that its observation "demonstrates" the prediction. Resolution: ρs(T) at zero field and at fields below the crossover with the same method, c-axis coherence through the transition, the field-angle dependence, and engagement with the argument of Korshunov and Larkin.

#### I-3: "Establishes" magnons as local probes of superconducting electrodynamics in low-dimensional materials goes beyond one material pair (F-01)

The evidence is one stack in two devices with a 187 nm BSCCO flake that is not low-dimensional until the field acts. No spatial map of ρs is shown (the maps of Fig. 1f, g are of magnon amplitude), no thin or two-dimensional superconductor and no second superconductor is tested, and the dissipative part of the response (damping, σ1) is not extracted although the SI shows that the damping carries it. Resolution: the method on a superconductor with known λL(T) and on a thin or two-dimensional one, with a spatial scan across an inhomogeneity.

## 4. Minor and cosmetic points

Minor:
- A-01: Tc = 62 K and "underdoped" are asserted; no transport or susceptibility data are shown for the flake used.
- A-04: the correlation estimator's bias of up to 6.5% (Fig. S2b) is not stated to be applied.
- B-05: "Our measurements show" the dipolar-Meissner origin; the data exclude only tunnelling; no scan in spacer thickness, L or h tests the mechanism's scalings.
- B-06: the premise "vanishing equilibrium net magnetization" describes zero field; all data are taken in 0.15 to 0.40 T.
- C-04: the simulation resembles Fig. 1f, g qualitatively; no metric; Fig. 3c gives ω0 ≈ 33.7 GHz against 26 GHz in the SI.
- C-07: the London σ2-only model is untested through the vortex state in a parallel field; neglected damping matters only below a few K of stiffness.
- D-01: the velocity curves in Fig. 4a, c are vertically displaced without a caption note; the "above about 0.3 T" threshold is not quantified.
- D-02: ρs is not shown below 0.3 T; step width is not defined.
- D-04: field independence is shown only for 0.30 to 0.40 T.
- E-02: γ ≈ 700 is not measured on this crystal; B* ≈ 0.2 T against about 0.3 T observed.
- E-05: the string-energy statements of Ref. [22] were not checked beyond its abstract (Cannot Evaluate).
- F-02: "dynamical information unavailable in static standing-wave measurements" is asserted; no dynamical quantity is extracted (Unsupported).
- No data or code availability statement.
- The bare-CrSBr velocity differs between figures (about 5.5, 5.9, 6.4 and 6.5 to 6.6 km/s) without discussion (Q-2).

Cosmetic:
- "penetation depth" (p. 5, before Eq. 6).
- The temperature and field of the example in Fig. 2b, c and of the calculation in Fig. 3 are not given.
- The convergence "approximately 5 K above Tc" reads 4 to 9 K in Fig. 2d.
- The conclusion writes the jump as "equal to 2Tc/π" where the text says "2T_BKT/π" and "within 10%".

## 5. Concerns raised at intake

Not applicable: this was a standard review and no concerns were given.

## 6. References

- [3] Borst et al. (Science 382, 430): opened in full (arXiv version); supports the coupling mechanism and the extraction of λL for a ferromagnet under a conventional superconducting film at about 3 GHz with an independent check; not for antiferromagnets, cuprates, tens of GHz or the vortex state (Supports in part, C-001).
- [25] Colson et al. (PRL 90, 137002): opened in full (arXiv version); supports γ of order 600 for underdoped BSCCO at 0.5Tc for Tc = 69.4 K with γ(T) decreasing, so "γ ≈ 700" is a rounded value for other samples (Supports in part, C-002).
- [21] Korshunov and Larkin: abstract opened; argues the decoupling transition is impossible, against Efetov (Supports the paper's "no consensus"; its conclusions bear on E-01, C-003).
- [22] Blatter, Ivlev and Rhyner: abstract opened; Kosterlitz-Thouless-type behaviour in the smectic vortex state with an algebraic current-voltage law (Supports in part, C-004).
- [5] Beasley, Mooij and Orlando and [4] Nelson and Kosterlitz: abstracts opened; the jump of the superfluid density for two-dimensional systems and the analogy for superconducting films (Support, C-005, C-006).
- [1] Bae et al.: arXiv abstract opened; supports strong magnon-exciton coupling and long coherence in CrSBr (C-011).
- [7] Efetov: not reached (C-007). [9] Blatter et al. (RMP): abstract opened; it does not address the coherence length or γ it is cited for, so it stays unverified (C-008). [2] Sun et al.: abstract of the arXiv preprint opened; supports optical readout of magnon propagation via spin-exciton coupling (C-012).
- Relevant work not cited and opened by abstract: Ambegaokar et al. (finite-frequency dynamics of the transition, C-009) and Benfatto et al. (broadening of the BKT transition, C-010).

## 7. Methods

Sound: in-situ comparison on one flake, three controls (bare flake, above Tc, hBN spacer), a derivation of the correlation estimator's validity criterion, a reproducible inversion, correct layer conversion. Gaps: no uncertainty budget or error bars, no independent λL, sample characterization not shown, bare reference differing between figures, pump power and heating not tested, no zero-field or low-field ρs, field alignment and the static moment of CrSBr not discussed, no data or code statement. See 05_methods.md (nine topics and a 28-item checklist close-out).

## 8. What would settle the open questions

Most decisive first. The smallest set to resolve the three Major issues is items 1 to 3.

1. ρs(T) at 0, 0.15 and 0.2 T on the same flake with the same conversion, plotted with the 0.3 to 0.4 T data (E-01, D-02, D-04).
2. An uncertainty budget propagated from v0, ω0, L, h, d, beam width and the Fig. S2b bias, with error bars on Fig. 4b, d and a defined step height (C-01, D-03).
3. An independent λL(T) on the same flake (mutual inductance, microwave resonator or magnetization) (C-01).
4. c-axis coherence (for example Josephson plasma resonance) and the field-angle dependence of the step (E-01, E-02).
5. The velocity enhancement against spacer thickness from 10 nm to about 1 µm and against L and h (B-05).
6. The magnon damping against temperature converted to σ1, and the stiffness at more than one magnon frequency (C-07, F-02).
7. The method on a second superconductor and on a thin or two-dimensional one, with a spatial scan (F-01).
8. A data and code statement and the raw traces behind Fig. 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: magnon group velocity substantially enhanced below the superconducting transition | established |
| C-01: velocity allows extraction of λL and thus ρs | established in part |
| C-09: contactless, local, all-optical measurement of phase stiffness | established |
| D-03: step agrees with the universal BKT jump to within 10% | established in part |
| E-01: demonstrates a parallel-field-induced BKT transition in bulk cuprates | established in part |
| F-01: establishes magnons as local probes in low-dimensional materials | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample and Tc = 62 K | 1 | Partially Supported | Minor | Medium |
| A-02 | Earlier arrival on BSCCO | 1 | Supported | none | High |
| A-03 | 6.6 to 8.6 km/s, 30% | 1 | Supported | none | Medium |
| A-04 | Correlation estimator for ⟨v_g⟩ | 2 | Partially Supported | Minor | Medium |
| A-05 | Precise determination of v_g | 1 | Supported | none | Medium |
| A-06 | Citation: CrSBr coupling and coherence | 1 | Supported | none | Medium |
| A-07 | No electrical contacts | 1 | Supported | none | High |
| B-01 | Velocity enhanced below Tc | 2 | Supported | none | High |
| B-02 | Converges about 5 K above Tc | 1 | Supported | none | Medium |
| B-03 | Enhancement from superconductivity | 2 | Supported | none | Medium |
| B-04 | hBN spacer excludes tunnelling | 2 | Supported | none | Medium |
| B-05 | Dipolar-Meissner origin | 2 | Partially Supported | Minor | Medium |
| B-06 | AFM with vanishing net magnetization couples | 2 | Partially Supported | Minor | Medium |
| C-01 | Velocity gives λL and ρs | 2 | Partially Supported | Major | Medium |
| C-02 | Dispersion relation | 2 | Supported | none | Medium |
| C-03 | Dispersion steepens as λL falls | 1 | Supported | none | High |
| C-04 | Simulations reproduce Fig. 1f, g | 2 | Partially Supported | Minor | Medium |
| C-05 | No adjustable parameters | 2 | Supported | none | Medium |
| C-06 | Layer stiffness from λL | 1 | Supported | none | High |
| C-07 | Eq. 3 applied across the transition, in field | 2 | Partially Supported | Minor | Medium |
| C-08 | Worked inversion at 59 K | 1 | Supported | none | Medium |
| C-09 | Contactless, local, all-optical | 2 | Supported | none | Medium |
| D-01 | Smooth to step-like above 0.3 T | 2 | Partially Supported | Minor | Medium |
| D-02 | ρs sharpens, width 0.02 Tc | 2 | Partially Supported | Minor | Medium |
| D-03 | Step within 10% of universal jump | 3 | Partially Supported | Major | Medium |
| D-04 | Jump field-independent | 2 | Partially Supported | Minor | Medium |
| D-05 | Reproduced with hBN spacer | 2 | Supported | none | Medium |
| E-01 | Demonstrates parallel-field BKT | 3 | Partially Supported | Major | Medium |
| E-02 | B* ≈ 0.2 T agrees with crossover | 2 | Partially Supported | Minor | Medium |
| E-03 | Efetov predicted decoupling | 1 | Supported | none | Medium |
| E-04 | No consensus in theory | 1 | Supported | none | Medium |
| E-05 | Confinement and logarithmic interaction [22] | 2 | Cannot Evaluate | Minor | Low |
| F-01 | Establishes magnons as local probes | 2 | Partially Supported | Major | Medium |
| F-02 | Dynamical information unavailable statically | 1 | Unsupported | Minor | Medium |

Totals: 18 Supported, 14 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate; severities: 4 Major, 12 Minor.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Borst et al., Observation and control of hybrid spin-wave-Meissner-current transport modes, Science 382, 430 (2023); arXiv:2307.07581 | full_text | confirmed |
| C-002 | S. Colson et al., Vortex fluctuations in underdoped Bi2Sr2CaCu2O8+δ crystals, PRL 90, 137002 (2003); arXiv:cond-mat/0204493 | full_text | confirmed |
| C-003 | S. E. Korshunov and A. I. Larkin, Problem of Josephson-vortex-lattice melting in layered superconductors, PRB 46, 6395 (1992) | abstract | confirmed |
| C-004 | G. Blatter, B. I. Ivlev, J. Rhyner, Kosterlitz-Thouless transition in the smectic vortex state of a layered superconductor, PRL 66, 2392 (1991) | abstract | confirmed |
| C-005 | M. R. Beasley, J. E. Mooij, T. P. Orlando, Possibility of vortex-antivortex pair dissociation in two-dimensional superconductors, PRL 42, 1165 (1979) | abstract | confirmed |
| C-006 | D. R. Nelson and J. M. Kosterlitz, Universal jump in the superfluid density of two-dimensional superfluids, PRL 39, 1201 (1977) | abstract | confirmed |
| C-007 | K. B. Efetov, Sov. Phys. JETP 49, 905 (1979) | none | unverified |
| C-008 | G. Blatter et al., Vortices in high-temperature superconductors, Rev. Mod. Phys. 66, 1125 (1994) | abstract | unverified |
| C-009 | V. Ambegaokar, B. I. Halperin, D. R. Nelson, E. D. Siggia, Dynamics of superfluid films, PRB 21, 1806 (1980) | abstract | confirmed |
| C-010 | L. Benfatto, C. Castellani, T. Giamarchi, Broadening of the BKT superconducting transition by inhomogeneity and finite-size effects, PRB 80, 214506 (2009) | abstract | confirmed |
| C-011 | Y. J. Bae et al., Exciton-coupled coherent magnons in a 2D semiconductor, Nature 609, 282 (2022); arXiv:2201.13197 | abstract | confirmed |
| C-012 | Y. Sun et al., Dipolar spin wave packet transport in a van der Waals antiferromagnet, Nat. Phys. 20, 794 (2024); arXiv:2309.03278 | abstract | confirmed |

The statuses are the final ones set in Phase 7.

## Appendix C: Limits of this review

- Not reached: the original of Efetov (Ref. [7]) and the full texts of Refs. [4], [5], [6], [9], [21], [22] (abstracts only, or the record only); Ref. [2] read at the abstract of its arXiv preprint. Claims resting on them (E-03, E-04, E-05) carry Medium or Low confidence.
- Ref. [3] and [25] were read in their arXiv versions, not in the published journal versions.
- The derivation in SI Secs. 1.1 to 1.4 and Sec. 2 (the ω− mode) was checked for structure, units and limits and by numerical reproduction of the inversion; it was not re-derived line by line.
- My recomputation of the inversion (work/R0011/chk2.py, chk3.py) assumes σ = FWHM/(2√(2 ln 2)) and |A|² = e^(−k²σ²) for the Gaussian beam, which reproduces the SI value of v0 to 0.4%; the sensitivities quoted come from that calculation, not from the paper.
- Values read from plots (Figs. 1e, 2d, 3c, 4a to d, S2, S3) carry reading uncertainties of about ±3 K on ρs, ±0.3 K on T and ±0.1 to 0.3 km/s on velocity.
- The σ1/σ2 estimate in C-07 uses an assumed normal-state conductivity of 10⁵ S/m, not a value from the paper.
- No raw data or code are available, so no analysis could be re-run on the data.
- The paper was reviewed at v1; the arXiv page lists no other version.
