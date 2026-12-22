# Group C: ARPES flat band

### C-01: kz-independent flat band at EF

**Claim (verbatim).** "ARPES also clearly reveals the presence of a kz-independent flat band at the Fermi level, in all EDMs" (p.10)

**Internal evidence.** Fig. 2e shows weak near-EF intensity in cuts at 72 and 53 eV, and Fig. 2f,g a near-EF peak with 5.9 eV. These give the kz = 0 and kz = pi planes and one laser value, not a continuous kz scan of this feature. Fig. S9b maps out-of-plane intensity but does not track the flat feature with an EDC analysis. The band's momentum extent and flatness are not quantified.

**Literature.** None needed.

**Alternatives.** A kz-broadened bulk 5f band (Fig. S10a shows many near EF), angle-integrated scattering from localized states, or a Fermi-edge effect on broad f weight.

**Standard practice.** EDC peak position against photon energy over a full kz period (P-15).

**Strongest reading.** A narrow near-EF feature is seen in surface-sensitive ARPES at the energies shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e-g; Fig. S9b
- **Would settle it:** Photon-energy series with fitted EDC peak positions.
- **Summary:** kz independence and flatness rest on two planes and are not quantified.

### C-02: Flat band not in DFT, points to Kondo screening

**Claim (verbatim).** "This flat feature is not captured by bulk DFT calculations and directly points towards an emergent Kondo screening of local moments." (p.10)

**Internal evidence.** Bulk LSDA without U is the only comparison. Fig. S10a shows dense U 5f bands around EF, and the paper reports that correlations narrow near-EF bands by about three, which moves them toward EF. So the absence of an identical feature in LSDA does not by itself imply a Kondo resonance. The temperature dependence (Fig. 2h) is consistent with one.

**Literature.** In USbTe, an isostructural compound, a U 5f flat feature near 20 meV binding energy, with limited coherence, disperses below about 50 K, and DMFT puts flat f bands near EF [C-001]. So a Kondo-related 5f feature in this family is not specific to a surface.

**Alternatives.** Renormalized 5f band, surface state of U or S layers, spectral weight of localized states; thermal broadening and surface ageing for the temperature dependence.

**Standard practice.** DMFT or DFT+U and a slab calculation (P-6, P-18).

**Strongest reading.** A Kondo origin is a reasonable candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,h; Fig. S10a; C-001
- **Would settle it:** Slab DFT+DMFT for the measured termination against the data.
- **Summary:** Kondo origin is compatible with the data but not singled out.

### C-03: 6 meV width

**Check.** Fig. 2g marks a 6 meV full width on the laser EDC. No instrumental resolution or background model is given, so it is an upper scale, not an intrinsic width.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g
- **Summary:** The plotted peak has about that width.

### C-04: Sharpness proves surface state

**Claim (verbatim).** "The fact that the flat band is so very sharp in energy evidences directly that we are dealing with a surface state." (p.10)

**Internal evidence.** The sentence is the only argument given at that point. A narrow line does not identify where a state lives.

**Literature.** None needed; the point is that linewidth alone does not locate a state.

**Alternatives.** Bulk quasiparticle near EF, where lifetime broadening is small in any Fermi liquid.

**Standard practice.** Surface character is shown by photon-energy (kz) dependence, surface dosing or slab weight (P-15).

**Strongest reading.** The sharpness shows the state is long-lived.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.10
- **Would settle it:** Surface-contamination or termination-resolved ARPES.
- **Summary:** Linewidth does not discriminate surface from bulk.

### C-05: Peak disappears above 50 K and returns

**Claim (verbatim).** "the EDC peak associated with this flat band consistently disappears above ∼ 50 K and reappears upon cooling" (p.10)

**Internal evidence.** In Fig. 2h the -4 meV peak is clear to 25 K, only a weak shoulder at 30-40 K, and barely or not present at 50 K. In the heating panel the 2.67 K curve is lower than the 10 K curve, so intensity is not monotonic. The cooling panel shows recovery.

**Literature.** None needed.

**Alternatives.** Thermal broadening on a rising background, surface ageing or adsorption-desorption.

**Standard practice.** Fitted peak weight against T, with cycle order (P-11).

**Strongest reading.** The peak fades between about 25 and 50 K and can be recovered.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2h
- **Would settle it:** Fitted spectral weight versus temperature.
- **Summary:** The fade is real; the quoted temperature is at the upper end and unfitted.

### C-06: TK agrees with disappearance temperature

**Claim (verbatim).** "This value of TK agrees remarkably well with the temperature at which the Kondo-resonance flat band observed in ARPES disappears." (p.13)

**Internal evidence.** TK = 52 K is a half-width scale from STS below 22.5 K. A Kondo resonance does not vanish at TK; its weight falls gradually, roughly logarithmically, above it. The ARPES peak is already weak at 30-40 K (C-05). Fig. S15a shows the STS peak still present at 50-55 K.

**Literature.** None needed.

**Alternatives.** The agreement can be coincidental: ARPES thermal broadening of 4 kB T is 10-17 meV at 30-50 K, comparable to the width.

**Standard practice.** Compare fitted ARPES widths with the same formula (P-8).

**Strongest reading.** The two temperatures are of the same order (about 50 K), and both probes show their features weakening over tens of kelvin; this is not an independent measurement of TK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h; Fig. S15a; p.13
- **Would settle it:** Analyse ARPES width and weight against T.
- **Summary:** The two temperatures are of the same order, but a disappearance temperature is not a measurement of TK.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
