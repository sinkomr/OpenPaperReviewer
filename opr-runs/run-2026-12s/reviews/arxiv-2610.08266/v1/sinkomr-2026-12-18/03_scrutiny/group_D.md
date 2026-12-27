# Group D: Reading the diffuse scattering as localization

### D-01: The Co-3d electrons gradually localize on cooling (title claim)

**Claim (verbatim).** "the observed temperature evolution suggests that the real-space distribution of the Co–3d electrons becomes extended at high temperatures and gradually localizes upon cooling." (Sec. III B, p. 11; the title states "Gradual Localization of Itinerant Cobalt 3d Electrons")

**Internal evidence.** The only data are the normalised profile along one line, I(h)/I(0.3), and the difference maps (C-04). The step from the profile to a real-space size needs three things that are not shown: that the signal is magnetic (C-02), that its q dependence is the form factor times a constant (C-07), and a fit that returns a form-factor width with an uncertainty. None of the three is shown. The observed ratios exceed the largest ratio a 3d form factor can give at h = 1.9 (0.41 to 0.67 against 0.19 for a free Co²⁺ ion by the calculation in C-07), so a flat component is present and its relative weight alone can reproduce the trend; a uniform offset of about +130 units, if it also applies at h = 0.3, explains about 40% of the change at h = 1.9 (C-02; an order-of-magnitude illustration that the argument does not depend on, since the free-ion f² limit above already requires a flat component). The timing is also not that of the other phenomena the paper links it to: 0.19 of the 0.26 total rise of the ratio at h = 1.9 occurs between 300 and 100 K, and the rise is flat between 50 and 3 K (C-04), whereas the anisotropy and the metamagnetic transition are below about 100 K. The text itself says "Further detailed measurements on the diffuse scattering are required to clarify the microscopic origin of the gradual localization".

**Literature.** [36] (C-005) is the only precedent; its abstract reports a fitted partially delocalized form factor in an energy-resolved data set from a paramagnetic metal (D-02), not a ratio of elastic intensities in an ordered ferromagnet.

**Alternatives.** (i) A change in the weight of a Q-independent component (C-07). (ii) Energy-window effects (C-02). (iii) The q dependence of the susceptibility near T_C, strongest in the 250 to 300 K curves. (iv) Nonmagnetic temperature dependence (C-02). The paper tests none of these by a measurement.

**Standard practice.** A quantitative form-factor analysis with a stated background, at several temperatures, with uncertainties and the alternatives tested (P-8, P-12, P-32).

**Strongest reading.** The elastic diffuse profile along (h,h,2h) flattens on cooling in a way that is compatible with a more compact Co-3d spin density, and also with other causes; the localization is a hypothesis the data are compatible with.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, C-07
- **Basis:** paper: Fig. 5(h), Sec. III B; C-005
- **Would settle it:** polarized diffuse-scattering data at several temperatures, fitted with f²(Q; r) times a susceptibility factor plus a measured nonmagnetic background, with the fitted form-factor radius against T and its uncertainty.
- **Summary:** The title claim is a hypothesis compatible with the flattening profile; no form-factor fit, magnetic separation or alternative test supports it.

### D-02: [36] showed a partially delocalized form factor from low-q diffuse scattering

**Claim (verbatim).** "Such sensitivity has been demonstrated in LiV2O4, where low q magnetic diffuse scattering was used to identify a partially delocalized magnetic form factor [36]."

**Check.** The abstract of [36] (C-005): "Spin fluctuations were studied over a wide momentum and energy space in the frustrated d-electron heavy-fermion metal LiV2O4 by time-of-flight inelastic neutron scattering… The data are described by a simple response function, a partially delocalized magnetic form factor, and antiferromagnetic short-range spatial correlations". The source used energy-resolved Q–E data, a response function and short-range correlations, in a paramagnetic heavy-fermion metal; the paper's phrasing is closer to a statement about elastic diffuse scattering in a ferromagnet. The partially delocalized form factor is there, so the citation supports a narrower statement. Access: abstract only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** the full text of [36], to see whether the form factor was fitted to low-q elastic data.
- **Summary:** [36] fitted a partially delocalized form factor to energy-resolved data in a paramagnet, a different method and regime.

### D-03: Itinerant and localized form factors differ most at low q

**Check.** A general statement with no reference and no evidence in the paper. The difference between compact and extended spin densities is a small fractional change at low |Q| and grows with |Q| in fractional terms; whether that is "most evident at low q" depends on whether a difference or a ratio is meant. This rests on recollection of the field and is recorded with Low confidence. The paper's own Q range, 0.66 to 4.2 Å⁻¹, is mostly not the low-q region it appeals to.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** A general statement of unreferenced textbook type; plausible, not checked.

### D-04: Localization reflects flat-band-derived localized character

**Check.** Offered with "may therefore reflect". It rests on D-01, on the flat bands of [22] (D-06) and on the general flat-band literature [10, 37, 38] (records match; not opened). No band structure, density of states or temperature-dependent spectroscopy is shown, and nothing distinguishes it from ordinary localization of moments with falling temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Would settle it:** temperature-dependent photoemission or a DFT+DMFT calculation of the flat-band width against temperature.
- **Summary:** A hedged link from D-01 to the flat bands, with no direct evidence.

### D-05: The anisotropy below 100 K is associated with the evolution

**Check.** Too vague to test as written ("may also be associated"). Against it, the profile ratio changes mostly above 100 K (0.41 to 0.60 at h = 1.9 between 300 and 100 K) and little below (0.60 to 0.68), whereas the anisotropy appears below about 100 K [22].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Would settle it:** the temperature dependence of an anisotropy constant (from [22]) against a fitted localization measure, on a common temperature axis.
- **Summary:** Untestable as stated, and the profile changes mostly above 100 K.

### D-06: Nearly flat Co-3d bands near the Fermi level

**Check.** [22] abstract (C-006): "suggesting that Co-3d flat bands near the Fermi level induce the spin polarization". A DFT result of the authors' earlier paper, correctly cited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the abstract of [22].

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
