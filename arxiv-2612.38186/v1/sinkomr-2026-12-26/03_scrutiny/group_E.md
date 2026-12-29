# Phase 3: Group E, Work function and Fermi level

### E-01: Sec. 3.4, p. 22

**Claim (verbatim).** "approximately half of the oxides have been desorbed and half of the InP(110) surface has been exposed." (Sec. 3.4, p. 22; Fig. 8(e))

**Internal evidence.** Fig. 8(e) shows dark windows over roughly half the field.

**Literature.** Nothing further bears on this.

**Alternatives.** The windows open by reaction with In from the droplets, so they may be left In-covered or In-rich.

**Standard practice.** A spectrum inside a window would show it.

**Strongest reading.** Oxide is removed over about half the field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** XPS of a window showing the In chemical state and the In:P ratio.
- **Summary:** Windows cover about half the field, but that they are bare InP is assumed.

### E-02: Sec. 3.4, p. 23

**Check.** Digitizing the embedded curves gives minima differences of 0.44 eV (n) and 0.61 eV (p). The cited method takes the mirror-mode transition (inflection point) [C-001], not the minimum; the steepest-descent points give 0.38 and 0.58 eV, so the difference between types stays at 0.16-0.19 eV. No uncertainty or repeat area is given (note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(a,b); C-001
- **Summary:** Both offsets (0.45 eV, and 0.60 eV for p-type) reproduce from the plotted curves.

### E-03: Sec. 3.4, p. 25

**Claim (verbatim).** "∆φ = ∆EF = 0.60 − 0.45 = 0.15 eV" (Sec. 3.4, p. 25; Fig. 9(d); Sec. 4)

**Internal evidence.** With Phi = Evac - EF, a surface that reaches its mirror-mode transition at higher E has the higher work function [C-001]. Under the paper's assumption of identical oxides: Phi(n) = Phi(ox) - 0.45 and Phi(p) = Phi(ox) - 0.60, so Phi(p) - Phi(n) = -0.15 eV. With equal electron affinity, EF(n) - EF(p) = Phi(p) - Phi(n) = -0.15 eV: the Fermi level of the p-type window lies 0.15 eV closer to the conduction band than that of the n-type window. Fig. 9(d) draws the opposite. The sign is part of the claim: the text compares 0.15 eV with the 1.29 eV of Fig. 9(c), which is EF(n) - EF(p). The subtraction 0.60 - 0.45 drops it.

**Literature.** The sign convention is that of the cited method [C-001].

**Alternatives.** The oxides on the two samples could differ by more than 0.15 eV, or the windows could differ in In coverage or surface dipole. Either would remove the basis for any n-p comparison, and neither is measured. Lateral fields at work-function steps can also distort apparent differences [C-001]; the size of this effect for these windows is not estimated.

**Standard practice.** One area per sample, no uncertainty, no reference surface (P-2, P-7).

**Strongest reading.** The two oxide-window offsets differ by about 0.16-0.19 eV, with p-type the larger. Read as the paper reads it, the p-type work function is the lower.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 9(a,b), Sec. 3.4; C-001
- **Would settle it:** Absolute work functions of n and p windows against a common in-field reference, on several areas and samples.
- **Summary:** The measured offsets put the p-type work function 0.15 eV below the n-type one, opposite to Fig. 9(d).

### E-04: Sec. 3.4, p. 25

**Claim (verbatim).** "which implies that the surfaces maintain the same conductivity type, though with much reduced dopant concentrations." (Sec. 3.4, p. 25)

**Internal evidence.** A finite difference of either sign is read as retained type. The data give EF(p window) above EF(n window) (E-03).

**Literature.** Fischer measured a surface Fermi level 1.04 eV above the valence band on cleaved InP(110) [C-005], so surface EF need not follow bulk doping.

**Alternatives.** Surface pinning by In and defects [C-006].

**Standard practice.** A measurement of surface carrier type.

**Strongest reading.** The two processed surfaces differ in work function. If both had kept their type, with the paper's identical oxides and equal affinity, EF(n) would lie above EF(p); the offsets give the reverse. What type each surface has is not determined.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 9(a,b,d)
- **Would settle it:** Surface potential measurement with known sign, e.g. KPFM against a reference, or core-level shifts.
- **Summary:** Retained types would put n above p in Fermi level; under the paper's own assumptions the offsets give the reverse.

### E-05: Sec. 3.4, p. 25

**Claim (verbatim).** "The reduced ∆EF reflects the loss of dopant atoms to vacuum due to noncongruent sublimation" (Sec. 3.4, p. 25)

**Internal evidence.** Asserted. The nominal 1.29 eV recomputes (0.669 + 0.620 eV) from bulk doping with Boltzmann statistics at 300 K.

**Literature.** Metal deposition on III-V surfaces creates defects that pin the Fermi level [C-006].

**Alternatives.** Pinning, band bending under the In-covered or damaged surface and surface photovoltage all shrink the n-p difference without any dopant loss. To bring Boltzmann Fermi levels within 0.15 eV at 333 K would need carrier densities within a factor of about 14 of intrinsic on each side (if equal), many orders below the initial doping.

**Standard practice.** SIMS or Hall measurement of near-surface dopants (P-10).

**Strongest reading.** The surface difference is much smaller than the bulk one; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4; C-006
- **Would settle it:** SIMS depth profiles of S and Zn before and after sublimation.
- **Summary:** No dopant concentration is measured, and surface pinning is not considered.

### E-06: Sec. 3.3, p. 19

**Claim (verbatim).** "at high temperatures, particularly ~TC, all substrates are practically intrinsic [35], so substrate types should not yield different results." (Sec. 3.3, p. 19)

**Internal evidence.** From Fig. 9(c), Ei - EFp = 0.620 eV at 300 K for p = 3.5e17 gives ni(300) = p exp(-0.620/0.02585) = 1.3e7 cm^-3.

**Literature.** The cited textbook [35] was not opened.

**Alternatives.** Estimate: ni(643 K) = ni(300) (643/300)^1.5 exp[-(Eg/2k)(1/643 - 1/300)]. For Eg = 1.34 eV this is 4e13 cm^-3 and for Eg = 1.2 eV about 1e13 cm^-3; a band gap shrinking with temperature raises it, to about 1e14 cm^-3 for Eg(643 K) = 1.23 eV in sqrt(Nc Nv) exp(-Eg/2kT). All are more than 1000 times below 3.5e17 cm^-3.

**Standard practice.** Nothing further bears on this.

**Strongest reading.** Bulk InP of this doping is extrinsic at TC. The observation that heating looks alike on both types stands on its own.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2, Fig. 9(c)
- **Would settle it:** see Phase 5
- **Summary:** At 370 °C InP with these doping levels is still strongly extrinsic.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
