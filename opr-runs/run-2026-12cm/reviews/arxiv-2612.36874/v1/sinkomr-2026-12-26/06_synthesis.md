# Review of "Giant zero-field spin splitting and parallel-field magnetoresistance in (001)- and (111)-oriented Al2O3/SrTiO3 heterostructures with high electron concentration"

| | |
|---|---|
| Paper | arXiv:2612.36874, v1 |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetotransport in two Al2O3/SrTiO3 films, one on (001) and one on (111) SrTiO3, and claims a spin splitting of about 26 meV, a parallel-field magnetoresistance from interlayer phase coherence with a layer spacing of at least 18.5 nm, and a planar Hall effect from orbital anisotropy. The measured resistance, magnetoresistance and angle dependences are clear. The three interpretations are not established. The main reason is that the localization formulas are applied far outside their range: the signals are 10⁵ to 10⁶ times a quantum correction, the mean free path (micrometres) is far longer than the fitted spin and phase lengths (tens of nanometres), and the 26 meV is computed from a two-dimensional Fermi wave vector twice the size of the SrTiO3 Brillouin zone boundary.

**In plain language.** The measurements show that these samples conduct extremely well and respond strongly to magnetic fields. The explanations offered use theories for small quantum effects in disordered thin films, and the samples appear to be neither disordered in that sense nor necessarily thin. The large "spin splitting" comes from a formula whose assumptions the paper's own numbers break.

## 2. What the paper establishes

- Both samples are metallic with very low sheet resistance at 2 K and residual resistance ratios near 2000 (A-02).
- Perpendicular magnetoresistance of about 610% and 950% at 9 T (A-03).
- Out-of-plane angular magnetoresistance up to about 131% in S001 and 102% in S111 at 10 K, with large positive magnetoresistance for field along the current (C-01). The positive sign argues against a chiral anomaly (D-04).
- A cosine Hall response under rotation (C-04).
- A two-fold planar Hall signal in both samples (D-01), and an in-plane resistance that is two-fold in the (001) device and gains a four-fold part at high field in the (111) device (D-06).
- A reproducible low-field feature survives the chosen background subtraction, with minima near 1.7 T (B-03).

The angle sweeps are dense and smooth, and the symmetrisation of longitudinal and Hall data is stated.

## 3. Main problems

### 3.1 Critical

#### I-1: The 26 meV spin splitting and what follows from it (B-01, B-07, B-08, B-09)

Three problems compound. First, the "weak antilocalization" curve is what remains after subtracting an empirical background from a magnetoresistance of hundreds of percent. Its size is about 10⁵–10⁶ G0 (G0 = e²/(2π²ħ)), where an interference correction is of order G0 (supp. Fig. S1; Fig. 3). Second, the fit formula needs a mean free path much shorter than the spin-orbit and phase lengths. The paper gives 1–80 µm (p. 12) against about 20 and 50 nm, and the implied spin relaxation time (about 10⁻¹⁷ s) is a million times shorter than the momentum scattering time, the reverse of what the splitting formula assumes. Third, Eq. (3) takes kF = (2πn1)^0.5 with n1 = 4.3×10¹⁵ cm⁻². That gives 1.6×10¹⁰ m⁻¹, twice π/a for SrTiO3, and a Fermi energy of 8.6 eV.

With the same fitted length but the density spread over a thickness t, the same formula structure gives about 4 meV (t = 0.1 µm), 2 meV (0.5 µm) or 0.2 meV (0.5 mm). These are not measurements either; they show that the headline value is set by an assumed geometry. The comparison with other work and the explanation through high density therefore do not stand.

What would resolve it: locate the carriers, then measure the splitting without Eq. (3), for example from quantum oscillations.

#### I-2: Parallel-field magnetoresistance attributed to interlayer coherence (C-07, C-10, C-11)

Eq. (4) reproduces the curve shapes, but only with a prefactor up to 4×10⁵ (Fig. 7f). In the source of the equation the prefactor is 1/2 or −1, and in its single-film form d is the film thickness [C-002]. The bound d ≥ 18.5 nm uses β ≤ 1/3, the single-film limit; for two coupled layers the same source gives a β running from near 0 to 1, so the picture of "two layers" would give about 11 nm instead, even if the model applied. The equation also depends on d and Lφ only through the product βd²Lφ², so the two cannot both be obtained from the parallel-field data. The "two effective layers" idea is introduced to explain the bound and has no other support.

What would resolve it: a measured conducting thickness, and a test against orbital and classical three-dimensional magnetoresistance.

#### I-3: Planar Hall effect in the (111) sample (D-08)

The paper's Eqs. (5) and (6) tie the transverse and longitudinal signals to one amplitude. At 9 T in S111 the transverse data require about 0.13 Ω, while the longitudinal resistance varies by about 0.010 Ω/□, some 13 times less. Threefold symmetry of the (111) surface also requires equal two-fold amplitudes. Unequal low-temperature domains of SrTiO3 could break that symmetry; the paper does not test this, so the confidence is Medium.

![Planar Hall and longitudinal resistance of S111 against in-plane angle](figures/fig9_b_d.png)

*Compare the swing of Rxy in (b), about −0.06 to +0.07 Ω at 9 T, with the total variation of Rs at 9 T in (d), about 0.01 Ω/□. From Fig. 9 of Qin et al., arXiv:2612.36874v1; cropped to panels (b) and (d).*

What would resolve it: swapped current and voltage contacts, stated Hall-bar dimensions, several current directions.

### 3.2 Major

#### I-4: Where the current flows and in how many dimensions (A-05, B-10, B-12)

The density assigned to the interface channel is larger than the interface capacity the paper itself quotes. Reduced SrTiO3 substrates can carry three-dimensional conduction with sheet resistance in this range [C-001], and no processed bare substrate is measured. The layered stacking of SrTiO3 does not make a channel up to 590 nm thick two-dimensional. Orientation comparisons drawn from fit outputs cannot then be read as comparisons of interfaces.

#### I-5: The background and the large prefactor (A-04, B-02)

The identification of the high-field magnetoresistance as classical disorder rests on a generic formula fitting it. The large fitted α is defended by citing other large values; the cited study that was read attributes its own to bulk channels and its magnetoresistance to something other than antilocalization [C-007].

#### I-6: Excluding classical magnetoresistance in parallel field (C-05, C-06)

One cited source states the opposite of "applies only to two-dimensional systems": the mechanism is expected to remain valid in three dimensions [C-005]. Linear magnetoresistance in three-dimensional metals has been predicted [C-008]. A vanishing average Hall voltage does not remove local current distortion.

#### I-7: Parallel-field fit parameters (C-09)

Eq. (4) contains only the product βd²Lφ², so the agreement of Lφ between the two analyses is not an independent test unless one of them was fixed, and the paper does not say.

#### I-8: Planar Hall effect in the (001) sample (D-05)

Both signals are two-fold, but their amplitudes differ by about a factor of 2 and the signs do not follow Eqs. (5) and (6). A fourfold (001) surface allows two independent amplitudes, so this does not exclude orbital anisotropy; it does show that the paper's single-amplitude model is too simple, and contact and current-path artefacts are not tested.

## 4. Minor and cosmetic points

- A-06: the maximum mobilities quoted for μ2 are those of μ1 in Fig. 4c,d.
- A-07: the depth of the S111 channel is asserted, not measured.
- B-04, B-11: fitted Lφ and Δso are flat below about 10–15 K only as fit outputs.
- B-05: the ballistic dephasing rate has ln(EF/kBT), not ln T [C-003].
- B-06: α does not fall monotonically (Fig. 3c,d).
- C-02: orbital AMR is compared with ferromagnetic AMR.
- C-03: AMR at 10 K is 131% in Fig. 6c and about 113% in Fig. S3c; parallel MR at 10 K is about 43% (Fig. 7a) and 27% (Fig. S4b).
- C-12: extension into the substrate is likely; the quoted depth is not established.
- C-13, C-14: the supplement says α ≈ γα//, but Fig. S4e,f shows differences of up to about 8 times in both directions, so the mass-anisotropy explanation of α// < α lacks its premise.
- D-02: magnetism is unlikely, not excluded.
- D-03: Rs in S111 does not peak at θ2 = 0 at high field.
- D-07: spin scattering as the origin of the four-fold term is untested.
- E-01: no basis is given for a 26 meV room-temperature requirement.
- E-02: the data add to the record; the main interpretations do not.
- References [6]/[30] and [8]/[15] are duplicates; the author list of [20] is malformed.
- The WAL-route relation in Caviglia et al. (k-linear) differs from Eq. (3) by √2 [C-004]; the cubic-Rashba version could not be checked.

## 6. References

- [77] supports the logarithmic form, not its use for a two-layer spacing with β ≤ 1/3.
- [4] supports a WAL route to a k-linear splitting in the diffusive regime only.
- [42] reports large fitted α, without making it physical.
- [73] contradicts, and [25] does not support, the statement that classical linear MR applies only in two dimensions.
- [29], [37], [49] and [78] could not be read; [45] was not read.
- Not cited and relevant: Herranz et al. on substrate conduction [C-001]; Narozhny et al. on ballistic dephasing [C-003]; Song et al. on three-dimensional linear MR [C-008].

## 7. Methods

Sound: dense angle and field sweeps, stated symmetrisation, both orientations loaded in one deposition. Gaps: no substrate control or depth measurement; one film per orientation; an unvalidated background subtraction; no fit uncertainties; missing growth and geometry parameters; no data statement; planar Hall amplitudes that do not fit the paper's own model.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1–3.

1. Identically processed bare SrTiO3 of both orientations, and back-thinning of the film samples, to find where the current flows (I-1, I-2).
2. Quantum oscillations at several field angles for densities, dimensionality and splitting (I-1, I-2).
3. Planar Hall with permuted contacts, reversed current and stated bar dimensions (I-3).
4. A joint multiband fit of ρxx(B) and ρxy(B) to see how much of the "WAL" feature is classical.
5. A statement of free parameters in the Eq. (4) fits, with uncertainties.
6. More films per orientation and several current directions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: Δso of about 26 meV | not established |
| B-08: larger than reported values | not established |
| B-09: caused by high density and large Bso | not established |
| C-01: AMR up to 130% with large parallel MR | established |
| C-07: parallel MR from interlayer coherence | contradicted |
| C-10: layer spacing at least 18.5–49 nm | not established |
| C-11: several layers act as two | not established |
| D-04: planar Hall not from chiral anomaly | established |
| D-05: orbital MR accounts for planar Hall (S001) | established in part |
| D-08: orbital MR accounts for planar Hall (S111) | contradicted (medium confidence) |
| D-06: two-fold (001), four-fold at high field (111) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film deposition | 1 | Supported | none | Medium |
| A-02 | metallic resistance | 1 | Supported | none | High |
| A-03 | perpendicular MR | 1 | Supported | none | High |
| A-04 | linear MR from classical disorder | 2 | Unsupported | Major | Medium |
| A-05 | interface and bulk channels | 2 | Partially Supported | Major | High |
| A-06 | which mobility is 8×10⁴ | 1 | Contradicted | Minor | High |
| A-07 | S111 channel lies farther from the interface | 2 | Unsupported | Minor | High |
| B-01 | a WAL peak at every temperature | 3 | Unsupported | Critical | High |
| B-02 | precedent for α of 10⁵–10⁶ | 3 | Unsupported | Major | High |
| B-03 | position of the minimum | 1 | Supported | none | Medium |
| B-04 | fitted Lφ plateau | 2 | Partially Supported | Minor | Medium |
| B-05 | electron–electron dephasing | 2 | Unsupported | Minor | Medium |
| B-06 | α falls monotonically | 1 | Contradicted | Minor | High |
| B-07 | spin splitting of about 26 meV | 3 | Unsupported | Critical | High |
| B-08 | larger than reported values | 3 | Unsupported | Critical | High |
| B-09 | cause of the enhancement | 3 | Unsupported | Critical | High |
| B-10 | orientation does not change the coupling | 2 | Unsupported | Major | Medium |
| B-11 | temperature-independent Δso | 2 | Partially Supported | Minor | Medium |
| B-12 | transport is two-dimensional | 2 | Unsupported | Major | High |
| C-01 | AMR up to 130% and large parallel MR | 2 | Supported | none | High |
| C-02 | larger than in magnetic materials | 1 | Partially Supported | Minor | Medium |
| C-03 | calculated AMR matches Fig. 6 | 1 | Partially Supported | Minor | High |
| C-04 | cosine Hall response | 1 | Supported | none | High |
| C-05 | classical linear MR is only two-dimensional | 2 | Contradicted | Major | High |
| C-06 | Rxy ≈ 0 rules out classical MR in parallel field | 2 | Unsupported | Major | Medium |
| C-07 | parallel MR from interlayer phase coherence | 3 | Contradicted | Critical | High |
| C-08 | Eq. (4) reproduces the curves | 2 | Supported | none | Medium |
| C-09 | Lφ agrees between analyses | 2 | Unsupported | Major | High |
| C-10 | interlayer spacing of at least 18.5–49 nm | 3 | Unsupported | Critical | High |
| C-11 | several layers behave as two | 3 | Unsupported | Critical | High |
| C-12 | conduction extends into the substrate | 2 | Partially Supported | Minor | Medium |
| C-13 | α matches γα// | 2 | Contradicted | Minor | High |
| C-14 | mass anisotropy explains α// < α | 2 | Unsupported | Minor | High |
| D-01 | two-fold planar Hall signal | 1 | Supported | none | High |
| D-02 | magnetic origin impossible | 2 | Partially Supported | Minor | Medium |
| D-03 | Rs peaks at B parallel to I in both samples | 2 | Contradicted | Minor | High |
| D-04 | not the chiral anomaly | 2 | Supported | none | Medium |
| D-05 | planar Hall from anisotropic orbital MR, S001 | 2 | Partially Supported | Major | Medium |
| D-06 | two-fold in (001), four-fold in (111) | 2 | Supported | none | High |
| D-07 | four-fold from spin scattering | 2 | Unsupported | Minor | Medium |
| D-08 | planar Hall from anisotropic orbital MR, S111 | 2 | Contradicted | Critical | Medium |
| E-01 | 26 meV needed for room temperature | 1 | Unsupported | Minor | Medium |
| E-02 | results deepen understanding | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Herranz et al., PRL 98, 216803 | full_text | confirmed |
| C-002 | Lin et al., PRB 88, 041307 | full_text | confirmed |
| C-003 | Narozhny et al., PRB 65, 180202 | full_text | confirmed |
| C-004 | Caviglia et al., PRL 104, 126803 | full_text | confirmed |
| C-005 | Kisslinger et al., PRB 95, 024204 | full_text | confirmed |
| C-006 | Parish and Littlewood, Nature 426, 162 | full_text | confirmed |
| C-007 | Zhou et al., PRB 109, 205303 | full_text | confirmed |
| C-008 | Song et al., PRB 92, 180204 | abstract | confirmed |
| C-009 | Nakamura et al., PRL 108, 206601 | metadata | unverified |
| C-010 | Liang et al., PRB 92, 075309 | metadata | unverified |
| C-011 | Xue et al., PRB 96, 235310 | metadata | unverified |
| C-012 | Christensen et al., PRApplied 9, 054004 | metadata | unverified |
| C-013 | Santander-Syro et al., Nat. Mater. 13, 1085 | none | removed |

## Appendix C: Limits of this review

- Sources read as arXiv versions only; published versions were not opened.
- [29] and [78]: no open copy found. [37] and [49]: listed open copies are on hosts this session's network settings block. [45]: not read. [46], [47], [50–53], [57–72], [82–94]: not opened.
- Values from figures were read by eye from rendered pages; factors of 2 or more are well outside that uncertainty.
- No raw data, device geometry or substrate thickness is available, so the location of the current and the cause of the planar Hall mismatch cannot be decided.
- The symmetry arguments on planar Hall amplitudes (I-3, I-8) are the reviewer's own reasoning, not taken from a source.
- The Brillouin-zone estimate uses the SrTiO3 lattice constant 0.3905 nm, a textbook value not checked against a source in this run.
