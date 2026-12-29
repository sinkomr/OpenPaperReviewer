# Review of "Recombination of non-equilibrium quasiparticles in disordered superconductors"

| | |
|---|---|
| Paper | arXiv:2612.34893v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial (refs. 37 and 69 not opened) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures single-photon pulses in β-Ta microwave kinetic inductance detectors and finds a fast, then slow, decay. It varies photon wavelength and absorber volume and argues that the shape is not caused by quasiparticles recombining with each other (self-recombination), proposing instead that they relax, localise and recombine at disorder sites. The measurements are informative and the case against the usual uniform-density version of self-recombination is reasonably good. The stronger statements go further than the evidence: the pulse shapes are similar but not identical across photon energy, "any type" of self-recombination is not excluded, the volume experiment does not validate the model, and the localisation picture is untested and, as stated, lacks enough partner quasiparticles.

**In plain language.** A photon hitting a superconductor breaks electron pairs, and the pieces later rejoin. In this material the signal dies away unusually fast at first. The paper shows that the most familiar explanation, the pieces finding each other, is probably not the whole story. It has not yet shown what the true explanation is.

## 2. What the paper establishes

- A strongly non-exponential phase response at all wavelengths and volumes shown (B-01), with pulse heights linear in photon energy to about 4% (checked from the plotted curves, B-04).
- The model with independently estimated parameters does not reproduce the decay (B-02), and forcing it with unphysical parameters does not either (B-03). The uniform-density formula fails too (A-04).
- β-Ta quasiparticle distributions should stay non-uniform for a long time (A-05).
- The amplitude response lacks the slow tail at low temperature and read power (D-06), and read-out feedback is an unlikely cause of the phase tail there (D-07).
- Resolving power of about 7 to 20, with noise and intrinsic contributions separated (E-02); no counter-example to the priority statement was found in a limited search (E-03).
- The extraction procedure is described in repeatable detail (A-07), and a premise on dissipation matches the cited abstract (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Shape independence and the exclusion of self-recombination are stated too strongly (B-05, B-06, B-07)

No normalised comparison is shown. Curves read from the PDF of Fig. 3(b) and normalised to their peaks agree at 0 and 20 µs, but between 35 and 100 µs they are ordered by photon energy and differ by up to about 28% (75–100 µs: 0.0071 at 402 nm, 0.0090 at 1545 nm). At 5 µs the order is reversed (0.31 against 0.27). This still argues against a dominant pairwise term, but not for exact independence. The step to "any type of self-recombination" also assumes that local density grows with photon energy. Recombination within dense regions whose number, not density, grows with energy would give linear heights and a fixed shape; nothing shown excludes it. The established statement is that uniform or single-hot-spot self-recombination with the estimated parameters is not the main cause at large volume. It would be settled by normalised overlays with uncertainties, a four-wavelength series on the smallest device and simulations with clustered initial conditions.

#### I-2: The volume experiment does not show what it is used to show (C-01, C-03)

The smallest device (1.4 µm³) does decay fastest, and the initial decay time falls steadily with volume (about 3.4, 3.2, 2.7, 2.0 µs, read from Fig. 4(b)). At later times the ordering fails: after normalisation the 11.5 µm³ curve lies below the 2.4 µm³ curve. Each volume is one device at one wavelength, so the dependence on excitation that would identify self-recombination is not tested, and NbTiN barriers could act in other ways. The model misses the data at every volume, so the conclusion that the model and its parameters are validated does not follow. Only the direction of one trend agrees. The volume is also labelled 2.4 µm³ in Fig. 4(b) and 3.36 µm³ in Fig. 4(a).

#### I-3: The proposed mechanism is untested and short of partners (D-01, D-02)

The localisation picture is offered as a hypothesis, and the paper notes that it does not readily explain the amplitude response. Its step "recombine rapidly with an equilibrium (i.e., localized [18]) quasiparticle" conflicts with the paper's own densities: 10 µm⁻³ at 120 mK and about 10⁻²⁷ µm⁻³ at 20 mK, against roughly 10² µm⁻³ created by a photon. Unless a much larger non-equilibrium background exists, which is not shown, most excess quasiparticles have no resident partner, and recombination among themselves would again depend on their number. A measured background density, or pulses against a controlled background or disorder level, would decide.

#### I-4: The tail is not tied to the equilibrium measurement where the data were taken (B-09, D-05)

Section V says the fluctuation and tail times are equivalent. Appendix A says they agree above 130 mK and that below it the tail is much longer for an unclear reason. In Fig. A1 at 120 mK the tail is about 75 to 110 µs and the fluctuation time about 20 µs. The pulse data discussed were taken at 20 and 120 mK.

![Relaxation times against temperature](figures/fig_A1.png)

*Orange triangles (pulse tail) leave the grey squares (fluctuations) below about 140 mK and level off. Part of Fig. A1 of de Rooij et al., arXiv:2612.34893v1; cropped.*

#### I-5: The design trade-off is not isolated to disorder (E-04)

Only one disordered film is measured; the comparison is with Al, which differs in material, critical temperature and phonon trapping; absorption efficiency is not measured. For this β-Ta film the fast decay does lower signal to noise. Films of one material at several resistivities would test the trade-off.

## 4. Minor and cosmetic points

- A-02: equal volume, T/Tc and energy do not imply equal Al and β-Ta shapes; material constants differ.
- A-03: δnqp(0) recomputes to about 230 µm⁻³, not 380 (380 corresponds to ηpb = 1); n0qp = 160 µm⁻³ does not follow from the stated R and τtail. The argument survives.
- A-06: the thickness diffusion time is about 60 ps, not 3.3 fs.
- B-04: absolute efficiency has no uncertainty budget; Appendix D uses a large hot-phonon variance with zero mean loss.
- B-08: only 673 nm at 20 mK is shown for membrane against substrate; curves differ by about 30% at 50 µs; legend and caption swap line styles; "orange curve" should be the green one.
- B-10: tail times below 100 mK read about 95–190 µs and differ between read powers.
- C-02: no Dqp sweep supports the order-of-magnitude bound.
- D-03: 8 µs corresponds to a chosen energy of 1.18Δ0; the quoted average 1.12Δ0 gives about 24 µs (scattering formula recalled; ref. 37 unverified).
- D-04: 1.03Δ0 is above the gap and far from the quoted disorder scale.
- D-08: the transition at τtail is a definition, not an observation.
- D-09: ref. 69 is, by its title, a paper on tantalum film structure, not on Shockley–Read–Hall recombination (record only; unverified).
- D-10: the rejection of the TiN analysis is not tested on TiN.
- E-01: "typical MKIDs" rests on one film.
- Fig. 1(b) is called the substrate device while Fig. 3 says its membrane device is the same MKID; Fig. 3's legend says Eq. (2) where the caption says Eq. (3); text references to Fig. 3 panels are shifted.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs. 33, 23, 20, 22 and 9 (abstract) support their use. Ref. 18 supports the equilibrium mechanism, not its extension to the photon-generated population or to lower temperatures. Ref. 35, read in its arXiv version, supports the description in substance; it says the diffusion coefficient is about two orders below the estimate where the paper says three. Ref. 69 could not be read (unverified) and its title points elsewhere. Ref. 37 was not opened.

## 7. Methods

Pulse extraction is clearly described; counts and uncertainties are missing. Shape statements need normalised overlays. The model uses independent parameters but has no sweeps. Read-power controls are informative; the phonon-trapping control shows one condition. Several derived numbers and labels need correction. A data and script deposit is stated; it was not opened.

## 8. What would settle the open questions

Smallest set for the main issues first:

1. Four-wavelength pulses on the 1.4 µm³ device, normalised, with uncertainties.
2. Normalised overlays of the existing large-volume data, and simulations with clustered or energy-dependent initial conditions.
3. A measurement or bound of the background quasiparticle density at 20 mK.
4. Fluctuation or small-signal relaxation data at the pulse temperatures.
5. Quantitative fits with a Dqp sweep.
6. Films of differing disorder for the trade-off.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: strong non-exponential decay | established |
| B-05: shape independent of photon energy | established in part |
| B-06: not self-recombination, another mechanism | established in part |
| B-07: any type of self-recombination excluded | established in part |
| C-01: self-recombination induced at small volume | established in part |
| D-01: localisation hypothesis | established in part (as a candidate only) |
| E-04: trade-off set by disorder | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Excess loss blamed on quasiparticles | 1 | Supported | none | Medium |
| A-02 | Simple picture would give Al and β-Ta the same pulse shape | 2 | Unsupported | Minor | Medium |
| A-03 | Quasiparticle densities that self-recombination would imply | 1 | Contradicted | Minor | High |
| A-04 | The simple self-recombination formula does not fit the decay | 2 | Supported | none | High |
| A-05 | Slow diffusion makes the β-Ta distribution non-uniform | 1 | Supported | none | Medium |
| A-06 | Diffusion across width and thickness can be neglected | 1 | Contradicted | Cosmetic | High |
| A-07 | Pulse extraction, selection and averaging | 1 | Supported | none | Medium |
| B-01 | Strong non-exponential single-photon decay in β-Ta | 2 | Supported | none | High |
| B-02 | Model with estimated parameters predicts a near-exponential decay | 2 | Supported | none | Medium |
| B-03 | Tuned parameters still fail and are unphysical | 2 | Supported | none | Medium |
| B-04 | Pulse heights imply ηpb = 0.59 and no major hot-phonon loss | 2 | Partially Supported | Minor | Medium |
| B-05 | Pulse shape independent of photon energy | 2 | Partially Supported | Major | Medium |
| B-06 | The non-exponential decay is not self-recombination | 3 | Partially Supported | Major | Medium |
| B-07 | Any type of self-recombination is excluded | 3 | Partially Supported | Major | Medium |
| B-08 | Membrane and substrate give the same response | 2 | Partially Supported | Minor | Medium |
| B-09 | Tail time and fluctuation time are equivalent | 2 | Contradicted | Major | High |
| B-10 | Tail time saturates at about 100 µs for all read-out powers | 1 | Contradicted | Minor | High |
| C-01 | Self-recombination induced at the smallest volumes | 2 | Partially Supported | Major | Medium |
| C-02 | Diffusion constant agrees with Eq. (5) within an order of magnitude | 2 | Unsupported | Minor | Medium |
| C-03 | The model and its parameters are validated | 2 | Unsupported | Major | High |
| D-01 | Hypothesis: relaxation, localisation and fast on-site recombination | 3 | Partially Supported | Major | Medium |
| D-02 | Recombination is with resident quasiparticles | 3 | Unsupported | Major | Medium |
| D-03 | Relaxation times match the decay | 2 | Partially Supported | Minor | Medium |
| D-04 | After one emission the quasiparticle is likely to localise | 3 | Unsupported | Minor | Medium |
| D-05 | Tail: delocalisation by phonon absorption limits recombination | 2 | Partially Supported | Major | High |
| D-06 | No slow tail in the amplitude response at low temperature and power | 1 | Supported | none | High |
| D-07 | Read-out feedback does not explain the low-power tail | 2 | Supported | none | Medium |
| D-08 | Initial decay hands over to the tail after about τtail | 2 | Unsupported | Minor | High |
| D-09 | Analogy with Shockley–Read–Hall recombination | 1 | Partially Supported | Cosmetic | Medium |
| D-10 | Earlier TiN localisation analysis is rejected | 2 | Partially Supported | Minor | Medium |
| E-01 | Disorder does not induce self-recombination in typical MKIDs | 2 | Partially Supported | Minor | Medium |
| E-02 | Resolving power 7–20, limited by signal to noise at long wavelength | 2 | Supported | none | Medium |
| E-03 | No other disordered-absorber MKID with R above 10 | 2 | Supported | none | Low |
| E-04 | Disorder sets a trade-off between signal to noise and absorption | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | de Rooij et al., Nat. Commun. 16, 8465 (2025); arXiv:2410.18802 | full_text | corrected |
| C-002 | Hu et al., arXiv:2404.10785 | full_text | confirmed |
| C-003 | Gao et al., arXiv:1208.0871 | full_text | confirmed |
| C-004 | Zobrist et al., arXiv:2204.13669 | full_text | confirmed |
| C-005 | de Visser et al., arXiv:2103.06723 | full_text | confirmed |
| C-006 | Zobrist et al., arXiv:1911.06434 | full_text | confirmed |
| C-007 | Read and Altman, doi:10.1063/1.1754294 | metadata | unverified |
| C-008 | Charpentier et al., Sci. Adv. 12, eaed3922 (2026); arXiv:2507.08953 | abstract | confirmed |
| C-009 | Kaplan et al., doi:10.1103/PhysRevB.14.4854 | none | unverified |

## Appendix C: Limits of this review

- The Zenodo deposit could not be opened (host not reachable), so no data or code were re-analysed.
- Curve values come from the vector paths of the published figures (and by eye for Fig. A1); plotted traces may be simplified by the plotting software, and they carry noise with no stated uncertainty.
- The model was not re-solved. Scattering times were recomputed from a formula recalled from ref. 37, which was not opened.
- Ref. 35 was read only in its arXiv version.
- The search for counter-examples to the priority statement covered arXiv titles only.
