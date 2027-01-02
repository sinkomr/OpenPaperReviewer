# Scrutiny, group C: Anomalous Hall effect and quantization

### C-01: Anomalous Hall at ν = 1 and 3

**Claim (verbatim).** "Magnetotransport measurements show pronounced anomalous Hall effects at one and three electrons per moiré unit cell when they are polarized away from the moiré interface" (Abstract)

**Internal evidence.** Fig. 3d-f show hysteretic Ryx loops near ν = 1 and near ν = 3 for all three layer numbers, all at negative D. The amplitude near ν = 3 varies a lot: about 0.4 kΩ for (1+3) at ν = 2.99 (Fig. 3d), 5 kΩ for (1+4), and 3.5 kΩ for (1+5) at ν = 3.24.

**Literature.** The same pairing of odd fillings was reported in twisted monolayer-bilayer graphene [C-002].

**Alternatives.** Contact-mixing artefacts are removed by antisymmetrization; a hysteretic, sign-definite loop is not expected from ordinary Hall response.

**Standard practice.** Shows the signal, its hysteresis and several devices (P-8). The layer polarization is not measured; it follows from the sign of D and the calculation. (P-7, P-8)

**Strongest reading.** The claim as written, reading 'polarized away from the interface' as the calculated meaning of D < 0.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-f; C-002
- **Summary:** Hysteretic Hall loops are shown near ν = 1 and 3 for n = 3, 4, 5; the layer assignment comes from band theory.

### C-02: Quantized plateaus C = 4, 5

**Claim (verbatim).** "In the (1 + 4) and (1 + 5) devices, Ryx develop quantized plateaus corresponding to C = 4 and C = 5, respectively, indicative of the high-Chern-number quantum anomalous Hall state" (Sec. II, pp. 5-6; Fig. 3e,f)

**Internal evidence.** h/4e² = 6.453 kΩ and h/5e² = 5.163 kΩ. (1+4): |Ryx| = 6.1 kΩ, 95% (Table 1; Fig. 3e), with Rxx ≈ 0.2 kΩ, flat over D (Extended Data Fig. 6e). (1+5): |Ryx| = 5.1 kΩ, 99% (Fig. 3f), but Rxx ≈ 6 kΩ at the same point, larger than Ryx. Extended Data Fig. 8i replots it as ρxx ≈ 1 kΩ, so ρxx/ρyx ≈ 0.2; no geometry factor is given. The other (1+5) configuration has ρxx ≈ 4.4 kΩ against ρyx = 4.8 kΩ (Fig. 8e). No uncertainties are given.

**Literature.** The usual QAH criterion pairs quantized Rxy with vanishing Rxx; a twisted bilayer benchmark reached 0.1% with activated Rxx [C-013].

**Alternatives.** A value near h/5e² with large dissipation can come from partial edge transport, geometry or series contributions, or coincidence at a chosen D and ν. Nothing shown (nonlocal, contact permutations, ρxx→0 on cooling) separates these.

**Standard practice.** P-10: no Rxx minimum approaching zero for n = 5 and no stated quantization criterion beyond Ryx percentage. (P-10, P-11)

**Strongest reading.** (1+4): near-quantized (95%) Hall resistance with small Rxx. (1+5): zero-field Ryx close to h/5e² with substantial residual Rxx.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e,f; Extended Data Figs. 6e,f, 8e,i; Extended Data Table 1; C-013
- **Would settle it:** Rxx and Ryx versus temperature down to 50 mK for (1+5) with stated geometry, reciprocal contact pairs and nonlocal voltages.
- **Summary:** (1+4) Ryx is 95% of h/4e² with small Rxx; (1+5) reaches 99% of h/5e² but with large Rxx, so full QAH is not shown for n = 5.

### C-03: Minimum Rxx 0.2 kΩ

**Check.** Read Rxx ≈ 0.2 ± 0.1 kΩ from Fig. 3e and Extended Data Fig. 6e,f.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 6; Fig. 3e
- **Summary:** Fig. 3e and the D and ν line cuts show Rxx near 0.2 kΩ.

### C-04: (1+5) quantization D range

**Check.** Fig. S4 could not be obtained. Extended Data Table 1 gives a related but different range for (1+5)-1: ν = 1.02, D = −0.65 to −0.57 V/nm at 50 mK. A minimal Rxx of 3.5 kΩ is itself far from dissipationless (see C-02).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 6; Supplementary Fig. S4
- **Would settle it:** Supplementary Fig. S4.
- **Summary:** The data are in Supplementary Fig. S4, which was not available.

### C-05: Repeatable across thermal cycles

**Check.** No thermal-cycle data are in the preprint.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 6
- **Would settle it:** The supplementary thermal-cycle data.
- **Summary:** The evidence is only in the unavailable Supplementary Information.

### C-06: 9.7 kΩ at ν = 2.73

**Check.** h/3e² = 8.60 kΩ and h/2e² = 12.9 kΩ; 9.7 kΩ matches neither, and Rxx ≈ 4 kΩ at this point. An unquantized anomalous Hall value does not fix C: it can exceed h/Ce² of a nearby insulator through resistivity-tensor mixing in a dissipative state. The value itself is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 6; Fig. 3e
- **Would settle it:** A Landau fan at ν = 2.73 showing a gapped trajectory with integer slope.
- **Summary:** 9.7 kΩ lies between h/3e² and h/2e², with Rxx about 4 kΩ and no Středa analysis, so no Chern number follows.

### C-07: Dispersing hot spots in (1+5)

**Check.** Visible in Fig. 3c and Extended Data Fig. 8a,b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 6; Fig. 3c
- **Summary:** The dispersing branch is plainly visible in Fig. 3c and in both contact pairs of Extended Data Fig. 8.

### C-08: Resemblance to hBN-aligned RhG

**Check.** Read [22] as arXiv:2412.09985v1 [C-012]: its text reports C = ±1 at ν = 1 controlled by doping and does not describe hot spots between ν = 1 and 2 dispersing with D. The published version may differ.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-012
- **Would settle it:** Naming the figure of [22] that shows the feature.
- **Summary:** The preprint of [22] describes a doping-switched ν = 1 Chern insulator, not clearly this dispersing ν = 1-2 feature; the published version was not opened.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
