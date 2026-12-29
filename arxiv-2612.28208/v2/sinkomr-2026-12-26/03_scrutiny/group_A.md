# Scrutiny, group A: Materials and charging

### A-01: Comparator is 316L

**Claim (verbatim).** "The lean grade 316plus (EN 1.4420), in which nitrogen and chromium replace part of the nickel and molybdenum, is compared with conventional 316L (EN 1.4404)" (§1, p.2)

**Internal evidence.** Table 1 gives 316L Ni 9.43, Mo 1.994, Cr 17.18 wt%. Calculation from Eq. 1: Md30 = −47.4 °C as measured; holding everything else fixed it becomes −64 °C at 10.0 wt% Ni, −93 °C at 11 wt% (close to 316plus at −103.7 °C) and −122 °C at 12 wt% (more stable than 316plus).

**Literature.** Li et al. [C-001] describe conventional 316L as having approximately 12 wt% Ni and quote Md30 of about −103 °C for it. The EN 10088 range for 1.4404 is, from recollection and a search summary only (not opened), 10.0–13.0 wt% Ni.

**Alternatives.** The spectrometer may read Ni low (316plus also sits below the 8.6–8.74 wt% that [C-001] reports for its plate). No certified reference or mill certificate is given that would tell the two apart.

**Standard practice.** A comparison that names a standard grade states the mill certificate or shows the composition is within specification (P-4, P-11).

**Defence.** The sheets come from the same producer as 316L (EN 1.4404), in the same thickness and condition (§1), and the composition was measured (§2.1). The measured Ni is nonetheless what Eq. 1 uses, and no certificate is shown.

**Strongest reading.** 316plus was compared with one low-Ni 316L-type sheet of the measured composition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-001
- **Would settle it:** Mill certificates of both sheets, or an independent ICP analysis of Ni and Mo.
- **Summary:** The 316L sheet measures 9.43 wt% Ni, leaner than conventional 316L, so its low stability may not represent the grade.

### A-02: Same charging for both

**Check.** Solution, temperature and 72 h are shared. Two potentials (−490 and −503 mV) are given without saying which steel got which, and no current density; this is worth stating but does not contradict the claim (P-18).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Same electrolyte, temperature and duration; potential assignment and current density are not reported.

### A-03: Charged depth

**Check.** Calculation: D = 1.25×10⁻¹⁵ m²/s, t = 2.59×10⁵ s gives 2√(Dt) = 36 µm; 2×36/1500 = 4.8 %. D from [38] was not opened; [C-001] uses 1.6×10⁻¹⁵ m²/s at 60 °C, which is consistent. No depth profile was measured, and faster paths or surface damage would deepen it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic reproduces; the depth is a lattice-diffusion estimate, not a measured profile.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03
- Registry changes made in this phase: none
