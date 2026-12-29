# Group A: headline claims

### A-01: Non-volatile spin-valve effect

**Claim (verbatim).** "We report the fabrication and microwave characterization of split-ring resonators based on Nb/Co/Nb/Co/Nb/Al spin-trigger multilayers and demonstrate a non-volatile spin-valve effect on their resonant properties." (Abstract)

**Internal evidence.** The zero-field fres depends on field history (Figs. 4b, 5a, 7a), and the field sweeps show hysteretic jumps of about 0.7 MHz at ±2.5 mT (Fig. 3c). Nb is flat (Fig. 7a). The part tied to the relative orientation of the two layers is weak: in the alternating-pulse run (Fig. 5a) the values after positive and after negative pulses of equal size differ by about 0.3 MHz from about 4 to 20 mT, while both climb together by about 3.8 MHz (near 3 mT both series rise too steeply for one pair to give the polarity part). "Non-volatile" rests on reading at zero field after removing the field; no retention time is given.

**Literature.** Kapran et al. find an antiparallel state at a few mT in Nb/Co(1.5/2.5) multilayers, then a polydomain state [C-001].

**Alternatives.** Remanent domains in either layer; vortices from domain stray fields [C-001]. No magnetometry of these films separates them from a relative-orientation effect (P-18).

**Standard practice.** M(H) of the stack, a minor loop on the soft layer, repeated toggling between two states and a retention test (P-15, P-18).

**Strongest reading.** The zero-field resonance frequency of the Al-capped multilayer depends on magnetic history and holds its value during readout; a sub-MHz hysteretic feature at 2.5 mT is consistent with reversal of the thin layer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 5a, 7a; C-001
- **Would settle it:** M(H) minor loops on a co-deposited film, plus repeated ±5 mT toggling read at zero field.
- **Summary:** Magnetic memory is shown; a relative-orientation spin valve is only weakly indicated.

### A-02: Reversal gives up to 4 MHz

**Claim (verbatim).** "Reversal of the relative magnetization orientation of the cobalt layers produces a reproducible shift of the resonant frequency up to 4 MHz at zero applied magnetic field" (Abstract)

**Internal evidence.** The paper's own body assigns about 0.5 MHz to thin-layer reversal and about 4 MHz to domain formation in one layer, which needs 20-40 mT pulses and depends "on the pulse amplitude rather than polarity" (p. 5). The antiparallel state is stated to exist already at 2.5 mT (p. 4), where the shift is below 1 MHz (Figs. 3c, 4b, 5a). The large value is reached near 30 mT (Fig. 4b: 3.6 MHz), a state the paper itself describes as containing domains. In Fig. 5a, opposite pulses above 2.5 mT, which should toggle the thin layer between antiparallel and parallel, differ by only about 0.3 MHz, including at 13-20 mT where the common rise has nearly stopped. The Discussion (p. 6) itself separates "up to 4 MHz upon full magnetization reversal" from "∼ 0.5 MHz" on switching the thin layer. Domains in one layer would change the local relative orientation, which would allow a broader reading of the abstract, but the paper makes no such argument and shows no domain fraction.

**Literature.** In similar Nb/Co stacks the antiparallel window is at a few mT and is followed by polydomain states [C-001].

**Alternatives.** Domain formation (the paper's own explanation on p. 5); stray-field vortices [C-001]; non-collinear remanence.

**Standard practice.** Assigning a shift to relative orientation needs magnetometry showing which state each pulse leaves (P-18, P-19).

**Strongest reading.** The claim holds only in a weaker form: magnetic history changes the zero-field frequency by up to about 3.6 MHz on the 4.7 GHz resonator (up to 8.7 MHz on the 6.5 GHz one, Fig. 7a); at most about 0.7 MHz of it can be tied to reversal of the thin layer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 4-5, Figs. 3c, 4b, 5a
- **Would settle it:** magnetometry after each of the 2.5, 5 and 30 mT protocols.
- **Summary:** The paper attributes most of the 4 MHz to domains; reversal is tied to under 1 MHz.

### A-03: Change in kinetic inductance

**Claim (verbatim).** "corresponding to a change in the kinetic inductance of the structure." (Abstract)

**Internal evidence.** At zero field the geometry is fixed, so a frequency change points to the film's inductance. Recomputed: Δf/f = 3.6/4690 = 7.7e-4, so ΔL/L = -1.5e-3; with L/LK ≈ 7.3 (from 5.05 against 4.69 GHz), ΔLK/LK ≈ -1.1 %, matching Fig. 7b (-1.23 %). Nb shows no change (Fig. 7a).

**Literature.** Standard: kinetic inductance follows the superfluid density.

**Alternatives.** Temperature history: fres moves by about -28 MHz/K at 2.5 K (Fig. 6a), so 3.6 MHz equals about 0.13 K; this too would be a kinetic-inductance change, and the symmetric non-monotonic curve (Fig. 4b) argues against simple coil heating. Drive-level nonlinearity (P-17) likewise acts through LK.

**Standard practice.** No uncertainty or temperature stability is given (P-3, P-4).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The size and sign agree with a ~1 % change of kinetic inductance.

### A-04: Al enhances contrast about three times

**Claim (verbatim).** "The incorporation of a proximitized aluminum overlayer is shown to enhance the inductance contrast between the parallel and antiparallel magnetic states by a factor of approximately three relative to structures without this layer." (Abstract)

**Internal evidence.** No parallel-to-antiparallel contrast is reported for any Al-free resonator, and no ΔLK/LK is computed for one. Fig. 7a: one Al-free resonator stays between -0.4 and +0.7 MHz; the Al-capped 4.7 GHz one reaches 3.6 MHz (ratio about 5), the 6.5 GHz one 8.7 MHz. The text quotes 1-1.5 MHz for Al-free samples (ratio 2.4-3.6), and Fig. S3 shows an Al-free resonator moving by up to about 3.4 MHz (ratio near 1). The frequency ratio is also not the inductance-contrast ratio: with LK/L of 0.165 (Al-free, 4.615 GHz) against 0.137 (Al-capped), ΔLK/LK ratios run from about 1.2 to 6 over these choices. The paper's own bound of 1-1.5 MHz would give about 3, but Fig. S3 does not respect that bound (D-04).

**Literature.** The predicted 3-4 of Ref. [40] could not be checked [C-003].

**Alternatives.** Sample-to-sample differences in domain structure or interfaces; only one Al-free resonator appears, and the paper calls its response irreproducible.

**Standard practice.** Same protocol on several resonators of each stack, with scatter (P-15, P-16).

**Strongest reading.** In Fig. 7a the Al-capped resonators show a larger history-dependent shift than the one Al-free resonator; the factor is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 7a, S3, p. 6
- **Would settle it:** ΔLK/LK for a defined pair of states on several Al-free and Al-capped resonators from one deposition run.
- **Summary:** A larger shift with Al is seen in one comparison; the factor of three is not established.

### A-05: Quantitative agreement with the Usadel model

**Claim (verbatim).** "The experimental results are in quantitative agreement with a microscopic model based on the Usadel equations." (Abstract)

**Internal evidence.** Fig. 6a follows fres(T) to within a few MHz from 2.5 to 3.5 K, and the model's state difference there is of the right size (about 4 MHz). Reading the figure: at 3.0 K both lines lie 2-3 MHz above the data; at 4.08 K the model has P ≈ 4.581 and AP ≈ 4.600 GHz against data of 4.587 and 4.592, a model splitting about three to four times the measured one, with residuals larger than the 4 MHz effect. Qi is not modelled. The "AP" data are compared with a uniform antiparallel calculation although the paper assigns most of that shift to domains (p. 5). Six material parameters are listed and no fit procedure or uncertainty.

**Literature.** Model from Ref. [40], not readable [C-003].

**Alternatives.** A smooth two-curve fit with several free parameters can follow fres(T) for other microscopic descriptions.

**Standard practice.** Fix parameters independently, then predict the splitting (P-21, P-2).

**Strongest reading.** With adjusted parameters the model reproduces fres(T) and a splitting of the right order at low temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, p. 5
- **Would settle it:** plot measured and computed f(AP)-f(P) against temperature, with parameters fixed from independent data.
- **Summary:** Agreement holds for f(T) at low temperature, not for the state splitting near 4 K.

### A-06: Viable field-programmable elements

**Claim (verbatim).** "The demonstrated magnetic memory of the resonant frequency at zero field establishes spin-trigger multilayers as viable field-programmable inductive elements for superconducting digital and neuromorphic circuits." (Abstract)

**Internal evidence.** The change is about 0.15 % of the total inductance (1.2 % of LK) and about one tenth of the linewidth (loaded Q ≈ 130 from the dip in Fig. 2a). Retention, cycling endurance, switching speed, state repeatability and use in any circuit are not measured. Returning to the starting state takes 80-100 mT. The conclusion says "proof-of-principle level".

**Literature.** None cited for a required tuning range.

**Alternatives.** Not applicable.

**Standard practice.** Retention, repeated write/erase and a required-contrast estimate (P-8).

**Strongest reading.** A proof of principle that a zero-field, history-set inductance change exists.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 7b, p. 7
- **Would settle it:** a write-read cycling and retention measurement with the tuning range a circuit needs.
- **Summary:** Viability is not shown; a small history-dependent change is.

## Group A summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
