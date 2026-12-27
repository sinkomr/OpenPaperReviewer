# Group C: Corbino-disk bulk resistivity

### C-01: Training raises the maximum bulk resistivity at all temperatures shown

**Check.** Fig. 3, read at 300 dpi (± 0.1): at 4.2 K the cycles after the first give ρ/ρuntr ≈ 4.05, 2.9, 2.45 and a plateau ≈ 2.4; at 30 K ≈ 2.7 then 2.0–2.3; at 60 K ≈ 2.2 then 2.0–2.2. The first cycle (Vg,min ≈ 0) is below 1 at 4.2 K (≈ 0.9), so training does not raise ρ in every cycle; the claim is about the training sequence, and holds for all but the first cycle. One device, one cooldown (Fig. 5 is a different cooldown with the optimum shifted from −0.5 to −1 V).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 7
- **Summary:** ρ rises 2–4× in all but the first cycle at all three temperatures, on one device.

### C-02: Factor four at 4.2 K, more than two at 60 K

**Check.** Fig. 4b: ratio 4.0 at 4.2 K, 2.2 at 60 K (± 0.1); Fig. 3 agrees (4.05, 2.2). Fig. 4a: 4.9 / 1.2 MΩ/□ = 4.1. The factor four applies to the single best cycle (Vg,min = −0.5 V); the fully trained state (−5 V) gives 2.85 / 1.2 = 2.4. The claim says "the maximum", which is what is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** values reproduce from Figs. 3 and 4; the factor four is the best cycle, the trained plateau is about 2.4.

### C-03: 300 %, 120 %, 60 % at 4.2, 60, 80 K

**Check.** Fig. 4b: 4.0 → +300 %, 2.2 → +120 %, 1.6 → +60 % (± 0.1, i.e. ± 10 percentage points). Recomputed from Fig. 4a (inset, 80 K): 0.020 / 0.013 = 1.5 ± 0.2, consistent with 1.6. Agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the percentages follow from Fig. 4a/b within reading uncertainty.

### C-04: Fourfold bulk gain at 4.2 K, gains to at least 80 K

**Claim (verbatim).** "Corbino measurements reveal a fourfold higher maximum bulk resistivity at 4.2 K, with gains persisting to at least 80 K." (Abstract, p. 1)

**Internal evidence.** The measurement is direct (Corbino geometry, ρb = 2πR/ln(D2/D1), contact resistance assumed negligible: with ρ ≈ 3–5 MΩ/□ the disk resistance is R = ρ ln(8/3)/2π ≈ 0.5–0.8 MΩ, far above any plausible contact resistance). The ratios are 4.0 (4.2 K), 2.2 (60 K), 1.6 (80 K), 1.3 (95 K) (Fig. 4b ± 0.1). Two points qualify the wording. First, "persisting" means that retraining at each temperature again raises ρ: SI S2 says the gate was returned to 0 V and the training procedure repeated at each temperature; it does not show that a state trained at 4.2 K persists on warming. Second, the reference is the first down-sweep at each temperature, whose thermal and gate history is not stated; if the device was not thermally cycled between temperatures, later "untrained" references are partly trained, which would make the ratios conservative. The gain also shrinks from 4.0 to 1.3 over the range while ρb,max falls from 4.9 to ≈ 0.011 MΩ/□ (a factor ≈ 450): the temperature dependence of ρb dwarfs the training effect.

**Literature.** Ref. [12] (C-001) reports training at each temperature and hysteresis limiting it at higher temperature; consistent.

**Alternatives.** Thermal-history differences and sweep-direction effects (the reference is a down-sweep, the trained values are up-sweep maxima) could contribute; the Hall-bar down-sweep values do not change with training (Fig. 2), which suggests that the reference state is a stable one.

**Standard practice.** State thermal history and repeat on a second device (P-20, P-6).

**Strongest reading.** In one Corbino disk (wafer B, HfO₂), the maximum bulk resistivity after training exceeds that of the first untrained down-sweep by a factor ≈ 4 at 4.2 K, ≈ 2.2 at 60 K, ≈ 1.6 at 80 K and ≈ 1.3 at 95 K, with training repeated at each temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3–4, SI S2; C-001
- **Summary:** shown directly on one device; "persisting" means retrained at each temperature, and the gain falls from 4× to 1.3×.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (D-01, D-11, E-01, E-02, E-03)
- Registry changes made in this phase: none
