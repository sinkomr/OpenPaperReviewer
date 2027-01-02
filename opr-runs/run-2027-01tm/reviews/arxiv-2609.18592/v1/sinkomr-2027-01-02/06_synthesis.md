# Review of "Optical investigation of the electronic structure of a ferromagnetic Weyl semimetal CeAlSi"

| | |
|---|---|
| Paper | arXiv:2609.18592v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the infrared conductivity of CeAlSi from 5 to 300 K and compares it with DFT and DFT+DMFT. The main optical result stands: no large spectral change between 40 and 5 K, light carriers, and a clear failure of itinerant-4f DFT that localized-4f calculations largely repair. The finer readings are weaker. The slight intensity gain below TC is largely present already at 10 K, above TC. The inference of ferromagnetic fluctuations from a linear scattering rate is not established, mainly because the 10 K spectrum, above TC ≈ 9 K, is just as linear, and no control or second surface supports it. The Weyl-cone Fermi velocity depends on an unstated node number and sits where the paper's own node energies would block Weyl transitions. Several statements of agreement with theory go further than the plotted curves.

**In plain language.** The material reflects light in nearly the same way just above and below its magnetic ordering temperature, so magnetism does not rearrange its electrons much. A calculation that keeps the cerium f electrons tied to their atoms explains the data far better than one that lets them move. The further suggestion that magnetic jitter scatters the electrons is not shown by these data.

## 2. What the paper establishes

- σ1 keeps its shape between 40 and 5 K (C-01), and the calculation likewise changes little (C-04).
- Itinerant-4f DFT disagrees strongly with CeAlSi (B-02); the localized-limit and CTQMC solutions coincide (B-06).
- Ce 4f states are plausibly almost localized (E-01).
- Carriers are light (D-01, D-05), unlike a heavy-fermion system (D-04).
- Polishing damages the surface spectrum (A-03), a useful methodological result.
- No new split feature appears below TC (C-05).
- The ω-linear component in related compounds is correctly cited for PrAlSi and NdAlSi (C-14).

Methods done well: in-situ gold referencing, a three-surface comparison, a non-magnetic analogue, two impurity solvers, and interaction parameters fixed independently of the spectra.

## 3. Main problems

### 3.1 Critical

#### I-1: Ferromagnetic fluctuations are not shown by the linear scattering rate (D-11, D-10)

The 5 K scattering rate is linear below 50 meV. So is the 10 K curve, which is above TC (digitized from Fig. 4(b), 13–49 meV: rms from a straight line 0.05 and 0.08 meV; the 130–300 K curves are curved). The 10 K point is close to TC, where critical fluctuations could still act, so this does not exclude them; it shows that the data do not single them out. No predicted form is given, LaAlSi is not analysed as a non-magnetic control, and the cited support [C-004] is a study of CeRhSn near an antiferromagnetic instability. The cleaved surface, which the supplement considers closer to bulk, has 1−R about twice that of the as-grown one at 11 meV and nearly flat to 40 meV (SM Fig. S1; see I-3). The paper words this as "possibly suggests" in the body, but the abstract states it as a result. Resolution: 1/τ on a cleaved surface through TC and in a magnetic field, with LaAlSi analysed identically.

![Fig. 4 of the paper](figures/fig4.png)

*Compare (b) with (d): note the different energy ranges, and the 10 K curve in (b) running parallel to the 5 K curve. From Fig. 4 of Kimura et al., arXiv:2609.18592v1; cropped and enlarged.*

### 3.2 Major

#### I-2: The Weyl-cone reading of the 0.13–0.23 eV slope (C-06, C-11; C-07 Minor)

An untilted Weyl node at energy Δ from E_F contributes interband absorption only above 2|Δ| [C-001]. SM Table I puts the nodes 131–174 meV above E_F, so the onset would be 0.26–0.35 eV. The paper's answer is that E_F in the sample lies closer to the nodes. That is credible: other calculations put some nodes within 25 meV of E_F and find sample-to-sample shifts [C-006], and an earlier tilt analysis of CeAlSi has μ = 0 [C-001]. It is not tested for these crystals. The slope extrapolates to zero at about 0.07 eV, not the origin. The velocity follows from v_F = N e²ω/(24πħσ1); N = 40, the node count of SM S3, reproduces 1.0×10⁵ m/s, but formula and N are not stated. The earlier optics reports 6×10⁵ m/s from a slope above about 0.24 eV [C-001], so the two are not like for like.

#### I-3: The cleaved-surface comparison (A-02)

Edge and phonon agree between surfaces; low-energy absorptivity does not (1−R 0.052 against 0.025 at 11 meV, 10 K). Either the surfaces differ or the reflectivity on the small facet is uncertain at the level that sets 1/τ.

#### I-4: The 75 meV hump and its match to theory (D-07)

The summary says DFT+DMFT qualitatively reproduces the hump, but the calculated feature is at about 140 meV. No interband or ε∞ subtraction is stated; for ε∞ of 60–100 (an estimate) a featureless Drude term acquires a rise of 20–40% in apparent m* by 75 meV. The E_F offset invoked for σ1 might explain the energy difference but is not tested here. Related points on the extended Drude analysis (D-02, D-06) are Minor.

#### I-5: Agreement of the spectral shape (B-05)

DFT+DMFT is far closer than DFT, but shows a distinct 0.47 eV maximum absent from the data and is about half the measured value at 0.2 eV. "Reproduced semi-quantitatively" is what Fig. 2(a) supports.

#### I-6: The intensity increase below TC and its reproduction (C-02, C-03)

5 K lies about 0.5×10³ Ω⁻¹cm⁻¹ above 40 K at 0.6 eV. The 10 K spectrum of Fig. 2(a), above TC, already shows more than half of that step, and the paramagnetic spectra in Fig. 1 scatter non-monotonically by about 0.3. The calculation gives a same-sign increase, clear near 0.47 eV, but about five times smaller than measured at 0.6–0.8 eV.

#### I-7: How weak the Weyl–4f coupling is (E-03, C-09)

The data exclude a large reconstruction or heavy mass. They do not bound couplings of order 10 meV: the paper's own Weyl nodes move by up to about 14 meV, and temperature-dependent ARPES has reported ferromagnetic band effects [C-005].

## 4. Minor and cosmetic points

- Extrapolation insensitivity is asserted, not shown (A-01).
- The σ1 minimum is called a plasma edge (A-04); the low carrier density does not by itself place carriers at Weyl nodes (A-05).
- The Fano asymmetry is not quantified (A-06).
- The measured and calculated 1/τ are not alike apart from an offset (D-08, Contradicted): from 13 to 70 meV the measured curve rises by about 2.8 meV and the calculated ones by 0.3–0.6 meV, with the opposite temperature order below 60 meV. The abstract and summary claim no agreement here.
- The rise of m* on cooling assumes a fixed carrier density taken from other crystals (D-02); the measured and calculated m*(ω) differ in shape and temperature dependence (D-06).
- The experimental v_F needs a stated formula and N (C-07).
- DFT reproduces LaAlSi only broadly (B-01); the 4f origin of the 0.5 eV DFT peak is not shown (B-03); the 0.5 eV experimental "peak" is a shoulder (B-04).
- Calculated v_F values differ by 12% without fit uncertainty (C-08); "bands close to EF are almost steady" conflicts in emphasis with SM S3 (C-10).
- The LaAlSi velocity factor and the 300 K broadening reading are untested (C-12, C-13).
- The SdH comparison could not be checked (D-03); the 300 K ω² form does not identify a Fermi liquid (D-09).
- A reduced ordered moment is expected for a localized crystal-field doublet (E-02); prior ARPES on FM effects is not discussed where novelty is stated (E-04).
- Fig. 1 legend colours do not match the curves; the supplement link is "https://xxx".

## 6. References

[16], [15], [10], [26], [13], [42] support their use, [15] only for a 2 K density. [22] (read as preprint) gives transport on other crystals. [43] supports only a general link between magnetic fluctuations and non-Fermi-liquid scattering, in a different compound. [14] could not be opened, and [41] was not opened.

## 7. Methods

Reflectivity referencing and the surface comparison are sound; no uncertainty or repeatability is given. The extended Drude analysis states no interband treatment and borrows n. The Weyl analysis omits its formula and N. Theory-experiment comparisons lack stated temperatures, broadening and residuals. No data statement is given.

## 8. What would settle the open questions

1. **(Resolves the Critical finding)** 1/τ(ω) from a cleaved facet through TC and in field, with LaAlSi analysed the same way.
2. Band- and k-resolved calculated σ1 and measured node energies, with formula and N for v_F.
3. Extended Drude analysis after interband and ε∞ subtraction, with Hall data on these crystals at each temperature.
4. A dense temperature series through TC with repeat scans and difference spectra against theory.
5. Momentum-resolved node shifts across TC at zero field.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: σ1 unchanged across TC | established |
| E-01: Ce 4f almost localized | established |
| B-05: DFT+DMFT reproduces the spectral shape | established in part |
| C-04: theory reproduces the invariance | established |
| D-01: effective mass very small | established |
| D-05: theory reproduces the small mass | established |
| D-11: ferromagnetic fluctuations | not established |
| E-03: very weak Weyl–4f interaction | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Extrapolations do not matter | 1 | Unsupported | Minor | High |
| A-02 | As-grown surface is representative | 1 | Partially Supported | Major | Medium |
| A-03 | Polishing degrades the spectrum | 1 | Supported |  | High |
| A-04 | Plasma edge in σ1 | 1 | Partially Supported | Minor | High |
| A-05 | Low carrier density from Weyl pockets | 2 | Partially Supported | Minor | Medium |
| A-06 | Fano phonon indicates coupling | 2 | Unsupported | Minor | Medium |
| B-01 | DFT reproduces LaAlSi | 1 | Partially Supported | Minor | High |
| B-02 | DFT fails for CeAlSi | 1 | Supported |  | High |
| B-03 | Origin of the DFT peaks | 2 | Unsupported | Minor | Medium |
| B-04 | Three experimental features | 1 | Partially Supported | Minor | High |
| B-05 | DFT+DMFT reproduces the shape | 2 | Partially Supported | Major | Medium |
| B-06 | CTQMC agrees with Hubbard-I | 2 | Supported |  | Medium |
| C-01 | σ1 unchanged across TC | 2 | Supported |  | High |
| C-02 | Intensity rises below TC | 2 | Partially Supported | Major | Medium |
| C-03 | Theory reproduces the intensity change | 2 | Partially Supported | Major | Medium |
| C-04 | Theory reproduces the invariance | 2 | Supported |  | High |
| C-05 | No Zeeman splitting seen | 2 | Supported |  | Medium |
| C-06 | Linear segment is the Weyl response | 2 | Unsupported | Major | Medium |
| C-07 | Fermi velocity value | 2 | Unsupported | Minor | Medium |
| C-08 | Calculated vF barely changes | 2 | Partially Supported | Minor | Medium |
| C-09 | Weyl states unchanged at TC | 2 | Partially Supported | Major | Medium |
| C-10 | Only distant bands split | 2 | Partially Supported | Minor | Medium |
| C-11 | Onset offset from the Fermi level | 2 | Unsupported | Major | Medium |
| C-12 | LaAlSi Fermi velocity | 2 | Unsupported | Minor | Medium |
| C-13 | 300 K linearity from broadening | 2 | Unsupported | Minor | Low |
| C-14 | Linear component seen in related compounds | 1 | Supported |  | Medium |
| D-01 | Effective mass is very small | 2 | Supported |  | Medium |
| D-02 | Mass grows on cooling | 2 | Partially Supported | Minor | High |
| D-03 | Agreement with quantum oscillations | 1 | Cannot Evaluate | Minor | Low |
| D-04 | Light carriers imply localized 4f | 2 | Supported |  | Medium |
| D-05 | Theory reproduces the small mass | 2 | Supported |  | Medium |
| D-06 | Mass spectra very similar | 2 | Unsupported | Minor | High |
| D-07 | Hump corresponds to a calculated peak | 2 | Unsupported | Major | Medium |
| D-08 | Scattering spectra very similar | 2 | Contradicted | Minor | High |
| D-09 | 300 K Fermi-liquid behaviour | 2 | Partially Supported | Minor | Medium |
| D-10 | Linear scattering at 5 K | 2 | Partially Supported | Major | Medium |
| D-11 | Ferromagnetic fluctuations | 2 | Unsupported | Critical | Medium |
| E-01 | 4f states almost localized | 2 | Supported |  | Medium |
| E-02 | Moment consistent with itinerancy picture | 2 | Unsupported | Minor | Medium |
| E-03 | Weak Weyl–4f interaction | 2 | Partially Supported | Major | Medium |
| E-04 | Bulk FM effect not yet revealed | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kunze et al. 2024 | full_text | confirmed |
| C-002 | Piva et al. 2025 | full_text | confirmed |
| C-003 | Piva et al. 2023 | full_text | confirmed |
| C-004 | Kimura et al. 2025 | full_text | confirmed |
| C-005 | Cheng et al. 2024 | full_text | confirmed |
| C-006 | Yang et al. 2021 | full_text | confirmed |
| C-007 | Kimura et al. 2006 | full_text | confirmed |
| C-008 | Morita et al. 2025 | full_text | confirmed |
| C-009 | Meena et al. 2025 | metadata | unverified |
| C-010 | Corasaniti et al. 2021 | metadata | unverified |

## Appendix C: Limits of this review

- All opened sources were read as arXiv versions, not published ones.
- Refs. [14] and [41] were not read; most background references had only record checks or none.
- Values read from figures carry the stated reading uncertainties; no raw spectra are available.
- The ε∞ range used in Topic 2 is the review's estimate, not a fit.
- A notice check on the paper covered the arXiv abstract page only.
- No person has checked this review.
