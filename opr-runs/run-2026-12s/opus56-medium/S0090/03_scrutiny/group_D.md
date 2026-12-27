# Group D: Zero-bias photocurrent in the vertical device

### D-01: Zero-bias photocurrent with switchable sign

**Claim (verbatim).** "exhibit zero-bias photocurrent with a polarity controlled by both photon energy and optical polarization orientation within the ab-plane" (Abstract, p. 1)

**Internal evidence.** Fig. 3a shows a smooth sign change. Fig. 3b shows a sign change with polarization, small on the negative side (-0.7 nA/W fitted, scatter about 0.5). Fig. 3d confirms it well: at 405 nm the current grows from zero with power to about +7.6 pA at 0 degrees and -2.6 pA at 90 degrees, which a fixed offset could not do. Current at 3.88 eV is about -0.3 pA (5.7 nA/W x 57 uW). One 90 nm device is shown, though the sentence says "devices".

**Literature.** Similar behaviour is known in related devices [C-005, C-007].

**Alternatives.** Offset current is excluded by Fig. 3d for polarization, and by the size and sign of the current for photon energy.

**Standard practice.** A second device and the light-off current would strengthen it (P-13); optional for the observation.

**Strongest reading.** The claim, for one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b, 3d, p. 6
- **Summary:** Both sign changes are visible, and the opposite-sign power curves rule out a fixed offset.

### D-02: Sign change at 3.41 eV

**Check.** The zero crossing read from Fig. 3a is 3.41 ± 0.02 eV, in agreement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, p. 6
- **Summary:** The plotted zero crossing agrees with the quoted value.

### D-03: Sign change from Berry connection

**Claim (verbatim).** "The sign change in PR is consistent with a reversal in the sign of ∆χcv" (Sec. III.D, pp. 5-6)

**Internal evidence.** No shift-current spectrum or shift vector is computed for CuScP2S6. The statement is that a sign change could occur, not that this one is predicted.

**Literature.** Shift-current sign changes with energy are real in calculated and measured BaTiO3 [C-013], so the mechanism is possible.

**Alternatives.** Two opposed interface junctions, drawn by the paper itself in Fig. 1c, also reverse sign with wavelength when absorption moves between them; this has been shown in a device with opposed junctions [C-006]. The reversal at 3.41 eV coincides with the IB1 absorption (3.35-3.40 eV), where the absorption depth changes fast.

**Standard practice.** A first-principles tensor or a thickness series (P-7).

**Strongest reading.** The sign change is compatible with a shift current, as the paper says, but does not favour it over opposed junctions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c, p. 3; paper: Fig. 3a, p. 6; C-006; C-013
- **Would settle it:** A calculated shift-current spectrum for Cc CuScP2S6 compared with Fig. 3a.
- **Summary:** Compatible with a shift current, but no calculation predicts it here and opposed interface junctions can give the same reversal.

### D-04: Contacts cannot explain the sign change

**Claim (verbatim).** "making the observed sign change difficult to explain when solely accounting for possible photocurrent contributions originating from the Schottky contact regions" (Sec. III.D, p. 6)

**Internal evidence.** The argument is that +6.6 and -5.7 nA/W are similar in size. Two opposed junctions of similar strength can give just that when light moves from one to the other. The paper reports Schottky junctions that are asymmetric (p. 4), and its conclusions say the devices "all utilized sub-optimal back-to-back Schottky contacts" (p. 7). The net signal is tiny: 2.5 nA/W at 3.06 eV is 2.5e-9 x 3.06 = 7.7e-9 electrons per photon, so a very small imbalance between junctions is enough.

**Literature.** Interface and bulk contributions are "comparable" in vertical ferroelectric devices and hard to separate [C-005]. Opposed junctions reverse photocurrent with wavelength [C-006].

**Alternatives.** The interface explanation is the leading alternative and is not tested.

**Standard practice.** Scanning photocurrent, swapping top and bottom illumination, thickness series, or symmetric contacts (P-7).

**Strongest reading.** A single junction could not give both signs; two can.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c, p. 3; paper: Sec. III.C, p. 4; C-005; C-006
- **Would settle it:** Repeat Fig. 3a with illumination from the opposite side, and on several thicknesses.
- **Summary:** Equal and opposite peaks are what two opposed Schottky junctions, which the device has, can give.

### D-05: 180-degree sinusoid

**Check.** Fig. 3b follows A + B cos(2 theta) with A about 0.9 and B about 1.6 nA/W and scatter of roughly 0.5 nA/W. For normal incidence on a crystal with one mirror plane this form is allowed for out-of-plane shift current, and it is equally the form of linear dichroism, so it does not separate mechanisms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, p. 6
- **Summary:** The data follow a two-fold sinusoid with about 0.5 nA/W scatter.

### D-06: Polarization dependence means larger shift vector

**Claim (verbatim).** "indicates an enhanced R oriented out of plane occurring for the 180" (Sec. III.D, p. 6)

**Internal evidence.** Photocurrent depends on absorption as well as on the shift vector R. Polarization-resolved absorption was not measured. The paper also gives the 90-degree value as 0.7 nA/W without its negative sign. The lamp spectrum in Fig. 3a reads about 3.9 nA/W at 3.06 eV, above the 2.5 nA/W maximum for any polarization in Fig. 3b; the difference is not discussed.

**Literature.** Ref. [37], cited in support, reports that "Both bulk and interface-driven photovoltaic effects give rise to sinusoidal dependence", with a 90-degree phase difference, and measured absorption anisotropy to tell them apart [C-005]. In that BiFeO3 device excitation well above the gap gave the bulk response, which helps the paper's case, but the source established this by measurement and it does not transfer to CuScP2S6 untested.

**Alternatives.** Linear dichroism alone cannot reverse a single junction, but with two opposed junctions, or a fixed interface current plus an anisotropic one, it can.

**Standard practice.** Polarized absorption or reflectance on the same flake (P-7).

**Strongest reading.** The net current is polarization dependent; R was not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, p. 6; C-005
- **Would settle it:** Polarized absorption at 405 nm on the same flake, to normalise Fig. 3b.
- **Summary:** R cannot be read from current without polarized absorption, and cited ref. [37] shows interfaces give the same sinusoid.

### D-07: Linear to square-root transition

**Claim (verbatim).** "A transition from linear power dependence (I ∝ P) to square-root power dependence I ∝ P1/2 is observed and fit analytically." (Sec. III.D, p. 6)

**Internal evidence.** Local log-log slopes from the digitised Fig. 3d. At 0 degrees: about 0.8 (5-45 W/cm2), 0.68 ± 0.02 (45-165), 0.46 ± 0.07 (120-165). At 90 degrees: about 0.9 to 1.0 (5-45), 0.68 ± 0.05 (80-165), 0.42 ± 0.14 (120-165). Over the regions the paper labels P^1/2 the slope is therefore about 0.7, not 0.5; the paper's own fitted lines there average about 0.7 too. Only the last quarter of the range is compatible with 0.5, and the curves are still bending. The full range covers 165 W/cm2 on linear axes, and the assigned square-root regions span less than a factor of four. No fit function, parameters or residuals are given.

**Literature.** Works cited for the same trend use the lines as "guidelines" [C-007].

**Alternatives.** Saturation of any kind, heating, or series resistance also bends I(P).

**Standard practice.** Log-log axes over several decades, with fitted exponents (P-6).

**Strongest reading.** The current is close to linear at low power, for 90 degrees, and sublinear at high power for both.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d, p. 6
- **Would settle it:** The same data on log axes over at least two more decades, with fitted exponents.
- **Summary:** The curves turn sublinear, but the slope over the regions labelled square-root is about 0.7; only the top quarter is compatible with 0.5.

### D-08: Consistent with a shift-current origin

**Claim (verbatim).** "This sign-dependence combined with a characteristic power-law transition from linear to square-root scaling are consistent with a shift-current origin to this bulk photovoltaic effect (BPVE)." (Abstract, p. 1; title)

**Internal evidence.** Each strand can also come from interface photovoltage: sign change with wavelength (D-03, D-04), a two-fold sinusoid (D-06) and sublinear power dependence (D-07). No open-circuit voltage, illuminated I-V, thickness series, spatial map, calculated tensor or centrosymmetric control is shown.

**Literature.** Refs. [38] and [41] do report the linear to square-root trend in shift-current studies [C-007, C-012], and ref. [40] uses it as its confirmation [C-008]. It follows from recombination limiting carrier collection, as the paper says (p. 6), so it is not specific to shift current. Another CuInP2S6 study finds current linear in power [C-009]. The needed polar symmetry is disputed by two cited sources (A-04).

**Alternatives.** Opposed graphite Schottky junctions; Cu-ion displacement, which reverses photocurrent in CuInP2S6 [C-010] and may relate to the hysteresis in Fig. 1c.

**Standard practice.** Tests that differ between bulk and interface (P-7).

**Strongest reading.** Polarization- and wavelength-dependent zero-bias photocurrent that is compatible with BPVE and also with interface photovoltage. The title states shift current as a finding.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c, p. 3; paper: Fig. 3, p. 6; C-005; C-006; C-007
- **Would settle it:** Thickness series and reversed illumination with polarized absorption, against a calculated tensor.
- **Summary:** Compatible with shift current, but every strand can also come from opposed interface junctions, which are not excluded.

### D-09: Solid evidence for BPVE

**Claim (verbatim).** "offer solid evidence for a polarization sensitive BPVE" (Sec. III.D, p. 6)

**Internal evidence.** Three measurements on one device are combined, but all three share the same weakness: none separates bulk from interface current. The next clause says theory is needed "to clarify the precise origin".

**Literature.** Ref. [37] shows the two effects are comparable in vertical devices and need dedicated tests [C-005].

**Alternatives.** As D-08.

**Standard practice.** As D-08.

**Strongest reading.** Solid evidence for a polarization-sensitive zero-bias photocurrent; suggestive evidence for BPVE.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.D, p. 6; paper: Fig. 1c, p. 3; C-005
- **Would settle it:** As D-08.
- **Summary:** The evidence is solid for a polarization-sensitive zero-bias current, not for its bulk origin.

### D-10: Same transition in other BPVE materials

**Check.** Ref. [38] reports "a transition from linear to square-root dependence" [C-007] and ref. [41] the same [C-012]. The abstract of ref. [40] says that power dependence was used [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007; C-012
- **Summary:** Refs. [38] and [41] report the transition in the words claimed.

### D-11: Same symmetry as earlier SHG

**Claim (verbatim).** "mirroring the two fold symmetry observed in previous reports of polarization orientation dependent SHG measurements in CuScP2 S6 .[3, 4]" (Sec. III.D, p. 6)

**Internal evidence.** No SHG data are shown or overlaid, and the crystal axes are not marked on Fig. 1c.

**Literature.** The abstract of ref. [3] confirms polarization-dependent SHG was measured but gives no pattern [C-001]. Ref. [4] was not reached [C-014].

**Alternatives.** Not assessed.

**Standard practice.** Crystal axes should be tied to theta.

**Strongest reading.** Polarization-dependent SHG was measured by others.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-014
- **Would settle it:** The SHG polar pattern on the same flake, with crystal axes marked.
- **Summary:** The SHG patterns are only in sources that could not be read.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-08
- Registry changes made in this phase: none
