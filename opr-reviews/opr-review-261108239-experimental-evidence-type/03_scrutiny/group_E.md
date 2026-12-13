# Group E: Field-sweep hysteresis

Figure re-read at 300 dpi before writing (Fig. 3, p. 3). Edges of the superconducting window, taken where C crosses halfway between the normal value and the edge peak (readings to about ±1 Oe):

| Panel | Sweep | Lower edge | Upper edge | Centre | Width |
|---|---|---|---|---|---|
| (a) 2.00 K | up (black) | ≈ −13 Oe | ≈ +9 Oe | ≈ −2 Oe | ≈ 22 Oe |
| (a) 2.00 K | down (red) | ≈ −23 Oe | ≈ +3.5 Oe | ≈ −10 Oe | ≈ 27 Oe |
| (b) 1.90 K | up (black) | ≈ −28.5 Oe | ≈ +23.5 Oe | ≈ −2.5 Oe | ≈ 52 Oe |
| (b) 1.90 K | down (red) | ≈ −37.5 Oe | ≈ +15.5 Oe | ≈ −11 Oe | ≈ 53 Oe |

The crystal and the field orientation used for Fig. 3 are not stated, nor the field step, whether each point was taken at a stabilized field, the sweep range before each branch, or any magnet reset.

### E-01: Hysteresis between up and down sweeps

**Check.** In nominal field, the down-sweep window is displaced by ≈8 Oe (2.00 K) and ≈8.5 Oe (1.90 K) towards negative field relative to the up-sweep window, at both edges, well beyond the field step (≈2 Oe) and reproduced at two temperatures. A hysteresis in nominal field is observed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: The hysteresis confirms supercooling

**Claim (verbatim).** "The hysteresis observed between field-up and field-down sweeps (Fig. 3) confirms the presence of supercooling during the superconducting-to-normal phase boundary traversal." (Sec. III.C, p. 2)

**Internal evidence.** Supercooling in a symmetric field loop would make the normal-to-superconducting edge of each sweep (lower edge of the up sweep, upper edge of the down sweep) sit at smaller |H| than the superconducting-to-normal edge, so the up-sweep window would be centred at positive field and the down-sweep window at the same distance on the negative side; the two centres would straddle zero. In Fig. 3 both centres are negative (≈ −2 and ≈ −10 Oe at 2.00 K; ≈ −2.5 and ≈ −11 Oe at 1.90 K). So the nominal field is offset from the field at the sample by roughly −6 to −7 Oe on average, and this offset is not corrected. Read in nominal field, the up branch even has the opposite asymmetry to supercooling (normal-to-superconducting at |H| ≈ 13 Oe, superconducting-to-normal at ≈ 9 Oe at 2.00 K; 28.5 and 23.5 Oe at 1.90 K); only after an assumed offset do both branches look like supercooling of ≈4 Oe. The remaining ±4 Oe could be supercooling, or a sweep-direction-dependent field error of the magnet, which has the same signature: a rigid shift of each branch with an unchanged window width. The widths of the two branches are nearly equal (22 vs 27 Oe; 52 vs 53 Oe), which both readings predict, so the data do not decide between them. The paper reports no field calibration, remanence correction or reference measurement (P-21, P-29). The wording also has the physics reversed: supercooling is the persistence of the normal state on the field-decreasing (normal-to-superconducting) traversal, not on the "superconducting-to-normal" one.

**Literature.** [4], on OsB2 crystals measured in the same kind of instrument, reports that "A remanent field of about 25 Oe was present in addition to the applied magnetic field" in its heat-capacity measurements [C-004]. Offsets of this size are therefore known for exactly this measurement; the hysteresis claimed here is ≈8 Oe.

**Alternatives.** (1) Remanent and sweep-direction-dependent field of the superconducting magnet: not excluded; the global offset shows a field error is present. (2) Thermal lag or heating during the field sweep: not addressed; a small effect at these sweep conditions is likely but not shown. (3) Supercooling of the sample, as claimed. (4) Pinning-related irreversibility in a Type-II sample would also give hysteresis between branches; not excluded.

**Standard practice.** P-29 (field at the sample measured or remanence corrected, especially near zero field and in hysteresis loops), P-30 (sweep protocol, rate dependence), P-26 (hysteresis shown to belong to the sample), P-7 (a control without the effect, e.g. a reference sample such as a Pd standard or a Hall sensor swept in the same way, or temperature-sweep hysteresis at fixed field after a magnet reset, which does not depend on the magnet's field hysteresis).

**Strongest reading.** In nominal field the transition occurs ≈8 Oe apart on up and down sweeps; the paper has not shown how much of this, if any, belongs to the sample.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 (window centres both negative); Sec. II (no field calibration); C-004
- **Would settle it:** repeat the loops with the field measured at the sample (Hall probe or reference superconductor) or after a magnet reset with the offset subtracted, or show hysteresis in temperature sweeps at fixed field.

### E-03: Pronounced magnetic hysteresis indicative of supercooling (abstract)

**Claim (verbatim).** "(iii) pronounced magnetic hysteresis in field-ramped transitions indicative of supercooling." (Abstract)

**Internal evidence.** The hysteresis is in heat capacity against nominal field, not a magnetic measurement; "magnetic hysteresis" describes the field sweep, not the quantity measured. The supercooling reading rests on E-02.

**Literature, alternatives, standard practice.** As in E-02.

**Strongest reading.** As in E-02.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 3; C-004
- **Would settle it:** as for E-02.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02 (F-01, F-02)
- Registry changes made in this phase: none
