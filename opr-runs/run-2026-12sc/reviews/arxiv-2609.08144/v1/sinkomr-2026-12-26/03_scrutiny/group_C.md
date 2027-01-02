# Group C: cavity performance

### C-01: Q 3–4 times copper across the tuning band

**Claim (verbatim).** "we achieved a quality factor 3–4 times higher than in copper cavities across its tuning band in an 8-T magnetic field." (abstract)

**Internal evidence.** Fig. 2b gives Q0 ≈ (1.7–2.3)×10^5 for 3.700–3.833 GHz, 133 MHz of the stated 3.21–4.05 GHz (16%). No copper cavity is measured, simulated or cited for this geometry. The review computes a geometry factor G ≈ 280 Ω for the TM010-like mode with this rod in the search band (calc_modes.txt).

**Literature.** Copper baselines the review can construct: copper surface resistance ≈5 mΩ at 7 GHz [C-002], scaled as ν^0.59 [C-001] to 3.75 GHz, gives 3.5 mΩ and Q_Cu ≈ 8×10^4; the measured OFHC polygon cavity, Q = 55,500 at 6.9 GHz [C-002], with an estimated G ≈ 390 Ω for its size, gives 4.9 mΩ at 3.75 GHz and Q_Cu ≈ 6×10^4. [19] quotes copper as Q ≲ 10^5 [C-001]. The paper's own copper figure is the same ceiling (p. 1), against which Q0 ≈ 2×10^5 is a factor of about 2.

**Alternatives.** Not an interpretive claim.

**Standard practice.** Same-geometry copper reference (P-17) and Q over the whole claimed range (P-18).

**Strongest reading.** In 3.70–3.83 GHz at 8 T, Q0 ≈ 2×10^5, roughly 2–4 times what a copper cavity of this shape would plausibly give (estimate, resting on two indirect copper values and a ν^0.59 scaling).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-001; C-002
- **Would settle it:** Q0 of a copper-walled version of the same cavity, and Q0 of the HTS cavity, across 3.21–4.05 GHz.
- **Summary:** Factor is plausible in the search band, but no copper reference is given and Q covers 16% of the tuning range.

### C-02: Q0 ≈ 2×10^5 across 3.7–4.0 GHz

**Claim (verbatim).** "enabling the cavity to reliably maintain Q0 ≈ 200, 000 across 3.7–4.0-GHz at 8 T [Fig. 2(b)]." (p. 3)

**Internal evidence.** Fig. 2b covers 3.700–3.833 GHz only; there Q0 ≈ 1.7–2.3×10^5.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Show the range claimed (P-18).

**Strongest reading.** Q0 ≈ 2×10^5 (±15%) over 3.700–3.833 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Q0 data for 3.833–4.0 GHz.
- **Summary:** The cited figure stops at 3.833 GHz.

### C-03: broadly tunable

**Claim (verbatim).** "using a broadly tunable high-temperature superconducting (HTS) haloscope" (abstract)

**Internal evidence.** Fig. 2a follows TM010 from about 3.90 to 3.68 GHz (≈220 MHz); physics data span 133 MHz. The stated range 3.21–4.05 GHz has no measured spectrum. The review's mode calculation reproduces that range for the stated geometry (3.20–4.03 GHz for offsets 16–0 mm), so it is what the design should give; this does not show that the built rod covers it without sticking or mode crossings.

**Literature.** End gaps cause mode crossings that can block parts of a range [C-008].

**Alternatives.** Not interpretive.

**Standard practice.** Mode map and Q over the claimed range (P-18).

**Strongest reading.** Tuning is shown over about 3.68–3.90 GHz (6%); the wider range is a design value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-008
- **Would settle it:** A measured mode map over 3.21–4.05 GHz with the cavity cold.
- **Summary:** Measured tuning is about 3.68–3.90 GHz; 3.21–4.05 GHz is not shown.

### C-04: TM010 tracked

**Check.** Fig. 2a shows a continuous TM010 trace with avoided crossings near 3.68 GHz and near 3.88–3.90 GHz; the search band between them is clear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The mode map shows the tracked mode through the search band.

### C-05: coupling adjustments

**Check.** Fig. 2b shows β ≈ 1.6–2.9 with jumps, around the value β ≈ 2 usually chosen for scan rate; Q0 ≈ Q_L(1+β) agrees (2×10^5/3 ≈ 0.67×10^5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent with the plotted values.

### C-06: oxidation from flux residue

**Claim (verbatim).** "incomplete cleaning of soldering flux residues caused localized oxidation of the REBCO lattice, partially exposing underlying silver protection and copper stabilizer layers." (p. 3)

**Internal evidence.** "Post-run inspection" is reported; no image, area estimate or chemical analysis is shown.

**Literature.** None cited.

**Alternatives.** Damage during delamination, soldering or thermal cycling would look similar.

**Standard practice.** Image or analysis (P-8).

**Strongest reading.** Damaged patches were seen.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Photographs and surface analysis of the patches with their area.
- **Summary:** The inspection is reported but nothing from it is shown.

### C-07: dielectric loss from a sapphire axle

**Claim (verbatim).** "Dielectric volume loss from the sapphire tuning axle (Qdielectric ∼ 109 ) is orders of magnitude smaller than Q0 and strictly negligible." (p. 3)

**Internal evidence.** No calculation; the axle is not otherwise described, and the rod is said to be held by a copper pivot pin at the bottom.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** A participation-ratio estimate (P-14). Low-loss sapphire with small field participation would plausibly give a very high Q.

**Strongest reading.** Sapphire loss is probably small.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** The simulated participation ratio and loss tangent used.
- **Summary:** The estimate and axle geometry are not given.

### C-08: fixed-frequency Q of 1.3×10^7

**Claim (verbatim).** "This architecture has yielded fixed-frequency quality factors up to Q0 ∼ 1.3 × 107 at 8 T [19]" (p. 2)

**Internal evidence.** Page 1 gives 1.4×10^7 for the same result.

**Literature.** [19], versions 1 and 2, gives 1.4×10^7 [C-001].

**Alternatives.** Not applicable.

**Standard practice.** P-13.

**Strongest reading.** The source reports 1.4×10^7.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: pp. 1–2; C-001
- **Would settle it:** Using one value.
- **Summary:** The source and page 1 say 1.4e7, not 1.3e7.

### C-09: copper near Q ≲ 10^5

**Check.** Consistent with [19]'s statement and with the copper values in [18] scaled as above [C-001, C-002]; [13] (anomalous skin effect) was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with copper values in the cavity sources read.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
