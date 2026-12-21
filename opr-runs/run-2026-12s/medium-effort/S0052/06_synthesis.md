# Review of "Resonantly Enhanced Phonon Transport by Magnon Pumping in a Ferromagnetic/Piezoelectric Bilayer"

| | |
|---|---|
| Paper | arXiv:2609.27101v1 (cond-mat.mes-hall), submitted 22 Sep 2026 |
| Notices on the paper | none found on the arXiv listing (opened 2026-12-19); no ancillary files |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports one Co(60 nm)/128° YX LiNbO3 SAW delay-line device and one bare reference device. At the 11th SAW harmonic (≈3.52 GHz) the gated transmission S21 of the bilayer has a narrow positive peak (3.8 ± 0.1 dB, ≈12 Oe wide) at 220 Oe, which coincides with the Kittel field of the film (221.9 Oe from the paper's own fit); the bare device shows no field dependence; the 7th and 9th harmonics show nothing in the scanned windows. From this the authors conclude that magnon pumping gives a first-observed, FMR-selective, solely phonon–magnon "enhancement of phonon transport" and an "efficient" magnon-to-phonon energy transfer. What holds is the observation: a field-dependent peak at the Kittel field exists only with Co present. What does not hold is the interpretation. The paper's own Kittel parameters put the 7th and 9th harmonics' resonances at ≈92 and ≈152 Oe, inside the plotted windows where nothing is seen; the stated 145 ns gate cannot contain the acoustic arrival of the stated 4.2 mm line (≈0.8–1.1 µs); the peak is about ten times narrower than the film's own FMR line; no field-angle dependence or phase is shown; the two prior SAW-FMR studies opened for this review report attenuation at resonance, and one of them also reports transmission peaks near FMR that the paper does not mention; and no energy-transfer measurement or magnon source exists. The most important single reason is that the acoustic, magnetoelastic origin of the peak is not established against electromagnetic coupling through the film.

**In plain language.** The authors send sound waves along a chip coated with a cobalt film and see a small bump in the transmitted signal at one magnetic field, where the cobalt's magnetic resonance is expected. That bump is real in their data. But they do not show that the bump comes from the sound wave rather than from stray microwaves, two of their own other measurements go against their explanation, and the same kind of experiment was earlier reported to mostly reduce the transmitted sound, with some peaks also seen in one earlier study. The claims about being the first, and about a new, efficient way to move energy from magnetism to sound, are not supported.

## 2. What the paper establishes

- A-01, C-02, C-03, D-01, D-02 (Supported): a Co film was sputtered on the substrate; the bare LiNbO3 device shows no field dependence over the scanned range; a narrow positive peak in the gated 11th-harmonic S21 of the Co device appears at 220 ± 2 Oe, equal to the Kittel field for 3.52 GHz (221.9 Oe) within the reading uncertainty; the 7th-harmonic trace is flat in its window. These are observations of one device pair, reported without repeats or uncertainties.
- The Kittel curve with γ = 2.8 GHz/kOe and 4πMeff = 6.9 kOe reproduces the five FMR points of Fig. 2b to within 0.1 GHz (recomputed, B-03), and I recomputed that it gives 220 Oe at 3.52 GHz.
- Conventional FMR and SAW data were taken on the same film, and the SAW-FMR coincidence is independent of the fitting of the SAW data (the Kittel curve was determined from Fig. 2 first), which is a sound design choice.

## 3. Main problems

### 3.1 Critical

None. The one finding that was rated Critical in the draft (the energy-transfer claim, E-06) was lowered to Major in Phase 7 (see 07_verification.md, section 5): its draft basis, that both prior studies report the opposite sign, was wrong for [C-002], and a narrower form of the claim survives.

### 3.2 Major

#### I-1: No energy transfer from magnons to phonons is shown (E-06, E-04)

The paper contains no power balance, no conversion efficiency and no independent source of magnons: the SAW is the only drive of the magnetization (E-03), so the title's "magnon pumping" has no pump in the experiment. Fig. 3a shows the bilayer rising from ≈10.5 dB to ≈12 ± 1 dB on resonance, a change in the transmitted SAW, not a measurement of energy flowing from magnons to phonons. For a linear passive film the net transmission at resonance cannot exceed its off-resonance value unless a second path interferes or the film adds gain (derivation and assumptions in E-04); the paper shows neither the phase nor a power dependence that would tell which. The literature is mixed rather than opposite: [C-001] reports attenuation at resonance ("In resonance, the SAW transmission is attenuated"), [C-002] reports absorption dips and also transmission peaks at θ = 60° that it models as phonon generation, and the paper discusses neither. The narrower statement that stands: a positive peak in gated S21 at the Kittel field, possibly a back-conversion of magnetization dynamics into the SAW as modelled in [C-002]; "efficient" and "energy transfer" are not shown. What would resolve it: independent microwave drive of FMR with detection of the SAW generated, and S21 amplitude and phase vs field, with a power balance.

#### I-2: The acoustic, magnetoelastic origin of the peak is not established (A-05, E-01, E-02, E-05)

(a) The gate (145 ± 22.5 ns, p. 3) corresponds to a path of 0.57 mm at 3.912 km/s; the stated 4.2 mm line needs 0.8–1.1 µs (A-05); no time-domain trace is shown; the stated geometry is itself inconsistent (4 mm film plus two 1 mm gaps against a 4.2 mm line, A-03) and the harmonics imply 5.1 km/s, not a Rayleigh wave (A-04). (b) The Co-free control cannot exclude electromagnetic coupling through the Co film, which is just as localized in field at the same frequency: Fig. 2a is itself an electromagnetically driven resonance at 220 Oe (E-01, E-02). (c) The field-angle dependence that [C-001] gives as the fingerprint of acoustic FMR is not shown and θ is never stated. (d) The peak is ≈12 ± 3 Oe wide, the film's FMR line ≈130 ± 30 Oe, a ratio of ≈10 (6–17) that is not explained (E-05). The narrower statement that stands: a narrow positive peak in gated S21 coincides with the Co Kittel field at 3.52 GHz. Resolution: time-domain trace with the pulse inside the gate, angle dependence, the S21 phase, and a device on a non-piezoelectric substrate.

#### I-3: The harmonic selectivity is contradicted by the paper's own Kittel fields (D-03, D-04)

With the paper's fit (γ = 2.8 GHz/kOe, 4πMeff = 6.9 kOe) the 7th (2.25 ± 0.05 GHz) and 9th (2.90 ± 0.05 GHz) harmonics resonate at 92 ± 4 and 152 ± 5 Oe. The 7th and 9th windows in Fig. 4 (≈30–120 and 120–175 Oe) contain these fields, and the figure's own dashed arrows are drawn there. The text (p. 9) and caption nevertheless say these harmonics "remain outside the resonance condition". So frequency selectivity is not explained by the FMR condition; [C-002] reports coupling at 2.24 and 3.56 GHz of one device. The narrower statement that stands: only the 11th harmonic shows a peak. Resolution: sweep each harmonic over a common wide field range, with raw S21 and the angle dependence.

#### I-4: Novelty and significance claims ignore directly relevant prior work (F-01, F-02, F-03)

Ref. [12] (opened, [C-002]) studies "the phonon transmission in LiNbO3 manipulated by the dynamic magnetization in a Ni thin film" and reports "dips and peaks in the transmission power", the peaks being an increase of SAW transmission near FMR at θ = 60°; [C-001] measures SAW magneto-transmission in Ni/LiNbO3 (attenuation). The paper cites [12] only for spin pumping in paramagnetic/ferromagnetic heterostructures and asserts "Unlike previous studies" (F-02). "First observation" is therefore contradicted by the work the paper itself cites, and holds only as the observation of a peak in a Co device (F-01), "new paradigm" is not supported (F-03), and the observation itself is not shown to be an acoustic enhancement (I-2). The narrower statement: FMR of an adjacent film modulates SAW transmission, as already reported, and a positive peak at the Kittel field is seen in this Co device. Resolution: discuss [1] and [12] and explain how this peak differs from the peaks and dips in [12].

## 4. Minor and cosmetic points

- A-02: the benefit of 600 K deposition on linewidth is asserted, not shown.
- A-03: the film and delay-line dimensions are inconsistent (≈6 mm needed vs 4.2 mm stated).
- A-04: the harmonic comb implies v ≈ 5.1 km/s; S21 is plotted in positive dB (0–16 dB); the 11th-harmonic level is ≈7.8 dB in Fig. 1b and ≈10.4 dB in Fig. 3b.
- B-01, B-02: "homogeneous response" and "relatively narrow linewidth" are not backed by a number (the width reads ≈130 Oe).
- B-03: no uncertainty on 4πMeff; γ is fixed at 2.8 GHz/kOe; 6.9 kG is low against the saturation induction of Co (recalled, unverified); Fig. 2b's y axis is labelled "FMR Signal (a. u.)" but is a frequency.
- C-01, C-04: Fig. 3 is a 3D plot that cannot show the agreement quantitatively; the plotted ΔS21 (0 dB floor, positive only) is not a log of a difference of linear coefficients, and any absorption would be invisible.
- D-05: selectivity among three harmonics rules out only a harmonic-independent background; the bare device already shows no field dependence (rated Minor in Phase 7).
- E-03: the SAW-drive mechanism is established for Ni/LiNbO3 [C-001] but not tested for this film.
- F-04: applications are speculative.
- G-01: [16] (YIG three-magnon, cited for the Kittel formula), [27]–[30] (not measurements of this film) cannot be the source of 4πMeff; [16] = [17] and [23] = [29] are duplicate entries; [25]'s title differs from its Crossref record ("thick" vs "thin" Ni films); the "[1–12]" citation for the dB-to-power identity cites no source for it.
- Data are "available on reasonable request"; no repeats or noise levels.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

[1] (C-001): supports that SAW-driven FMR exists in ferromagnet/LiNbO3; reports attenuation, not enhancement; supplies the angle fingerprint. Supports in part. [12] (C-002): does not support the use the paper cites it for (spin pumping in paramagnetic/ferromagnetic heterostructures); it is prior work on phonon transmission under FMR on LiNbO3, reporting attenuation dips and also transmission peaks. [16], [27]–[30]: records exist, but their titles are on other systems; not opened (unverified, C-003 to C-006). No further references were opened.

## 7. Methods

SAW delay-line gating and geometry: gap (Topic 1). Conventional FMR and Kittel fit: sound as a description of five points, with gaps in uncertainty, linewidth and magnetization (Topic 2). Controls: the substrate control is sound; the control for the headline is missing (Topic 3). Differential processing: not reproducible from the text (Topic 4). Widths of the SAW and FMR resonances: inconsistent (Topic 5). Statistics and availability: single device pair, no repeats (Topic 6). See `05_methods.md`.

## 8. What would settle the open questions

Smallest set that would resolve the Major findings, most decisive first:

1. (Resolves I-1, I-2) Time-domain S21 for both devices with the acoustic pulse inside the gate and the feedthrough outside; the complex S21 (amplitude and phase) vs field at the 11th harmonic.
2. (Resolves I-2) The peak amplitude vs field angle θ at fixed |H|, expecting zero at 0° and 90° for acoustic FMR [C-001].
3. (Resolves I-3) The 7th and 9th harmonics swept over a wide, common field range with their Kittel fields marked.
4. (Resolves I-1) Independent FMR drive and detection of the SAW generated, with a power balance.
5. (Resolves I-2) The same film on a non-piezoelectric substrate; repeat devices; the SAW-driven linewidth against the FMR linewidth.
6. (Resolves I-4) A comparison with [1] and [12], and of the peak here with the dips and peaks of [12].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-04: only the harmonic satisfying the FMR condition produces an enhancement | established in part |
| E-05: enhancement originates solely from phonon–magnetization interaction | established in part |
| E-06: efficient magnon-to-phonon energy transfer | established in part (a peak in S21 only) |
| F-01: first observation of resonantly enhanced phonon transport by magnon pumping | not established as first; a peak at the Kittel field is observed |
| F-03: magnetization dynamics control phonon transport, a new paradigm | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Co film deposition | 1 | Supported | none | Medium |
| A-02 | Warm deposition narrows linewidths | 1 | Unsupported | Minor | Medium |
| A-03 | Delay-line and film geometry | 1 | Contradicted | Minor | Medium |
| A-04 | Harmonic spectrum | 1 | Partially Supported | Minor | Medium |
| A-05 | Time gate | 2 | Contradicted | Major | Medium |
| B-01 | Single resonance peak | 1 | Partially Supported | Minor | Medium |
| B-02 | "Relatively narrow linewidth" | 1 | Unsupported | Minor | Medium |
| B-03 | Kittel fit and 4πMeff | 1 | Partially Supported | Minor | Medium |
| C-01 | Agreement of the transmission maximum with the Kittel curve | 2 | Partially Supported | Minor | Medium |
| C-02 | No field dependence for the bare substrate | 1 | Supported | none | Medium |
| C-03 | The effect needs the Co layer | 1 | Supported | none | Medium |
| C-04 | Differential map definition | 2 | Partially Supported | Minor | Medium |
| D-01 | Seventh harmonic flat | 1 | Supported | none | Medium |
| D-02 | 11th harmonic peak at the Kittel field | 2 | Supported | none | Medium |
| D-03 | Only the 11th harmonic intersects the resonance curve | 2 | Contradicted | Major | High |
| D-04 | Frequency selectivity set by the FMR condition | 2 | Partially Supported | Major | High |
| D-05 | Selectivity excludes a trivial field dependence | 2 | Unsupported | Minor | Medium |
| E-01 | Localization excludes electromagnetic coupling | 2 | Contradicted | Major | High |
| E-02 | Bare-substrate control excludes artifacts and crosstalk | 2 | Unsupported | Major | High |
| E-03 | SAW strain drives FMR | 1 | Partially Supported | Minor | Medium |
| E-04 | Magnetization transfers energy back to the SAW | 3 | Unsupported | Major | Medium |
| E-05 | Enhancement originates solely from phonon–magnetization interaction | 3 | Partially Supported | Major | Medium |
| E-06 | Efficient magnon-to-phonon energy transfer | 3 | Partially Supported | Major | Medium |
| F-01 | First observation | 3 | Partially Supported | Major | Medium |
| F-02 | "Unlike previous studies" | 2 | Contradicted | Major | Medium |
| F-03 | New paradigm for controlling phonon transport | 2 | Partially Supported | Major | Medium |
| F-04 | Prospective applications | 1 | Unsupported | Minor | High |
| G-01 | Sources for the Kittel equation and 4πMeff | 1 | Unsupported | Minor | Low |
## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Weiler et al., Phys. Rev. Lett. 106, 117601 (2011) (arXiv:1009.5798v2) | full_text | confirmed |
| C-002 | C. Zhao et al., Phys. Rev. Applied 13, 054032 (2020) (arXiv:1910.08148v1) | full_text | confirmed |
| C-003 | R. O. Cunha et al., Appl. Phys. Lett. 106, 192403 (2015), the paper's [16] | metadata | unverified |
| C-004 | R. McCurrie, Nature 216, 149 (1967), the paper's [27] | metadata | unverified |
| C-005 | O. Mosendz et al., Phys. Rev. Lett. 104, 046601 (2010), the paper's [28] | metadata | unverified |
| C-006 | W. W. G. Silva et al., Adv. Mater. Interfaces 10, 2202143 (2023), the paper's [23] and [29] | metadata | unverified |

## Appendix C: Limits of this review

- References [16], [27]–[30] and all other background references were checked at record level only (Crossref); their content was not read, so the statements about them (G-01, F-02) rest on titles and topics and are marked unverified. [5], [9], [15], [17], [30] records were not retrieved.
- Values read from Figs. 2–4 carry the reading uncertainties given in `00_extraction.md`; Fig. 3 is a 3D plot and its values are the least certain (±1 dB).
- The saturation induction of Co (≈17–18 kG) is recalled and not opened; it enters only a Minor point (B-03).
- No supplementary material, raw data or time-domain trace exists to check the gate or the baselines (A-05, C-04).
- Whether further work reports an enhancement of SAW transmission at FMR was not searched; F-01 rests on [C-001] and [C-002] only. [25] in the paper's list ("Generation and attenuation of phonons at ferromagnetic resonance in thin Ni films") was not opened.
