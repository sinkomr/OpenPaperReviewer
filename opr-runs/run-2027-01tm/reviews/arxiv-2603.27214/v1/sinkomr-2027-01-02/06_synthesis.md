# Review of "Scanning tunneling microscopy study of helimagnetic monolayer CrBr2 on s-wave superconductor NbSe2: a topologically trivial system due to weak interfacial coupling"

| | |
|---|---|
| Paper | arXiv:2603.27214v1 |
| Notices on the paper | none found on arXiv or in the Crossref record of the published version |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM/STS of monolayer CrBr2 grown on NbSe2. The central observations hold: the film is insulating, the NbSe2 gap and vortex lattice are seen through it nearly unchanged, and in-gap states on two island edges occur at clusters or disordered segments, not on clean segments. The conclusions built on them go further than the data. The magnetic order of the monolayer is not measured, so "helimagnetic" rests on bulk neutron data. The exchange estimate offered as the explanation uses the in-plane Cr-Cr exchange as the prefactor for Cr-to-Nb coupling. The comparison across other films leaves out contrary reports, including some in cited references. The most important point: the null result is an observation about weak effective coupling on the probed islands; the paper does not show why it is weak.

**In plain language.** The authors put an ultrathin magnetic insulator on a superconductor, hoping to learn whether exotic "Majorana" states appear. They saw no sign of them, and that observation is reasonably solid for the spots they examined. They did not check how the thin layer is actually magnetised, and their calculation of why the two materials barely interact is not sound.

## 2. What the paper establishes

- A distorted CrBr2 lattice with a moiré pattern consistent with the quoted lattice constants (A-01, A-04).
- An insulating film acting as a tunnelling barrier (B-01, B-02).
- A continuous hard gap across a step, with gap floor and peak energies close to bare NbSe2, and lower coherence peaks (C-01, C-02); similar shallow gaps at 5 K (C-03).
- An Abrikosov lattice undisturbed by the film edge, with the expected spacing (D-01, D-02).
- Clean edge segments with a hard gap and in-gap states only at clusters or the disordered segment, on two islands (E-01, E-02).
- Methods done well: an in situ bare-substrate reference, measurement at about 30 mK with stated effective electron temperature, and field-dependent vortex imaging.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The magnetic order of the monolayer is not measured, yet the conclusions name it (A-02, F-01)

The title calls the monolayer helimagnetic; the abstract calls CrBr2 a "helimagnet candidate". No figure probes magnetism. The evidence is a bulk neutron study (helimagnetic below 17 K, 147° per Cr) [C-007]. Monolayer order on NbSe2 may differ. The STM null (no subgap band, no clean-edge state) stands, but it is a result about these islands, not a demonstration that a helimagnetic-insulator/s-wave system is topologically trivial. Resolution: spin-polarised STM or XMCD/XMLD on the same films, and zero-bias maps over more islands.

#### I-2: Field and temperature behaviour is shown as similar, not as nearly identical (C-05)

Temperature has two points (30 mK, 5 K). Field spectra are at unstated positions relative to vortices, and the ZEC depends strongly on that position. Fig. 2g plots about 0.57 for the film at 3 T where Fig. 2f reads 0.52, and shows no film point at 5 T, where Fig. 2f reads 0.89 with a visible dip (C-04, minor). The authors can point to the nearly coinciding linear fits in Fig. 2g and to the vortex maps and spacing of Fig. 3; these support a similar trend, not near identity at each field. Resolution: core-referenced or spatially averaged spectra and a temperature series to Tc.

#### I-3: The explanation of the weak coupling is not established (F-02, G-01, G-03)

The estimate J ~ J0 exp(−2kd) takes J0 to be the in-plane Cr-Cr exchange (1-1.5 meV). That is superexchange between two localised Cr spins; it does not set the coupling of a Cr moment to NbSe2 conduction electrons. The cited Slonczewski work concerns two ferromagnetic metals across a barrier [C-009, abstract only]. With the paper's ranges the result runs from 1.5×10⁻⁸ to 0.027 meV, and k has no source. All these values lie below the quoted bound, so the arithmetic is not the problem; the choice of prefactor is. A DFT study of CrCl3/NbSe2 gives Cr-Nb pair exchange of about 0.05 meV in island interiors and 0.2 meV at edges [C-005]; this is another compound, its authors rely only on the relative size of J, and it does not give CrBr2's value. The weak coupling is read from the spectra; attributing it to missing proximity and small exchange is untested. Resolution: DFT for this interface, or a bound on the dimensionless coupling from the spectra, together with the measured magnetic order.

#### I-4: The generalisation across magnet/NbSe2 films omits contrary reports (G-05)

The paper groups CrBr3, CrCl3, MnSe and MnTe as similarly weakly coupled. MnSe [C-006] fits, and CrCl3 shows only trivial edge states [C-005]. For CrBr3, ref. 46 reports topological superconductivity with edge modes [C-001, preprint]; ref. 47 disputes it [C-002, preprint]; the paper cites ref. 46 only for a band shift and DFT. For MnTe, the abstract of ref. 48 reports a double-gap spectrum on the film that is absent on bare NbSe2, which it relates to the moiré superlattice, not to magnetic exchange [C-004, abstract only]. Ref. 49, cited as a tunnelling-barrier example, reports in-gap edge states in CrI2 on NbSe2 and interprets them as topological [C-003, preprint]. Resolution: discuss these and narrow the statement.

![Vortex ZEC profiles: the red CrBr2 curve lies inside the black NbSe2 curve](figures/fig3f_vortex_profiles.png)

*For the minor point on coherence lengths below: the film curve (red) is the narrower one. From Fig. 3f of Li et al., arXiv:2603.27214v1; cropped and enlarged.*

## 4. Minor and cosmetic points

- **ξ values reversed (D-03, Contradicted).** The text gives 14.2 nm for CrBr2/NbSe2 and 12.5 nm for NbSe2; Fig. 3f shows the film profile narrower. Two independent fits to the digitised curves give 11.5-13.0 nm (film) and 12.9-14.7 nm (bare); the absolute values depend on the fit form, the ordering does not.
- Fig. 2g and Fig. 2f disagree (C-04).
- Step height of 0.45 nm at 3 V is electronic as well as structural; the attribution to interlayer interaction is untested (A-03).
- The 30 meV shift rests on one broad feature with no uncertainty (B-03); the cited CrBr3 values are 30 and 80 meV, and the CrCl3 shift was not confirmed (B-04).
- The link between band shift and gap size is untested (C-06).
- Absence of a persistent zero mode in two vortex cuts does not "preclude" MZMs (D-04).
- YSR assignment and exclusion of Andreev states are untested; no spectrum shows that the clusters are insulating (E-03, E-04).
- |J0| sources mix neutron, NMR and DFT results (G-02). J > Δ is necessary, not sufficient, in ref. 30, and the abstracts of refs. 31-34 do not state it (G-04).
- "space group C/m" (III.A) is not a complete space-group symbol; C2/m is presumably meant (not checked against ref. 44).
- Ref. 33 page "14451" should read 144513 (per its DOI).

## 6. References

Supports: ref. 53. Supports in part: 28, 30, 46, 47, 50. Does not support the use made: 48 (abstract). Could not access the full text: 58 (abstract only), and 31-34, 59, 61 (abstracts only). Ref. 49 is cited for barrier behaviour, which it supports; its in-gap edge states are not discussed.

## 7. Methods

Sound: structural identification, bare-substrate reference, low-temperature spectroscopy, vortex spacing analysis. Gaps: no magnetic characterisation; no sample or island counts; averaging, normalisation, spectrum positions and fit functions not stated; edge states probed by point spectra only; exchange estimate not physically grounded; data on request only.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Measure the magnetic order of the monolayer on NbSe2.
2. DFT (or equivalent) for the Cr-to-NbSe2 exchange and induced splitting.
3. Zero-bias maps over several islands and edge orientations, with tip-height dependence of cluster states.
4. Position-controlled field spectra and a temperature series.
5. Correct the ξ assignment and reconcile Figs. 2f and 2g.
6. State sample and island counts and deposit data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: helimagnetic monolayer CrBr2 | established in part |
| B-01: film is insulating | established |
| B-02: low-energy states come from NbSe2 | established |
| C-02: gap spectra nearly identical | established |
| C-05: temperature and field dependence nearly identical | established in part |
| E-01: in-gap states only at dirty edges | established |
| E-02: no intrinsic edge states (suggested) | established |
| F-01: topologically trivial | established in part |
| F-02: cause is no proximity and weak magnetic coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Br lattice matches bulk CrBr2 | 1 | Supported | none | Medium |
| A-02 | The monolayer is helimagnetic | 2 | Partially Supported | Major | High |
| A-03 | Step height attributed to interface | 1 | Unsupported | Minor | Medium |
| A-04 | Moiré from lattice mismatch | 1 | Supported | none | High |
| B-01 | Film is insulating | 1 | Supported | none | High |
| B-02 | Low-energy states come from NbSe2 | 1 | Supported | none | High |
| B-03 | ~30 meV shift | 1 | Partially Supported | Minor | Medium |
| B-04 | Similar shifts in CrBr3 and CrCl3 | 1 | Partially Supported | Minor | Medium |
| C-01 | Hard gap across the step | 1 | Supported | none | High |
| C-02 | Gap spectra nearly identical | 2 | Supported | none | Medium |
| C-03 | 5 K spectra | 1 | Supported | none | Medium |
| C-04 | Linear ZEC and complete suppression at 5 T | 1 | Partially Supported | Minor | Medium |
| C-05 | Temperature and field dependence nearly identical | 2 | Partially Supported | Major | Medium |
| C-06 | Shift causes gap variation | 2 | Unsupported | Minor | Medium |
| D-01 | Triangular vortex lattice without pinning | 1 | Supported | none | Medium |
| D-02 | Abrikosov spacing | 1 | Supported | none | High |
| D-03 | Coherence length values | 1 | Contradicted | Minor | High |
| D-04 | X-shaped states preclude MZMs | 2 | Partially Supported | Minor | Medium |
| E-01 | In-gap states only at dirty edges | 2 | Supported | none | Medium |
| E-02 | No intrinsic edge states | 2 | Supported | none | Medium |
| E-03 | In-gap states are YSR states | 2 | Unsupported | Minor | Medium |
| E-04 | Andreev bound states excluded | 2 | Unsupported | Minor | Medium |
| F-01 | System is topologically trivial | 2 | Partially Supported | Major | Medium |
| F-02 | Cause: no proximity, weak magnetic coupling | 2 | Partially Supported | Major | Medium |
| G-01 | Exchange law J0 exp(-2kd) | 2 | Unsupported | Major | High |
| G-02 | |J0| = 1-1.5 meV from neutrons | 1 | Partially Supported | Minor | Medium |
| G-03 | J_Cr-Nb much below 0.1 meV | 2 | Unsupported | Major | High |
| G-04 | J > Δ criterion | 1 | Partially Supported | Minor | Medium |
| G-05 | All these heterostructures couple weakly | 2 | Partially Supported | Major | High |
| G-06 | Suggested route: metals or narrow-gap magnets | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Kezilebieke et al. (doi:10.1038/s41586-020-2989-y) | full_text | confirmed |
| C-002 | Y. Li et al. (doi:10.1038/s41467-024-54525-2) | full_text | confirmed |
| C-003 | P. Li et al. (doi:10.1021/acs.nanolett.4c01848) | full_text | confirmed |
| C-004 | J. H. Nie et al. (doi:10.1021/acs.nanolett.3c02772) | abstract | confirmed |
| C-005 | J. P. Cuperus et al. (doi:10.1038/s41535-025-00759-2) | full_text | confirmed |
| C-006 | M. Aapro et al. (doi:10.1021/acsnano.1c05532) | full_text | confirmed |
| C-007 | J. A. Schneeloch et al. (doi:10.1103/PhysRevB.111.054403) | full_text | confirmed |
| C-008 | W. Chen and A. P. Schnyder et al. (doi:10.1103/PhysRevB.92.214502) | full_text | confirmed |
| C-009 | J. C. Slonczewski et al. (doi:10.1103/PhysRevB.39.6995) | abstract | confirmed |
| C-010 | M. B. Stone et al. (doi:10.1103/PhysRevB.88.104413) | abstract | confirmed |
| C-011 | S. E. Nikitin et al. (doi:10.1103/PhysRevLett.129.127201) | full_text | confirmed |
| C-012 | A. Narath and H. L. Davis et al. (doi:10.1103/PhysRev.137.A163) | abstract | confirmed |
| C-013 | S. Kezilebieke et al. (doi:10.1002/adma.202006850) | full_text | confirmed |
| C-014 | Y. M. Lu and Z. Wang et al. (doi:10.1103/PhysRevLett.110.096403) | abstract | confirmed |
| C-015 | S. A. Díaz et al. (doi:10.1103/PhysRevB.104.214501) | abstract | confirmed |
| C-016 | A. O. Zlotnikov et al. (doi:10.1103/PhysRevB.107.144513) | abstract | confirmed |
| C-017 | P. Chatterjee et al. (doi:10.1103/PhysRevB.109.L121301) | abstract | confirmed |
| C-018 | J. A. Schneeloch et al. (doi:10.1103/PhysRevB.109.144403) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists for v1; none was referred to.
- The published version (Phys. Rev. B 113, 094519) was not read; findings may have been addressed there.
- Several sources were read as preprints (C-001, C-002, C-003, C-007, C-008, C-011, C-018) or abstracts (C-004, C-009, C-010, C-012, C-014 to C-017). Refs. 1-25, 29, 35-44, 51, 52 and 54-57 were record-checked only; ref. 26 was not checked.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
