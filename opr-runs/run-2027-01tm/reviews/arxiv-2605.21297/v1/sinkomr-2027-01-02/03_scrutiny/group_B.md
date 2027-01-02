# Group B: SOT switching measurements

### B-01: Pulse and read protocol

**Check.** Text, Fig. 2 caption and SI 1.3 agree on 5 ms pulses, 20 s wait and 1 uA AC readout.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A standard write-pulse, wait, read protocol.

### B-02: Charged and stable after the first pulse

**Claim (verbatim).** "The Hall bar devices become charged and stabilized after the first current pulse due to the property of the SrTiO3(111) substrate." (p.6)

**Internal evidence.** Fig. S1 shows rho_yx(0) of one (343) device falling from 22.9 to 1.8 kOhm after a full pulse sweep. No rho_yx(0) or Vg sweep after the first pulse alone, and no trace against pulse number, is shown.

**Alternatives.** Progressive charging through the sweep, or current-dependent charging.

**Standard practice.** A trace of the reference Hall value against pulse number (P-18).

**Strongest reading.** Charging occurs during a pulse sequence; the loops close well enough that the state is roughly stationary during them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Fig. S1
- **Would settle it:** rho_yx(0) recorded after each of the first several pulses and at the end of the sweep.
- **Summary:** SI Fig. S1 compares states before and after a whole pulse sequence; no data show when the state stabilizes.

### B-03: Four switching ratios

**Claim (verbatim).** "We find that the switching ratios yx/yx(0) are ~70.1% and ~68.2% for the (043) and (343) heterostructures, respectively, whereas they are significantly smaller, specifically ~16.0% and ~28.9% for the (342) and (340) heterostructures, respectively." (p.7; Fig. 2c-f)

**Internal evidence.** Plateaus read from Fig. 2c-f give about 0.70, 0.69, 0.16 and 0.28 (+/-0.02), matching 70.1, 68.2, 16.0 and 28.9 %. Fig. 3e-h is consistent within reading error for three samples; for (340) the -0.05 T extremum is about +0.30 and the +0.05 T one about -0.27.

**Literature.** Yasuda et al. report a switched fraction of about 0.4 in a Cr-doped TI bilayer [C-007]; Yuan et al. estimate 83.8 % for a (343) device at 20 mK [C-001]. The values here are within that range.

**Alternatives.** The denominator rho_yx(0) is measured after pulses and depends on the charged state; its preparation (field-trained or not) is only partly stated.

**Standard practice.** Several devices per stack, with spread, are usual (P-11); none are given. This limits generality more than the values for these devices.

**Strongest reading.** These four devices switch these fractions of their post-pulse Hall resistance at Vg - Vg0 = -20 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-f
- **Summary:** Fig. 2 plateaus reproduce the four ratios, for one device each.

### B-04: Polarity reversal between stacks

**Check.** (043) and (343) loops reverse relative to (342) and (340) in Fig. 2 and at every field in Fig. 3; bottom-only (043) and top-only (340) having opposite signs is what opposite surface spin helicity predicts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Polarity reversal is plain in both figures and consistent between them.

### B-05: Field dependence of the ratio

**Check.** Fig. 3e-h show this for all four samples, with arrows at 0.09, 0.06, 0.03 and 0.05 T; the maxima are broad, so the stated optima are approximate, as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ratio is zero at zero field, odd in Hx and passes through a maximum.

### B-06: Decline attributed to tilting

**Claim (verbatim).** "whereas a large 0Hx tilts the magnetization into the sample plane, thereby reducing the SOT switching efficiency." (p.8)

**Internal evidence.** No hard-axis or tilt measurement is reported. Yuan et al. give an anisotropy field of about 0.7 T for a (343) sandwich [C-001]; then sin(tilt) = 0.15/0.7 = 0.21 (12 deg), whereas the (342) ratio falls to nearly zero by 0.15 T (Fig. 3g).

**Alternatives.** Domain nucleation aided by the in-plane field, or multidomain relaxation after the pulse.

**Standard practice.** Anisotropy field for each stack (P-9).

**Strongest reading.** The ratio falls above an optimum field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e-h; C-001
- **Would settle it:** In-plane field sweeps giving each anisotropy field, compared with the fall-off.
- **Summary:** The tilt at 0.15 T is small on the anisotropy scale of this stack, and no measurement ties the decline to it.

### B-07: SOT drives the switching

**Claim (verbatim).** "To further confirm that SOT drives the observed electrical switching, we measure the Ixdependent yx/yx(0) curves for the (043), (343), (342), and (340) heterostructures under different 0Hx (Fig. 3a-d)." (p.8; Fig. 3)

**Internal evidence.** No switching at Hx = 0; reversal with either current or Hx; opposite sign for opposite surfaces (Fig. 3).

**Literature.** This is the switching phenomenology of a damping-like torque with an in-plane field [C-009], reported in Cr-doped TI stacks before [C-007, C-001].

**Alternatives.** Oersted field: about mu0 I/(2w) = 4e-7 pi x 1.5e-4 / (4e-6) = 47 uT at 150 uA and w = 2 um, far below the 25-90 mT coercive fields. Heating alone cannot give a sign that follows current and Hx; it can assist (SI 5).

**Standard practice.** Symmetry checks done (P-16). No torque efficiency is extracted, which the claim does not need.

**Strongest reading.** As written: current-induced torque, probably thermally assisted, drives the switching.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-h; C-007; C-009
- **Summary:** Switching that is absent at zero field and odd in both current and in-plane field is the SOT signature.

### B-08: Interfacial spin accumulation

**Check.** Used as the framework; bulk spin Hall contributions, which Yuan et al. also invoke at hole doping [C-001], are not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The standard spin-accumulation picture, with opposite signs at the two interfaces.

### B-09: Torque symmetries

**Check.** The torque symmetries stated are the usual ones for the geometry of Fig. 2a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** M x Sy reverses with M and Sy does not.

### B-10: Measurement circuit

**Check.** Fig. 2b shows the DC pulse source and AC source in parallel on the source contact.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The circuit diagram matches the text.

## Group B summary

- Verdicts: 8 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-05
- Registry changes made in this phase: none
