# Group C: CsCr3Sb5

### C-01: AP order

**Check.** Ref. [19] (preprint) describes a concurrent density-wave and antiferromagnetic transition [C-004]; Fig. 3a shows the anomaly near 55-58 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited study reports intertwined density-wave and antiferromagnetic order near this temperature.

### C-02: SC dome

**Check.** Ref. [19] preprint: superconductivity above 3.6 GPa up to 8 GPa, maximum Tc onset 6.4 K at 4.2 GPa [C-004]. The range is approximately right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The source preprint gives a dome from about 3.65 to 8 GPa with maximum onset 6.4 K.

### C-03: ZBCP at 5 GPa

**Check.** Zero-bias value 0.728 against 0.592 at 8 K (Fig. 3b): a ratio of 1.23.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3b shows a clear cusp-like zero-bias maximum at 1.6 K that broadens on warming.

### C-04: ZBCP as hallmark

**Claim (verbatim).** "Such a ZBCP is widely regarded as a hallmark of unconventional superconductivity, typically arising from sign-changing order parameters that support Andreev bound states at interfaces." (Results, CsCr3Sb5, pp. 5-6)

**Internal evidence.** The paper offers no test of the transport regime for the CsCr3Sb5 contact.

**Literature.** A zero-bias enhancement from critical current in thermal-regime contacts is demonstrated [C-012]; broadened dips can make a zero-bias maximum look like a sharp peak [C-011]; heating strongly affects point-contact conductance [C-013].

**Alternatives.** Order-of-magnitude, assuming the thermal regime with the Wiedemann-Franz law: T_eff² = T² + V²/(4L), L = 2.44e-8 V²/K². At V = 2 mV, V/(2√L) = 0.002/(3.12e-4) = 6.4 K. The half width of the 1.6 K peak (about 2 mV) then corresponds to T_eff = 6.6 K, close to Tc (about 6.4 K). So a heating origin has the right scale and must be excluded.

**Standard practice.** P-9, P-24 not met.

**Strongest reading.** A sign-changing gap is one possible origin of the peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-012; C-011; C-013
- **Would settle it:** Show the junction is ballistic or spectroscopic: several junction resistances, no change of peak shape with contact size, and field dependence.
- **Summary:** Sign-changing gaps can give such peaks, but so can thermal and critical-current effects in non-ballistic contacts, so a peak alone is not a hallmark.

### C-05: ZBCP vs T

**Check.** Fig. 3b: the peak falls from 0.728 (1.6 K) to 0.619 (5 K) and is gone into a broad maximum at 8 K. A thermal or critical-current feature would also vanish at Tc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown at four temperatures.

### C-06: d-wave fit

**Check.** Fig. 3c: the fits follow all three spectra. Z, injection angle and broadening model are not all reported and no s-wave or thermal alternative is fitted (P-26); the statement is only that the features are captured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The curves follow the normalized data; this shows adequacy of the fit, not uniqueness.

### C-07: gap 2.3 meV

**Claim (verbatim).** "yielding Δ(0) ≈ 2.3 meV and a strong-coupling ratio 2Δ(0)/kBTc ≈ 8.2" (Results, CsCr3Sb5, p. 6)

**Internal evidence.** Recomputed: 4.6/(0.08617 x 6.5) = 8.2; with zero resistance near 4.5 K: 4.6/(0.08617 x 4.5) = 11.9. Γ is about 1.0, 1.6, 3.4 meV at 1.6, 3, 5 K, that is 0.4, 0.7 and 1.7 times Δ; kBT is 0.14 meV at 1.6 K, so Γ is about 7 kBT. Δ(T) has three points and does not show closure.

**Literature.** No independent gap measurement is cited for this compound.

**Alternatives.** If the peak is partly thermal or critical-current in origin (C-04), Δ is not a gap. Fit degeneracy among Δ, Γ and Z is not examined.

**Standard practice.** P-22, P-26.

**Strongest reading.** A d-wave BTK parameterisation with Δ near 2 meV describes one junction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c,d
- **Would settle it:** Several ballistic junctions of known orientation, fitted with all parameters and uncertainties stated, giving a consistent gap.
- **Summary:** The value rests on an untested model with large broadening, unreported parameters and an onset Tc; with zero-resistance Tc the ratio is about 12.

### C-08: consistent with unconventional

**Claim (verbatim).** "These results provide spectroscopic evidence consistent with unconventional pairing" (Results, CsCr3Sb5, p. 6)

**Internal evidence.** One junction, one pressure, zero field. No control contact in which the peak should be absent.

**Literature.** Critical-current and thermal enhancement produce similar peaks [C-012], [C-011].

**Alternatives.** Thermal or critical-current regime (C-04), and Josephson coupling between grains or weak links, are not excluded.

**Standard practice.** P-7, P-9, P-11.

**Strongest reading.** The spectra do not rule out unconventional pairing and resemble spectra reported for it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-012
- **Would settle it:** Field dependence, junction-resistance dependence and, on oriented faces, directional spectra; or an independent probe of the gap.
- **Summary:** A zero-bias peak is compatible with unconventional pairing but does not discriminate it from ordinary contact effects.

### C-09: d-wave character

**Claim (verbatim).** "likely d-wave character, in pressurized CsCr3Sb5" (Results, CsCr3Sb5, p. 6)

**Internal evidence.** No s-wave, s±, or heating alternative is fitted. Junction orientation is not stated; the text concerns a silver-paste dot on a crystal.

**Literature.** For an in-plane d(x²-y²) or d(xy) gap, zero-energy bound states need a sign change between incident and reflected momenta, which occurs for in-plane injection; directional point-contact data on a nickelate show a V shape with peaks for c-axis and a zero-bias peak only for in-plane contacts, within a d-wave reading [C-005].

**Alternatives.** If the contact is on the ab face, a sharp d-wave bound-state peak is not expected from the ideal geometry; soft contacts sample rough facets, so it is not excluded either.

**Standard practice.** P-27.

**Strongest reading.** The data can be parameterised by a d-wave model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-005; C-011
- **Would settle it:** Directional spectra on c-axis and in-plane faces, plus s-wave and d-wave fits compared quantitatively.
- **Summary:** Only a d-wave fit is shown; the crystal face and injection direction are not given, and c-axis injection would not produce d-wave bound states.

### C-10: agreement with [27-30]

**Claim (verbatim).** "in good agreement with recent experiments and theoretical predictions [27-30]." (Results, CsCr3Sb5, p. 6)

**Internal evidence.** The sentence joins "likely d-wave character" to [27-30].

**Literature.** Ref. [27] (read as arXiv v2 and published abstract): a leading s± and a competing (dxy, dx²-y²) order [C-002]. Ref. [29] is an optical study of density-wave and nematic order with no pairing-symmetry result [C-008]. Ref. [30] treats electronic structure and magnetism (abstract) [C-009]. Ref. [28] is a review centred on AV3Sb5 whose abstract mentions possible unconventional superconductivity in CsCr3Sb5 and names no pairing symmetry (abstract) [C-010].

**Authors' reply.** The paper says theory predicts that nodal states, including d-wave, can be stabilized (p. 6); [27] does list d-wave, as the competing state, and its leading s± is sign-changing with line nodes. So the agreement holds for unconventional, possibly nodal pairing, not for d-wave as the favoured state.

**Alternatives.** None.

**Standard practice.** P-12.

**Strongest reading.** The data are compatible with a calculation predicting unconventional spin-fluctuation pairing in which s± leads and d-wave competes [27]; no cited experiment reports a pairing symmetry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-008; C-009; C-010
- **Would settle it:** Cite a work that measures or predicts d-wave pairing as the leading state, or state that theory favours s±.
- **Summary:** Agreement holds only for unconventional pairing: the main theory cited finds s± leading with d-wave competing, and no other cited source was found to report a pairing symmetry.

### C-11: theory citation

**Claim (verbatim).** "theoretical studies have predicted that strong antiferromagnetic fluctuations and flat-band-enhanced correlations can stabilize nodal pairing states, including the dxy and dx2-y2-wave pairing symmetries [27]." (Results, CsCr3Sb5, p. 6)

**Internal evidence.** The sentence is literally compatible with [27], which has line nodes in its s± solution and a competing d-wave.

**Literature.** [C-002].

**Alternatives.** None.

**Standard practice.** Citation accuracy.

**Strongest reading.** The calculation allows nodal states, with s± leading and d-wave competing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Add that s± is the leading solution in the cited calculation.
- **Summary:** Ref. [27] does list d-wave, but as the competing state; its leading solution, s±, is omitted.

## Group C summary

- Verdicts: 5 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-08, C-09
- Registry changes made in this phase: none
