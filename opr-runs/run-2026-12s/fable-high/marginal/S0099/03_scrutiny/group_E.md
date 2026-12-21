# Group E: Electric-field switching

### E-01: A 300 kV/cm in-plane pulse reverses the polarization

**Claim (verbatim).** "we applied an in-plane electric field pulse (E ∼ 300 kV/cm) to the BFO sample, which successfully induced a full and reversible flip of the ferroelectric polarization P" (p. 4–5)

**Internal evidence.** No PFM image after poling and no polarization–field loop is shown (P-28). The evidence is indirect: the NV stripes reorient and return (Fig. 3a, E-02), and the photocurrent changes (Fig. 3c,d). The electrode gap, voltage and pulse length behind "300 kV/cm" are not given (P-3). "Full ... flip of P" refers to the net in-plane polarization; the next sentence says each domain rotates by 71°.

**Literature.** [C-006] shows this switching path in the same film type with PFM and a ferroelectric loop: an in-plane field reverses the net in-plane polarization by 71° switching of each domain, reversibly. [C-001] reports that the photovoltaic response of such films is switchable above the coercive field.

**Alternatives.** Partial switching under the electrodes or within the gap cannot be assessed without PFM.

**Standard practice.** PFM of the gap before and after, or a loop (P-28): a normal part of such a demonstration, and missing.

**Strongest reading.** The behaviour shown is consistent with the reversible in-plane switching that is established for these films; its completeness is not demonstrated here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4–5 and Fig. 3, p. 8 (no PFM or loop); C-006
- **Would settle it:** PFM of the device gap after +300 and −300 kV/cm, with the gap and voltage stated
- **Summary:** Reversible switching is consistent with the NV and photocurrent data and with prior work, but no PFM or polarization loop shows it directly.

### E-02: Each domain switches by 71° and q rotates by 90°

**Claim (verbatim).** "we find that the ferroelectric direction within each ferroelectric domain undergoes a 71◦ reorientation (corresponding to a 90◦ in-plane rotation), accompanied by a 90◦ rotation of the q vector" (p. 5, Fig. 3a)

**Internal evidence.** Fig. 3a has three NV images, about 20 to 25 pixels across, with arrows drawn on them. The stripe modulation is weak relative to pixel noise; a change of stripe orientation between panels 1 and 2 and its return in panel 3 is plausible by eye but is not quantified by a Fourier transform or line cut (P-9, P-29). The dashed domain wall is drawn tilted in panel 2 and upright in panels 1 and 3. The three panels differ in their noise, so they are separate scans (P-19). NV imaging gives the propagation axis; the polarization in each domain is not measured after switching, so "we find that the ferroelectric direction ... undergoes a 71° reorientation" is inferred from q (P-28).

**Literature.** [C-006] measured exactly this with co-located PFM and NV: under in-plane fields each domain reorients by 71° and "the directionality of k changes from [110] to [1̄10] and back to [110] under successive switching events".

**Alternatives.** None that matter: the cited behaviour is the expected one.

**Standard practice.** As for E-01.

**Strongest reading.** The NV images are consistent with a 90° rotation of the propagation axis in each domain on poling, as previously established; the polarization rotation is inferred.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, p. 8; C-006
- **Would settle it:** Fourier transforms of each domain in the three images, and PFM at the same location
- **Summary:** The images are consistent with the known 90° rotation of q under 71° switching, but they are noisy, unquantified, and do not measure P.

### E-03: The handedness flips and the spin splitting reverses by 180°

**Claim (verbatim).** "Accordingly, cycloid’s rotational direction (handedness) is flipped from clockwise to counterclockwise (or vice versa) upon polarization reversal and the effective spin-splitting undergoes a 180◦ reversal." (p. 5, Fig. 3a)

**Internal evidence.** "Accordingly" marks an inference: no measurement of handedness exists before or after poling (C-03, P-29), and "clockwise" has no stated convention. The second half concerns the net quantity: the next sentence says "the net effective spin-splitting direction should be reversed", and in Fig. 3a the drawn σ⊥total points up, down, up. The per-domain arrows rotate by 90° (left domain up-left, then down-left; right domain up-right, then down-right), so only the sum reverses; the sentence does not say which is meant, but it does not conflict with the figure. The arrows keep the sign convention of Fig. 2b (C-04, P-16). The text's "from the [010] orientation to the [010] orientation" has lost its overbar.

What symmetry gives: as drawn in Fig. 3a, [11̄1] becomes [1̄1̄1] and [111] becomes [1̄11], each a 71° switch, and the resulting pair is the original pair rotated by 180° about the film normal with the two domains exchanged. Every in-plane property of the film reverses under that rotation, including the cycloid's odd-in-k spin texture, and equally the polar lattice's response.

**Literature.** Simulation supports reversal of the chirality vector with P for 180° reversal [C-013]; [C-006] shows the cycloid axis following P and does not address handedness.

**Alternatives.** Not applicable; the statement is an unmeasured inference.

**Standard practice.** A handedness-sensitive measurement before and after poling (P-29).

**Strongest reading.** If the cycloid follows the polarization, as [C-006] shows for its axis and [C-013] predicts for its rotation sense, the poled texture is the original rotated by 180° about the normal, and the axis the paper calls the net spin splitting reverses. In that conditional form the claim stands. The flip of handedness is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 3a arrows, p. 8; text p. 5; C-006; C-013
- **Would settle it:** a measurement of the cycloid's rotation sense in each domain before and after poling
- **Summary:** The reversal of the net axis follows from the 180° rotation relating the poled states if the cycloid follows the polarization; the handedness flip itself is inferred, not measured.

### E-04: The CPGE sign after +300 and −300 kV/cm

**Check.** Read from Fig. 3c: after +300 kV/cm, I(45°) ≈ 340 pA and I(135°) ≈ 265 pA; after −300 kV/cm, I(45°) ≈ 425 pA and I(135°) ≈ 510 pA (± 10 to 15 pA). The differences, ≈ +75 and ≈ −85 pA, have opposite signs and exceed the scatter of the points about the fitted curves (≈ 10 to 20 pA), although Fig. 3c has no error bars (P-21). The helicity-dependent amplitude (half the difference, ≈ 38 and ≈ 43 pA) is roughly 10 % of the total current, whose helicity-independent level (≈ 340 and ≈ 540 pA) does not change sign.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3c shows the stated inequalities, with differences of about +75 and −85 pA.

### E-05: The sign reversal is clear and deterministic

**Claim (verbatim).** "The results reveal a clear and deterministic sign reversal of the CPGE photocurrent" (p. 5, Fig. 3c,d)

**Internal evidence.** "Clear" holds (E-04). "Deterministic" is a statement about repeatability, and the evidence is one pair of pulses (Fig. 3c) and one field loop of seven values per branch (Fig. 3d), on what appears to be one device. The number of devices, cycles and films is not stated, nor how the device and region shown were chosen (P-20, P-22). Fig. 3a adds one there-and-back sequence of NV images.

**Literature.** None needed.

**Alternatives.** Chance is unlikely given the size of the effect; device-to-device variation is unknown.

**Standard practice.** Repeated cycling and more than one device are the usual basis for "deterministic" (P-20).

**Strongest reading.** In the device shown, the CPGE sign reversed once in each direction and followed a hysteresis loop.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d, p. 8; Methods p. 11–12 (no device or cycle counts)
- **Would settle it:** I_CPGE over many ± cycles and on several devices
- **Summary:** One reversal each way and one loop on one device show a clear reversal; "deterministic" needs repeated cycles and devices.

### E-06: The sign reversal manifests reversal of the p-wave spin polarization

**Claim (verbatim).** "This sign reversal directly manifests the reversal of the p-wave spin polarization direction, given that the CPGE current is linearly dependent on the spin polarization orientation." (p. 5)

**Internal evidence.** The premise ("the CPGE current is linearly dependent on the spin polarization orientation") has no derivation and no reference, and the paper computes no CPGE response (P-27). The observation is the reversal of E-04. The poled state is the original rotated by 180° about the film normal (E-03), and normally incident circular light is unchanged by that rotation, so every in-plane photocurrent tied to the film's structure must reverse: a current from the polar lattice exactly as much as one from the cycloid. The reversal therefore shows that the CPGE follows the ferroelectric state and does not identify which broken symmetry produces it (P-8, P-24). No control separates the two (P-6, P-25).

**Literature.** [C-001] reports that the photovoltaic response of this film type is switchable by fields above the coercive field (shown for linear light), and derives a lattice circular photocurrent perpendicular to the polarization, which must therefore reverse with it. Ref. [28] of the paper reports, for the cycloid state measured with the same optical method, a CPGE that keeps its sign for both field polarities and attributes it to "gyrotropy from crystal symmetry or canted moments" [C-005]. That observation differs from Fig. 3 here (thinner film, electrodes at 45° to the polarization), and the paper does not discuss the difference. Either way, neither source supports reading a CPGE reversal as a signature of p-wave polarization in this material.

**Alternatives.** (1) Lattice CPGE reversing with P: not excluded. (2) Helicity-dependent part of the bulk photovoltaic current through the film's optical anisotropy, reversing with P: not addressed. (3) Change of the detection-electrode photoresponse after poling: the helicity-independent current changes from ≈ 340 to ≈ 540 pA without changing sign, which shows that poling alters more than one contribution.

**Standard practice.** A tier-3 attribution needs a measurement whose outcome differs between mechanisms (P-8, P-12).

**Strongest reading.** The helicity-dependent photocurrent reverses when the in-plane polarization is reversed. It is tied to the ferroelectric state. That it is tied to the p-wave spin polarization is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5 (premise asserted), Fig. 3c,d, p. 8; C-001; C-005
- **Would settle it:** a case in which polarization and cycloid are decoupled: a film without cycloid poled the same way, or a state where q changes while P does not
- **Summary:** Reversing the in-plane polarization must reverse any structure-linked photocurrent, lattice or magnetic, so the reversal does not single out p-wave spin polarization.

### E-07: The loop is hysteretic

**Check.** Read from Fig. 3d: on the descending branch I_CPGE stays at ≈ +36 to +41 pA down to 0 kV/cm, is ≈ +1 pA at −100 and ≈ −40 pA at −300 kV/cm; on the ascending branch it stays at ≈ −40 pA up to 0 kV/cm, is ≈ −10 pA at +100 and ≈ +35 pA at +300 kV/cm. The two remanent values at zero field, ≈ +41 ± 6 and ≈ −44 ± 10 pA, differ by many error bars, so the hysteresis is real (P-21). The smooth curves are guides: they miss the ascending points at −100 and +200 kV/cm by 12 to 15 pA, several error bars (P-23). I_CPGE here equals the fitted amplitude of Fig. 3c, whereas Fig. 2e plots about twice the amplitude; the paper defines neither (P-17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3d shows two remanent states of opposite sign, about ±40 pA, well separated relative to the error bars.

### E-08: The loop tracks the ferroelectric loop and coercive field

**Claim (verbatim).** "well-correlated with the ferroelectric polarization loop of BFO, with the CPGE current sign flipping precisely when the electric field crosses the coercive field of the ferroelectric domain switching" (p. 5, Fig. 3d)

**Internal evidence.** The paper shows no ferroelectric polarization loop and gives no coercive field, for this device or any other (P-13, P-18). The comparison has nothing to be compared with. From Fig. 3d the zero crossings are at ≈ −100 kV/cm on the descending branch and between +100 and +200 kV/cm on the ascending one, with a field step of 100 kV/cm, so "precisely" cannot be resolved to better than about ±50 kV/cm.

**Literature.** [C-006] shows a ferroelectric loop for an in-plane device of this film type, switching at −30/+40 V; without that device's gap or this one's, no comparison of fields can be made.

**Alternatives.** Not applicable.

**Standard practice.** Show the polarization loop, or PFM after each field step, of the same device (P-28).

**Strongest reading.** The CPGE changes sign at fields of order 100 kV/cm, a plausible coercive field. No correlation with a measured ferroelectric loop is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d, p. 8, and text p. 5 (no ferroelectric loop or coercive field anywhere)
- **Would settle it:** the polarization–field loop of the same device plotted with Fig. 3d
- **Summary:** No ferroelectric loop or coercive field is given, so the stated correlation has nothing to rest on.

### E-09: The hysteresis confirms electric control of p-wave spin polarization

**Claim (verbatim).** "This hysteretic response not only confirms the reversible electric-field control of antiferromagnetic p-wave spin polarization but also represents the realization of a voltage-controlled odd-parity spin splitting magnet operating at room temperature." (p. 5)

**Internal evidence.** The hysteresis is real (E-07) and shows that the helicity-dependent photocurrent is non-volatile and follows the poling history. Reading it as control of p-wave spin polarization repeats the step of E-06, which is not established: the photocurrent has not been tied to the cycloid as opposed to the polar lattice. No spin splitting is measured in any experiment of the paper (B-06), so "voltage-controlled odd-parity spin splitting" rests on the calculation of Fig. 1 together with the assumption that the cycloid follows P (P-12, P-14).

**Literature.** As for E-06: [C-001] and [C-005].

**Alternatives.** Hysteresis of the lattice photogalvanic response with the ferroelectric state: expected, not excluded.

**Standard practice.** As for E-06.

**Strongest reading.** A non-volatile, electrically reversible CPGE is realized at room temperature in a material whose cycloid is predicted to carry odd-parity spin polarization, and whose cycloid axis is known to follow the polarization. The step from the first to control of the second is inference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-06
- **Basis:** paper: p. 5 and Fig. 3d, p. 8; C-001; C-005
- **Would settle it:** as for E-06, plus a probe of the spin polarization itself (for example spin-resolved photoemission on a single-domain film) before and after poling
- **Summary:** The hysteresis shows non-volatile control of a photocurrent; its identification with p-wave spin polarization depends on the unestablished attribution of E-06.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04, E-05, E-06 (F-04), E-09 (F-05)
- Registry changes made in this phase: none
- Changed in Phase 7: E-03 from Unsupported to Partially Supported, still Major, confidence Medium, no longer blocked by C-04 (see 07_verification.md)
