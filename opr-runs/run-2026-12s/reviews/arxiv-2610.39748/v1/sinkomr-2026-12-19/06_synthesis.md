# Review of "Direct Observation of Electron Trapping States in SiO₂ by Constant-Final-State Photoelectron Yield Spectroscopy: Insights into the Electron-Transfer Model of Contact Electrification"

| | |
|---|---|
| Paper | arXiv:2610.39748, version v1 (submitted 29 Oct 2026) |
| Notices on the paper | none found on the arXiv abstract page (https://arxiv.org/abs/2610.39748v1); no ancillary files |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50), skill entry, unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Of the 20 outside sources used, nine were read at abstract level and are confirmed for the statements they are cited for; one (C-013, Ref. 15) was read at abstract level and corrected (its DOI had been recorded without the "/v1" suffix of the paper's reference and the source had been recorded as unreachable); ten are unverified (nine reached as bibliographic records only, and one, C-009, whose abstract does not address the statement). Statements that rest on unverified sources are marked as such. The abstracts of C-003, C-004 and C-005, first read by a fetch sub-agent, were opened again in Phase 7 and their quotations confirmed. There is no Critical finding and no Contradicted verdict in this review.

## 1. Summary

The paper measures the occupied density of states (DOS) inside the band gap of a 100-nm thermal SiO₂ film on p⁺-Si with HS-UPS and constant-final-state yield spectroscopy (CFS-YS), and reports (i) weak occupied states over about seven decades, (ii) a bias-dependent increase of the signal after "electron-beam" irradiation, read as electron trapping, (iii) a much larger irradiation effect after a 300 °C vacuum anneal, read as a water effect, and (iv) an equilibrium charging simulation from the measured DOS that is said to reproduce literature contact-charging data and to put the charge near the surface; it concludes that in-gap states mediate electron transfer in contact electrification (CE). The measurements (A-06, B-01, C-01, D-01, D-02) show a large change in the in-gap signal with annealing and irradiation. The weaker steps are the absolute DOS scale (stitched through a digitised, differentiated PYS curve of another laboratory, without an uncertainty), the assignment of the irradiation effect to trapped injected electrons without any charge or surface-potential measurement, a comparison with literature charging data that needs a factor of seven and whose input spectrum moves the result by more than that, and a conclusion about CE that is not tested by any contact-charging measurement. The most important reason is the last: the data show that occupied in-gap states exist and respond to treatment, and they are consistent with, but do not discriminate for, the electron-transfer model.

**In plain language.** The authors shone ultraviolet light on a thick silicon-dioxide (glass) layer and measured which electron energy levels sit inside its forbidden energy gap, and how these change when the layer is baked in vacuum or hit with electrons. The levels are real, and baking changes them a lot. The claim that these levels carry the charge in static electricity between materials is plausible but was not tested by actually rubbing or touching materials, and the numbers needed a seven-fold adjustment to line up with older data.

## 2. What the paper establishes

- **Occupied in-gap states are present and measurable (A-06, B-01, B-03, B-04, B-07).** Two techniques that fail differently, HS-UPS and CFS-YS, show emission from within the gap; the CFS-YS spectrum spans about seven decades (Fig. 3), and a particle sample has a higher signal than the film in the same energy range. The location of the states (bulk, surface, interface) is not established.
- **Annealing changes the spectrum strongly (D-01).** At 4.0 eV the signal rises by about 50 times and the noise-floor edge moves from about 3.8 to 2.1 eV (reading uncertainty ± 0.1 eV).
- **Irradiation increases the signal more after annealing than before (C-01, C-02, D-02).** The increase grows with the sample bias (100 V < 200 V) and the annealed film's integrated increase exceeds that of the non-annealed film by at least about two orders of magnitude in one pair of runs; this ratio does not depend on the absolute DOS scale.
- **The simulation is internally consistent (E-04, E-05, Fig. 5).** The charge profiles of Fig. 5(b) integrate to the surface charges of Fig. 5(a) within about 10 %, and for the input the paper chose the charge lies within about 10 nm of the contact.
- **A relative, shape-level DOS is credible (A-07, in part).** The spectral shapes and the ratios between spectra are unaffected by the scale problem described below.
- **Stated limits are correct (F-08, B-07, A-01).** The equilibrium assumption, the difference between CFS-YS and DPYS shapes, and the difficulty of photoemission on insulators are stated by the paper and are right.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The absolute DOS scale and "quantitatively determined" rest on an unquantified stitching procedure (A-07)

The DOS axis in cm⁻³ eV⁻¹ comes from SM p. 2: a MAES spectrum of 0.6-nm SiOₓ/Si(111) is scaled to a calculated α-quartz DOS; a digitised, spline-smoothed and differentiated PYS curve of a 40-nm oxide from another laboratory then bridges to CFS-YS (Fig. S1). In the overlap the CFS-YS and DPYS curves differ in shape (shoulder near 6.5 eV, slope below 5 eV), which alone leaves a factor of about 2–3 in the scale (read from Fig. S1 at 150 dpi). The paper writes that DOS from differentiated PYS "is qualitative" (p. 2) and cites "uncertainty in the absolute DOS" (p. 5), but gives no uncertainty. The abstract of Ref. 13 (C-003, organic semiconductors) cautions that derivative PYS can misestimate in-gap DOS. Ratios between spectra survive; the quantities in cm⁻³ (the 10¹⁶ cm⁻³ trapped density, the DOS fed into the simulation) do not carry a stated uncertainty. Resolved by a propagated uncertainty of the stitching (window, smoothing, alignment) and one independent absolute calibration.

#### I-2: The post-irradiation increase is not shown to be trapped injected electrons, nor to map the trap distribution (C-03; related minor points C-04, C-05, C-06, C-08)

The "electron beam" is an ion gauge with a positive sample bias for 10 min (p. 3), with no current, dose or pressure. Nothing measures the injected or retained charge or the surface potential afterwards. The partial decay over 48 h is read as detrapping, but a simple estimate (C-04) gives a thermal-release energy of only about 1.1 eV in 48 h at 300 K, below the at least 1.2 eV that the data lie under the conduction band, so that process is excluded; and the 28-h and 48-h spectra fall below the annealed spectrum measured before irradiation (Fig. S3: "the origin of this behavior remains unclear"), showing a changing surface or baseline. Electron-stimulated desorption of surface species, gauge photons, defect generation and baseline drift are untested alternatives, and the paper itself argues that adsorbates change the DOS by two orders. The increase is also not saturated (200 V exceeds 100 V), so the occupied DOS is a partial filling, not the trap distribution. Resolved by the surface potential or retained charge after irradiation, a no-bias control, and a time series of an annealed film without irradiation.

#### I-3: The simulation comparison depends on one rescaling factor and on a chosen input spectrum (E-02; minor E-01, E-03, E-04)

Fig. 5(a) matches eight literature points only after multiplying them by seven (stated in the text, not in the abstract). The points cover φ = 3.8–5.15 eV, one side of the neutral level, and one point (4.8 eV) is out of order by 1.2 mC m⁻². The zero crossing is set by the CNL input (5.5 eV; Ref. 25's abstract, C-007, does not give the value). The input is the spectrum after 200 V irradiation; at 4.0 eV it exceeds the annealed one by about 10 and the pristine one by about 500, and with σ ∝ D^½ (an assumption, order-of-magnitude only) the simulated charge would change by about 3 or 22, a larger spread than the discrepancy being rescaled; the depth of about 10 nm for the chosen input (E-05, Supported on the paper's own input after the Phase 7 defence pass: Fig. 5(b) and p. 5 answer it) scales as D^(−½), an assumption, so for a pristine-like DOS, which the paper's own reasoning does not call for, it could exceed the film; this is a note on the sensitivity of the simulation and is carried here; what the depth means for surface states is in I-4. The experimental conditions of the data (Ref. 26 unread, C-012) and the framework (Ref. 15, C-013) could not be checked. Resolved by repeating the simulation with all four spectra without rescaling, data for φ > 5.5 eV, and Refs. 15, 25 and 26.

#### I-4: The conclusions about contact electrification go beyond what was measured (F-02, F-03, F-04)

No contact between two materials is made. The data show that occupied in-gap states exist, that they respond to annealing and irradiation, and that a one-parameter equilibrium model fed with one spectrum has the right sign and slope for φ < 5.2 eV. That is necessary for the model of Lowell and Rose-Innes and does not show that contact charge passes through these states, nor that it does so near the surface; the particle comparison for the "surface" claim has one preparation, differing in several ways (B-05). The water sensitivity of the DOS is as consistent with ion transfer (Ref. 6; C-016 abstract: ion transfer proposed as a still-unproved explanation of contact electrification; a role of surface water as the source of ions is the reviewer's inference, not in that abstract) as with electron states, and no measurement distinguishes them. The simulation also assumes equilibrium, as the paper notes (F-08). Resolved by contact charging of the same films before and after annealing and re-hydration, compared with the prediction from each measured DOS without rescaling.

## 4. Minor and cosmetic points

- A-02 (Cannot Evaluate) and A-04 (Cannot Evaluate): the suppression of charging by low-energy photons and the S/N advantage of CFS-YS rest on Ref. 15 (its abstract, C-013, does not address them and its body was not read) and the abstract of Ref. 13; the spectra of this paper do not test them.
- A-03: Fig. 2's peak at 7.1 eV has a kinetic energy of 0.6 eV at hν = 7.7 eV, equal to the CFS-YS final energy of 0.54 eV; a secondary-electron origin is not excluded; "weak" is not demonstrated on the linear axis.
- A-05, B-06: how the vacuum level and the Fermi-level arrows were established is not stated; the 0.4 eV shift of the arrows with annealing is not discussed. The common 2.1 eV edge of the annealed, 100 V and 200 V spectra argues against a rigid shift between them.
- A-08: the 10²–10⁴ detection-limit advantage depends on an arbitrary alignment (Fig. S2a against b).
- B-02: the "onset" of 4 eV is the noise floor of the pristine run.
- B-05: one differently prepared particle sample.
- C-02: the visible 200 V increase ends near 7 eV, not 8 eV.
- C-05, C-06, C-07, C-08: overlap of a 3-eV-wide increase with reported trap levels is non-discriminating; one of the two calculated levels coincides with a bump at 6 eV; Refs. 3 and 22–24 are theory or other methods, with energies not checked in the sources; photoemission measures vertical energies, trap depths are thermal or optical.
- D-03, D-04: no measurement of water; other thermal effects (carbon desorption, vacuum-level shift, interface) are not separated; "surface" and "charging behavior" go beyond the electron-beam result.
- E-01: Eq. (3) uses a non-equilibrium occupied DOS as a total DOS; ε_r and ρ_CNL are not given.
- F-05, F-06, F-07: earlier observations of in-gap states are cited by the paper itself (C-001 abstract of Ref. 10); the importance of experimental DOS is not demonstrated by a case where it discriminates; the closing statement on device degradation is speculative.
- Cosmetic: the Fig. 4 annotations give the density in "/cm⁻³" (a reciprocal of cm⁻³) where cm⁻³ is meant; the SM Fig. S2 legend reads "Thearmally-grown".
- Data are "available upon reasonable request" and no code is provided (Topic 7).

## 5. Concerns raised at intake

None; this is a standard review. The intake question was not asked because the run was automated.

## 6. References

Of the seven references on the reading list, none could be read in full. Ref. 13 (abstract, C-003) partly supports its use (DPYS is qualitative) and cautions against its use for in-gap DOS; Ref. 25 (abstract, C-007) uses the CNL method but gives no SiO₂ value; Ref. 3 (abstract, C-004) supports the existence of calculated negatively charged defects but not the energies quoted; Refs. 11, 18 and 26 were reached as title and record only (C-010, C-011, C-012); Ref. 15 was read at abstract level only (C-013; its abstract describes the same group's simulation of contact charging from a measured DOS for polyethylene and does not address the photon-energy or signal-to-noise statements or give the CNL derivation). All references with a DOI match their Crossref records (Ref. 15 with the DOI as the paper gives it, ending "/v1"); SM Ref. 1 could not be checked. No correction or retraction notice was found. The consequences are recorded as lower confidence, Cannot Evaluate verdicts (A-02, A-04), and unverified statements; no verdict was lowered because of an unread source.

## 7. Methods

Sound: two photoemission techniques agree on the existence of in-gap emission; the ratio between spectra does not depend on the DOS scale; the two panels of Fig. 5 are consistent; the paper states its equilibrium assumption and the CFS-YS/DPYS shape difference. Gaps: no replicate or sample count (Topic 3); no uncertainty on the DOS scale (Topic 2); no charge or dose for the irradiation (Topic 4); no test for substrate or secondary-electron contributions (Topic 1); no direct evidence for the water explanation (Topic 5); an uncontrolled input choice and rescaling in the simulation (Topic 6); data and code on request only (Topic 7). Details are in `05_methods.md`.

## 8. What would settle the open questions

The smallest set that resolves the Major findings is marked ★.

1. ★ Surface potential or retained charge after irradiation; a no-bias or blocked-beam control; a time series of an annealed film without irradiation (I-2).
2. ★ A propagated uncertainty of the DOS stitching and an independent absolute calibration (I-1).
3. ★ The simulation repeated with the annealed, 100 V and pristine spectra and no rescaling; data for metals with φ > 5.5 eV (I-3).
4. ★ Contact charging of the same films before and after annealing and re-hydration, compared with each prediction (I-4).
5. Films of 20, 50 and 100 nm and a second photon energy for the HS-UPS peak (substrate and secondary-electron contributions; Topic 1).
6. At least three independent films per condition with the order and timing of treatments (Topic 3).
7. A hydroxyl or water measurement and re-hydration of the annealed film (D-03).
8. Particles of two or three diameters (B-05).
9. Deposition of the raw spectra, the digitised Ohta curve and the simulation script (Topic 7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: "directly ... determined the in-gap DOS" (occupied states observed by CFS-YS and HS-UPS) | established |
| A-07: "quantitatively determined the in-gap DOS" | established in part (shape and ratios; the absolute scale has no stated uncertainty) |
| B-01: "Weak occupied states were observed within the band gap" | established |
| C-01: increase after 100 V irradiation over 2–5 eV | established |
| C-03: "electron-trapping states are distributed over a broad energy range" | established in part (increase shown; trapped-charge origin and trap distribution not shown) |
| D-01: annealing shifts the onset and raises the DOS | established |
| D-02: trapped-electron density nearly two orders higher in the annealed sample | established (as a ratio of the irradiation-induced increase in one pair of runs) |
| E-02: simulations "approximately reproduced the previously reported charging behavior" | established in part (one factor of seven, one side of the neutral level, input-dependent) |
| E-05: "accumulated charge was concentrated near the surface" | established (for the input spectrum the paper chose; it follows from screening in a uniform DOS, and its dependence on the input is under I-3) |
| F-02: in-gap states "mediate electron transfer during CE" | established in part (states exist; mediation not tested) |
| F-03: "experimental support for the electron-transfer model" | established in part (consistent with, not discriminating for, the model) |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | photoemission spectroscopy, the standard technique for probing the DOS of materials, is… | 1 | Supported | none | Medium |
| A-02 | Low-energy photons suppress sample charging and photoinduced damage by substantially reducing primary… | 2 | Cannot Evaluate | Minor | Low |
| A-03 | HS-UPS suppressed sample charging even for the 100-nm-thick film and clearly detected… | 2 | Partially Supported | Minor | Medium |
| A-04 | detects weak spectral features with a higher signal-to-noise ratio than HS-UPS | 1 | Cannot Evaluate | Minor | Low |
| A-05 | CFS-YS determines the absolute energies of these states relative to the vacuum… | 2 | Partially Supported | Minor | Medium |
| A-06 | directly ... determined the in-gap DOS of amorphous SiO₂ using constant-final-state photoelectron… | 2 | Supported | none | Medium |
| A-07 | quantitatively determined the in-gap DOS of amorphous SiO₂ | 2 | Partially Supported | Major | Medium |
| A-08 | The CFS-YS detection limit was approximately two and four orders of magnitude… | 1 | Partially Supported | Minor | Medium |
| B-01 | Weak occupied states were observed within the band gap | 2 | Supported | none | Medium |
| B-02 | weak occupied states appeared at an onset energy of approximately 4 eV… | 1 | Partially Supported | Minor | Medium |
| B-03 | This distribution was resolved over a dynamic range of approximately seven orders… | 1 | Supported | none | Medium |
| B-04 | The particles have a high surface-to-bulk ratio and exhibit a higher in-gap… | 1 | Supported | none | Medium |
| B-05 | indicating a substantial surface contribution to the observed in-gap states | 2 | Partially Supported | Minor | Medium |
| B-06 | the onset lies above the substrate Fermi level, suggesting that the sample… | 1 | Partially Supported | Minor | Medium |
| B-07 | The CFS-YS and DPYS spectra differed in overall shape, possibly owing to… | 1 | Supported | none | High |
| C-01 | After electron-beam irradiation at a sample bias of Vₛ = 100 V… | 1 | Supported | none | Medium |
| C-02 | At Vₛ = 200 V (purple), a further increase occurred at binding… | 1 | Supported | none | Medium |
| C-03 | their marked increase after electron injection revealed that electron-trapping states are distributed… | 2 | Partially Supported | Major | Medium |
| C-04 | The increased signal partially decayed over time, consistent with electron detrapping (Figure… | 2 | Partially Supported | Minor | Medium |
| C-05 | The intensity increases after irradiation at 100 V broadly overlapped these reported… | 1 | Partially Supported | Minor | Medium |
| C-06 | the additional intensity at Vₛ = 200 V overlapped the theoretically predicted… | 2 | Partially Supported | Minor | Low |
| C-07 | CFS-YS therefore offer experimental access to these predicted negatively charged defect states. | 2 | Partially Supported | Minor | Medium |
| C-08 | injected electrons can be trapped over a broader energy range within the… | 2 | Partially Supported | Minor | Medium |
| D-01 | After annealing (red), the onset shifted to a lower binding energy, from… | 1 | Supported | none | Medium |
| D-02 | the trapped-electron density, calculated by integrating the irradiation-induced DOS increase over 2–5… | 2 | Supported | none | Medium |
| D-03 | These changes may reflect the removal of physisorbed water and partial surface… | 2 | Partially Supported | Minor | Medium |
| D-04 | This marked increase indicates that annealing-induced surface changes enhance electron trapping and… | 2 | Partially Supported | Minor | Medium |
| E-01 | This treatment enables the charge density to be calculated from the occupied… | 2 | Partially Supported | Minor | Low |
| E-02 | Charging simulations based on the experimentally measured in-gap DOS approximately reproduced the… | 2 | Partially Supported | Major | Medium |
| E-03 | The scaled values (red symbols) agreed reasonably with the simulation, indicating that… | 2 | Partially Supported | Minor | Medium |
| E-04 | The estimated charge penetration depth was approximately 10 nm, consistent with the… | 1 | Partially Supported | Minor | Low |
| E-05 | showed that the accumulated charge was concentrated near the surface | 2 | Supported | none | Low |
| F-01 | The electron-transfer model is widely regarded as a leading explanation for CE. | 1 | Supported | none | Medium |
| F-02 | in-gap states distributed over a broad energy range mediate electron transfer during… | 3 | Partially Supported | Major | Medium |
| F-03 | providing experimental support for the electron-transfer model | 3 | Partially Supported | Major | Medium |
| F-04 | these results indicate that electron transfer during CE proceeds through in-gap states… | 3 | Partially Supported | Major | Medium |
| F-05 | the density of states (DOS) involved in electron transfer has not been… | 2 | Partially Supported | Minor | Medium |
| F-06 | highlight the importance of considering experimentally determined DOS when evaluating proposed electron-transfer… | 1 | Partially Supported | Minor | Medium |
| F-07 | Beyond CE, these insights may help explain other electron-trap-related phenomena, including device… | 1 | Unsupported | Minor | Medium |
| F-08 | However, the simulations assumed thermal equilibrium, whereas actual CE may involve nonequilibrium… | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Zhu, W. Li, L. Ma, X. Xu, J. Luo, Laser Photonics Rev. 18, 2301069 (2024) | abstract | confirmed |
| C-002 | A. Ohta, T. Imagawa, N. Taoka, M. Ikeda, K. Makihara, S. Miyazaki, Jpn. J. Appl. Phys. 60, SAAC02 (2021) | abstract | confirmed |
| C-003 | R. Nakazawa, M. Kitaoka, R. Kaimori, M. Tateno, R. Hoshikawa, Y. Tanaka, H. Ishii, J. Phys. Chem. C 130, 3418 (2026) | abstract | confirmed |
| C-004 | L. Giordano, P. V. Sushko, G. Pacchioni, A. L. Shluger, Phys. Rev. Lett. 99, 136801 (2007) | abstract | confirmed |
| C-005 | A.-M. El-Sayed, M. B. Watkins, A. L. Shluger, V. V. Afanas'ev, Microelectron. Eng. 109, 68 (2013) | abstract | confirmed |
| C-006 | V. V. Afanas'ev, A. Stesmans, Appl. Phys. Lett. 70, 1260 (1997) | abstract | confirmed |
| C-007 | J. Robertson, B. Falabretti, J. Appl. Phys. 100, 014111 (2006) | abstract | confirmed |
| C-008 | T. Sato, H. Kinjo, J. Yamazaki, H. Ishii, Appl. Phys. Express 10, 011602 (2017) | abstract | confirmed |
| C-009 | T. Kunikiyo, K. Ishikawa, Y. Inoue, Y. Kamakura, K. Taniguchi, N. Kotani, J. Appl. Phys. 94, 1096 (2003) | abstract | unverified |
| C-010 | A. Ohta, M. Ikeda, K. Makihara, S. Miyazaki, Microelectron. Eng. 178, 85 (2017) | metadata | unverified |
| C-011 | H. Ishii, S. Masuda, Y. Harada, Surf. Sci. 239, 222 (1990) | metadata | unverified |
| C-012 | A. F. Labadz, J. Lowell, J. Electrostat. 26, 251 (1991) | metadata | unverified |
| C-013 | R. Hoshikawa, Y. Yamaguchi, N. Kubo, M. Yoshizawa, M. Ohara, R. Nakazawa, H. Ishii, TechRxiv (2026) | abstract | corrected |
| C-014 | L. T. Zhuravlev, Colloids Surf. A 173, 1 (2000) | metadata | unverified |
| C-015 | C. Xu et al., Adv. Mater. 30, 1706790 (2018) | metadata | unverified |
| C-016 | L. S. McCarty, G. M. Whitesides, Angew. Chem. Int. Ed. 47, 2188 (2008) | abstract | confirmed |
| C-017 | J. H. Thomas, F. J. Feigl, J. Phys. Chem. Solids 33, 2197 (1972) | metadata | unverified |
| C-018 | M. Oehzelt, N. Koch, G. Heimel, Nat. Commun. 5, 4174 (2014) | metadata | unverified |
| C-019 | Y. Ozawa, Y. Nakayama, S. Machida, H. Kinjo, H. Ishii, J. Electron Spectrosc. Relat. Phenom. 197, 17 (2014) | metadata | unverified |
| C-020 | A. Padovani, D. Z. Gao, A. L. Shluger, L. Larcher, J. Appl. Phys. 121, 155101 (2017) | metadata | unverified |

## Appendix C: Limits of this review

- Full texts were not reached for any outside source: publisher hosts were not reachable from this session (HTTP 403 or DNS failure), the TechRxiv preprint (Ref. 15) was read as a Crossref record with its abstract only, and the abstracts of Refs. 3, 13 and 24 (first read by a fetch sub-agent) were re-opened through OpenAlex and Semantic Scholar in Phase 7.
- Refs. 11, 18 and 26 are the sources the paper's DOS conversion and simulation comparison rest on; they were read as titles and records only, so what they contain (the PYS curve, the MAES spectrum, the eight charging points, the 30-nm limit, the CNL of 5.5 eV from Ref. 25) was checked only through how the paper uses it.
- The raw yield spectra, the digitised Ohta curve and the simulation inputs (ε_r, ρ_CNL) are not available; the simulation was not repeated, and the estimates that rest on σ ∝ D^½ are order-of-magnitude statements with that assumption.
- Values read from figures carry the reading uncertainties given (about ± 0.1 eV and ± 0.15 decade at 300 dpi, a looser ± 0.3 decade for Fig. S1 at 150 dpi).
- The Phase 7 verification was done by a fresh agent (see `07_verification.md`).
