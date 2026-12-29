# Review of "Collective excitation-mediated transport in nanoscale Josephson junctions that exhibit quantum confinement"

| | |
|---|---|
| Paper | arXiv:2609.21725v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports scanning tunneling spectroscopy of Coulomb-blockaded Pb islands on NaCl on a Pb film, measured with a Nb tip. It reads a weak peak about 3 mV inside a strong one as evidence that a collective excitation of the island carries most of the current, reports odd–even thickness oscillations of the charging gap and of the excitation, reads a 27 meV repetition of the spectrum as an island vibration, and proposes a probe of superconductivity. The spectra and their trends with tip height are clearly shown. The interpretations are not established. The most important reason is that three ordinary features of this kind of junction are not tested: the superconducting gap of the Nb tip (visible in the paper's own Fig. S3), the Coulomb staircase (whose step matches the "vibration" energy), and island-to-island capacitance. In addition, the odd-thickness values of the plotted charging gap are measured between the strong peaks, not between the peaks the paper uses to define the gap, and one island of unstated area stands for each thickness.

**In plain language.** The authors see extra peaks in the current through tiny lead islands and attribute them to new collective and mechanical motions. Some of these peaks look like what such a device produces anyway: single electrons charging the island one at a time, and the energy gap of the superconducting needle used to measure it. The measurements needed to tell these apart were not reported.

## 2. What the paper establishes

- Two-layer Pb stacks with a NaCl spacer were grown, and the overlayer keeps its own quantum-well states with a two-layer alternation (A-03, C-01, C-02).
- Every overlayer spectrum shown has a large Coulomb gap, and there is structure of several peaks at its edges (A-04, B-01, B-02, B-04).
- In the ten islands of Fig. 2, the separation of the strong peaks is larger for odd than for neighbouring even thickness (C-04 and C-05, in this narrower form only; I-3).
- With tip height, the weight moves between the strong and weak peaks, and their splitting falls from about 3.2 to 2.6 meV (B-07, B-10). These series are clear and densely sampled, with fit uncertainty bands.
- The spectra repeat at a fixed step of about 26.5 mV in one 17 ML stack, independent of tip height; the step falls with island volume (D-03, D-05); the splitting shrinks at higher repeats (D-06).
- The island can be removed by the tip (D-01).
- The addition voltages of one island alternate, more strongly at 2 T, and recover at 0 T (E-07, E-09). Returning to zero field is a useful control.

## 3. Main problems

### 3.1 Critical

#### I-1: A collective mode is not separated from the tip and island gaps (F-01, F-03, B-03, F-02)

The identification rests on one peak pair measured with one tip. Fig. S3 shows underlayer coherence peaks near ±3 mV for a sample gap of 1.42 meV, so the Nb tip carries a gap of about 1.5 meV [C-004, C-010]. With gapped electrodes, a strong threshold and a weak one from excited quasiparticles are expected, separated by twice the smaller gap [C-006].

**Hypothesis (reviewer's, not established).** α is the difference-gap threshold and β the sum-gap threshold of a gapped tip and island. It predicts a splitting of about 2.8–3.0 meV (observed 3.0–3.3), the negative conductance after α, and a splitting that falls at high current and in field. It does not obviously explain why α is seen only in odd-thickness stacks, why a splitting persists at 2 T where a Nb apex may be normal [C-004], why the charging steps show no parity alternation, or why α overtakes β at close approach (Fig. 1e). The last is the strongest reply from the paper's data: a difference-gap feature that large needs many excited quasiparticles injected by the current. The first, third and fourth depend on unknown relaxation rates; the second is testable. The hypothesis is falsified if a normal-metal tip on the same island gives the same splitting.

Because the mode is not established, the proposed plasmon or phonon origins (F-02) have nothing yet to explain, and the proposed probe of superconductivity (F-03) has no calibrated link to the island's state.

#### I-2: The 27 meV repetition matches a Coulomb staircase, not a vibration (D-04, D-02, D-07)

![Fig. 3a with measured spacings](figures/fig3a_steps.png)

*What to look at: the repeat step (red) equals the gap between the weak inner peaks (blue), not that between the strong peaks (grey). From Fig. 3a of Liu et al., arXiv:2609.21725v1; cropped, with the reviewer's spacing markers added.*

Single-electron charging gives peaks spaced by e/C, comparable to the gap [C-005, C-001]. Here the step is 26.3–27.0 mV and this island's inner-peak gap is 25.9 mV. The strong peaks across zero are wider apart (33.0 mV) than the step, so a plain staircase needs an added offset on each side, such as the gaps of I-1. The 10 ML spectrum before tip contact (Fig. S5a) shows the same pattern (step ≈ 46 mV, central strong pair ≈ 53 mV) with no driven motion described. The size dependence of Fig. 3d is what a charging energy does too.

A rigid island cannot plausibly vibrate at 27 meV, and Pb's own phonons peak near 4 and 8 meV [C-007]: for 17 layers, even a covalent-strength 100 N/m per interface atom gives ħω ≈ 2.7 meV (reviewer's estimate), and the fitted model implies a spring constant of about 10⁷ N/m.

It follows that the index i in Fig. 3e counts bias and charge steps, so the fall of the splitting with i does not show an effect of mechanical motion (D-07).

### 3.2 Major

#### I-3: The layer dependence of the charging gap is shown only for strong-peak separations in one island per thickness (C-04, C-05)

Fig. 1c defines E_C between the weak α peaks and warns that using β gives a wrong value. Digitising Fig. 2b, the odd-thickness points of Fig. 2d are the β–β separations:

| d (ML) | 13 | 15 | 17 | 19 | 21 |
|---|---|---|---|---|---|
| plotted E_C (meV) | 33.8 | 34.0 | 40.2 | 35.7 | 29.0 |
| β–β (mV) | 33.5 | 33.9 | 39.9 | 35.7 | 29.3 |
| α–α (mV) | 27.7 | 27.4 | 34.1 | 29.9 | 22.8 |

Even-thickness values (29.3, 27.0, 27.9, 28.9, 14.8 mV for d = 14–22) come from a strong pair. Replacing β–β by α–α for odd d removes the alternation (odd mean 28.4, even mean 28.3 mV without d = 22). That replacement is wrong, however, if the even-layer strong peak is the same process as β, and the paper's data suggest it is: on a 10 ML island (Fig. S5a) the central strong pair exceeds the repeat step by about 7 mV, as on the odd stack of Fig. 3a. On that reading the plot compares like with like and the strong-peak gap does alternate, but the 3 mV offset is then present in even layers too (I-4).

Independently, one island per thickness is compared without its area. The 15 ML stack of Fig. 1c has α–α ≈ 64 mV, the one of Fig. 2b 27 mV. That spread is far larger than the odd–even contrast. What stands: in these ten islands the strong-peak gap was larger for odd thickness, and its four largest values belong to low-LDOS stacks. A thickness law for E_C needs one definition and many islands of measured area.

#### I-4: Odd-only excitation and LDOS dependence rest on non-detection (C-08, C-09)

The splitting is flat (3.0–3.3 meV) across the odd stacks. Even stacks are assigned ε = 0 because no inner peak was resolved, one stack per thickness, without a detection limit. This shows a difference in visibility, not an energy that depends on the LDOS. The 10 ML spectrum of Fig. S5a suggests the offset is present in an even layer as well (I-3). The proposed switch from elastic to inelastic transport has no model or test.

#### I-5: The magnetic-field argument assumes a quench and overstates the shift (E-01, E-02, E-04, E-05)

Of six values of Δε, one is 0.99 meV, one 0.59 and four 0.07–0.29 meV, on ε ≈ 3 meV; most are well below the Pb gap, and the volume trend is not monotonic. The statement that the critical field is typically far below 2 T is at odds with measurements of 1.2–5.2 T on small Pb islands [C-003]; ref. 34 itself reports about 1.5 T for a 15.9 nm-radius island [C-002]. Without a shown quench, persistence at 2 T does not exclude a superconducting origin.

## 4. Minor and cosmetic points

- NaCl: 2 ML given as ~0.41 nm; the cited work does not report the phase-shift criterion (A-02).
- The underlayer fit omits the tip gap (A-05). No data are shown for contacted overlayers (A-06).
- The LDOS example labelled 16 ML does not match the 16 ML spectrum of Fig. 2a (C-03).
- "Odd" should presumably read "even" on p. 7 (C-06); 14 stacks in the text against 24 histogram entries (C-07).
- δ ≈ 2ε is a coincidence of energies only (B-06). The Δz of contact is not shown (B-08). Field and current effects are not separated (B-09).
- The red-shift precedents concern molecular excitons (B-11).
- The number of atoms attributed to ref. 35 was not found in its preprint (E-03). The confinement explanation ignores the rise of critical field in small islands (E-06).
- Peaks in Fig. 4c are spaced by 0.27 V with no capacitance ratio given; the argument about them rests on the unshown quench (E-08).
- Γ values in Fig. 4 do not match the stated currents; Fig. S1b axis unit reads mV.

## 6. References

Supports: 24 (underlayer gap with a superconducting tip), 25 (phonon energy). Supports in part: 15, 26–28, 34, 35, 37. Does not support: 23 (NaCl thickness). Could not access enough to judge: 12 and 33 (abstracts only). All 37 records that were looked up match, after correcting the identifiers the reviewer first tried; ref. 8 carries an erratum that bears on no claim.

## 7. Methods

Sound: in-situ growth with layer-resolved quantum-well spectroscopy; dense tip-height series with fit bands; zero-field return in the Coulomb-peak field series. Gaps: tip gap not handled; no double-junction analysis (gap, step, lever arm); one island per thickness without area; no uncertainties on E_C or on the LDOS extrapolation; quench assumed; no data or code statement.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. Re-measure the odd-layer islands with a normal-metal tip (or track the tip gap on the underlayer at each field and temperature).
2. For every island, list α and β positions, step period and area; plot the step and the gap from one definition against area and thickness.
3. Shift the island's residual charge (bias pulses, as in ref. 34) and check whether the 27 mV repeats move as staircase peaks do.
4. Temperature series through the island's transition; field series with underlayer spectra.
5. A double-junction model including both gaps, fitted to the tip-height series.
6. Even-layer tip-height series with a stated detection limit for α.
7. Deposit the spectra and fits.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: a collective mode in the overlayer enhances transport | not established |
| C-04: E_C has a bilayer oscillation | established in part (strong-peak gap, one island per thickness) |
| C-05: E_C largest at lowest LDOS | established in part |
| C-08: excitation depends on LDOS, absent in even layers | established in part |
| D-04: the 27 meV repetition is vibrational | contradicted |
| D-07: mechanical motion modifies the excitation | established in part (bias dependence only) |
| E-01: strong field dependence | established in part |
| F-03: indirect probe of superconductivity | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Underlayer thickness | 1 | Supported | none | Medium |
| A-02 | NaCl thickness | 1 | Partially Supported | Minor | Medium |
| A-03 | Identifying overlayers | 1 | Supported | none | High |
| A-04 | Coulomb blockade on all overlayers | 1 | Supported | none | High |
| A-05 | Underlayer gap | 1 | Partially Supported | Minor | High |
| A-06 | Contacted overlayers | 1 | Unsupported | Minor | High |
| B-01 | Four peaks | 1 | Supported | none | High |
| B-02 | β stronger than α | 1 | Supported | none | High |
| B-03 | β is inelastic | 3 | Unsupported | Major | Medium |
| B-04 | Resolution and E_C | 1 | Supported | none | High |
| B-05 | γ and phonons | 1 | Supported | none | High |
| B-06 | δ as harmonic | 2 | Unsupported | Minor | Medium |
| B-07 | Height dependence | 1 | Supported | none | High |
| B-08 | Contact point | 1 | Partially Supported | Minor | High |
| B-09 | Cause of crossover | 2 | Unsupported | Minor | Medium |
| B-10 | ε falls on approach | 2 | Supported | none | High |
| B-11 | Red-shift precedent | 1 | Partially Supported | Minor | Medium |
| C-01 | Bilayer QWS | 1 | Supported | none | High |
| C-02 | Layers decoupled | 1 | Supported | none | High |
| C-03 | LDOS estimate | 2 | Partially Supported | Minor | Medium |
| C-04 | E_C bilayer oscillation | 2 | Partially Supported | Major | Medium |
| C-05 | E_C and LDOS | 2 | Partially Supported | Major | Medium |
| C-06 | Inner peak only odd | 2 | Partially Supported | Minor | High |
| C-07 | Range of ε | 2 | Partially Supported | Minor | High |
| C-08 | ε depends on LDOS | 3 | Partially Supported | Major | High |
| C-09 | Why odd layers | 3 | Unsupported | Major | Medium |
| D-01 | Delamination | 1 | Supported | none | High |
| D-02 | Replicas | 2 | Unsupported | Major | High |
| D-03 | Ω constant | 1 | Supported | none | High |
| D-04 | Vibrational origin | 3 | Contradicted | Critical | High |
| D-05 | Not from NaCl | 2 | Supported | none | High |
| D-06 | ε_i falls with i | 2 | Supported | none | Medium |
| D-07 | Motion modifies the mode | 3 | Partially Supported | Major | High |
| E-01 | Strong field dependence | 2 | Partially Supported | Major | High |
| E-02 | Critical field below 2 T | 2 | Contradicted | Major | Medium |
| E-03 | Superconductivity in small clusters | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | Not solely superconducting | 3 | Unsupported | Major | Medium |
| E-05 | Δε and the gap | 2 | Partially Supported | Major | High |
| E-06 | Confinement suppression | 3 | Unsupported | Minor | Medium |
| E-07 | Even-odd spacing | 2 | Supported | none | Medium |
| E-08 | Spacings insensitive to superconductivity | 2 | Unsupported | Minor | Medium |
| E-09 | No change of charging energy | 1 | Supported | none | Medium |
| F-01 | Collective mode enhances transport | 3 | Unsupported | Critical | Medium |
| F-02 | Proposed origins | 3 | Unsupported | Major | Medium |
| F-03 | Indirect probe | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vlaic et al., Nat. Commun. 8, 14549 (2017), read as arXiv:1709.05238 | full_text | confirmed |
| C-002 | Trivini et al., PRL 135, 226001 (2025), read as arXiv:2507.12150 | full_text | confirmed |
| C-003 | Rolf-Pissarczyk et al., arXiv:1702.03686 | full_text | confirmed |
| C-004 | Kohen et al., arXiv:cond-mat/0412095 | full_text | confirmed |
| C-005 | Ingold and Nazarov, arXiv:cond-mat/0508728 | full_text | confirmed |
| C-006 | Ruby et al., tunneling processes into Shiba states, arXiv:1502.05048 | full_text | confirmed |
| C-007 | Schackert et al., PRL 114, 047002 (2015), read as arXiv:1402.0071 | full_text | confirmed |
| C-008 | Repp et al., PRL 92, 036803 (2004), read as arXiv:cond-mat/0311415 | full_text | confirmed |
| C-009 | Brihuega et al., PRB 84, 104525 (2011), read as arXiv:0904.0354 | full_text | confirmed |
| C-010 | Ruby et al., PRL 114, 157001 (2015), read as arXiv:1409.6638 | full_text | confirmed |
| C-011 | Rosławska et al., PRX 12, 011012 (2022), read as arXiv:2107.01072 | full_text | confirmed |
| C-012 | Zhang et al., Nat. Commun. 8, 15225 (2017) | abstract | confirmed |
| C-013 | Imada et al., Science 373, 95 (2021) | abstract | confirmed |
| C-014 | Becker and Berndt, PRB 81, 205438 (2010) | abstract | confirmed |
| C-015 | Nishio et al., PRL 101, 167001 (2008) | abstract | confirmed |
| C-017 | Zhang et al., PRL 136, 056201 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- All peak positions, gaps and steps quoted as "digitised" were read by the reviewer from the raster figures; no raw data were available.
- Published versions of the sources read as preprints were not opened. The critical-field comparison uses preprints and different substrates and thicknesses.
- Refs. 12, 33, 37, 26 and 27 were read as abstracts only; the abstracts of 12 and 33 are not enough to judge what the paper cites them for. Their table entries (C-014, C-015) are confirmed only for what the review says of them.
- The inference that even layers carry the same offset (I-3) rests on one 10 ML island (Fig. S5a), outside the 13–22 ML range, and on reading its repeats as a charging staircase.
- References used only as background were checked for their records, not read.
- The tip-gap explanation is a hypothesis; no tunneling model was computed. The vibration estimate is an order-of-magnitude calculation.
