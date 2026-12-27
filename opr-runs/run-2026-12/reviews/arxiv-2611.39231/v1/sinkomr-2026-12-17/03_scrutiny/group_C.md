# Group C: Finite wave vector, propagation and nonreciprocity

Sources used: C-001 [19], C-003 [38], C-005 [32], C-006 [33] (abstract), C-008 [37] (abstract), C-010 (uncited PRB 103, full text). Items: P-7, P-14, P-25, P-30, P-32.

### C-01: Propagating inertial spin waves

**Claim (verbatim).** "Introducing wave-vector-resolved Brillouin light scattering as a probe of inertial dynamics, we demonstrate propagating inertial spin waves in a ferromagnetic thin film." (Abstract; also p. 3 and Conclusions)

**Internal evidence.** BLS conserves the in-plane wave vector, so a peak at k = 5 to 23 rad/µm (Fig. 2a) shows an excitation with that in-plane k, and a frequency that rises with k (about 25 GHz over the range; D-01) gives a group velocity different from zero if the identification (B-09) holds. "Propagating" in the sense of a wave that travels a distance is a further step. The paper gives no propagation length. From Fig. 1d the line has FWHM 62 ± 3 GHz, an amplitude decay time 1/(π·FWHM) ≈ 5.1 ps; with the fitted velocity of about 9.5 km/s at k = 15 rad/µm and 14.6 km/s at 23 rad/µm (D-05), the amplitude decay length is about 50 and 75 nm, against wavelengths 2π/k of 420 and 270 nm, so 0.1 to 0.3 of a wavelength. If part of the width is inhomogeneous (a polycrystalline film, k spread) the decay length is longer; the paper does not separate the two.

**Literature.** [37] (C-008) reports antiferromagnetic spin waves with group velocities up to 22.5 km/s that propagate about 10 µm, and [36] (C-009) group velocities of a few 10 km/s (abstracts). The prior uniform observations ([19], C-001) say nothing on propagation.

**Alternatives.** A finite-k peak with k-dependent frequency can also come from a locally damped mode whose k is set only by momentum conservation. BLS cannot distinguish it from a propagating wave without a length or time measurement.

**Standard practice.** Demonstrations of propagating spin waves usually include a propagation length, a spatially resolved or time-resolved measurement, or at least a linewidth analysis giving the decay length (P-32).

**Strongest reading.** The paper shows a dispersive, magnetic excitation of about 0.5 THz with a defined in-plane wave vector (if B-09 holds) and a fitted group velocity of 10 to 15 km/s; that it propagates over a distance comparable to its wavelength is not shown, and the linewidth suggests a decay length of a fraction of a wavelength.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d (width), Fig. 2a, b; C-008
- **Would settle it:** a measurement or estimate of the propagation length (for example the k-resolved linewidth separated into homogeneous and inhomogeneous parts, or spatially resolved detection).
- **Summary:** A finite-k, dispersive excitation is shown; propagation over a wavelength is not, and the 62 GHz linewidth implies a short decay length.

### C-02: The peak persists at larger k, so it carries momentum

**Check.** Fig. 2a gives a peak at seven wave vectors from 5 to 23 rad/µm for both Stokes and anti-Stokes, so the excitation exists at finite in-plane k. Only the extracted frequencies are shown, not the spectra, but the frequencies carry ±3 to ±5 GHz error bars and sit in a consistent trend. "Carries momentum" is the same statement as "has a finite in-plane wave vector".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The peak is resolved at seven finite wave vectors in Fig. 2a.

### C-03: An independent higher-frequency branch

**Check.** In the cited theory ([38], C-003; [25], C-002) the nutation band is a separate band, shifted by 1/η at a given k, hybridizing with the precession band; the paper's "independent" is a matter of wording and Fig. 1f is a labelled schematic. [38] notes that the two hybridize, a point the paper's "independent" leaves out; no conclusion rests on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A distinct high-frequency band is what the cited theory gives.

### C-04: Field-reversible Stokes/anti-Stokes asymmetry

**Claim (verbatim).** "We find that the Stokes peak is substantially larger than the anti-Stokes peak, as shown in Fig. 1d. Upon reversal of the magnetic field, this intensity asymmetry reverses" (p. 3)

**Internal evidence.** Fig. 1d: Stokes (+H) 127.7 against 68 for −H; anti-Stokes (−H) about 127 against about 68 for +H; net heights above the baseline (about 39) in the ratio 3.0 ± 0.3. The reversal is clear against the noise (about ±5). The Stokes(+H) and anti-Stokes(−H) fit curves look identical in shape and height, which suggests a shared fit; the data points themselves differ and agree with the curves. The wave vector, field and sample of the panel are not stated (Q-1). A thermal Stokes/anti-Stokes ratio at 520 GHz is about exp(hf/kT) ≈ 1.09, so the factor 3 is not thermal.

**Literature.** Intensity asymmetries reversing with field are known for BLS in absorbing films ([33], C-006, abstract).

**Alternatives.** None for the observation itself; the interpretation is C-05, C-07.

**Standard practice.** Raw points with fits for both polarities and both sides are shown (P-8, P-9).

**Strongest reading.** At one wave vector, the asymmetry exists and reverses with field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** The field-reversible Stokes/anti-Stokes asymmetry is shown clearly in Fig. 1d.

### C-05: Chiral surface waves with field-reversible nonreciprocity

**Claim (verbatim).** "For propagation perpendicular to the magnetization, they form chiral surface waves with field-reversible nonreciprocity." (Abstract; p. 3, Conclusions)

**Internal evidence.** Shown: a field-reversible intensity asymmetry for k ⊥ M (Fig. 1d) and its absence for k ∥ M (Fig. 1e, C-09). Not shown: (i) the mode profile or any calculation of the expected asymmetry (the theory is stated as Eq. 2 with no derivation, C-06); (ii) the claimed increase of the asymmetry with k (C-08); (iii) nonreciprocity of the frequency: Fig. 2a shows f(k) ≈ f(−k), with Stokes above anti-Stokes by 3.6 GHz on average (within the ±5 GHz bars), so the only nonreciprocity measured is in BLS intensity. The symmetry of the asymmetry (odd in M, present for k ⊥ M, absent for k ∥ M) is also what the magneto-optic cross-term of an absorbing film produces for any mode with elliptical precession (the effect treated in [33], abstract only, C-006), so it does not by itself show that the waves sit at opposite surfaces. A film 50 nm thick with k d between 0.25 and 1.15 gives modest localization.

**Literature.** [32] (C-005) treats an unbounded medium; the dipolar surface nutation waves in films are predicted in C-010 (not cited), where they are backward waves of low group velocity in the magnetostatic limit; [31] was not opened.

**Alternatives.** Magneto-optic asymmetry of an absorbing film independent of surface localization; a field-odd instrumental asymmetry (the k ∥ M control addresses it); surface-localized waves (the paper's reading).

**Standard practice.** Surface-localization is normally shown by a calculated profile or by a thickness or capping-layer dependence, and the asymmetry compared with a calculated cross-section (P-25).

**Strongest reading.** For k ⊥ M the BLS signal shows a field-odd Stokes/anti-Stokes asymmetry of about 3, which vanishes for k ∥ M: the symmetry expected of a nonreciprocal Damon-Eshbach-type excitation. That the waves are chiral surface waves on opposite surfaces is a reading consistent with the data, not a result.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 1e, Fig. 2a, p. 3; C-006; C-010
- **Would settle it:** the calculated mode profile and cross-section with the measured asymmetry against k, and the asymmetry for the control film with a different thickness or capping layer.
- **Summary:** Field-odd asymmetry with the right symmetry is shown; surface localization and chirality are inferred from unshown theory.

### C-06: Inertial Damon-Eshbach-type localization at the surfaces

**Claim (verbatim).** "By virtue of the dipole field, inertial spin waves propagating along the x-axis are localized at the top and bottom surfaces of the thin film." (p. 3; with Eq. 2)

**Check.** The derivation ("extending Kalinikos' formalism of tensor magnetostatic Green's functions [24]") and any mode profile are not shown. References [30] (Damon-Eshbach, 1961, not inertial), [31] (twisted nanostrips, not opened) and [32] (an unbounded medium, C-005) do not contain the film result; the prior paper that predicts surface nutation waves in films, and finds them to be backward waves of low group velocity in the magnetostatic limit, is not cited (C-010). Whether the localization holds at the 0.5 THz frequency scale, where the dynamic response is far from resonant, and at k d below 1.2 is the part the paper has to show. The rule k ↑↑ m × n (Eq. 2) is the established Damon-Eshbach sign rule and may well hold; the localization is a tested result in the precessional case and an untested one here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, Eq. 2 without derivation; C-005; C-010
- **Would settle it:** the derivation with the calculated mode profile and dispersion for the 50 nm film.
- **Summary:** The localization result is stated and referenced to works that do not contain it.

### C-07: The asymmetry directly corroborates the surface localization

**Claim (verbatim).** "The observed intensity asymmetry of Stokes and anti-Stokes peaks directly corroborates this feature of inertial spin waves." (p. 3)

**Check.** The argument is that the 10 nm optical penetration (exponential attenuation) gives unequal overlap with waves at the top and bottom surfaces. The penetration depth is stated, not measured or computed for Py at 532 nm. The asymmetry has the right symmetry, but so does the absorbing-film magneto-optic asymmetry of [33] for modes with k ⊥ M (abstract only, C-006), so "directly" is stronger than the evidence: there is no calculated magnitude and no k or thickness dependence (C-08).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, p. 3; C-006
- **Would settle it:** the calculated asymmetry for the profile of C-06 compared with the measured values at several k.
- **Summary:** The asymmetry is consistent with surface localization, not diagnostic of it.

### C-08: The asymmetry increases with wave vector

**Claim (verbatim).** "Consistent with this expectation [34], we observe an increasing intensity asymmetry between the Stokes and anti-Stokes peaks." (p. 3)

**Check.** No figure or number shows the asymmetry against k; Fig. 2a shows frequencies only and Fig. 1d is at one k. The cited [34] was not opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, no corresponding figure
- **Would settle it:** the Stokes/anti-Stokes intensity ratio at each k of Fig. 2a.
- **Summary:** The k dependence of the asymmetry is asserted and not shown.

### C-09: No asymmetry for k parallel to M

**Check.** Fig. 1e: Stokes peak about 66 and anti-Stokes about 67 over a baseline of about 38, ±H curves overlapping within the noise (about ±5). The result is as the paper says. The peak frequency in 1e (about 500 GHz) is lower than in 1d (about 522 GHz); this is probably a different k or field (Q-14) and is not discussed. The wave vector and field of the panel are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1e shows overlapping spectra for both polarities.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (F-04), C-05 (F-04, F-06)
- Registry changes made in this phase: none
