# Phase 3: Group A, Fabrication and seam design

### A-01: delamination keeps the film working

**Check.** Cavity No. 4 gives Q0 about 1.4 × 10^7 (C-01), an effective Rs of 31 µΩ over all surfaces, so the films carry low-loss microwave current after peeling. No before-and-after Tc, Jc or microscopy is shown, so the statement covers microwave function, not structure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods p. 14; Fig. 2a
- **Summary:** A full cavity made from the peeled tape reaches a surface resistance of tens of microohms, which a badly damaged film would not give.

### A-02: residual buffer protects the surface

**Check.** The observations (appearance, brief chemical exposure) are described but not shown, and the paper says the residue was not characterized. Surface analysis (EDS or XPS) and a matched chemical-exposure comparison would settle it. No conclusion rests on it (P-5).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 5
- **Would settle it:** Surface analysis and a matched chemical-exposure comparison.
- **Summary:** Reflective appearance and resistance to visible damage are reported without images, controls or surface analysis.

### A-03: segmentation aligns seams with current

**Check.** Pole-to-pole wedge seams are meridional, parallel to TM010 wall currents on the barrel and ends of an azimuthally symmetric cavity. The earlier work [C-002] uses the same layout. The off-symmetry case (an off-axis tuner) does not arise, since the rod is axial.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b; Results p. 5; C-002
- **Summary:** For TM010 the barrel currents are axial and the end currents radial, so meridional seams run along them.

### A-04: copper deepens the conducting wall at gaps

**Check.** Follows from the layer stack in Table 1. What the added depth does to loss is judged under A-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 1b
- **Summary:** The copper stabilizer is 20 to 100 µm thick against a film of 2.5 to 5 µm.

### A-05: gap field is evanescent

**Check.** At a meridional slot the drive is the azimuthal magnetic field, normal to the slot faces; it couples to the parallel-plate TE1 mode (cutoff c/2w, 7.5 to 15 THz for w of 10 to 20 µm), which decays as exp(−πr/w). The symmetry excludes the TEM mode for straight seams in a symmetric cavity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Summary:** With the wall magnetic field across a narrow slot, only below-cutoff modes are excited, decaying over about w/π.

### A-06: attenuation values

**Check.** Recomputed: 10 log10 exp(−2π × 20/10) = −54.6 dB and 10 log10 exp(−2π × 20/20) = −27.3 dB. The values describe transmission of the evanescent wave to depth dCu, as the paper says, not ohmic loss on the slot faces (see A-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2)
- **Summary:** The quoted decibel values follow from the model.

### A-07: backing suppresses seam leakage and keeps high Q

**Claim (verbatim).** "Thus, the continuous copper backing effectively suppresses cross-seam RF leakage, preserving the intrinsic high-Q performance." (Results, p. 6)

**Internal evidence.** Cavity No. 4 has 14 seams and Rs,eff = 31 µΩ, so whatever the seams add is at most that. Eqs. (1)–(2) give the attenuation of the wave passing out through the slot, not the ohmic loss on the slot faces. That loss sits within a few µm of the surface: for w of 10 to 20 µm, 79 to 54% falls on the edge of the 2.5 µm film and 21 to 46% on silver and copper below (buffer ignored), so copper beyond a few µm adds nothing. My estimate, N w Rs,wall/(2π²R) with N = 14, R = 21 mm, Rs,wall = 6 mΩ (copper, Fig. 2b) over the whole face and slot-mouth field equal to the wall field (assumed; uncertain by a factor of 2 or more), is 2 to 4 µΩ. The same model favours the authors on one point: Hastelloy (125 µΩ·cm, Rs about 0.16 Ω) in place of the deeper copper would add very roughly 10 to 40 µΩ.

**Literature.** The 0.1 mm gap simulations used perfectly conducting walls [C-002], so they bound radiation leakage, not wall loss.

**Alternatives.** The gain over prototype No. 1 could come from the film (EuBCO with pinning centres against YBCO), its thickness, the substrate, frequency, temperature, clamping or polishing. None is varied alone.

**Standard practice.** A like-for-like pair, the same film and wedges with and without delamination, or a measured Q against deliberately set gap width, would be needed (P-4, P-5).

**Strongest reading.** Meridional segmentation with copper-backed tape is compatible with Q0 of about 1.4 × 10^7 at 8 T in a 5.4 GHz cavity, and a simple model suggests the copper lowers seam-face loss compared with a resistive substrate; that has not been measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (1)–(2); Table 2; C-002
- **Would settle it:** Two cavities identical except for substrate removal, with measured gap widths, at the same frequency and temperature.
- **Summary:** Seams do not prevent Q0 of 1.4e7, and a model suggests copper beats substrate at the seam, but no measurement isolates the backing.

### A-08: prototype No. 1 limited by seam leakage

**Claim (verbatim).** "was limited to Q0 ≈ 3.3 × 105 at 8 T, as RF fields leaked through the narrow assembly gaps into the lossy substrate due to the shallow conducting depth (dHTS ∼ 0.8 µm ≪ w)" (Results, p. 7)

**Internal evidence.** No. 1 and No. 4 differ in film, film thickness, pinning, substrate, frequency and size. No gap width or field distribution was measured for No. 1. G for a 33 × 100 mm pillbox is 453/(1 + R/L) = 389 Ω, so Q0 = 3.3 × 10^5 means Rs,eff = 1.2 mΩ. Slot faces of Ni-W (Rs assumed 0.1 Ω) at w = 20 µm and N = 12 add only about 0.07 mΩ.

**Literature.** The source shows that the substrate matters a lot: Q is 180,000 below about 0.23 T and up to 335,000 above, a step it reproduces in a copper cavity carrying one Ni-9W tape [C-002]. That is about 1.0 mΩ of substrate-related loss that goes away on magnetic saturation, far more than my slot estimate, so either the unsaturated alloy has Rs above about 1.5 Ω or the substrate is more exposed than smooth 20 µm slots imply. The source does not show what is left at 8 T, or that it enters through the gaps.

**Alternatives.** Exposed or damaged tape edges, the chemically bared YBCO surface, or end surfaces with the field across the film. Nothing separates these from gap depth.

**Standard practice.** A loss attribution needs the channel varied or measured (P-5).

**Strongest reading.** Fields reach the Ni-9W substrate of No. 1 and it adds substantial loss, at least at low field. That gap depth is the route and sets the 8 T value is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; Results p. 7; C-002
- **Would settle it:** A YBCO cavity of the No. 1 design with delaminated tape, or No. 1 remeasured with a measured and varied gap.
- **Summary:** The source shows the substrate adds large loss at low field; that shallow gaps let fields in and limit the 8 T value is not shown.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
