# Scrutiny, group A: Device, fields and basic optical response

### A-01: Zero-field valley splitting of about -2 meV

**Claim (verbatim).** "Both spectra exhibit the neutral exciton (X 0 ) resonance, which occurs at around 1.714 and 1.716 eV for σ+ and σ− excitation, respectively, resulting in a proximity-induced valley splitting ∆E = E0+ − E0− of approximately −2 meV." (Results, p. 2; Fig. 1b)

**Internal evidence.** Fig. 3b (V_G = 1.3 V) gives 2.2 meV at D = 0 and Fig. 4c (V_G = 0) gives 2.1 meV (vector paths of the figures, reading error about 0.05 meV). The B-sweeps of Fig. 2a,b,d at D = 0 give at B = 0 ΔE = +2.5 meV on one branch and -3.2 meV on the other, with E0 = 1.7055-1.7087 eV against 1.714-1.716 eV in Figs. 1b and 3b. Fig. 2 states no V_G. The two branches are time-reversed states, so their |ΔE| should agree; they differ by 0.65 meV.

**Literature.** Reported splittings for WSe2/CrI3 of 2-3.5 meV [C-002, C-005] cover both numbers.

**Alternatives.** A different gate voltage, spot, cooldown or fitting window in Fig. 2 could explain the offsets; the paper states none of these.

**Standard practice.** An uncertainty on E0 and ΔE, and a comparison of the two remanent states (P-3, P-24). (P-3, P-15, P-16)

**Strongest reading.** ΔE is about -2 meV in the gate and D sweeps of sample 1; its absolute size is reproducible only to about 1 meV between data sets shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b; paper: Fig. 2a,b,d; paper: Fig. 3b; paper: Fig. 4c
- **Would settle it:** State V_G, spot and fit settings for Fig. 2 and give ΔE with an uncertainty from both remanent states.
- **Summary:** The D-sweep data give about 2 meV; the B-sweeps at the same nominal D give 2.5 and 3.2 meV and energies about 7 meV lower.

### A-02: Independent control of V_G and D

**Claim (verbatim).** "The dual-gate geometry allows us to independently vary the effective gate voltage VG and the out-of-plane displacement field D by applying gate voltages VTG and VBG to the top and bottom graphite gates, respectively" (Results, p. 2; Methods, p. 8; Fig. 1a)

**Internal evidence.** The Methods formula makes D positive when the top gate is at the higher potential, so the field points from top to bottom. Fig. 1a draws WSe2 above CrI3 and the D arrow pointing up. Fig. 1c (positive D raises CrI3 electron states relative to WSe2) needs a downward field for that stacking: an electron in the lower layer is then at the higher energy. So the formula and Fig. 1c agree and the arrow does not. hBN thicknesses, and so the gate capacitances, are not given; D is nominal.

**Literature.** No outside source is needed beyond those in the basis.

**Alternatives.** No ordinary alternative that the data leave open was found.

**Standard practice.** Gate dielectric thicknesses and leakage limits (P-5). (P-5, P-17)

**Strongest reading.** V_G and D are set independently; the direction of positive D follows the formula, not the arrow.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Methods formula; paper: Fig. 1a; paper: Fig. 1c
- **Would settle it:** Correct the arrow or state the sign convention; give d_TG and d_BG.
- **Summary:** Standard geometry and formulas; the D arrow in Fig. 1a appears opposite to the sign given by the Methods formula and required by Fig. 1c.

### A-03: Gate-voltage response: electron side inert, hole side shows X+

**Check.** Fig. 1d and S2e show an unchanged X0 for V_G > -1.5 V and an X+ feature at negative V_G. Ref. 17 reports type-II alignment [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d; paper: Fig. S2; C-005
- **Summary:** Fig. 1d and S2 show the behaviour; type-II alignment is established by ref. 17.

### A-04: Device composition

**Claim (verbatim).** "The investigated devices consist of a monolayer WSe2 proximity-coupled to trilayer CrI3 and encapsulated in hexagonal boron nitride (hBN)" (Results, p. 2; Fig. S1)

**Internal evidence.** Fig. S1 outlines WS2, WSe2 and CrI3 in both devices, and the grey WS2 outline covers part of the WSe2/CrI3 overlap. The main text, Methods, Fig. 1a and the SI text do not say what the WS2 is for, whether it touches WSe2 or CrI3, or whether the optical spot avoids it. Layer numbers, hBN thicknesses, twist angle and spot size are not given.

**Literature.** No outside source is needed beyond those in the basis.

**Alternatives.** A WS2 layer on part of the stack would change dielectric screening and could change the band alignment at the measured spot.

**Standard practice.** A full stacking sequence and the measured position marked on the micrograph (P-2). (P-15)

**Strongest reading.** A WSe2/trilayer CrI3 stack with hBN and dual gates was measured; its full layer sequence at the spot is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; paper: Sec. S1
- **Would settle it:** State the stacking order including WS2 and mark the measured spot.
- **Summary:** Fig. S1 also outlines a WS2 flake overlapping the WSe2/CrI3 region in both samples; no other part of the paper mentions it.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
