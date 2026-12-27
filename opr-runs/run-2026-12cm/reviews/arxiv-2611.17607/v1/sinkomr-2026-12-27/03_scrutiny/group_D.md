# Group D: Impedance measurements and their interpretation

### D-01: gap maxima at end and DW nodes only

**Check.** Digitised: maxima at 22.8 kHz (end and DW, C3=33 nF); the bulk trace has a minimum there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6 shows gap maxima at the end and DW nodes and none at the bulk node.

### D-02: bulk-node maxima agree with LDOS

**Check.** Digitised bulk peaks against model: ratios 1.04 to 1.09 in Fig. 6(a), 1.04 to 1.07 in 6(c). Closely spaced odd and even pairs are not all resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Measured bulk-node peaks lie 4 to 9% above the model frequencies, within what 10% parts allow.

### D-03: separate end and DW gap maxima at C3=10 nF

**Check.** Model 21.1 and 27.6 kHz; digitised 21.8 and 28.2 kHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The end peak stays near 22 kHz and the DW peak moves to 28 kHz, as the model predicts within 2 to 3%.

### D-04: DW-node band maxima match the LDOS

**Claim (verbatim).** "the impedance measured in the DW site exhibits greater maxima within the bands, matching the theoretical LDOS." (Sec. IV, p. 16, Fig. 6)

**Internal evidence.** Digitised DW-node peaks against mirror-even model frequencies (kHz). C3=10 nF: 37.2/37.1, 45.3/41.6, 53.6/50.4, 69.7/66.7, 106.5/101.6, 215/210.8; ratios 1.00 to 1.09. C3=33 nF: 46.9/41.1, 55.1/49.0, 71.9/63.6, 107/94.2, about 220/187.4; ratios 1.12 to 1.17, against 1.04 to 1.09 for the bulk node. Between the two settings the model moves these peaks up by 1 to 12%; the measured ones stay within 4% of each other. A lossy simulation (11 ohm, frequencies scaled by 1.06) also predicts a DW-node peak of about 340 ohm near 199 kHz at C3=33 nF; the measured trace stays below about 35 ohm there, with only a weak broad maximum (about 31 ohm) near 221 kHz.

**Literature.** None cited.

**Alternatives.** A C3 value or connection different from nominal, a mislabelled trace, or loading would each do it; the paper gives nothing to decide.

**Standard practice.** Overlay the predicted impedance and show raw points (P-2, P-10, P-12).

**Strongest reading.** DW-node band maxima are much larger at C3=10 nF and match the model there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a-d; digitisation
- **Would settle it:** Repeat of the C3=33 nF DW-node sweep with measured C3, raw data released.
- **Summary:** Amplitudes are larger at C3=10 nF and those peaks match within 9%, but the C3=33 nF DW peaks sit 12 to 17% high.

### D-05: resonances at the coupling energies

**Check.** Fig. 6(c): the DW trace peaks near 107 and 215 kHz where the bulk trace (all modes) also shows 95 and 185 kHz without DW counterparts. Lower pairs are too close to separate. The C3=33 nF trace is less clear (D-04). What the selection demonstrates is judged in D-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** At C3=10 nF the DW-node peaks fall at the mirror-even modes and not at the isolated odd modes near 89 and 175 kHz.

### D-06: direct evidence of bulk-topological coupling

**Claim (verbatim).** "the topoelectrical platform provides direct experimental evidence of the selective bulk-topological coupling." (Sec. V, p. 17; Sec. IV, p. 16)

**Internal evidence.** The observation used is that the DW node responds to every other band mode (D-05). Odd modes have a node at the centre of a mirror-symmetric circuit, so they cannot appear there for any value of C3, including values giving eps_G=0, and independently of whether the centre is a topological DW. The alternation is therefore not a signature of coupling between a topological state and bulk states. No measurement changes topology while keeping symmetry, or breaks symmetry while keeping topology.

Sec. IV (p. 16) words the result more narrowly, as evidence of 'the affected and unaffected states'; that narrower statement stands. The Sec. V wording adds the topological mechanism.

**Literature.** No outside source is needed for the parity argument.

**Alternatives.** Mirror symmetry: nothing in the paper rules it out, and it predicts the same peaks. With 10% parts the symmetry is only approximate, which would weaken the odd-mode suppression rather than create it.

**Standard practice.** A control circuit: uniform couplings, or unequal domain lengths (P-3, P-4, P-13).

**Strongest reading.** Impedance at the central node selects the mirror-even modes predicted by the model, direct evidence for which modes can respond to a potential there.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6c,d, Fig. 5; symmetry argument
- **Would settle it:** The same sweep on a circuit with unequal domains or no DW.
- **Summary:** The data show that only mirror-even modes appear at the central node, which any mirror-symmetric chain does, topological or not.

### D-07: single DW-node maximum at C3 = 1 µF

**Check.** Model 4.98 to 5.0 kHz; Fig. 7(a) peak at about 5 kHz. The height is addressed in C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** One peak at about 5 kHz, as the model predicts (5.0 kHz).

### D-08: observed DW state confirms the spectral evolution

**Claim (verbatim).** "the emergence of a localized DW state outside the original band gap was experimentally observed, confirming the spectral evolution predicted by the theoretical analysis." (Sec. V, p. 18)

**Internal evidence.** With C3 = 1 µF, 1/(2 pi sqrt(L (C3 + 2 C1))) = 1/(2 pi sqrt(1 mH × 1.02 µF)) = 4.98 kHz: the peak is the resonance of the DW node's own inductor and capacitance, with the rest of the chain a 2% correction. It confirms that a large local capacitance makes a localised resonance. It does not show that the state developed from the outermost bulk mode, since no intermediate C3 above C2 - C1 is measured. The C3=10 nF sweep (eps_G = -27 nF) does show a DW-node peak near 215 kHz above the band modes, consistent with a split-off state on the other side; it was not followed with localisation data.

Sec. IV (p. 17) says the result 'is consistent with' the predicted evolution, which holds; Sec. V says it confirms it.

**Literature.** None cited.

**Alternatives.** An ordinary defect resonance, which occurs in a chain without topology (A-07), explains the 5 kHz peak; nothing excludes it.

**Standard practice.** Intermediate C3 values and the response at neighbouring nodes would show the hand-over and the localisation (P-3, P-12).

**Strongest reading.** A resonance outside the bands appears at the DW node at large |eps_G|, at the frequency the circuit model predicts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7a, Fig. 6c, Eq. 4; calculation
- **Would settle it:** A sweep of C3 through positive eps_G with responses at the DW and neighbouring nodes.
- **Summary:** A split-off resonance is observed, but at C3 = 1 µF it is the bare LC tank of the DW inductor and C3 and does not test how the shift accumulates.

### D-09: resonances accurately reproduce the LDOS

**Claim (verbatim).** "Impedance spectroscopy measurements revealed resonances that accurately reproduce the theoretical local density of states" (Sec. V, p. 17; Abstract)

**Internal evidence.** Recomputed model frequencies against digitised peaks: bulk-node ratios 1.04 to 1.09, gap peaks 1.02 to 1.08, DW node at C3=10 nF 1.00 to 1.09, DW node at C3=33 nF 1.12 to 1.17 (D-04). The data and LDOS are in separate panels in different units; closely spaced pairs are not resolved; heights are not compared, and the LDOS omits the losses that dominate the widths (C-04). Component tolerances of 10% allow a common shift of about 10%, not a trace-dependent one.

**Literature.** [C-003] shows ideal and measured impedance side by side for a topolectrical SSH circuit.

**Alternatives.** Component spread explains a few percent. It does not explain why one trace is offset more than others taken on the same circuit.

**Standard practice.** Overlay the simulated impedance of the measured circuit and propagate tolerances (P-2, P-10).

**Strongest reading.** The measured resonances correspond to the model's modes with a mostly common upward offset of about 6%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7; digitisation and simulation
- **Would settle it:** Measured component values, released data and an overlaid lossy circuit simulation.
- **Summary:** Peak positions agree to roughly 10%, with 12 to 17% for one trace; no overlay, uncertainty or heights comparison is given.

## Group D summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
