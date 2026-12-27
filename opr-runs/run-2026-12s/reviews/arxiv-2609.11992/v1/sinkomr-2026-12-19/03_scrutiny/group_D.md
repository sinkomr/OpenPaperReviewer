# Group D: STM and STS before and after air exposure

### D-01: RMS roughness falls from 27.23 nm to 12.52 nm

**Claim (verbatim).** "A clear decrease in RMS roughness was observed from 27.23 nm when freshly exfoliated to 12.52 nm after exposure" (Sec. IV.v, p. 6)

**Internal evidence.** No STM image, line profile, scan size, flattening procedure or uncertainty is shown or stated; the abstract's "clear change in surface roughness" rests on these two numbers. RMS roughness depends on scan area and on the plane or line subtracted, so two values without that information cannot be compared. The numbers are also hard to reconcile with the sample description ("mono to few-layer material", p. 3): one TiTe2 layer is 0.64 nm thick (c = 6.415 Å), and an RMS of 27 nm means height variations of tens of nm, i.e. tens of layers, and is a large fraction of the z-range of a room-temperature UHV STM scan. Neither the number of surfaces nor the number of scans is given.

**Literature.** None cited.

**Alternatives.** Different scan sizes or locations; tip changes; different amounts of tape residue; the exposed surface being a different piece of the flake.

**Standard practice.** A roughness comparison shows the images, with scan size, flattening and several areas (P-3, P-10, P-18).

**Strongest reading.** The authors report an RMS roughness of 27.23 nm before and 12.52 nm after exposure; the data are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.v p. 6, Sec. III p. 3
- **Would settle it:** the topographs with scan size and flattening, and roughness values for several areas on each surface.
- **Summary:** Two RMS values are given with no image, area or uncertainty, and 27 nm is hard to square with a mono-to-few-layer flake.

### D-02: The roughness change indicates an adlayer

**Claim (verbatim).** "indicating an adlayer/s formation at the crystal surface" (Sec. IV.v, p. 6; Abstract)

**Internal evidence.** The inference is from D-01, which is unshown. Even if a lower RMS were established, it does not by itself identify an adlayer: tape-exfoliated surfaces have steps and tape residue, and a reduction in RMS can come from a different area or a smoothing tip as well as from a film filling in the steps. Independent support for a surface layer of oxidised material is, however, given by the XPS in C-06 (Ti 2p dominated by Ti-O after exposure), which is consistent with a surface oxide film but gives neither its thickness nor its continuity.

**Literature.** None cited.

**Alternatives.** Area-dependent roughness; tip or scan change; tape residue; surface reconstruction unrelated to an added layer.

**Standard practice.** An adlayer claim usually comes with a step height, a coverage image or an angle-resolved XPS thickness (P-8, P-13).

**Strongest reading.** XPS shows an oxidised surface region after air exposure (C-06); an adlayer seen by STM is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Sec. IV.v p. 6; Fig. 8(c), p. 15
- **Would settle it:** STM images with step heights over the same area before and after exposure, or angle-resolved XPS thickness.
- **Summary:** XPS supports a surface oxide; the STM evidence for an adlayer is not shown.

### D-03: Fresh surface is metallic with flat-band conditions

**Check.** Fig. 9(a) is an I-V curve over ±22 mV (about ±80 pA, ohmic, 3.6 nS) from one location. That is consistent with a non-gapped surface at that energy scale, which fits the known metallic or semimetallic character of TiTe2, and it is the most the figure shows. It is a current-voltage curve, not a density of states: dI/dV is not shown, set-point and tip-sample distance for the spectrum are not given, and "flat band conditions" has no meaning for a metal. The small steps in Fig. 9(a) are not discussed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(a), p. 15
- **Would settle it:** dI/dV spectra over a wider bias range with set point stated.
- **Summary:** An ohmic I-V at ±22 mV is shown, not a density of states.

### D-04: Metal to semiconductor on air exposure

**Claim (verbatim).** "transitioning to semiconducting upon exposure to the atmosphere" (Sec. IV.v, p. 6; Abstract)

**Internal evidence.** Fig. 9(b), read at 300 dpi, shows current ≈ 0 between about -9.5 and +7.5 mV (± 2 mV) and a rise to ± 1 nA at about ±22 mV, with steps near +10.5, +14, +17 and -12, -14.5, -18 mV. The change from Fig. 9(a) is large and real as plotted: low-bias conductance is strongly suppressed after exposure. What it shows about the material is limited. (i) One curve per state is shown; no spatial or sample-to-sample statistics ("repeated several times", p. 3, with no counts). (ii) The curves are I-V, not dI/dV. (iii) Set points are not given for these curves (Sec. III gives 1 nA at 1.1 V "unless mentioned otherwise"); the current at 22 mV in Fig. 9(b) is 1 nA, which is about 45 nS against about 0.9 nS for the nominal set point, so the tip-sample distance cannot be the same as in the nominal set point. (iv) A window of ± 20 mV cannot distinguish a semiconductor from an insulating surface layer acting as an extra tunnel barrier; the oxide the XPS finds (3.2 eV gap for TiO2, [44]; not opened here) would itself be seen as an insulating layer. (v) At 298 K the thermal width of the spectra is about 90 mV (see D-05), so no gap of 8 mV can appear in a density of states. (vi) The step-like structure is symmetric and is not explained; steps of this kind are typical of discrete charging of an isolated cluster in a double tunnel junction, or of an unstable tip.

**Literature.** None cited for the STS claim.

**Alternatives.** A tip change or contamination between the two measurements; an insulating surface layer; charging of an adsorbate cluster. The paper tests none of them.

**Standard practice.** Spectroscopic evidence of a transition normally shows dI/dV on many points with the set point stated, a tip check on a reference surface after the measurement, and a temperature where the feature can be resolved (P-19, P-20, P-13).

**Strongest reading.** After air exposure, the tunnelling conductance of the surface at ±10 mV is strongly suppressed relative to the freshly cleaved surface, as one I-V curve for each state shows; this is consistent with a thin insulating or semiconducting surface layer, and does not establish a semiconducting band gap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 9, p. 15; Sec. III p. 3
- **Would settle it:** dI/dV maps and spectra on many spots with a stated set point, a tip check, a wide bias range, at low temperature.
- **Summary:** One I-V per state shows suppressed low-bias conductance after exposure; a semiconducting band gap is not established.

### D-05: Band gap of about 8.22 meV

**Claim (verbatim).** "The semiconducting phase shows a small bandgap of around 8.22 meV." (Sec. IV.v, p. 6)

**Internal evidence.** The paper states that the measurements "for all samples were performed at 298 K" (p. 3), at which k_B T = 25.7 meV. The thermal broadening of a tunnelling spectrum, from the Fermi function of the tip, has a full width at half maximum of 3.5 k_B T [C-001, Eq. 16 and text: "full width at half maximum (FWHM) of 3.5kB Tt (1.3 mV for the STM used here at 4.4 K)"; 3.5 × (k_B × 4.4 K = 0.3794 meV) = 1.33 meV, which agrees]. At 298 K, 3.5 k_B T = 89.9 meV, about 11 times 8.22 meV. A gap of this size, or of the ≈ 17 ± 2 mV full width of the zero-current region in Fig. 9(b), cannot be resolved by tunnelling at 298 K, and sharp structure 3-4 mV wide, as in the steps in Fig. 9(b), cannot come from the density of states of the sample at this temperature. Either the temperature given is not the temperature of the junction, or the features do not come from a density of states. The number is also inconsistent with the figure: the zero-current window in Fig. 9(b) is about 17 mV wide, twice 8.22 mV (an unstated half-width convention would match), and no extraction rule, threshold or uncertainty is given.

**Literature.** [C-001], opened in full: the 3.5 k_B T width is a general property of the Fermi function and is stated there for the tip; it does not depend on the instrument.

**Alternatives.** The paper does not offer one. A sub-thermal feature could arise from single-electron charging (but at 298 K this also needs an energy scale well above 25.7 meV), a tip-sample artefact, or a pressure-dependent transport effect at a different temperature.

**Standard practice.** A gap of order 10 meV is measured at liquid-helium temperature or below (P-19, P-15).

**Strongest reading.** A zero-current window about 17 mV wide appears in one I-V curve (Fig. 9(b)); its width cannot be a band gap measured at 298 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Sec. III p. 3 (298 K), Fig. 9(b) p. 15; C-001
- **Would settle it:** the same measurement at low temperature, with the gap defined from dI/dV and the temperature of the junction stated.
- **Summary:** A gap of 8.22 meV cannot be resolved at 298 K, where the thermal width of the spectrum is about 90 meV.

### D-06: n-type in vacuum, p-type after exposure

**Check.** Carrier type needs the position of the Fermi level relative to the band edges, which no spectrum in the paper gives (the window is ± 22 mV, and the metal has no edge). In Fig. 9(b) the zero-current window runs from about -9.5 to +7.5 mV (centre ≈ -1 mV, ± 1.5 mV), i.e. nearly symmetric about zero bias, which if read as a gap would put the Fermi level near the middle, not near a band edge. The statement is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9, p. 15
- **Would settle it:** dI/dV over a range wide enough to show the band edges relative to the Fermi level, or a gated or Hall measurement.
- **Summary:** No spectrum places the Fermi level against a band edge, and the zero-current window is symmetric.

### D-07: Metallic behaviour returns on re-exfoliation

**Check.** The only statements are on p. 3 ("repeated several times to ensure the results were repeatable") and p. 6. No spectrum of the re-exfoliated surface is shown, no number of cycles, locations or tips is given, and the result is stated for a single sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III p. 3, Sec. IV.v p. 6
- **Would settle it:** the spectra from each cycle, with the cycle count.
- **Summary:** The reversal is asserted and no re-exfoliated spectrum is shown.

### D-08: Reconstruction only at the surface; bulk crystallinity preserved

**Check.** The claim follows only if D-07 holds, and then only in part. If tape exfoliation of an air-exposed sample re-exposes metallic behaviour, it shows that the modified layer is removable by exfoliation; it does not measure the crystallinity of the layers beneath (no diffraction, XRD or STM lattice image after exposure is reported; the only XRD, Fig. 2, is of the as-grown crystal). If the re-exfoliated spectra were shown, a metallic spectrum on the new surface would support that the layers beneath are electronically intact, a narrower statement than preserved crystallinity. The wording "we can safely say" is not matched by data. The statement that "the reconstruction happens only at the surface" is also not shown by the paper's own TEM section, where e-beam exposure alters the bulk-like flake.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Sec. IV.v p. 6, Fig. 2
- **Would settle it:** XRD or diffraction on an air-exposed crystal, plus the re-exfoliated spectra of D-07.
- **Summary:** Even if shown, re-exfoliation shows the modified layer can be removed, not that the bulk crystallinity is preserved.

### D-09: Adlayers explain the super-periodic structure in SAED

**Check.** The SAED data (Fig. 3(b)) come from an ethanol-sonicated flake on a TEM grid after minutes of a 190 kV beam; the STM data come from tape-exfoliated flakes in a UHV chamber after air exposure. The text says that "additional diffraction spots corresponding to the diffraction planes of Ti and Te oxides and hydroxides" are observed, but no spot is indexed to an oxide or hydroxide plane, and the lobes in the inset are around the matrix spots (B-07). Nothing connects the two preparations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-07
- **Basis:** paper: Sec. IV.v p. 6, Fig. 3(b)
- **Would settle it:** SAED of an air-exposed (not beam-damaged) flake with the extra spots indexed to oxide planes.
- **Summary:** No SAED spot is indexed to an oxide plane, and the SAED and STM samples had different treatments.

### D-10: Disorder prevents atomic resolution in STM

**Check.** No STM image is shown, and the absence of atomic resolution at 298 K on a tape-exfoliated, air-exposed surface has many ordinary causes (thermal drift, tip state, adsorbates, vibrations). The statement is not tested and no conclusion rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.v p. 6
- **Would settle it:** a stated test of atomic resolution on the fresh surface and on the exposed surface.
- **Summary:** The cause of the missing atomic resolution is asserted and no image is shown.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05, D-02
- Registry changes made in this phase: none
