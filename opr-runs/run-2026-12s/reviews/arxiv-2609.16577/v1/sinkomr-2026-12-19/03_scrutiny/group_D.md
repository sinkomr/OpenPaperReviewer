# Group D: Zero-bias photocurrent in the vertical device (BPVE)

Currents implied by PR: the paper gives responsivities in nA/W. The lamp power at the sample (Fig. A4, panel plotted as power) is about 85 µW near 390 nm, about 50 µW near 320 nm and 5 to 10 µW near 250 nm (reading ±30 %). So the spectral photocurrent in Fig. 3a is I = PR x P of about 0.6 pA at the 3.21 eV maximum (6.6 nA/W), about -0.3 pA at 3.88 eV (-5.7 nA/W) and about -0.1 pA at 4.6 eV. The 405 nm series in Fig. 3d reaches +8 and -2.7 pA.

### D-01: Sign change of the zero-bias PR at 3.41 eV

**Claim (verbatim).** "The sign of the PR flips at 3.41 eV above which PR from higher energy transitions shows a negative polarity." (Sec. III.D, p. 5; Abstract "polarity controlled by both photon energy and ...")

**Internal evidence.** Fig. 3a (about 1.9 to 4.6 eV): PR about +1 to 2.5 nA/W from 2.0 to 3.0 eV (scatter about ±0.5), a maximum of about +6.6 nA/W at 3.21 eV, a zero crossing at 3.41 eV, a negative plateau of about -5 to -6 nA/W near 3.9 eV and about -9 nA/W at 4.6 eV, where the scatter is larger. The crossing is well outside the scatter. The implied photocurrent is about 0.1 to 0.6 pA (see above). No dark current, noise floor, repeat scan or second device is reported, and the polarization of the lamp is not stated although polarization alone flips the sign at 405 nm (D-02, Q-7). Fig. 3a at 3.06 eV reads about +3 nA/W, near the maximum of the angular curve in Fig. 3b and above its mean (+0.9 nA/W), which suggests that the lamp light is not unpolarized at that wavelength.

**Literature.** None needed for the observation.

**Alternatives.** Not an interpretive claim; interpretation is in D-03, D-04.

**Standard practice.** Dark and drift measurements at the same current scale, a repeat scan, and the polarization state of the source (P-3, P-9, P-19, P-30).

**Strongest reading.** In one scan on one device the sign of the sub-pA zero-bias photocurrent reverses at 3.41 eV under the lamp's (unspecified) polarization.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, p. 5
- **Summary:** A clear sign change at 3.41 eV is seen in one scan of one device, at sub-pA currents.

### D-02: 180-degree periodic polarization dependence with sign change

**Claim (verbatim).** "The data is tightly fit by a sinusoidal function with a period of 180◦" (Sec. III.D, p. 6; Abstract "polarity controlled by ... optical polarization orientation")

**Internal evidence.** Fig. 3b (405 nm, 0 to 360°): maxima of about +2.5 nA/W (data up to about 3.5) near 0°, 180° and 360°, minima of about -0.7 nA/W (data to about -1.2) near 100° and 270°, scatter about ±0.5 nA/W. The curve is a sinusoid with an offset (mean about +0.9 nA/W). The fit misses some extremes by 0.5 to 1 nA/W, so "tightly" overstates it, but the 180° periodicity and the two sign reversals per period are visible. One series, one device; the angle is measured in the laboratory frame; no information on power at each angle. The text's "(2.5 nA/W)" at 180° intervals and "(0.7 nA/W)" at 90° intervals gives the magnitude of the negative values.

**Literature.** None for the observation.

**Alternatives.** A 180° periodicity arises for any linear dichroic or anisotropic response, including ordinary anisotropic absorption.

**Standard practice.** Repeat series, a reference of θ to a crystal axis, power at each angle (P-17, P-22, P-30).

**Strongest reading.** At 405 nm the zero-bias photocurrent of this device changes sign twice per 180° of polarization rotation, with an amplitude of about 1.6 nA/W around a positive offset of about 0.9 nA/W.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, p. 6
- **Summary:** A 180° periodic, sign-reversing polarization dependence is seen in one series on one device.

### D-03: Sign change attributed to a reversal of Δχcv

**Claim (verbatim).** "The sign change in PR is consistent with a reversal in the sign of ∆χcv as different E ph probe different regions of the Brillouin zone."

**Internal evidence.** Fig. 3a only; no calculated shift-current spectrum for this structure, no k-resolved analysis. "Consistent with" is satisfied by many causes.

**Literature.** [34] (C-002, opened) reports a sign change of a model peak responsivity as a parameter is varied, not an energy-dependent sign change in a measured material; [35], [36] not opened. [5] (C-001, opened) states that a sign change of the total photocurrent can come from "competing contributions of the shift current and the drift current". [41] (C-004, opened) compares a measured wavelength dependence with a calculated shift-current spectrum, which is what an assignment of this kind uses.

**Alternatives.** Drift or interface photovoltaic current of opposite sign competing with a shift current (C-001); photon-energy dependent absorption depth in a film with two opposed junctions (D-04); polarization state of the source varying with wavelength (D-01).

**Standard practice.** A computed shift-current spectrum for the stated structure compared with the data (P-33).

**Strongest reading.** A shift-current sign change at some photon energy is possible in principle; the paper does not show that the one observed is one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Severity note (Phase 7):** lowered from Major. The paper words this as "consistent with" and states on p. 6 that "further theoretical studies are required to clarify the precise origin"; the missing calculation leaves D-09's weak "consistent with" reading standing, and the junction alternative that matters is carried by D-04.
- **Basis:** paper: Fig. 3a, p. 5 to 6; C-001; C-002; C-004
- **Would settle it:** a calculated shift-current spectrum for CuScP2S6 and a measurement that separates interface from bulk (D-04).
- **Summary:** The sign change is read as a Δχ reversal with no calculation, and an opened source names a drift-current alternative.

### D-04: Schottky-contact contributions argued away from peak sizes

**Claim (verbatim).** "making the observed sign change difficult to explain when solely accounting for possible photocurrent contributions originating from the Schottky contact regions."

**Internal evidence.** The only argument is that the positive peak (+6.6 nA/W at 3.21 eV) and the negative peak (-5.7 nA/W at 3.88 eV) are of similar size. The device is two Schottky junctions with different strengths (A-05; the paper's own I-V is strongly asymmetric). In such a device photogenerated carriers are collected by the field at the top and the bottom junction, which point in opposite directions, so the net current is a difference of two contributions weighted by where light is absorbed. Photon energy changes the absorption depth (the 1PA response in Fig. 1a rises by about a factor 30 from 2.5 to 4 eV; whether this tracks absorption is not established), so a sign change with energy is natural, and two contributions of similar magnitude are what a difference of competing terms gives. The argument of similar peak sizes does not exclude this.
What does speak for a bulk term is the sign reversal with polarization at fixed energy (D-02); interface effects would change the amplitude with anisotropic absorption but a sign reversal needs the weighting between junctions to change a lot. The paper does not test this.
No contact swap, contact-area scaling, spatial photocurrent map, temperature dependence or second device is reported; the paper reports hysteresis and trap transients in the I-V (Fig. 1c, p. 4), and zero-bias currents of 0.1 to 0.6 pA could include trap relaxation or photothermal currents; bias history before the measurement is not stated.

**Literature.** [38] (C-003, opened) separates BPVE from extrinsic photovoltaic effects by symmetry controls (reversed polarity at opposite edges); [5] (C-001) gives the shift/drift competition.

**Alternatives.** As above: interface photovoltaic effect with depth-dependent weighting; shift/drift competition; photothermal; trap or ion relaxation.

**Standard practice.** Controls that reverse or remove the interface contribution (P-6, P-29).

**Strongest reading.** Similar peak sizes do not discriminate between bulk shift current and a difference of two junction contributions. The polarization reversal is the stronger argument and is not tied to a bulk-only mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D p. 6, Fig. 1c, Fig. 3a; C-001; C-003
- **Would settle it:** contact-area scaling or contact-swap, photocurrent mapping across the active region, temperature dependence and a second device.
- **Summary:** An asymmetric two-junction device gives a sign change with photon energy without a shift current; only a peak-size argument is offered.

### D-05: Two-fold symmetry tied to the Cu sublattice and SHG

**Claim (verbatim).** "Both phenomena are likely linked to two fold symmetry of the Cu sub-lattice within the a-b plane."

**Internal evidence.** The SHG pattern is cited from [3, 4], which could not be opened. θ is a laboratory angle, with no crystal axis located on the flake (Q-9). No SHG or polarized Raman on this flake.

**Literature.** [3] (C-007) and [4] (C-008) not opened.

**Alternatives.** A 180° periodicity needs no crystal symmetry beyond linear anisotropy.

**Standard practice.** Orient the flake (polarized Raman, SHG) and reference θ (P-30, P-31).

**Strongest reading.** The paper offers a likely link; it cannot be assessed without the SHG data and the orientation of the flake.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6; C-007; C-008 not opened
- **Would settle it:** SHG and the shift-current angular curve on the same flake with θ referenced to a crystal axis.
- **Summary:** The link rests on SHG results not available and on an angle not referenced to the crystal.

### D-06: Enhanced out-of-plane R for the 180-degree orientation

**Claim (verbatim).** "The increased PR at intervals of 180◦ (2.5 nA/W) as compared to at intervals of 90◦ (0.7 nA/W) indicates an enhanced R oriented out of plane occurring for the 180◦ orientation."

**Internal evidence.** The numbers are read from Fig. 3b (maxima +2.5, minima -0.7 nA/W; the second is a negative value given as a magnitude). The step to a shift-vector direction needs a calculation: in the shift-current tensor the sign and size of the response for in-plane polarization along x or y are separate tensor elements, and the measured out-of-plane current does not identify a direction of R.

**Literature.** [5] (C-001) defines R and states that the response is determined by the full tensor.

**Alternatives.** Anisotropic absorption or collection; any positive offset in the angular curve.

**Standard practice.** Compare with a calculated tensor (P-31).

**Strongest reading.** The response is larger and positive near 0° and 180°, smaller and negative near 90°; no direction of R is derived.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, p. 6; C-001
- **Would settle it:** a calculated tensor, or measurements in a second geometry.
- **Summary:** The inference of an out-of-plane R from the amplitude ratio has no calculation behind it.

### D-07: Polarization sign change and ∇kφ

**Claim (verbatim).** "A sign change is observed, consistent with the polarization tunable ∇kϕ_vc^a component of the shift vector."

**Internal evidence.** Fig. 3b. A shift current from a monoclinic point group m can change sign with polarization angle if the tensor elements for x and y differ in sign (an allowed form for J_z); this is compatible with the observation. It does not identify the ∇kφ term over ∆χ, which the paper uses for the energy dependence.

**Literature.** [5] (C-001) gives R = -∂φ/∂k - (χc - χv), a sum of the two terms; both depend on polarization through the transition dipole.

**Alternatives.** As D-04.

**Standard practice.** As D-03.

**Strongest reading.** The polarization reversal is allowed by the symmetry of a shift current in the claimed structure; nothing shows that it is the ∇kφ part.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. 3c; C-001
- **Would settle it:** a calculation separating the two terms.
- **Summary:** Allowed by shift-current symmetry; not specific to the ∇kφ term.

### D-08: Linear to square-root power dependence

**Claim (verbatim).** "A transition from linear power dependence (I ∝ P) to square-root power dependence I ∝ P1/2 is observed and fit analytically."

**Internal evidence.** Fig. 3d: red (θ = 0°) reaches +7.5 pA and blue (θ = 90°) -2.7 pA at about 165 W/cm². Digitized, the red curve has a local log-log slope of about 0.8 below 60 W/cm², 0.57 at 60 to 100 and 0.52 at 100 to 165 W/cm²; the blue curve flattens above about 100 W/cm². The fitted functions and parameters are not given. Over the 60 to 165 W/cm² window (a factor 2.7 in power) three two-parameter forms fit the red curve equally well (rms 0.24 pA, the reading noise is about 0.2 pA): I = aP/(1+bP), I = a[1 - exp(-bP)] and I = aP/√(1+bP). A single power law aP^n gives n of about 0.7. The data therefore show a sub-linear, saturating trend; they cannot show a P^1/2 law, which would need a decade of range.

**Literature.** [38] (C-003) and [41] (C-004) show the same kind of curve with dashed guide lines, not fits.

**Alternatives.** Saturation by traps, by contact resistance, or recombination; photothermal sub-linearity.

**Standard practice.** At least a decade of power, fitted functions with uncertainties, and several devices (P-8, P-3, P-32).

**Strongest reading.** The photocurrent is linear at low power and saturates above roughly 50 to 100 W/cm² for both polarizations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Severity note (Phase 7):** lowered from Major. The digitized curve (re-read in Phase 7) has local slopes 0.8 below 60 W/cm2 and 0.5 to 0.55 above, so a linear-to-sub-linear transition is shown; the p. 6 wording is "consistent with" (Abstract) and the missing decade of range and fit functions is a caveat that leaves D-09 standing as written.
- **Basis:** paper: Fig. 3d, p. 6; C-003; C-004
- **Would settle it:** the power series over at least a decade with the fit functions and exponents stated.
- **Summary:** The curves are linear then saturating; a square-root law is not distinguished from other saturating forms.

### D-09: Shift-current origin of the zero-bias photocurrent

**Claim (verbatim).** "This sign-dependence combined with a characteristic power-law transition from linear to square-root scaling are consistent with a shift-current origin to this bulk photovoltaic effect (BPVE)." (Abstract; p. 6)

**Internal evidence.** The two pillars are the sign dependence (Fig. 3a, 3b) and the power law (Fig. 3d). The sign dependence is compatible with a shift current in a polar structure but is also what a pair of asymmetric junctions gives (D-04); the power-law shape does not single out a square root (D-08). The paper adds "further theoretical studies are required to clarify the precise origin" (p. 6), a caveat its title ("Shift Current") and Introduction ("show the shift current contribution to be dynamically switchable") do not carry. Magnitude: the measured responsivity is 6.6 nA/W at 3.2 eV; Ref. [34] (C-002) quotes peak shift-current responsivities of 0.1 to 10 mA/W at 3 eV and above for known materials (BiFeO3, hybrid perovskites, BaTiO3, NaAsSe2); the references it takes them from are first-principles calculations (checked in Phase 7 in [34]'s reference list), so these are calculated band-edge peaks, not measurements. The value here is smaller by a factor 1.5e4 to 1.5e6; a thin film at normal incidence and an out-of-plane tensor element may explain part of that, so this is an order-of-magnitude context point, not a test, and it is no support for a shift current.

**Literature.** [5] (C-001) gives the standard picture: the shift-current response is proportional to light intensity, and a sign change can arise from competition with a drift current; [38] and [41] (C-003, C-004) report linear-to-square-root curves "consistent with" a shift-current model and use symmetry controls or a calculated spectrum, which the paper lacks.

**Alternatives.** Interface photovoltaic effect at asymmetric contacts, photothermal current, trap or ion relaxation (D-04, A-05); none is excluded.

**Standard practice.** Bulk and interface contributions separated by controls; calculated spectrum or polarization pattern compared with data (P-6, P-29, P-31 to P-33). Not done.

**Strongest reading.** A zero-bias, wavelength- and polarization-dependent photocurrent of sub-pA to pA size is observed whose symmetry is compatible with a shift current in the claimed structure. The data do not discriminate it from interface effects, so "consistent with" holds only in that weak sense.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3b, 3d, Fig. 1c, p. 6; C-001; C-002; C-003; C-004
- **Would settle it:** contact-swap or area-scaling control, photocurrent mapping, temperature dependence, a second device, and a calculated shift-current spectrum.
- **Summary:** Shift current is allowed by the data but not distinguished from asymmetric-junction photovoltaic effects.

### D-10: Different crossover power for the two polarizations

**Claim (verbatim).** "This fact can be attributed to the enhanced BPVE response associated with the θ = 0◦ polarization orientation causing the shift current to become recombination limited at lower optical power."

**Internal evidence.** Fig. 3d. In the digitized fits I = aP/(1+bP), the saturation scale a/b is about 17 pA for θ = 0° and about 11 pA for θ = 90°, similar in size, with b of 0.0053 and 0.0020 cm²/W; a saturation at a common current scale would also move the crossover to lower power for the larger response, without a polarization-dependent recombination mechanism (rough, from reading noise of about 0.2 pA).

**Literature.** None.

**Alternatives.** A current limit set by contacts or by trap filling.

**Standard practice.** Fit parameters with uncertainties on more than one device (P-32).

**Strongest reading.** The larger signal saturates at lower power; the reason is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** the power series at several θ, showing whether the saturation current or the crossover power is what scales.
- **Summary:** The attribution to recombination is untested; a common current scale fits equally well.

### D-11: Solid evidence for a polarization-sensitive BPVE

**Claim (verbatim).** "the spectral, polarization, and power dependence measurements of photocurrent in our vertical CuScP2S6 device offer solid evidence for a polarization sensitive BPVE"

**Internal evidence.** The data show a polarization-sensitive zero-bias photocurrent (D-02); that it is a bulk effect needs D-04, D-08 and D-09 to hold, and they do not. One device.

**Literature.** C-003 shows how a polarity-reversal control can support BPVE.

**Alternatives.** As D-04.

**Standard practice.** As D-09.

**Strongest reading.** A polarization-sensitive zero-bias photocurrent exists in this device. Its bulk origin is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Figs. 3a, 3b, 3d; C-003
- **Would settle it:** as D-09.
- **Summary:** Polarization sensitivity is shown; "solid evidence" for a bulk effect is not.

### D-12: Square-root dependence in other BPVE materials and its cause

**Claim (verbatim).** "Such a transition occurs in other BPVE materials.[38, 40–43] In these cases the shift to I ∝ P1/2 power dependence is thought to occur due to quadratic recombination processes becoming the limiting factor in shift photocurrent generation."

**Internal evidence.** Citations only.

**Literature.** [38] (C-003) and [41] (C-004), opened, report a linear-to-square-root transition in ReS2 and MoS2 devices and call it consistent with a shift-current model; neither text states a quadratic-recombination cause (a text search of [38] for "recombination" found nothing; [41] mentions recombination only for another point). [40] (C-009) could not be opened; [42] and [43] were not opened.

**Alternatives.** Not applicable.

**Standard practice.** Cite the source of the explanation (P-32).

**Strongest reading.** Two of the five cited works show such a transition. The recombination explanation is not found in the two read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** the passage in [40] to [43] that gives the recombination explanation.
- **Summary:** The transition is reported by the two sources read; the stated cause is not in them.

### D-13: Sign changes with wavelength in other BPVE materials

**Claim (verbatim).** "Such wavelength dependent photocurrent sign changes are reported in other BPVE materials."

**Internal evidence.** Citations [34] to [36] only.

**Literature.** [34] (C-002, opened) reports a sign change of a calculated peak responsivity as a model parameter varies, not a measured sign change with photon energy. [35] and [36] (records match) were not opened. [5] (C-001) gives one documented case of a total-photocurrent sign change that arises from shift/drift competition.

**Alternatives.** Not applicable.

**Standard practice.** Cite a measured or calculated spectrum with a sign change (P-33).

**Strongest reading.** Sign changes in shift-current photoresponse are known in principle; [34] does not show a spectral one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-001
- **Would settle it:** the spectra in [35] and [36].
- **Summary:** [34] supports only in part; [35] and [36] were not opened.

### D-14: PR peaks at DB2 and IB1

**Claim (verbatim).** "The energies of these features are consistent with transitions DB2 and IB1."

**Internal evidence.** The text puts the PR peaks at about 2.65 and 3.21 eV (the first is a weak shoulder in Fig. 3a, the second a clear maximum). Table I gives DB2 at 2.53 to 2.59 eV (0.06 to 0.12 eV below) and IB1 at 3.35 to 3.40 eV (0.14 to 0.19 eV above 3.21 eV), against a reading uncertainty of about 0.03 eV. The next sentence says the PL spectrum shows emission near these energies, but Table I lists no PL for IB1.

**Literature.** None.

**Alternatives.** Other transitions lie in the wide ΔR/R features there.

**Standard practice.** State the energy difference (P-16).

**Strongest reading.** The features lie within about 0.1 to 0.2 eV of DB2 and IB1, not at the same energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Table I
- **Would settle it:** the fitted energies with uncertainties.
- **Summary:** The features are 0.06 to 0.19 eV from the transitions they are matched to.

## Group D summary

- Verdicts: 2 Supported, 7 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04 (D-09, D-11), D-08 (D-09), D-02 (D-09)
- Registry changes made in this phase: none
