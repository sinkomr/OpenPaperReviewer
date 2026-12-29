# Scrutiny, group F: Electronic structure, susceptibility and resistivity

### F-01: A-site substitution is a rigid shift

**Claim (verbatim).** "Density functional theory (DFT) calculations for YVS, SVS, and the isostructural analogue LuV6Sn6(LVS) reveal that changing the A-site ion produces a rigid shift in the electronic structure." (Abstract; Fig. 4)

**Internal evidence.** Fig. 4(a) shows near overlap of bands at M after alignment; Fig. 4(b) shows the DOS shifted. The alignment is at one point, and small differences remain at higher binding energy.

**Literature.** Yang et al. report a rigid shift of about 70 meV between YV6Sn6 and ScV6Sn6 by ARPES [C-003].

**Alternatives.** For the high-temperature hexagonal cell; the CDW cell of SVS is not rigidly shifted.

**Standard practice.** Sound. (P-6)

**Strongest reading.** As claimed, for the hexagonal cell.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-003
- **Summary:** Bands and DOS overlay closely; ARPES sees a similar ~70 meV shift.

### F-02: E_F in a DOS minimum, vHS minor

**Claim (verbatim).** "The Fermi energy (EF ) is found to lie inside a broad minimum of the density of states (DOS) with van Hove singularities making only a minor contribution to the DOS." (Abstract; Fig. 4(b))

**Internal evidence.** E_F sits in the minimum of Fig. 4(b); the cusps in the inset add a few tenths to D of about 3.2-3.5. For SVS this is the hexagonal cell.

**Literature.** Not needed.

**Alternatives.** None for a calculated quantity.

**Standard practice.** Numerical resolution of 3D cusps depends on the k-mesh (12x12x4); not tested. (P-6)

**Strongest reading.** As claimed, within DFT.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract; Fig. 4(b)
- **Summary:** Visible in the calculated DOS.

### F-03: vHS explain the low-T shoulder in LuV6Sn6

**Claim (verbatim).** "Such shallow maximum in χP (T) is discernable in experimental data as a shoulder riding on top of a Curie background [14, 29] and can thus be regarded as a direct consequence of vHSs in LVS." (p.17; Fig. 7(c))

**Internal evidence.** Fig. 7(c) shows the calculated maximum disappears without vHS; its size is about 0.5% of chi_P.

**Literature.** Refs [14] and [29] were not opened.

**Alternatives.** Curie background and minority phases can also shape a low-temperature shoulder.

**Standard practice.** A measured curve would be needed. (P-3)

**Strongest reading.** The calculated feature comes from the vHS.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 7(c)
- **Would settle it:** Overlay measured LuV6Sn6 susceptibility on the calculation.
- **Summary:** The experimental shoulder is in cited works not opened here.

### F-04: chi_P slope comes mainly from the DOS drop

**Check.** Fig. 7 shows the slope unchanged without the vHS. Attribution to the drop near -0.1 eV follows from Eq. (2) but is not isolated by a separate calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.18; Fig. 7
- **Summary:** Removing the vHS leaves the slope.

### F-05: SVS susceptibility is caused by DOS features

**Claim (verbatim).** "the unconventional temperature dependences of the resistivity and magnetic susceptibility in SVS are primarily caused by large-scale features of the DOS, i.e., a steep drop near 0.1 eV below EF , rather than van Hove singularities or the CDW state." (Abstract; conclusion (susceptibility part))

**Internal evidence.** Calculated chi_P rises from 3.44 to 3.66 in SVS (6%), similar in size to the measured rise above 90 K (M about 2.35 to 2.5e-5 emu). The same calculation gives a 13% rise for YVS, whose measured M falls; the paper attributes this to Curie impurities and says chi_P cannot be separated from them. chi_P is in arbitrary units, and core and orbital terms are not considered.

**Literature.** Not needed.

**Alternatives.** Orbital (Van Vleck) terms, Curie-Weiss background and CDW-phase DOS below 90 K are not separated.

**Standard practice.** A mechanism claim needs an absolute comparison and a control that behaves as predicted (P-3). (P-3, P-5)

**Strongest reading.** The DFT DOS predicts a paramagnetic susceptibility that rises with T, a candidate explanation for SVS above the CDW transition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d), Fig. 7, pp.17-18
- **Would settle it:** Fit measured chi(T) as Curie-Weiss plus calculated chi_P in absolute units for both compounds.
- **Summary:** Sign matches SVS, but YVS is calculated to rise more and measured to fall.

### F-06: SVS resistivity is caused by DOS features

**Claim (verbatim).** "Our results imply that the unconventional temperature dependences of the resistivity and susceptibility in SVS are primarily caused by large-scale features of the DOS" (Conclusion p.18 (resistivity part); Abstract)

**Internal evidence.** No resistivity calculation is given. p.16 says realistic electron-phonon couplings and scattering rates are required to evaluate whether the DOS evolution accounts for the changes, which the abstract and conclusion state as a result.

**Literature.** Cited alternatives (CDW fluctuations [14], vHS-Dirac scattering [32]) were not opened; the paper's objections to them are not tested here.

**Alternatives.** CDW fluctuation scattering and phonon anharmonicity remain open.

**Standard practice.** A cause needs a calculation or a discriminating measurement. (P-3, P-5)

**Strongest reading.** The DOS slope at E_F rises from YVS to SVS in step with sublinear rho(T): a candidate to test.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.16 ("Further studies ... are required")
- **Would settle it:** A transport calculation with electron-phonon coupling for both DOS, or doping data separating DOS slope from CDW fluctuations.
- **Summary:** No resistivity is calculated and p.16 says further study is needed.

### F-07: YVS susceptibility anomaly due to minority phases

**Claim (verbatim).** "Minority phases may be present that could be superconducting at low temperatures [29] or magnetic [15] and contribute an unusually large Curie contribution that flips the sign of the temperature derivative" (p.18)

**Internal evidence.** No impurity analysis; the YVS low-temperature upturn is comparable in size to the SVS one (Fig. 1c,d), although YVS has the opposite high-T slope. The text says "may".

**Literature.** Refs not opened.

**Alternatives.** The calculated chi_P itself may be inaccurate.

**Standard practice.** Needs a measurement. (P-3)

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.18
- **Would settle it:** Phase analysis and M(H) to quantify the Curie content of the measured crystals.
- **Summary:** Offered as a possibility with no evidence on these crystals.

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
