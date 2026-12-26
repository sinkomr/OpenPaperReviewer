# Scrutiny, group A: Direct gap, carrier valleys and calibration

### A-01: Direct gap at K

**Claim (verbatim).** "bMoTe2 ), which we show to uniquely host a direct bandgap at K and K ′ points of the Brillouin zone." (p. 1; also Abstract)

**Internal evidence.** PL and reflectance show the same resonances with no lower-lying emission in the recorded window (Fig. 7), and the bilayer exciton is as narrow as the monolayer one (2.7 vs 2.9 meV, Fig. 6c; different devices, 1.6 K vs 250 mK). This is good evidence that the lowest optical excitation is direct. Fig. 7 does not show how far below 1115 meV emission was searched, and an indirect emission in a doped bilayer could be weak.

**Literature.** Lezama et al. conclude that mono- and bilayer MoTe2 are direct [C-002]. Robert et al. compute a direct electronic gap for the monolayer and an indirect one for the bilayer while allowing a direct optical gap [C-003]. Froehlicher et al. state that the lower bilayer PL yield suggests the indirect optical gap is slightly smaller than the direct one at room temperature [C-004]. Ni et al., a concurrent study of the same system, report a direct optical gap and note that ab initio theory predicts an electronic indirect gap with the conduction minimum at Q [C-001]; for that they cite Robert et al., so it is not an independent calculation.

**Alternatives.** A direct optical gap with an indirect electronic gap (conduction minimum at Q, raised above K excitons by the smaller exciton binding at Q) produces the same spectra. Nothing in the paper excludes it: the DFT in App. 8 shows only the K-M and K-Gamma neighbourhood of K (Fig. 9a, |q| < 0.12 1/A), not Q.

**Authors' best reply.** "Direct bandgap" means the optical gap, which the data show. But p. 3 uses the gap to exclude carriers outside K, which needs the electronic reading.

**Standard practice.** A statement on the electronic gap needs a probe of the single-particle bands (or a calculation over the whole zone); P-14.

**Strongest reading.** Natural bilayer MoTe2 has a direct optical gap at K in this device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6, 7, 9a; C-001; C-003; C-004
- **Would settle it:** Band-structure or transport evidence for where the doped electrons sit (quantum oscillations with their degeneracy, or ARPES on a gated bilayer).
- **Summary:** Data show a direct optical gap (bright, narrow, coincident lines); a direct electronic gap is not shown, and cited works disagree on it.

### A-02: Linewidths

**Check.** Fig. 6c,d shows the stated widths, without uncertainties and from separate devices and temperatures. The comparison of HT with the monolayer trion is between different complexes; the neutral-exciton comparison carries the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6 gives 2.7 vs 2.9 meV for X0 and 1.6 vs 2.8 meV for HT and X-.

### A-03: PL matches reflectance

**Check.** In Fig. 7b the HT peaks agree (1129.5/1129.5, 1133.2/1133.5, 1137.7/1138.1 meV, read to about 0.3 meV). HB appears in reflectance only as a broad shoulder, so its Stokes shift cannot be read from this panel; the PL peak sits 1.5 to 2.5 meV below the shoulder.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** HT peaks coincide within about 0.5 meV in Fig. 7b and both branches track in Fig. 7a,c.

### A-04: Only K and K' valleys

**Claim (verbatim).** "providing further evidence that the underlying excitonic features originate exclusively from exciton-carrier interactions within the K and K ′ valleys" (p. 3)

**Internal evidence.** The argument is that electrons outside K would make the gap indirect and broaden the K exciton. It assumes that carrier valleys can be read from the optical gap. Narrow lines and PL-reflectance coincidence limit relaxation of the K exciton into lower-energy exciton states; they do not locate the Fermi surface.

**Literature.** Robert et al. find an indirect electronic gap for the bilayer alongside near-degenerate direct excitons [C-003]. Ni et al. state that in their electron-doped bilayer the electrons primarily occupy the Q valleys, with K valleys possibly populated under field, and report two lower-energy PL branches they attribute to momentum-indirect transitions [C-001]. That attribution is their interpretation, not a measurement of the Fermi surface.

**Authors' best reply.** Helicity selection and g-factors in a field (Fig. 4) fit K-valley states. The g-factors are those of the photoexcited pair, and a spin-dependent selection would not by itself exclude carriers elsewhere.

**Alternatives.** Resident electrons in Q valleys (strongly layer-hybridized in 2H stacking, and with more flavours) would change which Fermi seas dress the exciton. The twisted control (Fig. 8) does not exclude this, since twisting also changes the interlayer band structure away from K.

**Standard practice.** Valley filling is normally established from magneto-oscillations, Landau-level degeneracy or a band measurement; P-16.

**Strongest reading.** The observed resonances are consistent with K-valley electrons; other valleys are not ruled out.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 9a; C-001; C-003
- **Would settle it:** Landau-level or compressibility measurement giving the degeneracy of the electron Fermi sea, or a full-zone calculation with its uncertainty in the K-Q offset.
- **Summary:** Optical linewidths and PL probe the exciton, not where resident electrons sit; Q-valley electrons are not excluded.

### A-05: Density calibration

**Check.** Recomputed: n/Vmu = 2 eps0 eps_hBN/(e tb) = 2(8.854e-12)(3.1)/(1.602e-19 x 21e-9) m^-2/V = 1.63e16 m^-2/V = 1.63e12 cm^-2/V. No uncertainty is given on tb, eps_hBN or the thresholds, so densities carry an unstated scale error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 2*eps0*3.1/(e*21 nm) = 1.63e12 cm^-2 per volt; tb/tt = 21/29 = 0.72 matches.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
