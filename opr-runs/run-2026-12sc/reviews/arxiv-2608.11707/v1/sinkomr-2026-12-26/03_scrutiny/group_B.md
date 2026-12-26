# Phase 3: Group B, Transport circuits and reference films

### B-01: Reference Tc0 values

**Check.** Fig. 3b supports the three values to about 2 K. No Tc0 criterion or sample thickness is given. The heterostructure value, probes on the top layer, is essentially the YBCO value (see B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** The marked values agree with the plotted drop to the noise floor.

### B-02: What the interface circuit measures

**Claim (verbatim).** "To avoid possible parallel conduction [20] and ensure the current flows through the interface, the process in Fig. 1 was taken." (Sec. 3.2, p. 7)

**Internal evidence.** In Fig. 4c, I3+ and V3+ sit on the top square and V3- and I3- on bare YBCO, so current must enter the YBCO. But once YBCO superconducts, it takes the current close to the I3+ contact. Little or no current then flows in the top layer near V3+, and a high-impedance voltage probe there floats at the potential of the YBCO below. The V3+ to V3- voltage is then the drop along YBCO, whatever the top layer does, insulating included, provided the YBCO beneath and between the contacts is continuous and superconducting.

**Literature.** Reference [20] concerns parallel multifilament tapes [C-009].

**Alternatives.** The paper's own Fig. 3a is a test: with all probes on the top layer, the bilayer (top thickness not stated) reads like YBCO (linear, Tc0 90 K) and not like (Cu,C)-1234 (saturating, Tc0 80 K). The underlayer dominates even when the circuit is meant to sample the top.

**Standard practice.** A vertical (mesa or crossbar) junction, or a circuit in which the supercurrent is forced along a length of the top layer not backed by YBCO, is needed (P-16).

**Strongest reading.** The circuit forces current across the interface under one contact; it does not make the voltage sensitive to the top film's superconductivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 3a, 4c
- **Would settle it:** Repeat the Fig. 4c measurement with an insulator of known properties (for example PrBa2Cu3O7) in place of the top layer.
- **Summary:** Current crosses the interface, but the voltage pair can read the YBCO underneath, and parallel conduction is not avoided.

### B-03: Resistivity saturation

**Claim (verbatim).** "The emergence of resistance saturation may be derived from the MIR limitation [24]" (Sec. 3.2, p. 7)

**Internal evidence.** Figs. 3a and 3f show a nearly flat or slightly non-monotonic normal state. Only normalized values or ohms without geometry are given.

**Literature.** [24] reports saturation in lightly doped La2-xCexCuO4 at resistivities roughly consistent with the MIR estimate at low carrier density [C-006]; the argument there is a resistivity value.

**Alternatives.** Grain-boundary or a-axis/c-axis mixed conduction, and weak localization compensating a metallic slope, give flat R(T) too.

**Standard practice.** Resistivity and a carrier-density estimate are needed (P-17).

**Strongest reading.** The normal state is flat; its cause is open. The claim is worded as a possibility but is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3f; C-006
- **Would settle it:** Resistivity from measured geometry, compared with the MIR value.
- **Summary:** No resistivity is given, so the Mott-Ioffe-Regel comparison cannot be made.

### B-04: Field dependence

**Check.** Fig. 3c gives zero resistance near 66 K at 9 T and near 82 K at 0 T. The sample's thickness, circuit and field direction are not given, so this says nothing about the recovery series.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** R reaches zero near 66 K at 9 T.

### B-05: Degradation in the multi-step process

**Claim (verbatim).** "the YBCO underwent the growth process of (Cu,C)-1234 and (Cu,C)-1234 grown on YBCO layer both lowered the quality than solely prepared ones." (Sec. 3.2, p. 8)

**Internal evidence.** YBCO falls from Tc0 91 to 78 K (one curve) and the 188 nm (Cu,C)-1234 arm reads 73.5 K against 80 K for a separately grown film.

**Literature.** No outside source.

**Alternatives.** The (Cu,C)-1234 reference arm in Fig. 1d lies on LAO, not on YBCO, so its drop cannot be an effect of growth on YBCO; the paper attributes it to CO2 gradients, and oxygen loss for YBCO, without tests.

**Standard practice.** Replicates and a thickness for each compared film would be needed (P-12).

**Strongest reading.** Films made in the multi-step process have lower Tc than separately grown ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 3b, 3d, 3f
- **Would settle it:** Tc of repeated single and multi-step films with stated thickness.
- **Summary:** Both reference arms have lower Tc, but the (Cu,C)-1234 arm is on LAO, and the causes are conjecture.

### B-06: Comparability of the three circuits

**Claim (verbatim).** "This configuration minimizes sample-to-sample variations and enables a direct evaluation of the superconducting proximity effect by comparing the transport behavior of the isolated films with that of the heterostructure." (Sec. 2.4, p. 5)

**Internal evidence.** Arms on one substrate share a growth run. S1 to S4 are four growth runs, and only one YBCO-after curve (Fig. 3d) is shown, for an unnamed one. The S1 to S3 bilayer Tc0 (60 to 67.5 K) lie well below that 78 K, so the YBCO under each bilayer cannot be taken as known.

**Literature.** No outside source.

**Alternatives.** Differences between bilayers may come from each run's YBCO, oxygen content or contacts.

**Standard practice.** The control needed is the V3 circuit reading for the matching bare YBCO and a non-superconducting overlayer (P-7).

**Strongest reading.** Arms on one substrate share a growth run (Sec. 2.4), which limits run-to-run differences between them; position still differs (p. 8), and the circuits give no direct test of proximity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 3d, 4
- **Would settle it:** Show the YBCO arm for each of S1 to S4.
- **Summary:** Arms share a growth run, but the bilayer circuit does not isolate the top layer and each thickness is a different substrate.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
