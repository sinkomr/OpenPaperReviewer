# Group C: Floquet origin

### C-01: gap only while driven

**Check.** At ±300 fs the EDCs are described by two peaks (reviewer's refit: two peaks adequate; four add little), and at 0–67 fs they need more (Fig. 3g). The plotted Δ = 0 points are set by the two-peak model and carry no upper limit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The splitting appears only near time zero.

### C-02: coherent Floquet sidebands

**Claim (verbatim).** "reveals gap opening at Floquet band crossings, accompanied by coherent Floquet sidebands" (abstract)

**Internal evidence.** The difference image (Fig. 3f) and intensity trace (Fig. 3i) show weak replicas during the pump. Nothing measured separates Floquet replicas from Volkov replicas or their interference; the stated reason for excluding Volkov states does not hold (A-05).

**Literature.** Choi et al. and Merboldt et al. used polarization dependence to separate the contributions in graphene [C-002, C-003].

**Alternatives.** Volkov (laser-assisted photoemission) sidebands have the same energy spacing and timing.

**Standard practice.** Polarization-dependent sideband intensity (P-25).

**Strongest reading.** Pump-induced sidebands accompany the gap. The gap implies Floquet dressing, so they should contain a Floquet part, but its share against Volkov emission is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Fig. 3f,i, p.8; C-002; C-003
- **Would settle it:** Sideband intensity against polarization angle, fitted with Floquet-Volkov theory.
- **Summary:** Sidebands are seen, but their Floquet part is not separated from Volkov replicas.

### C-03: timing window

**Check.** Pump 135 fs and probe 66 fs give a cross-correlation of √(135² + 66²) = 150 fs, as stated. Δ at ±67 fs is about 145 meV against 220 meV at zero, compatible with a field-following gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both signals follow the pump-probe overlap.

### C-04: time domain confirms Floquet origin

**Claim (verbatim).** "This suggests that they are both driven by the coherent light fields, confirming their Floquet origin from the time domain perspective." (pp.8–10)

**Internal evidence.** Coincidence with the pump shows that the effect needs the pump field or something as fast. Any instantaneous pump-driven effect, including Volkov sidebands, has the same timing.

**Literature.** Aeschlimann et al. find pump-coincident broadening and replicas without gaps [C-004].

**Alternatives.** Field-driven lineshape change; Volkov replicas.

**Standard practice.** Origin tests are the fluence and polarization dependences, not timing alone (P-8).

**Strongest reading.** The timing is consistent with a Floquet origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3h,i; C-004
- **Would settle it:** The polarization-angle dependence of both signals.
- **Summary:** Timing is consistent with, but cannot confirm, a Floquet origin.

### C-05: √F scaling

**Claim (verbatim).** "the light-induced gap ∆ scales with the pump fluence F and the light field E by ∆ ∝ √F ∝ E" (p.10)

**Internal evidence.** ED Fig. 3k: 173 ± 24, 191 ± 19, 215 ± 16, 237 ± 16 meV at 2.1–4.1 mJ/cm². A weighted log-log fit gives exponent 0.45 ± 0.19. With exponent 0.5 χ² = 0.1, with 1 it is 8.6, with 0 it is 5.9 (3 degrees of freedom). The range is only a factor of 2 in fluence.

**Literature.** Linear field scaling of the gap is expected [C-012]; reported for black phosphorus [C-010].

**Alternatives.** A fit bias that grows with linewidth would have to mimic the square root.

**Standard practice.** A wider fluence range (P-21).

**Strongest reading.** The data agree with √F and disfavour Δ ∝ F.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Exponent 0.45 ± 0.19 agrees with the expected 0.5 over a narrow range.

### C-06: gap at 600 meV drive

**Check.** ED Fig. 4d,e shows a splitting of about 0.26 eV at a momentum farther from K than for 490 meV, as resonance at larger |k| requires. The text gives no value or uncertainty for it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A splitting moves with the drive energy as expected.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
