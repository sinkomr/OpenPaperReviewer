# Group B: Quasi-static mechanics

### B-01: Tensile response

**Check.** Fig. 2a agrees with the text; the meaning of the shaded band and the number of specimens are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Fig. 2a shows monotonic hardening to about 1.8–1.9 MPa near stretch 8.5, with a shaded spread.

### B-02: Small-stretch hysteresis

**Check.** The loops at stretch 2 and 2.7 are nearly closed. The curves are offset along the stretch axis without saying so, which hides residual strain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** The CL-HEN loops in Fig. 2b are very narrow; no tabulated ratios are given.

### B-03: Fracture toughness

**Check.** Ratios 10.1/3.5 = 2.9 and 10.1/5.6 = 1.8 agree with the text. The specimen height H, which multiplies the result directly, and n are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Methods, Fracture toughness
- **Summary:** Values with spreads are reported from a standard pure-shear method; specimen dimensions and replicate numbers are not given.

### B-04: Compressive strength at 95% strain

**Claim (verbatim).** "At a compressive strain of 95%, its stress reached 90.2 ± 3.8 MPa, approximately 3.9 times that of SEN (22.9 ± 1.2 MPa)" (Results, p. 9; Fig. 2f; also Introduction, p. 3)

**Internal evidence.** Derivation: A0 = π(6 mm)² = 113 mm²; F = 90.2 N/mm² × 113 mm² = 10.2 kN (SEN: 22.9 × 113 = 2.6 kN). If 6 mm were the diameter, A0 = 28 mm² and F = 2.55 kN. If the plotted stress were true stress the force would be far higher (the area grows about 20-fold at 95% strain if volume is conserved), so that reading does not help. The ratio 90.2/22.9 = 3.9 is right.

**Literature.** A published dataset describes an Instron ElectroPuls E3000 with a 3 kN load cell [C-001]; this is one laboratory's configuration, and the manufacturer's rating was not opened.

**Alternatives.** A different load cell or frame, or a radius that is really a diameter, would each explain it; the paper gives nothing to choose among them.

**Standard practice.** Force range and specimen size should be consistent with the reported stress (P-5).

**Strongest reading.** CL-HEN reaches a higher compressive stress than SEN and HEN under the same protocol; the absolute value is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods, Compression tests; Fig. 2f; C-001
- **Would settle it:** State the load cell and machine used and the specimen diameter, and release the raw force-displacement data.
- **Summary:** For 6 mm radius cylinders, 90 MPa needs about 10 kN, above the 3 kN load cell reported for that Instron model; a dimension or instrument statement is wrong or missing.

### B-05: Tensile cycling at stretch 2.7

**Check.** Fig. 2e shows what the sentence says, for one specimen. The quoted 84–93% energy retention at larger stretches is in the missing Fig. S4 (B-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Summary:** The four plotted cycles overlap closely with small offsets.

### B-06: 5,000 compression cycles

**Claim (verbatim).** "At a maximum compressive strain of 90%, CL-HEN retained nearly unchanged stress–strain responses and returned close to its initial configuration after unloading" (Results, p. 9–10; Fig. 2h,i)

**Internal evidence.** Fig. 2i falls to about 80%, which the text states; Fig. 2h peak stress falls from about 37 to about 31 MPa, so 'nearly unchanged' overstates it. Derivation: 37 N/mm² × 113 mm² = 4.2 kN. At 0.1 s⁻¹, one 0→0.9→0 cycle takes 18 s, so 5,000 cycles take 9×10⁴ s = 25 h; no humidity or water-loss control is described.

**Literature.** Load cell of the same machine model: 3 kN [C-001].

**Alternatives.** Drying over a day would change the response; lubrication and platen friction are not described. Neither is excluded.

**Standard practice.** Long cycling of hydrogels needs water-loss control (P-12).

**Strongest reading.** Loops of similar shape persist over many cycles with a loss of about 20% in dissipated energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h,i; Methods, Compression tests; C-001
- **Would settle it:** Report load cell, waiting protocol, specimen height and mass before and after cycling, and humidity control.
- **Summary:** Loops persist, but 'nearly unchanged' overstates a fall to about 80% in energy that the paper reports; drying control and the load range (B-04) are open.

### B-07: Energy retention at larger stretches

**Check.** No main-text figure shows these values.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results, p. 9
- **Would settle it:** Supply Supplementary Fig. S4.
- **Summary:** The evidence is only in supplementary material that was not supplied.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
