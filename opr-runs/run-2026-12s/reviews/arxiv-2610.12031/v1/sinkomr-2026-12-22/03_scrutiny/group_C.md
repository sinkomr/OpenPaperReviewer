# Group C: Torque quantification and origin

### C-01

**Claim (verbatim).** "The damping-like and field-like effective field HDL and HFL can be extracted using [37]:" (pp. 6-7; Eq. (1), Fig. 3)

**Internal evidence.** V2w against H_x has slopes of one sign for both M_z and a field-independent offset of about 3.4 uV that flips with M_z (Fig. 3b). Only a 20 nm trace is shown. No planar Hall resistance is given.

**Literature.** The cited method states that the planar Hall effect mixes the field components and matters when it is not small [C-009]. A related single-layer study writes a perpendicular anomalous Nernst term into V2w beside H_DL [C-010].

**Alternatives.** Calculation: a vertical temperature gradient gives a Nernst voltage proportional to M_x, and M_x/M = H_x/H_k for both M_z, so it adds a slope with the damping-like symmetry. With H_k = 2K_U/M_S = 2 (3.9e6 erg/cm3)/(299 emu/cm3) = 26 kOe at 20 nm, M_x/M = 0.077 at 2 kOe. Producing the whole 1.7 uV change would need a Nernst amplitude near 22 uV; its real size is unknown (P-9).

**Strongest reading.** Eq. (1) gives an apparent H_DL.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 3b; C-009; C-010
- **Would settle it:** Planar Hall resistance per thickness and a separation of the Nernst term.
- **Summary:** Eq. (1) omits the planar Hall correction and no thermoelectric term is separated, although a perpendicular Nernst signal has the damping-like symmetry.

### C-02

**Claim (verbatim).** "The calculated χDL in MCG single layers is larger than the χFL, indicating that the SOT is dominated by the DL component." (pp. 6-7; Eq. (1), Fig. 3)

**Internal evidence.** Fig. 3b shows a smaller H_y slope for 20 nm only (about 0.16 against 0.85 uV/kOe). No H_FL or chi_FL is given for any thickness.

**Strongest reading.** For the 20 nm trace shown, the transverse slope is smaller.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. 3
- **Would settle it:** chi_FL against thickness.
- **Summary:** No chi_FL value is reported in the supplied paper.

### C-03

**Claim (verbatim).** "The 3 nm film exhibits a negative χDL of -22.71×10-7 Oe·cm2/A, while χDL becomes positive for thicker films and increases from 9.82 to 18.23×10-7 Oe·cm2/A" (pp. 6-7; Eq. (1), Fig. 3)

**Internal evidence.** Slopes of the Fig. 3c lines reproduce -22.7 and 18.2 x10^-7 Oe cm2/A. The 10 nm points (about 1.5 Oe at 3e6 and 12 Oe at 1e7 A/cm2) scatter about a line through the origin. The error bars of Fig. 3d are not explained (P-2).

**Alternatives.** See C-01 [C-009].

**Strongest reading.** H_DL is negative at 3 nm and positive at 6-20 nm, with apparent magnitudes as plotted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d; C-009
- **Would settle it:** The corrections of C-01, with stated uncertainties.
- **Summary:** The signs agree with switching; the magnitudes carry unquantified planar Hall and thermal terms.

### C-04

**Claim (verbatim).** "ξDL increases with film thickness, rising from -0.042 at tMCG=3 nm to 0.303 at tMCG=20 nm." (p. 8, Eq. (2), Fig. 3d)

**Internal evidence.** 0.01657 /nm x 20 nm = 0.331; Fig. 3d reads 0.33 +/- 0.02; Eq. (2) with M_S = 299 emu/cm3 and chi = 18.23e-7 gives (3.038e15)(2.99e5 A/m)(2e-8 m)(1.823e-14 T m2/A) = 0.331. At 3 nm, -0.01339 x 3 = -0.0402, not -0.042. The trend is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d, p. 8, Eq. (2)
- **Would settle it:** Corrected values.
- **Summary:** The paper's own xi/t and Fig. 3d give 0.33 at 20 nm, not 0.303.

### C-05

**Check.** Eq. (2) with Fig. 1f M_S gives -0.0134, 0.0110, 0.0092, 0.0166 /nm at 3, 6, 10, 20 nm. The quantity is not constant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** The ratios recompute from Eq. (2) and the plotted values.

### C-06

**Claim (verbatim).** "Here, we realize bulk spin-orbit torque (SOT) in a single-layer Mn1.6Co1.4Ga (MCG) Heusler alloy" (Abstract)

**Internal evidence.** Switching and harmonic signals occur in MCG with an Al cap on GaAs. |xi_DL| grows from 6 to 20 nm (0.066, 0.092, 0.33), which points to a volume contribution.

**Literature.** An interfacial torque at single-crystal Fe/GaAs(001) is reported to be comparable in size to metal bilayers [C-011]. Related self-induced-torque work varied the cap to test interface effects [C-001].

**Alternatives.** A negative interface torque plus a positive volume torque would reverse the net sign with thickness. The Al cap can also act as a spin sink or source. Neither is tested (P-10).

**Strongest reading.** Current switches the single MCG layer, and part of the torque at 6-20 nm likely grows with volume.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, p. 8; C-011; C-001
- **Would settle it:** The same films with a different buffer and cap.
- **Summary:** Current-induced torque in a nominally single magnetic layer is shown; its bulk origin is not isolated from interface torques.

### C-07

**Claim (verbatim).** "This behavior, together with the thickness dependence of χDL, supports a bulk origin of the SOT in MCG single layers." (p. 8)

**Internal evidence.** xi/t = -0.013, 0.011, 0.009, 0.017 /nm. chi_DL is flat from 6 to 10 nm (9.8, 10.3).

**Literature.** A bulk torque in thick FeTb single layers is identified by a constant xi/t [C-010].

**Alternatives.** An interface-plus-bulk sum, or thickness-dependent structure and resistivity (not reported).

**Strongest reading.** The growth of xi at larger t is compatible with a volume contribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-010
- **Would settle it:** More thicknesses, resistivity, and a fit of xi to an interface term plus a volume term.
- **Summary:** xi/t is not constant and changes sign, so the data do not show a uniform bulk torque.

### C-08

**Check.** For an interfacial torque with constant xi, Eq. (2) gives chi proportional to 1/t, so the expectation is reasonable. The abstract of [33] mentions no 1/t dependence [C-008].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 7; C-008
- **Would settle it:** The relevant figure of ref. [33].
- **Summary:** The cited full text was not reached; its abstract reports Pt/Mn-Co-Al bilayers and no thickness law.

### C-09

**Check.** No data on DMI appear in the main text. The sign reversal is also read from the damping-like field itself (Fig. 3c,d, p. 7), which does not rest on the DMI test, so the gap calls for a caveat.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 3c,d
- **Would settle it:** S3, or a direct DMI measurement.
- **Summary:** The DMI test is only in S3, which was not supplied.

### C-10

**Check.** No H_oop data appear in the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** S4.
- **Summary:** The out-of-plane-field data are only in S4.

### C-11

**Claim (verbatim).** "The SOT in MCG exhibits thickness dependence, including a sign reversal and suppression at large thickness, which is inconsistent with composition driven mechanisms." (p. 8)

**Internal evidence.** The argument is stated without data. The paper's own mechanism is a gradient that changes with thickness, so the same behaviour cannot exclude a composition gradient.

**Alternatives.** Interdiffusion at GaAs and oxidation at the cap give thickness-dependent profiles.

**Literature.** A single-layer torque that changes sign with composition is reported in FeTb near compensation [C-010].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 1f; C-010
- **Would settle it:** Composition depth profiles for each thickness.
- **Summary:** A thickness-dependent sign does not exclude composition gradients, which can themselves vary with thickness.

### C-12

**Check.** The main text gives no gradient size, thickness or data for the reversed-gradient films.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** S5.
- **Summary:** The reversed-gradient control is only in S5.

### C-13

**Claim (verbatim).** "For ultrathin films (3 nm), the structural disorder is stronger, and the SOT efficiency is relatively large but negative. As the thickness increases to 6-20 nm, the crystalline ordering improves" (p. 8)

**Internal evidence.** No rocking curves, order parameters or microscopy are shown. Low M_S at 3 nm is compatible with disorder but not specific to it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** Order parameter and rocking-curve width against thickness.
- **Summary:** No measure of disorder against thickness is given.

### C-14

**Claim (verbatim).** "When the thickness further increases to 40 nm, lattice relaxation significantly reduces the distortion and suppresses the bulk SOT." (p. 8)

**Internal evidence.** Fig. 3 has no 40 nm data. c(40 nm) = 6.13 A is above c(3 nm) = 6.06 A, where the torque is large. The 40 nm sweep reaches about 1.65e7 A/cm2 with coercivity about 2 kOe (Figs. 1e, 2c).

**Strongest reading.** No switching up to the current applied.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1f, 2c, 3
- **Would settle it:** Harmonic Hall measurement on the 40 nm film.
- **Summary:** No torque was measured at 40 nm, c there exceeds that of the 3 nm film, and the current sweep stopped near the 20 nm J_c.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 4 Unsupported, 1 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
