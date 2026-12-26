# Group D: Qubit test, significance and imported statements

### D-01: Transmon T1 averages

**Check.** Means of the ten bars in Fig. S14d give about 96 µs (T1) and 149 µs (echo); Q6 is 121 ± 23 µs in panel c. The ± values are spreads, not standard errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the bar heights.

### D-02: Compatible with junction processing, 100 µs

**Check.** One chip of ten transmons with 68-121 µs supports "can support" at this level. It does not compare against another film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ten working transmons with mean T1 near 96 µs.

### D-03: T1 shows loss beyond Purcell and surface TLS

**Claim (verbatim).** "The measured T1 therefore indicates loss beyond the estimated Purcell and surface-TLS contributions"

**Internal evidence.** With 1.64×10⁻³, T1,TLS = 270-420 µs. With 3.1×10⁻³ (B-07) it is 145-225 µs; adding Purcell rates of 240-1200 µs gives about 90-190 µs, which covers much of the measured 68-121 µs.

**Literature.** None.

**Alternatives.** Junction loss and surface damage may still contribute; they are not excluded.

**Standard practice.** A loss budget needs per-qubit values with uncertainty (P-22).

**Strongest reading.** Some excess loss is possible for some qubits.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-07
- **Basis:** paper: Eq. 14; Table S4; Fig. S7f
- **Would settle it:** Per-qubit budget with the tan δ uncertainty propagated.
- **Summary:** With the loss tangent most D5 resonators give, the two estimated channels can account for the measured T1.

### D-04: Suitable for full quantum processors

**Claim (verbatim).** "Ti-seeded, room-temperature-grown α-Ta(110) films are shown suitable for full quantum processor fabrication."

**Internal evidence.** One ten-transmon chip diced from WA13, with designed-minimal connectivity.

**Literature.** None.

**Alternatives.** Processor-level requirements (couplers, air bridges, wafer uniformity, seed thickness uniformity at 1 ML) are untested.

**Standard practice.** Such a claim needs wafer-scale and multi-qubit-operation data (P-12).

**Strongest reading.** The film supports working transmons on one chip.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. S13
- **Would settle it:** Wafer maps of phase and T1 across several chips.
- **Summary:** One test chip with no gates, uniformity or yield data.

### D-05: A reliable route to low-loss α-Ta

**Claim (verbatim).** "Our results establish ultrathin seed-layer engineering as a reliable alternative route to reproducible, low-loss α-Ta films"

**Internal evidence.** Phase: A-02, A-07. Loss: B-04. Low loss means comparable to the films made here; parity with the best published values is B-01.

**Literature.** Consistent with seeded routes elsewhere [C-004] [C-006].

**Alternatives.** Process-limited loss could mask film differences.

**Standard practice.** "Reliable" is supported by a modest number of films within one material stack; window breadth is A-03.

**Strongest reading.** Within the tested settings the seed route gives α films with resonator loss on a par with the high-temperature recipe.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1; Figs. 2, S7
- **Summary:** Phase reproduces in two systems and loss matches the other films made here.

### D-06: Clarifies role of purity and disorder

**Claim (verbatim).** "our study also helps clarify how purity and disorder-related material characteristics are reflected in resonator performance."

**Internal evidence.** No RRR, impurity analysis, rocking-curve width or defect density is reported for any film.

**Literature.** Bahrami et al. show what such a link needs: transport and structural measures [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Needs a measured material variable (P-24).

**Strongest reading.** The paper compares growth routes and treatments, not measured purity or disorder.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods; Sec. 1
- **Would settle it:** RRR and defect metrics for each wafer set against loss.
- **Summary:** No purity or disorder quantity is measured.

### D-07: Hydrogen loss partly recovers on annealing

**Claim (verbatim).** "Hydrogen incorporation during oxide removal has been reported to introduce additional microwave loss in α-Ta, with partial recovery after vacuum annealing"

**Internal evidence.** Sec. 5 citation of [8].

**Literature.** Lozano et al. report that 500 °C vacuum annealing "fully removes hydrogen and restores" the quality factors; the added loss is power-independent and was found after 10 vol% HF for 3 minutes or longer; BOE was not tested [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Report the source as it is.

**Strongest reading.** Hydrogen loss has been reported and reversed by annealing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Change "partial" to "full" and note the acid and loss type.
- **Summary:** The cited work reports full recovery.

## Group D summary

- Verdicts: 3 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
