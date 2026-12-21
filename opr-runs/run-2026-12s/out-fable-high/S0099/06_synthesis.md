# Review of "Room-temperature ferroelectric p-wave magnet"

| | |
|---|---|
| Paper | arXiv:2610.12892, v1 (9 October 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues, by symmetry and density-functional theory, that the incommensurate spin cycloid of ferroelectric BiFeO3 carries an odd-parity ("p-wave") spin polarization without spin–orbit coupling, and reports that a 100 nm BiFeO3 film on DyScO3 shows a helicity-dependent photocurrent (CPGE) at room temperature, directed along [010] and reversed, with hysteresis, by an in-plane electric field; it concludes that BiFeO3 is experimentally demonstrated to be a room-temperature, electrically switchable p-wave magnet. The theory holds as a prediction: any coplanar spiral has an out-of-plane spin polarization odd in momentum, and the calculation shows it (B-01, B-03, B-04). The measurements hold as observations: the photocurrent, its direction and its reversal are clearly above the error bars (D-02, D-03, E-04, E-07). What does not hold is the link between them. BiFeO3 is polar whether or not it is magnetically ordered, its lattice alone allows a circular photogalvanic current, and the two features offered as signatures of p-wave magnetism, the [010] direction and the sign reversal on poling, are required by the symmetry of the stripe-domain film for any photocurrent tied to its structure. The paper contains no control that separates a magnetic from a lattice origin. Thirteen claims carry a Major finding, in four issues; none is Critical, because each headline claim survives in a narrower form: a well-founded prediction and a real, switchable photocurrent, not yet connected.

**In plain language.** The authors predict that the spiral arrangement of magnetic moments in a well-known material should make its electrons behave in an unusual, potentially useful way, and that prediction looks right in principle. They then shine circularly polarized light on a thin film and measure a small current that flips sign when the film's electric polarization is flipped. They read this as proof of the predicted magnetic effect. But this material produces such a light-driven current from its crystal structure alone, and that current would point the same way and flip the same way, so the experiment does not yet show which of the two is being seen.

## 2. What the paper establishes

- **The symmetry argument (B-01, B-02).** For a coplanar magnetic structure without spin–orbit coupling, the spin component normal to the spin plane is odd in momentum. This is a standard result, stated the same way in the work the paper builds on [C-002], [C-004], and it applies to an ideal cycloid of any period.
- **The calculation (B-03, B-04, B-08).** A spin-spiral DFT calculation with the generalized Bloch theorem, the appropriate method for a 63 nm spiral, gives an out-of-plane spin polarization that is odd in momentum in a valence band and reverses with the cycloid's handedness, with spin–orbit coupling switched off. The stated wave vector reproduces the known cycloid period (A-07).
- **The premises (A-02 to A-05, A-07).** Earlier p-wave candidates order below 77 K; BiFeO3 is ferroelectric and hosts an incommensurate cycloid at room temperature, including in films on DyScO3.
- **The sample (C-01).** The PFM image shows the stripe-domain pattern usual for this film type; the NV images show a magnetic stripe modulation with two orientations, consistent with the cycloid (C-02, in part).
- **The photocurrent (D-02, D-03, D-04).** The raw polarization scans are shown for four cases and the helicity-dependent term is evident in them. The helicity-dependent current is a vector along ∓[010], with amplitude of order 100 to 200 pA, and the helicity-independent part is extremal along the net in-plane polarization.
- **The switching (E-04, E-07).** After +300 and −300 kV/cm the helicity-dependent current has opposite signs, and it follows a hysteresis loop with remanent values of about +41 ± 6 and −44 ± 10 pA. A non-volatile, electrically reversible CPGE at room temperature is shown for the device presented.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The CPGE is not separated from the photogalvanic effect of the polar lattice (D-01, D-05, D-06, E-06, E-09, F-02, F-03, F-05)

The experimental case for p-wave magnetism is: a CPGE exists; its direction matches the p-wave direction; its sign reverses when the cycloid is switched. Each step has the same weakness.

BiFeO3 has the polar space group R3c with or without magnetic order (paper, p. 2), so a CPGE tensor is allowed by the lattice alone. For the same system and geometry (BiFeO3 on DyScO3(110), 71° stripe domains, 405 nm, normal incidence) a helicity-dependent photovoltaic response has been reported and its allowed part derived from the crystal tensor: "the crystal symmetry also allows gyrotropy and thus the CBPV should be observable in BiFeO3", with the circular current "perpendicular to corresponding polarization vector" [C-001]. The paper does not cite this work. A work it does cite, ref. [28], uses the same optical method on BiFeO3 on DyScO3 and states that "the spin photocurrent from cycloid state exhibits a finite but unidirectional positive signal regardless of field polarity—consistent with the gyrotropy from crystal symmetry or canted moments" [C-005]; the paper does not discuss it.

The two signatures do not discriminate. Averaged over many stripes, the two-domain pattern is symmetric under the mirror normal to [010], which exchanges the two domains and reverses the helicity of normally incident light; a helicity-odd current must therefore lie along ±[010] and a helicity-even one along ±[100], for any microscopic origin. Fig. 2e shows exactly that (D-05). Within one domain the same holds: the plane containing P and the film normal is a mirror plane of lattice and cycloid alike, so at normal incidence both currents lie along ±q. The poled state is the original rotated by 180° about the film normal, so every in-plane current tied to the structure reverses, the lattice term included (E-06). The sentence that carries the attribution, "the CPGE current is linearly dependent on the spin polarization orientation" (p. 5), has no derivation or reference, and no CPGE is calculated (D-01).

There is no control (Topic 2): no film without cycloid, no temperature dependence, no photon-energy dependence. In the NiI2 precedent the signal was followed through the magnetic transition in a single helix domain [C-002].

What stands: a helicity-dependent photocurrent along ∓[010] that follows the ferroelectric state, compatible with a contribution from the cycloid and equally with the lattice term alone. What would resolve it: the same measurement on a film with the same domain pattern and no cycloid; or a geometry in which tensor predictions for the two mechanisms differ; together with a calculated CPGE for both.

#### I-2: The cycloid handedness, and its reversal on poling, are inferred and not measured (C-03, E-03, F-04)

"Electrically controlling the cycloid chirality" (abstract) requires the rotation sense of the cycloid before and after poling. Neither is measured. "Clockwise" and "counter-clockwise" are assigned in a caption without a convention (C-03), and the flip on poling is introduced with "Accordingly" (E-03); the NV images give the propagation axis only. The references given for the locking of handedness to polarization are a simulation [C-013] and an imaging study that measures the propagation axis [C-006]; ref. [27] was not opened.

What the figures and symmetry do give: the poled state drawn in Fig. 3a is the original rotated by 180° about the film normal, so if the cycloid follows the polarization the whole texture is rotated with it, and the axis the paper calls the net spin splitting reverses (E-03). That puts the reversal on the same footing as the reversal of the lattice response (I-1): it follows from the switching path, whatever the photocurrent's origin.

The prediction the experiment is compared with, a vector sum of per-domain "σ⊥" along [010] (p. 4, Fig. 2b), has the right axis and no defined sign (C-04, a Minor point: section 4).

What stands: the CPGE sign is reversed by an in-plane field that switches the ferroelectric state, shown once in each direction with one hysteresis loop on one device (F-04, E-05). What would resolve it: a handedness-sensitive measurement before and after poling, and a response tensor derived from the magnetic point group of each domain.

#### I-3: The 100 meV splitting is not shown to come from the cycloid (B-06)

The abstract's "large nonrelativistic spin splitting of approximately 100 meV associated with the cycloidal order" rests on Fig. 1e alone. No calculation for collinear order (q = 0) is shown, so the part due to the spiral is not isolated. In Fig. 1e the two highest valence bands are 0.04 ± 0.015 eV apart at their maxima; about 0.10 eV is reached only between the next two bands (B-05), and where the separations are largest the plotted spin polarization is near zero. An estimate from the figure: with a band slope of at most ≈ 2 eV Å and |q| ≈ 0.010 Å⁻¹, a spiral can shift spin components relative to each other by about ħvq ≈ 15 to 20 meV, and by nothing at a band maximum. Sources the paper cites describe ultrathin BiFeO3 without the cycloid as having spin-split (altermagnetic) bands [C-003], [C-010], and the paper itself says the two Fe sublattices of the collinear motif "break T t symmetry" (p. 2); a splitting already present without the spiral is the ordinary explanation for a larger separation. The value is also not "found" by CPGE, as the sentence suggests: no experiment in the paper measures a splitting. The functional and Hubbard U are not stated. What stands: the calculation gives non-degenerate valence bands 40 to 100 meV apart with an odd-parity spin polarization on parts of the zone. What would resolve it: the q = 0 bands and the q dependence.

#### I-4: The route is not distinct from the earlier NiI2 report (F-01)

The abstract contrasts "previously reported p-wave magnets based on ... T t" [8] with "a distinct route ... that does not require T t symmetry, and instead is based on incommensurate spin-spiral order". The cited work [8] describes NiI2 as "an incommensurate, proper-screw spin helix" whose odd-parity polarization is "protected by U2⊥T", the same symmetry used here [C-002]; ref. [10] of the paper says p-wave spin polarization was "demonstrated in an incommensurate magnet lacking the archetypal T t symmetry, namely the multiferroic insulator NiI2" [C-003]. What stands: the extension of that route, by symmetry and DFT, to a material ordering above room temperature. What would resolve it: restating the novelty accordingly.

## 4. Minor and cosmetic points

- A-01: the earlier NiI2 work is described as T t based; the cited works describe it as incommensurate.
- A-06, A-08: the references for handedness following the polarization are a magnon-transport study and a simulation; none measures handedness. Ref. [27] was not opened.
- B-05: "the two highest ... valence bands ... approximately 100 meV" does not match Fig. 1e (≈ 40 meV for the two highest).
- B-07: SOC shifts of 10 to 20 meV are "minor" against the dispersion but comparable to the splittings discussed; the spin colouring of the upper bands changes visibly.
- C-04: the "net spin splitting" along [010] is a sum of per-domain spin axes. Its axis is the one the mirror symmetry of the two-domain pattern requires, since the two labelled axes are mirror images of each other; a signed net vector is not defined for a polarization that is odd in momentum, and relative to the labelled q the two labels follow opposite rules (P × q in the left domain, −P × q in the right).
- C-02: the NV image shows the propagation axis, not "the magnetic moment distribution and rotation behavior"; no period is extracted; the colour scale is labelled "Stray field (Gauss)" in Fig. 2b and "Iso-B signal" in Fig. 3a.
- E-01, E-02: no PFM or ferroelectric loop after poling; gap, voltage and pulse length behind "300 kV/cm" are not given.
- E-05: "deterministic" rests on one reversal each way and one loop.
- E-08: the ferroelectric loop and coercive field with which the CPGE loop is said to correlate are not shown or stated.
- F-06: the device significance statement names no observable or estimate.
- I_CPGE is undefined and differs by a factor of two between Fig. 2e (≈ 2 × amplitude) and Fig. 3d (amplitude); "I_linear", the fit function and the error bars are undefined (Topic 1).
- The text says devices were rotated "from 0° to 180°"; Fig. 2e covers 0° to 360°. "Two distinct peaks and valleys" is one peak and one valley.
- The guide lines in Fig. 2e (a triangle wave) and Fig. 3d miss several points by more than the error bars.
- Cosmetic: overbars are missing from crystal directions in the text ("from the [010] orientation to the [010] orientation"); "a part of BFO region in Fig. 1a" should read Fig. 2a; a0 denotes both the lattice constant and the Bohr radius; the Fig. 2 caption assigns the wider green and blue arrows to Pnet and σ⊥total in the reverse order of the figure; refs. 22 and 23 are the published and preprint versions of one work; no reference is given for the BiFeO3 constants on p. 2; ref. [9] has an Author Correction (Nature 648, E3) not mentioned.

## 5. Concerns raised at intake

None: this is a standard review.

## 6. References

Records of 41 of the 42 references were checked; all exist as cited, apart from year differences for two preprints and the duplication of refs. 22 and 23.

- **Ref. [8]** (full text of the arXiv version): supports the description of the NiI2 experiment and its ordering temperature; does not support describing it as T t based. Supports in part.
- **Ref. [10]** (full text): supports the general statements; its account of prior work is inconsistent with the paper's novelty claim. Supports in part.
- **Ref. [39]** (full text opened, read in part): supports Eq. (1). Supports.
- **Ref. [26]** (full text): supports the 71°/90° switching path and the coupling of the cycloid axis to the polarization; contains nothing on handedness. Supports in part.
- **Ref. [30]** (full text of the arXiv version): shows a polarization-controlled chirality in magnon transport, not a reversal of cycloid handedness. Supports in part.
- **Ref. [28]** (full text): cited as background; reports a cycloid-state CPGE that did not reverse with field and attributes it to crystal gyrotropy or canted moments, which the paper does not discuss.
- **Not cited by the paper:** Knoche et al., Nat. Commun. 12, 282 (2021) [C-001] (full text), on the circular bulk photovoltaic effect of the same film type at the same wavelength.
- **Not read:** ref. [27]; ref. [41] (record only, used as an unverified benchmark for the DFT checklist item); the Author Correction to ref. [9]. Refs. [2], [24], [25], [29] were read as abstracts only.

## 7. Methods

- **Photocurrent measurement (Topic 1):** sound instrumentation, raw scans shown; fit function, definitions of I_CPGE and I_linear, error bars, spot size and maps not given.
- **Controls (Topic 2):** none separates a magnetic from a lattice origin; this is the decisive gap. At normal incidence the two share one axis, in the two-domain average and within each domain.
- **Symmetry link to a photocurrent direction (Topic 3):** the existence argument is sound; the direction argument is a sum of spin axes, not a tensor derivation: its axis is the one the pattern's mirror symmetry requires, its sign is undefined.
- **PFM and NV (Topic 4):** NV geometry quoted with uncertainties and the expected patterns seen; no co-location, period or post-poling PFM; handedness not measured.
- **Poling and replication (Topic 5):** effects large against the error bars for the device shown; device and cycle counts, error-bar meaning and the ferroelectric loop missing.
- **DFT (Topic 6):** appropriate method, correct q, symmetry-consistent results; functional, U and a q = 0 reference missing.
- **Theory against experiment (Topic 7):** no quantity is both computed and measured.
- **Availability (Topic 8):** data on request only.

## 8. What would settle the open questions

Most decisive first; item 1, supported by item 2, would resolve issue I-1, and item 3 would resolve I-2.

1. The same CPGE measurement on a BiFeO3 film with the same stripe-domain pattern in which the cycloid is absent, and, where feasible, its temperature dependence toward TN.
2. The response tensor derived from the magnetic point group for the cycloid and for the bare lattice, to find a geometry in which the two differ (at normal incidence they do not, in the two-domain average or within one domain), and a first-principles CPGE calculation with SOC for both.
3. A handedness-sensitive measurement of the cycloid before and after poling on the device used for the CPGE.
4. DFT for collinear order (q = 0) and for several q, with functional, U and in-plane spin components, to identify what the spiral contributes to the band separations.
5. A direct probe of the momentum-resolved spin polarization on a single-domain film.
6. Repeated poling cycles on several devices, the ferroelectric loop of the same device, co-located PFM and NV with Fourier analysis, and the fit function with one definition of I_CPGE.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: a distinct route to p-wave magnetism without T t symmetry, based on incommensurate spiral order | established in part: the route is valid by symmetry and DFT; it is not distinct from the earlier NiI2 report |
| F-02: the BiFeO3 cycloid realizes p-wave magnetism coexisting with ferroelectricity at room temperature | established in part: as a symmetry and DFT prediction for an ideal cycloid; not experimentally confirmed |
| B-06: a nonrelativistic spin splitting of about 100 meV associated with the cycloidal order | established in part: calculated band separations of 40 to 100 meV exist; their attribution to the cycloid is not shown |
| F-03: the p-wave spin polarization gives rise to the CPGE response | established in part: a CPGE is observed and is compatible with it; the lattice origin is not excluded |
| F-04: the CPGE sign is reversibly switched by electrically controlling the cycloid chirality | established in part: the sign is switched by an electric field with hysteresis; control of the chirality is inferred |
| F-05: experimental demonstration of a room-temperature ferroelectric p-wave magnet | established in part: a sound prediction and a switchable CPGE; no experiment connects them |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Earlier p-wave magnets are T t based and order below 77 K | 1 | Partially Supported | Minor | High |
| A-02 | Earlier signatures are in cryogenic spin-helix materials | 1 | Supported | none | High |
| A-03 | Song et al. reported CPGE switching in NiI2 | 1 | Supported | none | High |
| A-04 | BiFeO3 TN, TC and polarization | 1 | Supported | none | Medium |
| A-05 | Incommensurate cycloid below TN, no T t | 1 | Supported | none | High |
| A-06 | Polarization reversal reverses cycloid handedness [30] | 2 | Partially Supported | Minor | Medium |
| A-07 | R3c structure, P ∥ [111], q | 1 | Supported | none | High |
| A-08 | Chirality locked to P by inverse DM interaction | 2 | Partially Supported | Minor | Medium |
| B-01 | C2⊥T makes out-of-plane spin odd in k | 1 | Supported | none | High |
| B-02 | Eq. (1): polarization from mi × mj | 1 | Supported | none | High |
| B-03 | DFT gives odd out-of-plane spin polarization | 2 | Supported | none | Medium |
| B-04 | Chirality reversal reverses it (Fig. 1c,d) | 1 | Supported | none | High |
| B-05 | ≈ 100 meV in the two highest valence bands | 2 | Partially Supported | Minor | Medium |
| B-06 | 100 meV splitting associated with the cycloid | 2 | Partially Supported | Major | Medium |
| B-07 | SOC causes only minor changes | 2 | Partially Supported | Minor | Medium |
| B-08 | Exchange-driven origin | 2 | Supported | none | Medium |
| C-01 | PFM resolves 71° domains | 1 | Supported | none | Medium |
| C-02 | NV visualizes moments and rotation | 2 | Partially Supported | Minor | Medium |
| C-03 | Handedness clockwise / counter-clockwise | 2 | Unsupported | Major | High |
| C-04 | Net spin splitting along [010] | 2 | Partially Supported | Minor | Medium |
| D-01 | CPGE tensor sensitive to magnetic order | 2 | Partially Supported | Major | High |
| D-02 | CPGE sign at θ = 90° and 270° | 1 | Supported | none | High |
| D-03 | Sinusoidal θ dependence | 1 | Supported | none | High |
| D-04 | Linear part extremal at 0° and 180° | 1 | Supported | none | Medium |
| D-05 | Peak direction matches p-wave direction | 3 | Partially Supported | Major | High |
| D-06 | CPGE confirms p-wave magnetism with ferroelectricity | 3 | Unsupported | Major | High |
| E-01 | 300 kV/cm pulse reverses P | 1 | Partially Supported | Minor | Medium |
| E-02 | 71° switching with 90° rotation of q | 2 | Partially Supported | Minor | Medium |
| E-03 | Handedness flips; spin splitting reverses by 180° | 3 | Partially Supported | Major | Medium |
| E-04 | CPGE sign after ±300 kV/cm | 2 | Supported | none | High |
| E-05 | Clear and deterministic reversal | 2 | Partially Supported | Minor | High |
| E-06 | Reversal manifests p-wave polarization reversal | 3 | Unsupported | Major | High |
| E-07 | Hysteretic loop | 1 | Supported | none | High |
| E-08 | Loop tracks ferroelectric loop and coercive field | 2 | Unsupported | Minor | High |
| E-09 | Hysteresis confirms control of p-wave polarization | 3 | Unsupported | Major | High |
| F-01 | Distinct route without T t symmetry | 2 | Partially Supported | Major | High |
| F-02 | BiFeO3 cycloid is p-wave with ferroelectricity at room temperature | 3 | Partially Supported | Major | High |
| F-03 | p-wave polarization gives rise to the CPGE | 3 | Partially Supported | Major | High |
| F-04 | Sign switched by controlling cycloid chirality | 3 | Partially Supported | Major | High |
| F-05 | Experimental demonstration of a room-temperature ferroelectric p-wave magnet | 3 | Partially Supported | Major | High |
| F-06 | New avenues for spintronic devices | 2 | Unsupported | Minor | Medium |

Counts: 16 Supported, 19 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Knoche et al., Anomalous circular bulk photovoltaic effect in BiFeO3 thin films with stripe-domain pattern, Nat. Commun. 12, 282 (2021) | full_text | confirmed |
| C-002 | Song et al., Electrical switching of a p-wave magnet, Nature 642, 64 (2025); arXiv:2504.21086 (ref. 8) | full_text | confirmed |
| C-003 | Priessnitz et al., Ferroelectric p-wave magnets, arXiv:2603.19107 (ref. 10) | full_text | corrected |
| C-004 | Mitscherling et al., Microscopic origin of p-wave magnetism, arXiv:2603.09736 (ref. 39) | full_text | confirmed |
| C-005 | Wang et al., Electric field switching of altermagnetic spin-splitting in multiferroic skyrmions, arXiv:2601.06738 (ref. 28) | full_text | confirmed |
| C-006 | Meisenheimer et al., Switching the spin cycloid in BiFeO3 with an electric field, Nat. Commun. 15, 2903 (2024) (ref. 26) | full_text | confirmed |
| C-007 | Huang et al., Manipulating chiral spin transport with ferroelectric polarization, Nat. Mater. 23, 898 (2024); arXiv:2306.02185 (ref. 30) | full_text | confirmed |
| C-008 | Yamada et al., A metallic p-wave magnet with commensurate spin helix, Nature 646, 837 (2025); arXiv:2502.10386 (ref. 9) | full_text | confirmed |
| C-009 | Hellenes et al., P-wave magnets, arXiv:2309.01607 (ref. 2) | abstract | confirmed |
| C-010 | Husain et al., Anisotropic magnon transport in an antiferromagnetic trilayer heterostructure: is BiFeO3 an altermagnet?, arXiv:2601.04578 (ref. 29) | abstract | corrected |
| C-011 | Elcoro et al., Spin point group symmetry and classification of non-relativistic spin splitting in non-collinear magnetic structures, arXiv:2606.19254 (ref. 24) | abstract | confirmed |
| C-012 | Kurz et al., Ab initio treatment of noncollinear magnets with the full-potential linearized augmented plane wave method, Phys. Rev. B 69, 024415 (2004) (ref. 41) | metadata | unverified |
| C-013 | Bhattacharjee et al., Ultrafast switching of the electric polarization and magnetic chirality in BiFeO3 by an electric field, Phys. Rev. Lett. 112, 147601 (2014); arXiv:1403.0671 (ref. 25) | abstract | confirmed |

The one unverified source, C-012, is the benchmark named for checklist item P-30 and Topic 6; no verdict rests on it. C-003 and C-010 are marked corrected because the statement the review attached to them in B-06 was narrowed in verification: both describe spin-split bands in ultrathin BiFeO3, not in collinear BiFeO3 in general. All other uses of C-003 were confirmed as written.

## Appendix C: Limits of this review

- No supplementary material exists for this version, and none is referred to; nothing was missing on that account.
- The published versions of refs. [8], [9] and [30] were not read beyond their abstracts; the arXiv versions were read and may differ. The content of the Author Correction to ref. [9] was not opened.
- Ref. [27] was not opened; ref. [41] could not be reached beyond its record (the publisher's page did not serve automated access, and an open repository copy was not reachable from the review environment). Refs. [2], [24], [25] and [29] were read as abstracts.
- Values read from figures carry the reading uncertainties stated in the extraction; no underlying data were available.
- The symmetry statements in C-04, D-05, E-03 and E-06 (the axis and the reversal of any structure-linked photocurrent, in the two-domain average and within one domain) and the 15 to 20 meV estimate in B-06 are the review's own derivations from the geometry and figures of the paper. They were rederived independently in verification but have not been checked by a specialist, and the estimate depends on the zone-boundary distance assumed (0.6 to 0.9 Å⁻¹ gives 15 to 25 meV).
- The reviewer's search for prior work on the CPGE of BiFeO3 was limited to sources it could name and open; other relevant work may exist.
- Verification changed three verdicts or severities (C-04, D-05, E-03); the changes and their reasons are in `07_verification.md`.
- No person has checked this review.
