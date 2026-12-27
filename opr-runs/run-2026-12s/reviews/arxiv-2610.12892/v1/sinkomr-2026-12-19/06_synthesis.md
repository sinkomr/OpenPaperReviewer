# Review of "Room-temperature ferroelectric p-wave magnet"

| | |
|---|---|
| Paper | arXiv:2610.12892, version v1 (9 Oct 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-19; no correction, expression of concern or retraction) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Statements marked "derivation" are my own symmetry or order-of-magnitude arguments; statements marked unverified rest on sources I did not open.

## 1. Summary

The paper argues that the incommensurate cycloid of BiFeO3 (BFO) is a room-temperature ferroelectric p-wave magnet, with a computed nonrelativistic spin splitting of "approximately 100 meV", and that a circular photogalvanic effect (CPGE) whose sign reverses with electric poling demonstrates it experimentally. What holds: by symmetry and the DFT shown, a coplanar cycloid has the required odd-parity spin polarization (A-02, A-03, A-07, A-08), and in one device a helicity-dependent photocurrent reverses sign hysteretically with the poling field (E-01). What does not: the photocurrent measurements, as presented, cannot tell the p-wave state from the response of the polar BFO lattice itself, which also gives a current in the same direction (perpendicular to the in-plane polarization) and the same sign reversal when the polarization reverses (D-03, E-02, E-04, F-01, F-03). The cycloid handedness is assigned from the polarization, not measured (C-03), and the "approximately 100 meV" splitting appears in Fig. 1e for the second pair of valence bands (≈ 104 meV) but not for the "two highest" bands the text names (≈ 45 meV) (A-04, a labelling slip in the main text; the abstract's number is shown). The single most important reason is the missing control: no measurement removes or changes the cycloid while keeping the polar lattice.

**In plain language.** BiFeO3 is a crystal with a built-in electric polarization and a magnetic spiral. Theory says such a spiral should give electrons a spin-dependent "handedness" in momentum space. The authors shine circularly polarized light on devices and measure a tiny current whose direction depends on the light's rotation and flips when they flip the crystal's polarization. They take this as proof of the magnetic effect. But a crystal with only a polarization (and no magnetism) is expected to give the same kind of current in the same direction, and no experiment here tells the two apart. The calculation is consistent with the idea; the experiment does not yet confirm it.

## 2. What the paper establishes

- **Symmetry and calculation (A-02, A-03, A-07, A-08).** A coplanar spiral with broken inversion has spin-only symmetry that makes the out-of-plane spin component odd in momentum, and the DFT in Fig. 1c,d shows this, with the sign reversing between right- and left-handed cycloids. This agrees with the treatment of an incommensurate helix in ref. [8] (opened).
- **Spin-orbit coupling (A-06).** The plotted bands change little between SOC off and on (Fig. 1e,f), with the caveat that SOC was added perturbatively.
- **Cycloid scale (A-01).** The q quoted in the paper converts to a wavelength of about 63 nm (my conversion, recomputed in Phase 7 as 62.6 nm, assuming reciprocal-lattice units of the primitive rhombohedral cell with α = 60°), as expected for BFO; [28] gives "∼ 62 nm" for bulk BFO.
- **Domains (C-01).** The PFM image shows stripe domains typical of 71° walls in BFO on DyScO3 (110).
- **Switching of the photocurrent (E-01).** In one device, I_CPGE changes between about +40 and −40 pA between the two poled states (Fig. 3c), and the loop in Fig. 3d (seven field points per branch, plotted bars ≈ 3-10 pA) has plateaus well separated from zero and crossings near ±100 kV/cm.
- **Methods done well.** The NV tip, stand-off (47.7 ± 1.3 nm) and axis angles are stated with uncertainties; the photocurrent instrument chain is standard; the two-point CPGE estimator [I(45°) − I(135°)]/2 cancels the 4φ terms and offset under the usual fit model; ranges and axes are labelled in Figs. 2-3.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form: the narrower statements the evidence supports (a symmetry and DFT result, and a polarity-switchable helicity-dependent photocurrent) stand, so the headline findings below are Major under the rubric. (A draft third Major finding, on the 100 meV splitting, was withdrawn in Phase 7: it rested on comparing band maxima instead of the splitting at fixed k; see A-04 under Minor points.)

### 3.2 Major

#### I-1: The CPGE data do not separate p-wave magnetism from a polar-lattice response (D-03, D-04, E-02, E-04, F-01, F-03)

The inference chain is: DFT gives p-wave spin polarization; the CPGE has the direction of the "net spin polarization" [010]; its sign reverses with poling; therefore p-wave magnetism is "confirmed" and "electrically switchable". The measured direction and the sign reversal do not discriminate, because the polar lattice of BFO with no magnetic order gives both (derivation): in the polar group C3v the allowed form is j = β⊥ (P̂ × s), with s = i(E×E*). At normal incidence on a (001) film this gives, for P = [1 1̄ 1] and [111], currents ∝ −[110] and [11̄0] whose equal-area sum is ∝ −[010], perpendicular to the net in-plane polarization [100] and exactly at the observed peak (Fig. 2e, θ ≈ 90°/270°); it reverses when P reverses (Fig. 3). The paper's own bookkeeping with σ⊥ ∥ [010] gives the same geometry because the chirality is slaved to P (D-03). The linear photocurrent along P that the same device shows (Fig. 2e, bottom; D-02) is the expected polar-lattice background. The premise "the CPGE current is linearly dependent on the spin polarization orientation" (E-02, D-04) is stated without derivation, citation or a calculated CPGE tensor, and 405 nm (3.06 eV) excites states other than the plotted top valence bands.

Outside evidence that matters (opened in this run): in the NiI2 precedent [8] the helicity-dependent jump "vanishes at the transition temperature" and the response along the polarization is about two orders weaker, controls that the BFO paper does not have, and NiI2's polarization is itself spin-induced, so that argument does not transfer to type-I BFO (C-001). A measurement from the same film family and laser set-up [28] reports that the pristine cycloid's CPGE "remains positive during the application of both positive and negative electric fields" and attributes it to "the gyrotropy from crystal symmetry or canted moments" (C-002); the electrode geometry differs (45° to P), so this is not a contradiction, and the same polar-lattice form applied literally to [28]'s stated P states and electrode angle gives no sign change there (derivation, uncertain); but the paper cites [28] only in a list and does not discuss it. Alternatives not excluded: contact (Schottky) photovoltaic response, oxygen-vacancy drift under 300 kV/cm pulses (the mean photocurrent changes by about 200 pA between the poled states, Fig. 3c), and canted-moment gyrotropy.

What would resolve it: the CPGE versus temperature through the region in which the cycloid disappears, or on BFO with the cycloid suppressed (composition or strain), and on a non-magnetic polar control; plus a calculated CPGE tensor with and without the cycloid at 405 nm. These are the smallest set that would resolve I-1.

#### I-2: Cycloid handedness and its electrical reversal are assigned, not imaged (C-03; C-02 and C-04 Minor)

The SNVM maps (Figs. 2b, 3a) are scalar pixel maps (≈ 13 nm pixels, normalized 0.80-0.95) of a cycloid whose wavelength (≈ 63 nm from the paper's q, my conversion) is comparable to the stand-off (47.7 nm), so a harmonic of that period is attenuated to about 1 % at the NV, exp(−2π·47.7/63) = 0.9 % (derivation; the paper's own text takes the arrows from symmetry, p. 3, and [26], abstract opened, reports NV imaging of the BFO cycloid, so the maps are not dismissed). The wavelength, amplitude and noise are not extracted; the colour bar is "Stray field (Gauss)" in Fig. 2b and a dimensionless "Iso-B signal" with the same range in Fig. 3a. Stripe-like patterns with domain-dependent orientation are visible, in line with q along <110> and <11̄0>, but the clockwise/counter-clockwise labels and the σ⊥ arrows are not measured: a scalar map from one NV axis does not show the sense of rotation, so handedness is inferred from the polarization through the DMI-locking rule (B-02: of its cited sources [25]-[27], only the abstract of [26] was opened, and it supports the coupling in broad terms; [25] was not opened and the abstract of [27] does not address locking). Polarization after switching is not imaged by PFM, so the 71° reorientation is inferred too (C-04, Minor: the 70.5°/90° geometry of Fig. 3a is self-consistent and Fig. 3d shows the switching). The narrower statement that stands: the maps show orientation-dependent stripes before and after a poling event. Resolving it needs a quantitative analysis of the maps and a handedness-sensitive measurement before and after switching.

## 4. Minor and cosmetic points

- A-04: "approximately 100 meV" is read from Fig. 1e as the splitting at fixed k: ≈ 45 meV for the two highest valence bands (≈ 55 meV with SOC) and ≈ 104 meV for the second pair (≈ 105 meV with SOC) (±5 meV); the text names the "two highest spin-split valence bands" for the 100 meV, which does not match (a labelling slip; the abstract's number is shown in the figure, so A-04 is Supported). The functional, U, Fe moment, q and the maximum over the zone are not given, and no splitting versus |q| is shown. Order of magnitude (calculation): neighbouring Fe moments rotate by ≈ 0.028 rad (≈ 1.6°) from antiparallel over one nearest-neighbour step for λ ≈ 63 nm, and with Δ ∝ |k sin φ| ([39], C-003) a 45-105 meV splitting implies an effective scale of ≈ 1.6-3.7 eV at maximal noncollinearity: not excluded, not shown.
- C-02: "directly visualizing the magnetic moment distribution and rotation behavior" overstates what scalar Iso-B maps show (orientation-dependent stripes; no extracted wavelength, amplitude or rotation sense; the colour-bar units differ between Figs. 2b and 3a). The paper itself derives the σ⊥ arrows from symmetry (p. 3), so its conclusions do not rest on the map showing the sense of rotation; the handedness inference is rated in C-03.
- B-03: the abstract describes NiI2 [8] as a "T t"-based p-wave magnet; [8] and [10] describe it as an incommensurate helix protected by U2⊥T. The temperature statement holds.
- F-02: the incommensurate-spiral route "that does not require T t" is described for NiI2 in [8] and [10]; the new element is the room-temperature BFO instance.
- D-01: Fig. 2d gives I_CPGE ≈ −115 and +85 pA at θ = 90° and 270°, Fig. 2e ≈ −175 and +175 pA (factors ≈ 1.5-2); the text says devices were rotated 0-180° while Fig. 2e spans 0-360°; the text says "two distinct peaks and valleys" where Fig. 2e shows one of each; the extraction and error bars are undefined.
- D-02: the I_linear fit is a straight-line triangle wave and the scatter (up to ≈ ±100-150 pA) far exceeds the error bars; θ = 0° and 360° are the same angle.
- E-03: "well-correlated with the ferroelectric polarization loop" and "precisely when the electric field crosses the coercive field": no polarization loop or coercive field is shown.
- C-05: a "full and reversible flip of the ferroelectric polarization" is not imaged; the text itself describes 71° reorientation.
- A-05: "insulating band structure": only valence bands are plotted; no gap value.
- F-04: "route toward voltage-controlled spintronic devices" is an untested prospect.
- C-02: "a part of BFO region in Fig. 1a" should read Fig. 2a.
- Reference [23] is cited with arXiv:2411.00717 under the title "From superfluid 3He to altermagnets"; the record for that identifier is "Altermagnetism: an unconventional spin-ordered phase of matter" (the content of ref. [22]).
- Data are "available from the corresponding author on reasonable request"; no code or analysis detail for I_CPGE.

## 5. Concerns raised at intake

Standard review: no concerns were given.

## 6. References

- [8] Song et al. (full text, C-001): supports the temperature statement and the CPGE precedent; does not call NiI2 T t-based; its controls are absent here (D-03, B-03, F-02).
- [28] Wang et al. (full text, C-002): cited only in a list; its pristine-cycloid CPGE result bears on I-1 and is not discussed.
- [39] Mitscherling et al. (full text, C-003): supports Eq. (1) for the commensurate model; extension to incommensurate order and any magnitude for BFO are the paper's own (A-04, A-07).
- [10] Priessnitz et al. (C-004) and [9] Yamada et al. (C-005): used for context; consistent with their use.
- [2] Hellenes et al. (C-006): abstract only; the constraint was confirmed in [8].
- [25]-[27] (C-007 to C-009): records of all three match. Abstract of [26] read: the cycloid is "magnetoelectrically coupled through symmetry to the ferroelectric polarization" and this is maintained through switching (supports B-02 in broad terms); abstract of [27] read: it addresses cycloid period and switching speed in clamped films, not chirality locking; [25] not opened. B-02 and the handedness inference therefore still rest partly on unverified sources.

## 7. Methods

Sound: NV tip and stand-off stated with uncertainties; standard photocurrent chain; the two-point CPGE estimator. Gaps (Topics 1-7 in `05_methods.md`): missing DFT inputs and no q-scaling (Topic 1); unquantified SNVM maps (Topic 2); undescribed CPGE extraction, one device, undefined error bars (Topics 3, 6); no control without the cycloid (Topic 4); no polarization loop or PFM after poling (Topic 5); no calculation linking bands to 405 nm photocurrent (Topic 7).

## 8. What would settle the open questions

1. **(Smallest set for I-1)** CPGE versus temperature through the cycloid-suppressed regime, or on BFO with the cycloid suppressed, or on a non-magnetic polar control; and a calculated CPGE tensor.
2. A handedness-sensitive measurement before and after switching (I-2), with quantitative SNVM analysis (wavelength, amplitude, noise; C-02) and PFM before and after poling.
3. (Minor point A-04) State which bands and which k the ≈ 100 meV refers to; give the maximum spin splitting over the Brillouin zone with all DFT inputs, the gap, and the splitting versus |q|.
4. Device and film counts, error-bar definitions, the I_CPGE extraction and normalisation, a polarization loop with the coercive field, and deposited raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: spin splitting of approximately 100 meV | established (≈ 104 meV for the second valence pair; ≈ 45 meV for the two highest bands the main text names) |
| A-08: the cycloid realizes p-wave magnetism with ferroelectricity | established (as a symmetry and calculation statement) |
| C-03: handedness flips on polarization reversal | established in part (inferred, not imaged) |
| D-03: CPGE direction matches the p-wave spin polarization, confirming p-wave magnetism | established in part (consistent, not specific) |
| E-01: sign reversal of the CPGE photocurrent with poling | established (one device) |
| E-02: the sign reversal manifests the reversal of the p-wave spin polarization | established in part |
| E-04: p-wave polarization gives a CPGE switched by chirality | established in part |
| F-01: experimentally demonstrated room-temperature ferroelectric p-wave magnet | established in part |
| F-03: BFO established as a platform for electrically switchable p-wave magnetism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The BFO cycloid is incompatible with T t symmetry | 1 | Supported |  | Medium |
| A-02 | Odd-parity spin component from the spin-only symmetry | 1 | Supported |  | High |
| A-03 | DFT shows a collinear out-of-plane p-wave spin polarization | 2 | Supported |  | Medium |
| A-04 | Nonrelativistic spin splitting of approximately 100 meV | 2 | Supported |  | Medium |
| A-05 | The band structure is insulating | 1 | Partially Supported | Minor | Medium |
| A-06 | SOC changes the splitting little | 2 | Supported |  | Medium |
| A-07 | Chirality reversal reverses the spin polarization | 1 | Supported |  | Medium |
| A-08 | The BFO cycloid realizes p-wave magnetism coexisting with ferroelectricity | 2 | Supported |  | Medium |
| B-01 | BFO parameters (T_N, T_C, polarization) | 1 | Supported |  | Medium |
| B-02 | Cycloid chirality is locked to the polarization | 2 | Supported |  | Medium |
| B-03 | Earlier T t-based p-wave magnets order below liquid-nitrogen temperatures | 1 | Partially Supported | Minor | High |
| C-01 | PFM shows 71° stripe domains | 1 | Supported |  | Medium |
| C-02 | SNVM "directly visualizing the magnetic moment distribution and rotation be | 2 | Partially Supported | Minor | Medium |
| C-03 | Handedness flips on polarization reversal | 2 | Partially Supported | Major | Medium |
| C-04 | 71° reorientation of P and 90° rotation of q | 2 | Partially Supported | Minor | Low |
| C-05 | "a full and reversible flip of the ferroelectric polarization P" | 2 | Partially Supported | Minor | Medium |
| D-01 | Sinusoidal angular dependence of the CPGE current | 2 | Partially Supported | Minor | Medium |
| D-02 | Linear-polarization photocurrent follows the in-plane P direction | 1 | Partially Supported | Minor | Medium |
| D-03 | The CPGE peak direction matches the p-wave spin polarization, "confirming"  | 3 | Partially Supported | Major | High |
| D-04 | The CPGE tensor "sensitive to the parity-breaking magnetic order" | 2 | Unsupported | Major | Medium |
| E-01 | Sign reversal of the CPGE photocurrent with poling | 2 | Supported |  | Medium |
| E-02 | The sign reversal "directly manifests" reversal of the p-wave spin polariza | 3 | Partially Supported | Major | High |
| E-03 | The CPGE loop is "well-correlated" with the polarization loop | 2 | Unsupported | Minor | High |
| E-04 | P-wave spin polarization gives a CPGE whose sign switches with cycloid chir | 3 | Partially Supported | Major | Medium |
| F-01 | "we experimentally demonstrate that BFO’s cycloidal spin order is a room-te | 3 | Partially Supported | Major | High |
| F-02 | "a distinct route to a pristine p-wave magnetism that does not require T t  | 2 | Partially Supported | Minor | High |
| F-03 | BFO established as a room-temperature platform for electrically switchable  | 3 | Partially Supported | Major | Medium |
| F-04 | A route toward voltage-controlled spintronic devices | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Song et al., arXiv:2504.21086 (Nature 642, 64) [8] | full_text | confirmed |
| C-002 | Wang et al., arXiv:2601.06738 [28] | full_text | confirmed |
| C-003 | Mitscherling et al., arXiv:2603.09736 [39] | full_text | confirmed |
| C-004 | Priessnitz et al., arXiv:2603.19107 [10] | full_text | confirmed |
| C-005 | Yamada et al., arXiv:2502.10386 [9] | abstract | confirmed |
| C-006 | Hellenes et al., arXiv:2309.01607 [2] | abstract | confirmed |
| C-007 | Bhattacharjee et al., PRL 112, 147601 (2014) [25] | metadata | unverified |
| C-008 | Meisenheimer et al., Nat. Commun. 15, 2903 (2024) [26] | abstract | confirmed |
| C-009 | Pal et al., Adv. Funct. Mater. 36, e77954 (2026) [27] | abstract | confirmed (cycloid period in clamped films only; not the locking statement) |
| C-010 | Ganichev & Prettl, J. Phys.: Condens. Matter 15, R935 (2003) | metadata | unverified |
| C-011 | Choi et al., Science 324, 63 (2009) | metadata | unverified |
| C-012 | Yang et al., Nat. Nanotechnol. 5, 143 (2010) | metadata | unverified |
| C-013 | Gross et al., Nature 549, 252 (2017) | metadata | unverified |
| C-014 | Neaton et al., Phys. Rev. B 71, 014113 (2005) | metadata | unverified |
| C-015 | Lebeugle et al., Phys. Rev. Lett. 100, 227602 (2008) | metadata | unverified |
| C-016 | Sando et al., Nat. Mater. 12, 641 (2013) | metadata | unverified |
| C-017 | Catalan & Scott, Adv. Mater. 21, 2463 (2009) | metadata | unverified |
| C-018 | Elcoro et al., arXiv:2606.19254 [24] | metadata | unverified |
| C-019 | Husain et al., arXiv:2601.04578 [29] | metadata | unverified |
| C-020 | Brekke et al., Phys. Rev. Lett. 133, 236703 (2024) [3] | metadata | unverified |
| C-021 | Kurz et al., Phys. Rev. B 69, 024415 (2004) [41] | metadata | unverified |
| C-022 | Jungwirth et al., arXiv:2411.00717 (record for the paper's ref. [23]) | metadata | unverified |
| C-023 | Huang et al., Nat. Mater. 23, 898 (2024) [30] | none | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; the paper's data are "on request", so no raw photocurrent or SNVM data could be examined. Values from plots were read from 300-dpi crops with reading uncertainties of about ±10 pA (photocurrent), ±10 meV (bands) and ±10° (angles).
- Sources not opened beyond a record or abstract: [25] and [27] (full text), [26] (abstract only), the ad hoc benchmark papers (C-007, C-010 to C-017) and the background references (C-018 to C-023); records verified for most, none for [30]. Statements about the BFO photovoltaic literature, the cycloid wavelength of BFO, the known domain structure on DyScO3 and standard T_N, T_C and P values rest on recall and are marked unverified.
- The symmetry argument in I-1 is my own derivation for the C3v point group; I did not compute the CPGE tensor of BFO, and a calculation could show a different magnitude. The argument is that the direction and sign tests do not discriminate, not that the lattice response is larger than the observed signal.
- Whether the ≈ 100 meV could be reached elsewhere in the Brillouin zone is not known from the paper.
- The reference [28] comparison is across different devices and geometries and is not used as a contradiction.
- No sub-agent was used for Phases 0-6 (single agent); Phase 7 was done by a fresh sub-agent (see `07_verification.md`), which corrected the A-04 reading, lowered A-04 and C-02 to Minor and added the sources C-018 to C-023.
