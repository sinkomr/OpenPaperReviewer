# Review of "Magnetically memorable inductance in superconducting multilayer resonators"

| | |
|---|---|
| Paper | arXiv:2607.21147v1 (with its ancillary Supplemental Material) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Values "read from a figure" are the reviewer's readings, good to about ±0.1-0.3 MHz for Figs. 4 and 5 and ±1 MHz for Fig. 6.

## 1. Summary

The paper reports split-ring resonators made from a Nb/Co/Nb/Co/Nb/Al stack whose zero-field resonance frequency depends on the magnetic history. That memory is real in the data: the frequency moves by up to about 3.6 MHz at 4.7 GHz (8.7 MHz at 6.5 GHz); on the 4.7 GHz device this is about a 1 % change of kinetic inductance, and a niobium control shows nothing. What is not established is that this comes from switching the two cobalt layers between parallel and antiparallel. The paper's own body assigns most of the 4 MHz to domain formation, and its alternating-pulse experiment shows only a small dependence on pulse polarity. The factor-of-three enhancement by aluminium, and the agreement with theory, are also weaker than stated.

**In plain language.** The device remembers what magnetic field it has seen, and this slightly changes the frequency at which it resonates. The paper says this comes from flipping the relative direction of two thin magnetic layers. Its own data suggest that most of the change comes from a messier magnetic pattern that has not been directly observed. The claim that an aluminium layer makes the effect three times larger rests on very few devices.

## 2. What the paper establishes

- A zero-field, history-dependent change of kinetic inductance in the Al-capped multilayer (A-03, and the narrower forms of A-01 and A-02). Recomputed from the frequency shift it is about -1.1 %, close to the plotted -1.23 %.
- The effect needs the ferromagnetic stack: a Nb resonator run through the same protocol is flat (D-02, D-03).
- Sound basic characterization: Nb reference near its design frequency (B-01), kinetic inductance of about 1 nH in 8 nH (B-03), FMR-like anticrossings that move with resonator frequency (C-01), and return to the initial frequency beyond 80 mT on the 4.7 GHz device (C-06).
- The state the paper labels antiparallel sits above the parallel one in frequency and Q from 2.5 to 4.15 K (C-11).
- Methods done well: zero-field readout after each field step, both polarities, a second protocol with alternating pulses that genuinely tests the interpretation, two kinds of control, and a supplement that shows the irregular Al-free data and writes out the model.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The shift is not shown to come from parallel-antiparallel switching (A-01, A-02, C-04, C-05, C-09, C-12)

The abstract says that reversing the relative magnetization produces up to 4 MHz. The body says the antiparallel state exists already at 2.5 mT (p. 4), that thin-layer reversal contributes about 0.5 MHz, and that about 4 MHz comes from domain structure in one layer, set by pulse amplitude and not polarity (p. 5). The large value needs about 30 mT.

The alternating-pulse data go further. After a positive pulse above 2.5 mT the thin layer should be antiparallel, and after the following negative pulse parallel again, so the two series should differ by the full reversal signal. They differ by about 0.3 MHz from about 4 to 20 mT, while both rise by about 3.8 MHz. The stated 0.5 MHz offset is not what is plotted (C-09), and the 0.7 MHz jump between 2.5 and 3 mT appears in both polarities instead of being undone by the negative pulse. The sweep-direction hysteresis at ±2.5 mT (about 0.7 MHz, Fig. 3c) does fit thin-layer reversal (C-04), so a small relative-orientation effect is possible but unconfirmed. No magnetometry of the films is shown. In Fig. 4a, the source of the "4 MHz" sentence, the two minima are about 2.9 MHz apart (C-05). The Discussion (p. 6) does separate the 4 MHz "upon full magnetization reversal" from the ∼ 0.5 MHz of thin-layer switching, and domains in one layer would change the local relative orientation; but the abstract attributes the full shift to reversal of relative orientation, and no measurement shows domains or their fraction. About 3.8 MHz of polarity-independent change stands (C-12).

![Zero-field resonance frequency after alternating positive and negative pulses](figures/fig5a.png)

*What to look at: red and blue (opposite pulse polarity) climb together by about 3.8 MHz; the gap between them, about 0.3 MHz, is all that depends on polarity. Horizontal axis is pulse amplitude, 0 to 20 mT. From Fig. 5a of R. Tyumenev et al., arXiv:2607.21147v1; cropped to panel a.*

This rests on the assumption that the thin layer reverses fully at about 3 mT, as the paper states. If it reverses only partly, the pulse test is weaker, but then the 2.5 mT state is not a clean antiparallel state either. **Resolved by:** M(H) and minor loops on a co-deposited film, and repeated ±3-5 mT toggling read at zero field.

#### I-2: The aluminium enhancement and its reproducibility rest on too few, inconsistent data (A-04, D-04, D-05, D-06, D-07, D-09)

- No parallel-antiparallel contrast and no ΔLK/LK is given for any Al-free device.
- The Al-free shift is stated as at most 1-1.5 MHz, but the supplement reports 2.5 MHz scatter and in Fig. S3 the resonator moves up to about 3 MHz from its starting value (D-04). Fig. 7a shows under 0.75 MHz.
- Depending on the Al-free number, the ratio of ΔLK/LK runs from about 1.2 to 6 (reviewer's estimate). The paper's own 1-1.5 MHz bound would give about 3 against 3.6 MHz, but Fig. S3 does not respect that bound. The factor of three is not determined.
- "Not reproducible from sample to sample" is shown with one Al-free resonator run twice (D-06).
- The two Al-capped resonators differ: the 6.5 GHz one keeps 4.5 MHz at 80 mT, the 4.7 GHz one returns to zero; symmetry is shown for one only (D-07).

What stands: in the devices shown, the Al-capped ones give smoother and, in Fig. 7a, larger responses. **Resolved by:** several resonators of each stack from one deposition run, same protocol, ΔLK/LK with scatter.

#### I-3: Domains are not observed and stray-field vortices are not excluded (C-07, D-10)

The domain explanation is reasonable and stated as an attribution, but no measurement shows domains or in which layer. The Nb control cannot test vortices created by the ferromagnet's stray fields, which a study of similar Nb/Co multilayers, cited by the paper, found to be important [C-001]. That study measured resistance near Tc, so how much this matters at 2.5 K at zero field is open. **Resolved by:** magnetic imaging or magnetometry, and a warm-above-Tc, zero-field recool with the magnetization preserved.

#### I-4: The model agreement does not extend to the state splitting at higher temperature (A-05)

Fig. 6a follows fres(T) within a few MHz up to about 3.5 K. Read from the figure at 4.08 K, the model curves are about 18 MHz apart and the data about 5 MHz, with residuals (about 5 and 8 MHz) larger than the 4 MHz effect. Both curves are steep there and the overall fit over a range of about 100 MHz is close, but the quantity of interest is the splitting. The data labelled antiparallel are compared with a uniform antiparallel calculation although much of that shift is assigned to domains. Fit procedure and uncertainties are not given. **Resolved by:** parameters fixed independently, and measured and computed f(AP) - f(P) against temperature.

#### I-5: Viability as a programmable element is not shown (A-06)

The change is about 0.15 % of total inductance and about a tenth of the linewidth. Retention, cycling, repeatability, switching time and a circuit requirement are not measured. The conclusion's own wording, "proof-of-principle", matches the evidence.

## 4. Minor and cosmetic points

- C-03: µ0Meff = 1.8 T is not the standard value at 1.5-2.5 nm; the cited source gives about 1.1-1.35 T and g ≈ 2.36 [C-002]. With that g the 4.7 GHz crossing gives about 1.3 T, so the FMR assignment survives.
- C-02: the 6.5 GHz features are near ±27 mT in Fig. S2, not ±20 mT.
- C-08: the frequency moves about 0.2-0.5 MHz up to 1.5 mT in Fig. 5a, small beside 4 MHz but not zero.
- C-10: the memory is shown to 4.15 K, not "up to Tc" (quoted as 5.55 K).
- B-02: the Nb reference differs in thickness, so it does not isolate the ferromagnetic proximity effect.
- B-04: the Q ratio is about 50, not one order; "Fig.S2d" should be S1d.
- B-05: disappearance of the dip is not a Tc measurement.
- D-01: the Tc fit uses γB = 0.5, the resonance fit γB = 1.
- D-08: the current share in the Al is asserted; plot λ(x)^-2.
- E-02: the predicted factor 3-4 could not be checked.
- Drive level: "2 mW" with -20 dB attenuation suggests about -17 dBm at the chip, if nothing else attenuates; a power sweep would show the frequency is in the linear regime [C-005].
- No uncertainties, temperature stability or data availability statement. Near 2.5 K the frequency moves about 28 MHz/K, so 0.5 MHz equals about 18 mK.

## 6. References

[46] supports the statement it is cited for (read in full as a preprint). [45] does not support the "standard value". [38] supports the concept it is cited for (partial text). [40], which carries the predicted enhancement and the model, could not be read. Bibliographic records of the other references with DOIs looked up by the reviewer matched; [1]-[9] and [11]-[37] were not checked.

## 7. Methods

Protocols are well designed and controls informative. Gaps: no independent magnetic characterization; no uncertainties or replication; no power or temperature-stability information; fit procedure for the model not given; no data or code statement.

## 8. What would settle the open questions

In order of value. Items 1 to 3 are the smallest set that would resolve the Major findings on the headline claims.

1. Magnetometry with minor loops on the same stack.
2. Repeated two-field toggling at 3-5 mT, and at 30 mT, with zero-field readout and error bars.
3. Several Al-capped and Al-free resonators from one run, compared as ΔLK/LK.
4. Magnetic imaging, or a test for stray-field vortices.
5. Computed against measured state splitting versus temperature, with a parameter table.
6. Retention and cycling data; microwave power sweep.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: non-volatile spin-valve effect | established in part |
| A-02: reversal gives up to 4 MHz | established in part |
| A-03: kinetic inductance change | established |
| A-04: Al enhances contrast about 3x | established in part |
| A-05: quantitative agreement with model | established in part |
| A-06: viable programmable elements | established in part |
| D-09: shunt layer enhances and stabilizes | established in part |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Non-volatile spin-valve effect | 2 | Partially Supported | Major | Medium |
| A-02 | Reversal gives up to 4 MHz | 2 | Partially Supported | Major | High |
| A-03 | Change in kinetic inductance | 2 | Supported | none | Medium |
| A-04 | Al enhances contrast about three times | 2 | Partially Supported | Major | High |
| A-05 | Quantitative agreement with the Usadel model | 2 | Partially Supported | Major | Medium |
| A-06 | Viable field-programmable elements | 2 | Partially Supported | Major | High |
| B-01 | Nb reference near design frequency | 1 | Supported | none | High |
| B-02 | Shift due to ferromagnetic proximity | 2 | Partially Supported | Minor | Medium |
| B-03 | Lk about 1 nH of 8 nH | 1 | Supported | none | High |
| B-04 | Q an order of magnitude lower | 1 | Partially Supported | Cosmetic | High |
| B-05 | Tc about 5.55 K | 1 | Partially Supported | Minor | Medium |
| C-01 | FMR anticrossing | 2 | Supported | none | Medium |
| C-02 | Features at ±20 mT for 7 GHz design | 1 | Contradicted | Cosmetic | High |
| C-03 | Meff matches standard Co value | 1 | Contradicted | Minor | Medium |
| C-04 | Jump consistent with thin-layer reversal | 2 | Partially Supported | Major | Medium |
| C-05 | AP state 4 MHz above P | 2 | Partially Supported | Major | High |
| C-06 | Saturation above 80 mT | 1 | Supported | none | Medium |
| C-07 | Domain states explain the gradual rise | 2 | Partially Supported | Major | Medium |
| C-08 | No effect below 1.5 mT | 1 | Partially Supported | Minor | Medium |
| C-09 | 0.5 MHz offset from thin layer | 2 | Contradicted | Major | High |
| C-12 | 4 MHz from domain formation | 2 | Partially Supported | Major | Medium |
| C-10 | Memory persists up to Tc | 2 | Partially Supported | Minor | High |
| C-11 | AP higher in f and Q | 1 | Supported | none | High |
| D-01 | Fit parameters agree with Tc fit | 2 | Partially Supported | Minor | High |
| D-02 | Niobium shows no memory | 1 | Supported | none | High |
| D-03 | Effect originates in the magnetic subsystem | 2 | Supported | none | Medium |
| D-10 | Vortices ruled out | 2 | Partially Supported | Major | Medium |
| D-04 | Without Al at most 1-1.5 MHz | 1 | Contradicted | Major | Medium |
| D-05 | Factor of three agrees with theory | 2 | Partially Supported | Major | Medium |
| D-06 | Al-free response is stochastic | 2 | Partially Supported | Major | High |
| D-07 | With Al reproducible and symmetric | 2 | Partially Supported | Major | High |
| D-08 | Current flows mainly in Al | 2 | Unsupported | Minor | Medium |
| D-09 | Shunt layer enhances and stabilizes | 2 | Partially Supported | Major | High |
| E-01 | Kinetic inductance allows miniaturization | 1 | Supported | none | Medium |
| E-02 | Ref. 40 predicts 3-4 times | 1 | Cannot Evaluate | Minor | Low |
| E-03 | Similar domain behaviour reported | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kapran et al., Beilstein J. Nanotechnol. 12, 913 (2021), read as arXiv:2205.01534v1 | full_text | confirmed |
| C-002 | Beaujour et al., J. Appl. Phys. 99, 08N503 (2006), read as arXiv:cond-mat/0509036v1 | full_text | confirmed |
| C-003 | Neilo et al., JETP Lett. 121, 58 (2025) | metadata | unverified |
| C-004 | Neilo et al., Nanomaterials 14, 245 (2024) | abstract | confirmed |
| C-005 | Swenson et al., arXiv:1305.4281 | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. [40] was not reached (publisher HTTP 503; no arXiv copy found; mathnet.ru not reachable under the session's network settings).
- Refs. [45] and [46] were read as arXiv copies, not the published versions.
- References without DOIs, [1]-[9] and [11]-[37], were not checked.
- No raw data are available; figure values are readings.
- The estimates of ΔLK/LK ratios, drive level and Meff are the reviewer's calculations with the assumptions stated.
- No person has checked this review.
