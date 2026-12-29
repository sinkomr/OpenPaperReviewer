# Phase 3: Group B, Onset of the pair-breaking signal

### B-01: Peak grows below about 60 K

**Claim (verbatim).** "It appears below about 60 K, gains intensity on cooling and shifts to higher energy, with its maximum near 200 cm−1 (25 meV) at 20 K." (p. 3)

**Internal evidence.** ED Fig. 1e shows the hump in raw data at 20 and 30 K and weakly at 40 K. At 50 K the fitted component is small and broad; at 60–80 K none is fitted. Temperatures are nominal (see B-02).

**Literature.** None needed.

**Alternatives.** A sloping background and a vertical shift of each spectrum enter the subtraction; the 20–40 K feature is large compared with these.

**Standard practice.** One temperature series on one crystal and spot, 10 K steps (P-14).

**Strongest reading.** In nominal cell temperature, on crystal 1, a broad peak is detectable from 50 K down and grows on cooling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; ED Fig. 1e
- **Summary:** Seen in raw and difference spectra of one crystal, in nominal temperature.

### B-02: Onset at the diamagnetic transition

**Claim (verbatim).** "emerges only near the onset of diamagnetic shielding, some 30 K below the resistive onset" (Abstract)

**Internal evidence.** The onset comes from one series (crystal 1, 21.7 GPa). The temperature is that of a cernox "close to the gasket", called nominal. About 1 mW reaches a 5 µm spot, and the paper gives no heating estimate, power series or anti-Stokes check. Heating would make the true sample temperature higher than quoted, moving the true onset towards the zero-resistance (73 K) or resistive (92 K) temperatures. Rough size, an assumption-laden estimate: ΔT ≈ P_abs/(π κ a) with P_abs ≈ 0.7 mW, a = 2.5 µm gives about 9 K for κ = 10 W/(m K) and 30 K for κ = 3 W/(m K); κ and heat sinking into nitrogen are not known here. So the size is undetermined, not shown to be large. The Tc values are from Ref. 4 (arrows in Fig. 1a) at 20.6 and 21.6 GPa on other crystals, although the paper stresses large sample-to-sample variation.

**Literature.** Ref. 4's published abstract gives 92 K and 73 K at 21.6 GPa and a Meissner Tc of 60 K at 20.6 GPa [C-001]. Raman work that heats with the laser measures spot temperature from the Stokes/anti-Stokes ratio [C-011].

**Alternatives.** Laser heating; a different Tc of this crystal; a peak above 60 K too weak and low in energy to see (the 50 K signal is already marginal).

**Standard practice.** Measure or bound the spot temperature (P-22) and Tc of the measured crystal.

**Strongest reading.** The peak is first detected at a nominal temperature of 50 K and not at 60 K or above, on one crystal. That this equals the diamagnetic onset, 30 K below the resistive one, is not yet established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 8; Fig. 1a,f; C-001; C-011
- **Would settle it:** A laser-power series or Stokes/anti-Stokes thermometry at 40–70 K, with diamagnetic onset measured on the same loading.
- **Summary:** Onset is read in uncorrected cell temperature against Tc values from other crystals.

### B-03: Most of the sample pairs only at this transition

**Claim (verbatim).** "Pairing in most of the sample therefore sets in only at this transition, which suggests a small superconducting volume fraction as the origin of the resistive signatures." (p. 2)

**Internal evidence.** The inference needs the Raman intensity to measure the paired fraction of the sample. No intensity calibration or volume fraction is given, and the only temperature series is one spot about 5 µm across and tens of nanometres deep on one crystal (crystals reach 220 µm). Two spots and three crystals are compared at low temperature only, in unsupplied Supplementary Fig. 1.

**Literature.** Imaging finds superconductivity in pressurized La3Ni2O7 inhomogeneous on the few-µm scale [C-002], comparable to the laser spot, so one spot need not be representative.

**Alternatives.** The probed spot has a local Tc near 60 K while other regions pair higher; regions near the culet face are strained differently from the interior.

**Standard practice.** Spatially resolved temperature series or an intensity estimate of the paired fraction (P-25).

**Strongest reading.** In the probed spot of one crystal, the detectable pair-breaking signal appears near nominal 60 K. A statement about most of the sample needs more.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 8; Fig. 1f; C-002
- **Would settle it:** Temperature series on several spots and crystals, with the signal intensity referred to a volume fraction.
- **Summary:** The intensity is never converted to a volume fraction, and the T series samples one spot.

### B-04: Heterogeneity rather than preformed pairs

**Claim (verbatim).** "The absence of a pair-breaking signal above Tcdia within our sensitivity points to heterogeneity of the sample (Fig. 1b), rather than phase fluctuations of preformed Cooper pairs23 , as the origin of the separated signatures." (p. 5)

**Internal evidence.** The argument is the absence of a peak above Tc(dia). "Our sensitivity" is not quantified: the paired fraction or gap size that would have been seen is not stated, and at 50 K the signal is already weak. The closing sentence of the paper says that whether pairing in this fraction precedes global phase coherence is a central open question, which is weaker than this discussion statement.

**Literature.** Loss of the Raman pair-breaking peak without loss of the gap is discussed for underdoped cuprates [C-006, C-007].

**Alternatives.** Preformed, phase-incoherent pairs with no observable coherence peak; laser heating (B-02).

**Standard practice.** A sensitivity estimate and an incoherent-pair calculation (P-24).

**Strongest reading.** No pair-breaking peak is detected above nominal 60 K; this is consistent with a small paired fraction but does not exclude preformed pairs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5 and p. 7; C-006; C-007
- **Would settle it:** A stated detection limit and a probe sensitive to incoherent pairing on the same crystal.
- **Summary:** An absent peak cannot separate incoherent pairs from no pairs, and no sensitivity limit is given.

### B-05: Resistive onset reflects a small fraction

**Claim (verbatim).** "Our results suggest that the resistive onset likewise reflects a small volume fraction, which the pair-breaking peak allows us to separate from the bulk" (p. 7)

**Internal evidence.** Worded as a suggestion. It follows only if the absent signal above 60 K means few regions are paired there.

**Literature.** Heterogeneity on the µm scale in La3Ni2O7 supports the possibility [C-002].

**Alternatives.** Phase-incoherent pairing; heating.

**Standard practice.** Needs the same calibration as B-03.

**Strongest reading.** The data are consistent with a small fraction producing the resistive drop.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03, B-04
- **Basis:** paper: p. 7; C-002
- **Would settle it:** As for B-03.
- **Summary:** Plausible and worded as a suggestion, but it rests on the unproven inferences of B-03 and B-04.

### B-06: Identification as pair-breaking peak of the bulk phase

**Claim (verbatim).** "Its absence at lower pressures, its shift to higher energy on cooling and its onset close to Tcdia , well below Tczero and Tconset , identify it as the pair-breaking peak of the bulk superconducting phase." (p. 3)

**Internal evidence.** Pressure selectivity, growth on cooling and the hardening of the energy are what a pair-breaking peak should do, and the energy is of the expected size for a gap near 12 meV. These are three good reasons. "Bulk" rests on the onset temperature (B-02) and on one spot (B-03).

**Literature.** Pair-breaking peaks near twice the gap are standard [C-006].

**Alternatives.** A temperature-dependent phonon or collective mode is unlikely for so broad a feature; heating affects the onset comparison.

**Standard practice.** A magnetic-field or thermometry test would strengthen it (P-22).

**Strongest reading.** The broad feature at 21.7 GPa is very probably a superconducting pair-breaking response of the probed volume.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02, B-03
- **Basis:** paper: Fig. 1d-f; ED Fig. 1; C-006
- **Would settle it:** As for B-02 and B-03.
- **Summary:** Pair-breaking assignment is well supported; "bulk" is not.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
