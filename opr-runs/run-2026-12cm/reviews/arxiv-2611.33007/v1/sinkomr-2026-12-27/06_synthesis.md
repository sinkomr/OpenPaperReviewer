# Review of "Polar Streams through Active Condensation in Flocks"

| | |
|---|---|
| Paper | arXiv:2611.33007v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 to 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports dense streams of self-propelled Janus colloid dimers that move along their long axis, reproduces streams in a dipolar particle model, and derives a hydrodynamic criterion from which it concludes that "active nematic condensation" causes them, generically in dry flocks. The experimental streams and their difference from transverse bands are shown, and the simulations do form streams. The link between the two is not established. At the experimental density and speed the paper quotes (φ0 = 0.22, v0 = 8.44 µm/s) the paper's own phase diagram shows no streams, and no experiment tests the mechanism. In the theory, the central formula Eq. (8) has a denominator that does not follow from the paper's equations, and it depends on a coefficient b that the paper says it has no expression for and never states. The plotted stability values therefore cannot be reproduced.

**In plain language.** Tiny swimming particles are seen to gather into long, fast lanes. That observation is convincing. The explanation of why they gather comes from a computer model and a calculation; the model does not make lanes under the quoted laboratory conditions, and the calculation has a gap and an algebra error.

## 2. What the paper establishes

- Dense elongated streams with flow along their length occur in this suspension (A-01), with stream angle near 7°, unlike bands (A-06), and with a bimodal density (A-04).
- The dimer assembly is consistent with the images (A-02).
- The model flocks, shows bands and uniform flocks, and at higher speeds forms streams made of parallel chains (B-04, B-06, B-09); the h = 0 snapshots show no order (B-05).
- The friction estimate recomputes (B-03); the a = 0 line follows the flocking onset (C-02); P′ and the isotropic effective diffusivity are positive (C-03, C-06).

## 3. Main problems

### 3.1 Critical

None. Each affected headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The stability calculation behind the mechanism cannot be reproduced as written (C-04, C-05, C-07, C-09)

Linearising the paper's Eqs. (4) and (5) about the uniform flock gives δpx = a′p0 δρ/(2a). S.69a and Eq. (8) have 2a − γ²p0²/4Dr, apparently because the δQxx term was left out when it was eliminated. Allowing γ to depend on density, which the paper does not do, would not restore that denominator. The difference multiplies both a′ terms by 1 + γ²/(8Dr b). The coefficient b also sets p0² = a/(b + γ²/8Dr), which multiplies every condensation term; S3 D says b was not derived and that it does not affect stability; no value of b is given, and since b sets p0 it does affect stability. In addition, g(r,φ,θ) is taken from simulations that at some plotted state points are already classed as streams, and the theoretical boundary comes from an extrapolation with an unstated fit that sits above the simulated onset. A nematic term that lowers B exists independently of the denominator, so a narrower statement survives: the term can destabilise a flock if p0 is large enough.

Resolution: correct S.68b to S.71c, state b, recompute Fig. 4d,e and the green line, and show sensitivity to b and to the state used for g.

#### I-2: The model and theory do not give streams at the quoted experimental point, and no experiment tests the mechanism (B-13, D-01)

Movie 1 is listed at φ0 = 0.22 ± 0.01 and v0 = 8.44 ± 0.02 µm/s. Fig. 3g has Σ ≈ 0 to 0.2 for φ0 ≈ 0.17–0.22 and v0 ≈ 7.5–9 µm/s, against about 0.97 implied by the measured angle; the theory line starts near 12 µm/s and ends at φ0 ≈ 0.175. The mapping may be at fault (v0, dimer area, Dr), but the paper does not discuss it. In particular it does not say how v0 was obtained, and 8.44 µm/s is close to the mean speed of the whole field in Fig. 1h. A higher free speed would bring φ0 ≈ 0.17 into the stream region, but not φ0 = 0.22. Electrohydrodynamic attraction near electrodes [C-007], which the model omits, is an untested alternative. The narrower statement: active nematic condensation is a candidate suggested by a model.

![Streaming parameter map from the paper's Fig. 3g](figures/fig3g.png)

*What to look at: the colour at area fraction 0.17 to 0.22 and speed near 8.4 µm/s is close to zero. From Fig. 3g of Hahn et al., arXiv:2611.33007v1; cropped.*

#### I-3: The dimer rotational diffusivity is assumed (B-01)

Dr = 0.01 s⁻¹ follows from a monomer measurement [C-004] scaled by 1/ξr², which holds only for size-independent torque noise. A different scaling gives about 0.034 s⁻¹. Dr sets the flocking threshold and p0.

#### I-4: Phase separation of a flock is not observed experimentally (A-09, A-10)

The experiment shows steady-state streams at one field setting. There is no onset, time lapse or density series, although the text says streams emerge from flocks. The surroundings show locally coherent, turning flow without a measure of polar order. Narrower statement: dense polar streams coexist with a dilute moving surrounding.

#### I-5: The speed-up in streams is not explained (A-05)

The paper attributes the higher speed to alignment and fewer collisions, and concludes that collective motion is "even enhanced" (Sec. VIII), but measures neither. No free single-dimer speed is established: the quoted v0 = 8.44 µm/s, well below the in-stream peak of about 14.5 µm/s, may be an average over the whole field. Collective or background flow and PIV averaging in the dilute phase are not excluded.

#### I-6: Generality and cooperation are stated more strongly than shown (D-02, D-06)

One model and derivation do not show that the two condensation terms condense any dry flock; signs and sizes are system dependent. That any mechanism giving a negative inverse compressibility produces streams was already stated by Miller and Toner [C-001, C-002]. "Cooperate" is a causal statement supported only by the theory in I-1.

#### I-7: The contrast with Toner–Tu theory is overstated (D-03)

Nematic order is slaved to polarization in the paper's own analysis. Substituting it gives terms of the λ1, λ2, λ3 and anisotropic-pressure type, which Toner's general equations contain [C-003]. What the calculation adds is a microscopic estimate of coefficients.

## 4. Minor and cosmetic points

- A-03: the 1.95 ratio is of PIV flow speeds, not particle speeds.
- A-07, A-08, B-07: lengths of chains, lifetimes and the flocking surrounding rest on movies that were not available; the stream in Fig. 1d is about 120 µm wide against "100 µm".
- C-01: not all coefficients are derived; b is not, as S3 D says.
- A-11: the area-fraction recipe as written gives a dimer count per cell.
- B-02: the hydrodynamics estimate cited is for small clusters.
- B-08, B-10, B-11: the distinction from rod models, the chain-length interpretation (clusters up to about 2000 dimers, far longer than the box) and chain shielding are not tested.
- B-12: Extended Data Fig. 5c is labelled a stream at a uniform-flock state point. Fig. 3d is marked near φ0 = 0.05 while Movie 5's description says 0.07.
- C-08: the ranking of the polar term holds only for the unstated b.
- D-04: Toner–Tu includes cubic terms.
- D-05: the two mechanisms are instances of an earlier general criterion.
- E-01: the data DOI is not registered (checked 2026-12-26).
- S.14 and S.15 contain typos that do not propagate.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[13] supports its use. [19], [29], [34], [47], [57] and [58] support their use in part: [19] measured monomers, [34] concerns small clusters, [47] contains the cubic and anisotropic terms the paper passes over, and [57, 58] state a wider generality than the paper reports. All were read as preprints, a repository manuscript or, for [29], an abstract.

## 7. Methods

Sound: the stream-angle measurement, the friction estimate, disclosure of the cutoff dependence. Gaps: PIV parameters and bias; no controls or series; undefined uncertainties and 4 streams; the experiment-to-model mapping; the linearisation and b; data deposit.

## 8. What would settle the open questions

1. Correct the linearisation, state b and recompute Fig. 4 and the theory boundary (I-1).
2. Track isolated dimers for v0 and Dr, and simulate at the measured density and speed (I-2, I-3).
3. Time-lapse from switch-on and a density and voltage series across several cells (I-4).
4. Single-dimer tracking and flow tracers in and around streams (I-5).
5. Publish the data and code record.

No finding is Critical; items 1 to 3 would resolve the largest Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: polar streams observed | established |
| A-06: streams differ from bands | established |
| A-10: flocks phase separate into streams (experiment) | established in part |
| B-13: model captures the streams | established in part |
| C-07: nematic condensation turns B negative | established in part |
| D-01: experimental streams form by this mechanism | established in part |
| D-02: generic in any dry flock | established in part |
| D-03: nematic order missing from Toner–Tu | established in part |
| D-06: motion and separation cooperate | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Polar streams observed | 2 | Supported | none | High |
| A-02 | Dimer formation and geometry | 1 | Supported | none | Medium |
| A-03 | Speed ratio | 2 | Partially Supported | Minor | Medium |
| A-04 | Area-fraction ratio | 1 | Supported | none | Medium |
| A-05 | Why dense streams are fast | 2 | Unsupported | Major | Medium |
| A-06 | Stream angle and distinction from bands | 2 | Supported | none | High |
| A-07 | Long single-file chains | 2 | Cannot Evaluate | Minor | Medium |
| A-08 | Lifetime and size | 1 | Cannot Evaluate | Minor | Medium |
| A-09 | Dilute flocking surroundings | 2 | Partially Supported | Major | Medium |
| A-10 | Flocks phase separate into streams (experiment) | 2 | Partially Supported | Major | High |
| A-11 | Area-fraction algorithm | 1 | Partially Supported | Minor | Medium |
| B-01 | Dimer rotational diffusivity | 2 | Unsupported | Major | Medium |
| B-02 | Hydrodynamic interactions neglected | 1 | Partially Supported | Minor | Medium |
| B-03 | Dimer friction coefficients | 1 | Supported | none | High |
| B-04 | Flocking transition, bands and uniform flocks | 1 | Supported | none | High |
| B-05 | Head-tail asymmetry is required | 1 | Supported | none | Medium |
| B-06 | Simulated streams made of parallel chains | 2 | Supported | none | High |
| B-07 | Dilute phase flocking or isotropic | 2 | Cannot Evaluate | Minor | Medium |
| B-08 | Different mechanism from self-propelled rods | 2 | Partially Supported | Minor | Medium |
| B-09 | Streaming parameter identifies bands and streams | 2 | Supported | none | Medium |
| B-10 | Power-law chain lengths | 1 | Partially Supported | Minor | Medium |
| B-11 | Chain shielding, many-body origin | 2 | Unsupported | Minor | Medium |
| B-12 | State label of Extended Data Fig. 5c | 1 | Contradicted | Cosmetic | High |
| B-13 | Model captures the experimental streams | 2 | Partially Supported | Major | Medium |
| C-01 | All hydrodynamic coefficients determined | 2 | Contradicted | Minor | High |
| C-02 | Flocking boundary | 1 | Supported | none | Medium |
| C-03 | No MIPS in the isotropic state | 1 | Supported | none | Medium |
| C-04 | Saturation term does not affect stability | 2 | Contradicted | Major | High |
| C-05 | Effective inverse compressibility, Eq. (8) | 2 | Contradicted | Major | High |
| C-06 | Base inverse compressibility positive | 1 | Supported | none | Medium |
| C-07 | Nematic condensation makes B negative | 2 | Partially Supported | Major | Medium |
| C-08 | Polar condensation too weak alone | 2 | Partially Supported | Minor | Medium |
| C-09 | Streaming boundary from theory | 2 | Partially Supported | Major | Medium |
| D-01 | Experimental streams form by nematic condensation | 2 | Partially Supported | Major | High |
| D-02 | Generic mechanism in any dry flock | 3 | Partially Supported | Major | Medium |
| D-03 | Nematic order absent from Toner-Tu | 3 | Partially Supported | Major | Medium |
| D-04 | Order of terms in Toner-Tu | 1 | Contradicted | Minor | High |
| D-05 | Novelty of experiment and mechanisms | 2 | Partially Supported | Minor | Low |
| D-06 | Motion and phase separation cooperate | 2 | Partially Supported | Major | Medium |
| E-01 | Data and code availability | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Miller and Toner, PRL 132, 128301 | full_text (preprint) | confirmed |
| C-002 | Miller and Toner, PRE 109, 034606 | full_text (preprint) | corrected |
| C-003 | Toner, PRE 86, 031918 | full_text (preprint) | confirmed |
| C-004 | Zhang et al., Nat. Phys. 17, 961 | full_text (preprint) | confirmed |
| C-005 | Das et al., PRX 14, 031008 | full_text (preprint) | corrected |
| C-007 | Ristenpart et al., J. Fluid Mech. 575, 83 | abstract | confirmed |
| C-008 | Zhang, Yan, Granick, Angew. Chem. 2016 | full_text (manuscript) | confirmed |
| C-009 | DOI handle lookup for the Zenodo DOI | full_text | confirmed |
| C-010 | Raffel et al., Particle Image Velocimetry | none | unverified |
| C-011 | Cates and Tailleur, Annu. Rev. 2015 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Movies 1–7 were not obtained; no data or code could be downloaded.
- Sources were read as preprints or a manuscript, not as published; [58] and [13] in relevant parts only; [29] as an abstract.
- Two checklist benchmarks were not opened (C-010, C-011).
- Yan et al. 2016 [24] could not be read; nothing rests on it.
- The search for earlier experimental streams was limited and confirms no priority either way.
- Values from colour maps are visual readings.
- The corrected linearisation was derived for homogeneous perturbations; Fig. 4 was not recomputed, since b and the coefficients are not given, and the paper does not say how p0 was evaluated.
- The mean field speed compared with v0 was integrated from the curves of Fig. 1h and is approximate.
