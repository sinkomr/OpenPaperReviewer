# Phase 3: Group E, Comparisons, novelty, significance and citations

### E-01: Sixfold figure of merit

**Claim (verbatim).** "The coupling and quality-factor product exceeds that of reported ME resonators sixfold" (Abstract; §2.7, p. 16; §3)

**Internal evidence.** 75/12.6 = 6.0, which recomputes. The EB kt² entering it is not established (D-01). With kt² near 2 % (the alternative circuit, a hypothesis) the median product would be roughly 10, not above 12.6.

**Literature.** Ref. 11 [C-001] confirms kt² = 1.35 % and Q = 930 at 60.68 MHz. The SMR values of ref. 9 (1.0 %, 95) could not be checked [C-003]. Two comparators do not cover "reported ME resonators".

**Alternatives.** Fit artefact.

**Standard practice.** Same extraction, de-embedding, wider survey (P-11).

**Strongest reading.** None for the sixfold statement.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Tables S1, S2; C-001
- **Would settle it:** As for D-01, then a systematic comparison.
- **Summary:** The product inherits the unestablished kt²; comparison is with two works.

### E-02: Gain against earlier antennas

**Claim (verbatim).** "a single EB antenna (−17.6 dBi) reaches the level of the 3 × 3 FBAR ME antenna array reported previously (−17.3 dBi)" (§2.7, p. 16)

**Internal evidence.** −17.6 is a mean over 26 devices. §4.5 presents the gain method as comparing the two device sets of this work under identical conditions; the cross-paper comparison is made only in §2.7 and Fig. 9, not in the abstract or conclusion.

**Literature.** Ref. 8's abstract [C-002] gives −17.3 dBi for the 3 × 3 array and a 10 dB array enhancement, implying single elements near −27 dBi there, against −18 dBi in ref. 11 [C-001] and −20.6 dBi for this paper's NEB devices. Nominally similar single FBAR antennas thus span about 9 dB between reports, more than the 2–4 dB effect. Ref. 9 and ref. 45 gains match their abstracts [C-003, C-007].

**Alternatives.** Set-up, pad layout and calibration differences.

**Standard practice.** Same set-up comparison (P-4).

**Strongest reading.** The quoted EB value is numerically similar to the earlier array value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-001
- **Would settle it:** Array, single and EB devices measured in one calibrated far-field set-up.
- **Summary:** The numbers are close, but set-ups differ; a caveat is needed and no conclusion rests on it.

### E-03: First exchange-biased FBAR ME antennas

**Claim (verbatim).** "exchange bias is introduced into thin-film bulk acoustic resonator ME antennas for the first time" (Abstract)

**Internal evidence.** Asserted.

**Literature.** Searches (web and Crossref, queries on exchange-biased FBAR ME antennas) returned no earlier demonstration; exchange bias in ME sensors and SAW devices is earlier work that the paper cites. A search cannot prove absence.

**Alternatives.** Not applicable.

**Standard practice.** Scoped wording.

**Strongest reading.** As written, to the reach of the search.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Abstract
- **Summary:** A web search found no earlier report.

### E-04: Domain state governs coupling and loss

**Claim (verbatim).** "the magnetic domain state that governs their coupling and loss" (Abstract; §3)

**Internal evidence.** The stacks differ in domain state and also in layer number, FeGaB thickness, MnIr, Cu, total metal and stress. The coupling evidence fails (D-01); the loss assignment is untested (D-06); the domain state is seen only on the top layer (B-04). No measurement changes the domain state of one device and follows coupling or loss.

**Literature.** Not needed.

**Alternatives.** Any stack difference, or electrical parasitics.

**Standard practice.** Intervention on the claimed cause (P-7, P-12).

**Strongest reading.** The two stacks differ in magnetic state and in resonator response; a causal link is a hypothesis. No narrower form of "governs" stands.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: §4.1, §2.3, §2.6
- **Would settle it:** Field-controlled domain state on the same devices, with a thickness- and metal-matched control.
- **Summary:** The coupling difference is not established and no experiment varies the domain state.

### E-05: Design parameter for bias-free antennas

**Claim (verbatim).** "establishing exchange bias as a materials design parameter for bias-free, miniaturized gigahertz ME antennas" (Abstract; §3)

**Internal evidence.** Stack magnetics are changed (A-05); released EB devices differ in domain contrast, Q and received signal (B-04, D-04, C-06). The paper itself names thickness-matched controls and device FMR as next steps (§3), yet states the conclusion as established.

**Literature.** Not needed.

**Alternatives.** Stack thickness, metal content and wafer effects.

**Standard practice.** Matched control (P-5).

**Strongest reading.** Adding MnIr-pinned periods is a promising option that changes magnetics and was accompanied by better transmission and Q.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3
- **Would settle it:** A matched stack without MnIr pinning (for example annealed or deposited to remove bias).
- **Summary:** Exchange bias changes the film properties and accompanies higher Q and signal; the mechanism is open.

### E-06: NEB design attributed to ref. 11

**Check.** Ref. 11's stack is [Fe7Ga2B1 (45 nm)/Al2O3 (5 nm)] × 10 [C-001]. The design idea is the same; the spacer and repeat number differ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Ref. 11 used Al2O3 spacers, not SiO2.

### E-07: Exchange bias and coupling, cited support

**Claim (verbatim).** "which can modify the magnetoelastic interaction and improve electromechanical coupling" (§2.4, p. 11)

**Internal evidence.** Cited.

**Literature.** Ref. 19, read as arXiv:2312.04988 [C-005], concerns exchange-biased multilayers in inverse ME sensors (noise, detection limit, domain-wall suppression). No electromechanical coupling coefficient appears in the preprint text.

**Alternatives.** Not applicable.

**Standard practice.** Cite a source that reports the stated effect.

**Strongest reading.** Exchange bias suppresses domain activity in excited ME composites.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** A source reporting coupling changes with exchange bias.
- **Summary:** Ref. 19 reports better sensor detection limits, not electromechanical coupling.

### E-08: Miniaturization by acoustic resonance

**Check.** v_ac/c ≈ (5–11 km/s)/(3e8 m/s) = 2–4e-5, four to five orders in linear size. For this device (200 µm against λ/2 = 5.8 cm) the factor is about 300. Ref. 7 was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The ratio of acoustic to electromagnetic wavelength is of this order.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
