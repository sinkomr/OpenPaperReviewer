# Review of "Interaction and confinement effects for a 6Li2 condensate in a shaken lattice"

| | |
|---|---|
| Paper | arXiv:2611.27849v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a 6Li2 molecular condensate in a shaken lattice keeps its two-cluster momentum splitting for about 10 ms, against 2 ms before; that tighter confinement adds population at the Brillouin zone edge; and that the splitting is lost as the magnetic field approaches the Feshbach resonance. The long-lived splitting and the change of the momentum distribution with trap setting and with field are visible in the images. Several readings of those images go further than they allow. No claim found here fails outright at the headline level, but most headline claims hold only in a narrower form. The most consequential reason is that the field dependence is read from clouds released at the field under study, where collisions during expansion could by themselves remove two counter-moving peaks, and no measurement separates this from a change inside the lattice.

**In plain language.** The experimenters made a very cold gas of molecules split into two groups moving in opposite directions and kept the split much longer than before. When they made the molecules interact strongly, the split disappeared from their pictures. The pictures cannot yet tell whether the split was destroyed in the trap or smeared out by collisions after the trap was switched off. Some other statements, such as an equal division between two energy bands, have not been measured.

## 2. What the paper establishes

- The central splitting is visible up to 10 ms of shaking (A-07), with motion along the lattice axis (A-03). The earlier baseline of about 2 ms is as quoted (A-01).
- The long-time momentum distribution differs clearly between the two trap settings (B-01).
- Shaking-frequency spectroscopy shows population near the zone edge for the tighter trap (C-01); the calculated crossing frequencies are reproduced (C-04), and the 102 Hz case follows the lowest-band lines (C-03).
- Bragg differential imaging with trajectory fits is a well-constructed way to locate the two clusters; the signs of the fitted offsets and what follows from them hold (D-02, D-04, D-05).
- The scattering lengths and molecular sizes are correct (E-01, E-09), and the interaction field plainly changes the outcome (F-01): in the images the split is gone at 800 G and weaker at 750 G by 10 ms (E-04).
- Good practice shown: all Fig. 7 and Fig. 8 images are taken at one field; raw and difference images are shown for the spectroscopy and Bragg methods; the fit uncertainties are given; the round-trip field sequence is a sensible test of reversibility.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Field dependence is not separated from what happens during expansion (E-07, E-08)

Every cloud starts its flight at the field under study (the ramp to the imaging field comes about 3 ms later). Two clusters that still overlap (D-05) then pass through each other with a scattering length that grows from about 490 to 6500 Bohr radii. A reviewer estimate (Thomas-Fermi density, 9000 condensed molecules, one cluster's share of the density over one cloud radius) gives a collision opacity of about 0.2 at 650 G, 0.7 at 700 G, 2 at 750 G and above 10 at 800 G. These are order-of-magnitude values: thermal fraction, lattice compression and cluster separation are not included, and the split still seen at 750 G at 6 and 8 ms suggests they are high there. For strongly interacting 6Li2 expanding from a lattice of the same spacing, collisions were reported to give a diffuse cloud, and a fast field ramp was used to recover the peaks [C-002].

The paper says of Fig. 8 that "both clouds expand and imaged at the same field" (p. 11). Its Conclusion also says the second cloud returns to 650 G "before releasing", so its early expansion, when it is densest, would be at 650 G, and the comparison fits an expansion effect too. The timing of the return ramp is not stated; if it preceded release, this explanation would be much weakened.

The paper's suggested mechanism, averaging of the lattice over a large molecule, is offered without a test. A simple estimate scales the lattice amplitude by 0.92 at 750 G and 0.61 at 800 G, and a Floquet calculation at the final drive frequency still gives a double well at 800 G (barrier 0.34 against 0.39 recoil energies). This estimate ignores many-body effects. The conclusion itself calls the mechanism open.

**Would resolve it:** hold at 800 G, then ramp quickly to 650 G at release. A returning split would place the effect in the expansion.

#### I-2: The heating control tests a different sequence (E-06)

Fig. 8 shakes at 800 G for 0.4 ms. Fig. 7 shakes at 650 G, ramps up over up to 5.3 ms and then holds at the target field (from 0.3 ms to several ms), so heating and loss near resonance can accumulate, during the ramp as well as the hold. Time between shaking and release is not given for Fig. 8, and temperature rests on one width per case. What stands: a cloud heated by shaking at 800 G can still show a split when released after returning to 650 G. **Would resolve it:** the same round trip inserted into the Fig. 7 sequence, with matched total time and measured number and width.

#### I-3: The zone-edge "peak" is a shoulder, and its cause is not isolated (B-02, B-03)

No line profile is shown. Profiles made from Fig. 2(b) show a plateau or a bump of order 10% or less at the zone edge at 6–10 ms, not a clear maximum, although the excess over the weaker trap is plain. The trap setting changes the confinement along both z and x, the density and the depth together, so "confinement along the lattice direction" is not isolated, and equilibrium is not demonstrated.

![Momentum profiles from Fig. 2 at 6, 8 and 10 ms for both traps](figures/fig2_profiles.png)

*What to look at: the behaviour at the dotted line (zone edge), right column against left. Redrawn from Fig. 2 of Lee et al., arXiv:2611.27849v1; colours converted to optical density, central 91 rows averaged, lightly smoothed, positive and negative momenta overlaid.*

**Would resolve it:** averaged profiles with errors, and a change of z confinement at fixed depth and density.

#### I-4: "Roughly equal" band occupation is not measured (C-02)

No band fraction is fitted. The pulse resolution (about 9 kHz) is close to the 14 kHz separation of the two resonances, and line strengths are not given. The body text offers equal occupation only as one of two possibilities ("and/or"); the abstract states it as a result. The map does support a contribution from both bands near the edge. **Would resolve it:** a fit with computed line strengths and lineshape.

#### I-5: The gain in lifetime is not traced to the two named changes (A-04, A-05, A-08)

No measurement compares single-stage and two-stage shaking at matched times, or old and new alignment. No oscillation or atom-loss data are shown. The earlier experiment [C-001] also used a much tighter trap (810 Hz in y and (210, 500) Hz, against 204, 47 and 203 Hz here) and a deeper lattice (2.8 against 1.9 recoil energies); lower density alone could lengthen the lifetime. The fitted final momentum matches the 54 kHz minimum in the 203 Hz trap (0.214 against about 0.205) but not in the 102 Hz trap (0.336). "Counterdiabatic" normally means an added compensating term [C-006]; what is shown is a timed frequency step. **Would resolve it:** matched ablations.

#### I-6: The sequences are not shown to control the degree of overlap (D-06)

The fitted |d| values, 7.8 ± 0.4, 10.0 ± 2.1 and 7.4 ± 1.0 um, agree within about one standard error. Only the sign differs, which says which side each cluster is on. The sequences also differ in duration. **Would resolve it:** d and cloud widths against shaking time for both sequences.

## 4. Minor and cosmetic points

- E-02: the split at 750 G is not faint at 6 ms. Central-dip depths in row-averaged profiles of Fig. 7(b) at 650/700/750/800 G are 0.34/0.31/0.26/0.15 at 6 ms, 0.28/0.43/0.36/0.14 at 8 ms and, at 10 ms, 0.48/0.41/0.26 with no visible split at 800 G (single images; about ±0.1 with the choice of rows and smoothing). The paper's trend survives on the 10 ms row and at 800 G.
- B-06: the standing-wave mechanism, offered as one of two possibilities, puts population at 3k*. The Bragg fits give 3k* = 0.64 hbar kL for the 203 Hz trap, where the edge feature appears, and 1.01 for the 102 Hz trap, where it does not; peak positions in the longer-flight images (about 0.3–0.4 hbar kL) do not separate the two traps either. The paper should say so. Moving k* with the drive frequency would test it.
- A-06: survival to 12 ms is stated but no data beyond 10 ms are shown.
- A-09: the 7 ms scale bars (172 um per hbar kL) are 0.79 of free flight (218 um); state the calibration and any potential during flight.
- B-05: the uncertainty principle gives a width of about 0.06 hbar kL, far below what is seen.
- B-07: no data show survival peaking where 3k* meets the zone edge.
- C-05: the edge signal is above half its peak from about 102 to 132 kHz and weak towards 140 kHz.
- C-06: unresolved resonances do not show that the non-interacting band description fails.
- C-07: the data exclude band-1 relaxation as the only source, not as a contributor.
- D-01: "far more tightly" is not quantified.
- D-03: an in-situ density image cannot by itself label domains by momentum.
- E-03: at 700 and 750 G strong outer lobes appear near 1.2 hbar kL, which the text does not discuss.
- E-05: the round trip does not control for the extra evolution time.
- F-02: the split is no longer seen in images released at 800 G, so the outlook toward the crossover is untested.
- Cosmetic: the Fig. 8 caption says profiles are averaged along x, the imaging direction; Fig. 6 labels the lattice axis x although the text calls it z; Fig. 4's horizontal axis above 1 is not the quasimomentum and needs explanation. Typos: "evolves pass", "it's right", "from a interference".

![Row-averaged profiles of the twelve Fig. 7(b) panels](figures/fig7_profiles.png)

*What to look at (E-02): the central dip is present at 750 G (third column, upper two rows). Redrawn from Fig. 7(b) of Lee et al., arXiv:2611.27849v1; panel colours converted to optical density with the colour bar, central 91 rows averaged, lightly smoothed, momentum zero set by mirror symmetry.*

## 6. References

[32], [21], [17] and [35] support their use. [33] supports the principle of quasimomentum-selective modulation spectroscopy, but with a different drive and a pulse ten times longer, not a band-fraction reading. All 35 reference records checked exist as cited, on DOIs looked up by this review. Not cited and relevant: Chin et al., Nature 443, 961 (2006) on washout of momentum peaks by collisions during expansion [C-002].

## 7. Methods

Sound: one imaging field; calculated crossings that reproduce; differential Bragg imaging with stated fit errors; a single-stage case shown as a contrast. Gaps: release at the field under test; no repeats or selection rules; no one-factor controls for loading and confinement; a heating control on a different sequence; no band-strength analysis; fit model, pulse parameters and data availability not stated.

## 8. What would settle the open questions

1. Fast field ramp to weak interaction at release, at 750 and 800 G (I-1).
2. Repeat-averaged split contrast and zone-edge profiles with errors, against field and trap (I-3, E-02).
3. The round trip inside the Fig. 7 sequence with number and width (I-2).
4. Single- against two-stage loading at matched time and trap (I-5, I-6).
5. Spectroscopy with a longer pulse or computed line strengths (I-4).
6. Scan of k* against the edge feature (B-06).

There are no Critical findings; items 1 and 2 matter most.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: counterdiabatic multifrequency loading | established in part |
| A-07: splitting kept to about 10 ms | established |
| A-08: two named changes made this possible | established in part |
| B-01: distribution depends on confinement | established |
| B-02: peak at the zone edge | established in part |
| C-01: spectroscopy confirms zone-edge population | established |
| C-02: split roughly equally between two bands | established in part |
| E-04: splitting weakens and disappears with interaction | established (as seen in the images) |
| E-06: heating cannot account for the fading | established in part |
| E-07: field before release decides survival | established in part |
| E-08: molecular size causes the change | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Earlier lifetime | 1 | Supported | none | High |
| A-02 | Sample parameters | 1 | Supported | none | Medium |
| A-03 | Transverse motion suppressed | 1 | Supported | none | Medium |
| A-04 | Two-frequency loading of the minima | 2 | Partially Supported | Major | Medium |
| A-05 | Oscillation and loss suppressed | 2 | Unsupported | Major | High |
| A-06 | Survival to 12 ms | 2 | Unsupported | Minor | High |
| A-07 | Split visible to 10 ms | 2 | Supported | none | Medium |
| A-08 | What made the lifetime possible | 2 | Partially Supported | Major | High |
| A-09 | Release into free space | 1 | Partially Supported | Minor | Medium |
| B-01 | Confinement changes the distribution | 2 | Supported | none | High |
| B-02 | A peak at the zone edge | 2 | Partially Supported | Major | Medium |
| B-03 | Attribution to lattice-direction confinement | 2 | Partially Supported | Major | High |
| B-04 | Second-zone-centre population | 1 | Supported | none | Medium |
| B-05 | Uncertainty-principle width | 1 | Unsupported | Minor | High |
| B-06 | Standing-wave scattering | 2 | Unsupported | Minor | Medium |
| B-07 | Survival where 3k* meets the edge | 2 | Unsupported | Minor | Medium |
| C-01 | Zone-edge population in spectroscopy | 2 | Supported | none | High |
| C-02 | Equal split between two bands | 2 | Partially Supported | Major | High |
| C-03 | 102 Hz occupies one band | 2 | Supported | none | Medium |
| C-04 | Crossing frequencies | 1 | Supported | none | High |
| C-05 | Range of strong edge signal | 2 | Partially Supported | Minor | Medium |
| C-06 | Band picture inadequate | 2 | Unsupported | Minor | Medium |
| C-07 | Not from band-1 relaxation | 2 | Partially Supported | Minor | Medium |
| D-01 | Bragg images constrain trajectories | 1 | Partially Supported | Minor | Medium |
| D-02 | Single-stage clusters cross | 2 | Supported | none | High |
| D-03 | In-situ momentum domains | 2 | Unsupported | Minor | Medium |
| D-04 | Two-stage clusters move apart | 2 | Supported | none | High |
| D-05 | Substantial overlap | 2 | Supported | none | Medium |
| D-06 | Sequence controls overlap | 2 | Unsupported | Major | High |
| E-01 | Scattering lengths | 1 | Supported | none | High |
| E-02 | Split faint at 750 and 800 G | 2 | Partially Supported | Minor | Medium |
| E-03 | Side peaks weaken | 2 | Partially Supported | Minor | Medium |
| E-04 | Bifurcation weakens and disappears | 2 | Supported | none | Medium |
| E-05 | Heated cloud can still split | 2 | Partially Supported | Minor | Medium |
| E-06 | Heating excluded | 2 | Partially Supported | Major | Medium |
| E-07 | Field before release decides survival | 2 | Partially Supported | Major | Medium |
| E-08 | Molecular size as cause | 2 | Partially Supported | Major | Medium |
| E-09 | Molecular size values | 1 | Supported | none | High |
| F-01 | A new control parameter | 2 | Supported | none | Medium |
| F-02 | BEC-BCS in exotic bands is plausible | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., Phys. Rev. A 108, L051302 (2023) | full_text (arXiv) | corrected |
| C-002 | J. K. Chin et al., Nature 443, 961 (2006) | full_text (arXiv) | corrected |
| C-003 | Bartenstein et al., Phys. Rev. Lett. 94, 103201 (2005) | full_text (arXiv) | confirmed |
| C-004 | C. Chin et al., Rev. Mod. Phys. 82, 1225 (2010) | full_text (arXiv) | confirmed |
| C-005 | Petrov et al., Phys. Rev. Lett. 93, 090404 (2004) | full_text (arXiv) | confirmed |
| C-006 | Guery-Odelin et al., Rev. Mod. Phys. 91, 045001 (2019) | full_text (arXiv) | confirmed |
| C-007 | Heinze et al., Phys. Rev. Lett. 107, 135303 (2011) | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review

- No raw data were available. Profiles and dip depths come from the colour-mapped panels in the PDF, saturated at the top of each colour scale in places, from single images.
- Collision, size-averaging, Floquet and TOF-potential estimates are this review's own, with the simplifications stated; they indicate plausibility and do not replace a measurement.
- Outside sources were read as arXiv versions; published versions were not opened.
- References not on the reading list were checked for their records only.
- No supplementary material exists or was referred to.
