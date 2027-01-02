# Group D: Magnetotransport and heterostructure

### D-01: MR sign changes twice

**Check.** In Fig. 7a (enlarged at 600 dpi) ΔR/R of LSMO and of the bilayer stays below zero at all fields; the maximum near 0.6 T is about −0.1×10⁻³. The slope changes sign twice, not the MR. The p.13 "positive sign of MR at H = 1.1–5.5 kOe" is likewise a positive slope.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7a
- **Would settle it:** Say positive slope, or show the positive values.
- **Summary:** The slope reverses twice; the MR never turns positive.

### D-02: SrIrO3 coating reduces "MR difference" 1.5×

**Check.** "MR difference" is not defined. From Fig. 7a the dip-to-maximum span is about 0.6×10⁻³ (LSMO) and 1.1×10⁻³ (bilayer), so the coating enlarges it; at 7 T the magnitude is 1.85 times smaller (5.0 vs 2.7×10⁻³). Also the bilayer has 25 nm LSMO against 40 nm in the single film (P-3).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a, p.11, p.13
- **Would settle it:** Define the quantity and compare equal LSMO thickness.
- **Summary:** No reading of Fig. 7a clearly gives the stated reduction.

### D-03: SrIrO3 n-type with negative MR

**Check.** Fig. 7b gives Vxy ≈ −88 µV at 7 T, linear; Fig. 7a gives ΔR/R ≈ −1.8×10⁻³ at 7 T, with a slight positive part below 0.6 T. "n-type" is the net sign of a two-carrier system, consistent with ref. [47] [C-004]. One film at 10 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-004
- **Summary:** Net electron-like Hall sign and high-field negative MR are shown at 10 K.

### D-04: effective carrier densities

**Check.** The three values are mutually consistent with Fig. 7b and n = IB/(eVd) for one current of about 0.1 mA (reviewer's back-calculation: 99, 88, 100 µA). The current is not stated. A single-band number for a two-carrier film, and for a bilayer with d = 35 nm, is not a carrier density [C-004] (P-15).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b, p.14; C-004
- **Would settle it:** State I; fit a two-band model.
- **Summary:** The numbers are effective Hall values, not carrier densities, and the current is missing.

### D-05: µe/µh ≈ 0.3

**Check.** p.14 takes mobilities for SrIrO3 from ref. [47] and for La0.7Sr0.3MnO3 from ref. [44] and gives one ratio, without saying which mobility belongs to which material and without the values. Read for SrIrO3 alone it would oppose µe > µh (p.13; [C-004]), but it may compare the two materials, so it cannot be tested as written (P-7).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.13 vs p.14; C-004
- **Would settle it:** State the two mobilities, their values and their materials.
- **Summary:** The ratio does not say which materials' mobilities it compares and gives no values.

### D-06: two-carrier Hall formula

**Check.** Eq. (2) has (nhµh − neµe)² in the denominator. With σ0 = e(nhµh + neµe) the low-field two-band result has (nhµh + neµe)² [C-004], as the paper's own Eq. (3) does. The quoted neff use 1/(eRH) and are unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (2), (3); C-004
- **Would settle it:** Correct Eq. (2).
- **Summary:** Sign error in the denominator of Eq. (2).

### D-07: interface with strong SOC modulates MR and Hall

**Claim (verbatim).** "In SrIrO3/La0.7Sr0.3MnO3 heterostructures, the interface with strong spin–orbit coupling modulates the magnetoresistance and Hall response" (Sec. 4, p.14)

**Internal evidence.** The bilayer (10 nm SrIrO3 / 25 nm LSMO) differs from the 40 nm LSMO film in low-field dip depth, high-field MR and Hall sign (Fig. 7). The two also differ in LSMO thickness, and no bilayer with a non-SOC cap or thickness series is measured.

**Literature.** Ref. [20] reports the same kind of heterostructure on NdGaO3 and invokes a conducting interface layer [C-003].

**Alternatives.** Thinner LSMO; strain or disorder from growth; charge transfer; parallel conduction (see D-08).

**Standard practice.** A control bilayer with equal LSMO thickness and a cap without strong SOC (P-3).

**Strongest reading.** The bilayer's MR and Hall response differ from those of a thicker single LSMO film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6, 7, p.11; C-003
- **Would settle it:** LSMO films of the same thickness, bare and capped with SrIrO3 and with a light-metal oxide.
- **Summary:** A difference is shown; its attribution to spin–orbit coupling at the interface is not.

### D-08: consistent with resistive shunting

**Claim (verbatim).** "consistent with resistive shunting and strain-driven changes to defect chemistry" (Sec. 4, p.14)

**Internal evidence.** Reviewer's estimate at 10 K, assuming each layer keeps its single-film resistivity: sheet resistance LSMO 25 nm ≈ 40×40/25 = 64 Ω, SrIrO3 10 nm ≈ 1325×35/10 = 4600 Ω, parallel 63 Ω, against ≈ 22 Ω measured. Hall, Vxy = (G_S²V_S + G_L²V_L)/(G_S+G_L)² with V_S = −88×3.5 = −308 µV, V_L = +6×40/25 = +9.6 µV at 7 T: +9 µV, against −10 µV measured. A negative sign needs the SrIrO3 layer below about 360 Ω, 13 times less than estimated. The sign stays positive if the LSMO resistivity doubles. Reaching 22 Ω (or 26 Ω, from the paper's 1.57 ratio) needs an iridate layer of about 33–43 Ω, below that of any iridate film of Figs. 4 or 6 taken at 10 nm (at least about 57 Ω). No structural or composition data on the bilayer bear on "strain-driven changes to defect chemistry".

**Literature.** Ref. [20] states that the heterostructure resistance is below the parallel combination of the layers and adds an interface conduction channel [C-003].

**Alternatives.** An interfacial conducting layer or changed layer properties. The claim itself invokes defect-chemistry changes (Sec. 4, p.14), and p.11 speaks only of shunting by the manganite layer, so the estimate above, which holds layer resistivities fixed, does not refute it; nothing shows it either.

**Standard practice.** Compare with a parallel-conduction calculation (P-8).

**Strongest reading.** Some parallel conduction channel exists in the bilayer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6a, 7b, p.11; C-003
- **Would settle it:** The two-layer calculation with layer films of 10 and 25 nm.
- **Summary:** Parallel conduction of films like those measured gives neither the bilayer resistance nor its Hall sign; the changed layer properties needed are not shown.

### D-09: Hall response shows negative MR

**Check.** Vxy(H) is a transverse signal and does not demonstrate magnetoresistance, which is Fig. 7a; Vxy also falls with H for two of the three samples rather than increasing (P-9).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7, p.13
- **Would settle it:** Refer to Fig. 7a and give the signs.
- **Summary:** The Hall data cannot show magnetoresistance.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
