# Group G: Nanosecond decay and the charge-hopping picture

### G-01: Maximum suppression near 1 ns, then slow recovery to 100 ns

**Check.** Fig. 2e and SI Fig. 5b show ΔI/I falling from about -0.35 at 0.1-0.2 ns to about -0.6 to -0.65 at 0.5-1 ns, then recovering to about -0.27 at 100 ns. The instrument response is about 100 ps, the trace is noisy (scatter about +-0.05), and the extremum is broad, so "~1 ns" is a description with a width of several hundred ps. The text, abstract and SI agree.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e, SI Fig. 5b
- **Summary:** The synchrotron trace shows the maximum suppression at about 0.5-1 ns and a recovery out to 100 ns.

### G-02: Charge-order and lattice responses evolve independently

**Claim (verbatim).** "Together, these observations show that the charge-order and lattice responses evolve on fundamentally different timescales that are not correlated with one another." (p. 15)

**Internal evidence.** The traces are compared by eye, with no measure of correlation. Fig. 2d (Δq): at its extremum of about -1.3e-3 Å^-1 within about 0.2 ns, about -1.15e-3 at 1 ns and recovering to about -0.25e-3 Å^-1 (about 20% of the extremum) at 100 ns. Fig. 2e (ΔI/I): growing to -0.65 at about 1 ns and recovering to about -0.27 (about 40%) at 100 ns. After about 0.2 ns the lattice is on its plateau while the superlattice is still falling, which supports "different timescales" for the rise; but from about 1 ns both signals recover together over tens of nanoseconds, the relaxation of both being of a heated film cooling into the substrate, which is a correlated behaviour. The word "not correlated" is therefore too strong for the full window. The more important gap is the comparison variable: the lattice response is the c-axis strain alone (C-02). Lattice heating (the thermalization of the absorbed energy into phonons, normally tens of ps to 100 ps) is not tracked by Δq beyond the strain it produces. The superlattice intensity depends steeply on temperature (SI Fig. 2b: about 11e3 at 300 K, about 3e3 at 360 K, about 0 at 390 K), so a loss of 65% is the order of magnitude of a temperature rise to about 350 K. An estimate of the absorbed energy density is not in the paper; with my own assumptions (3.7 mJ cm^-2, 30-90% absorbed in 100 nm, molar volume from the lattice constants, heat capacity at the Dulong-Petit value for 7 atoms of 140-175 J mol^-1 K^-1) the temperature rise is about 30-120 K (3.7e-3 J cm^-2 × 0.3 to 0.9, over 1.9e-7 mol cm^-2 × 140 to 175 J mol^-1 K^-1). This is an order-of-magnitude estimate that rests on an assumed absorption, and is given to show that the thermal alternative cannot be set aside, not to claim it is the cause.

**Literature.** Ref. 8 treats thermal strain separately from electronic effects with a two-temperature model (C-003); ref. 25 gives T_CO about 400 K (C-001) and the superlattice intensity of this film is already falling steeply at room temperature (SI Fig. 2b).

**Alternatives.** The slow decay follows heating of the film (the lattice-temperature rise is not the c-axis strain) and an order parameter relaxing toward its new thermal value near T_CO; depth-dependent excitation with energy transport into less excited regions over a nanosecond (heat-diffusion length about 30 nm in 1 ns for a diffusivity of 1e-6 m² s^-1, my assumption); and inhomogeneity of the probed volumes.

**Standard practice.** A temperature-rise estimate and a comparison with the static temperature dependence of the same reflection; a fluence series at the nanosecond delays (P-24; D-05).

**Strongest reading.** After about 0.2 ns the superlattice intensity continues to fall while the c-axis strain is on its plateau, so the c-axis strain does not set the rise of the superlattice suppression; the recoveries of the two over 1-100 ns are similar in time scale, and the data do not exclude lattice heating as the origin of the superlattice change.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2d,e, SI Fig. 2b, SI Fig. 5; C-001; C-003
- **Would settle it:** An estimate of the absorbed energy density and temperature rise, with the ns delay scan repeated at two fluences and compared with the static T dependence of the superlattice intensity.
- **Summary:** The c-axis strain does not pace the rise of the superlattice suppression, but the two recover together and a heating origin is not examined.

### G-03: The continued decay is a randomization of the Fe3+-rich sheet, "polaron-like charge hopping"

**Claim (verbatim).** "This continued decay must therefore involve a degree of freedom to which in-plane SHG is insensitive: the progressive randomization, from one W layer to the next, of which sheet is Fe3+-rich, consistent with polaron-like charge hopping between the two sheets of each W layer." (p. 21)

**Internal evidence.** An argument by elimination: the superlattice intensity keeps falling (Fig. 2b,e) while the SHG sits on a plateau (Fig. 2c), so the loss must involve a variable the SHG does not see, taken to be the c-axis correlation of which sheet is Fe3+-rich. No measurement of the inter-layer correlation (peak width along L, diffuse scattering, resonant scattering) is shown: the width of the superlattice reflection is "not usefully constrained" (SI p. 10, SI Fig. 5f, scatter up to about +-0.5-1 in Δw/w), and the paper states the data cannot tell this state from a homogeneous Fe2.5+ state (p. 22). "Must" is not justified by what is shown. The premises are themselves open: the SHG plateau is that of a partial saturating response of the optically probed volume, whose depth is not given (B-04, B-05); the paper's own reference reports SHG following the c-axis correlation length (F-06, C-001), which is the variable the argument says it is blind to; and the SHG is measured at 3.2 mJ cm^-2 and in a saturated regime. The superlattice decays by 65% over the same window in which the temperature plausibly rises by tens of kelvin (G-02, my estimate), and its static curve falls steeply there.

**Literature.** Ref. 25 describes the equilibrium high-temperature phase in which the in-plane order persists and the c-axis correlation is lost (C-001); this is an analogue, and the same reference ties SHG to the c-axis correlation.

**Alternatives.** (1) Heating (superlattice intensity falls with temperature; ref. 25 reports SHG changing little between 300 and 400 K, so a heating-induced loss of superlattice intensity would leave the SHG nearly unchanged, as observed, with no hopping needed); (2) energy transport into less excited depths over 1 ns with different probed volumes (the optically probed depth against the whole film for the X-rays); (3) loss of in-plane order that the saturated SHG does not register; (4) a homogeneous Fe2.5+ state. None is excluded.

**Standard practice.** A probe of the proposed degree of freedom (superlattice width along L, diffuse scattering, resonant scattering or X-ray absorption), a temperature estimate and a fluence series (P-24, P-7).

**Strongest reading.** The superlattice intensity, which the paper reads as 3D charge-order correlation, continues to fall to about 1 ns while the in-plane SHG is flat; this is compatible with a loss of inter-layer correlation, as the abstract's "suggesting charge hopping" says, and equally with heating or inhomogeneity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2b,c,e, p. 22, SI Fig. 5f, SI Fig. 2b; C-001
- **Would settle it:** A measurement of the superlattice peak width along L (or diffuse scattering) at 0.5-1 ns with a temperature calibration, and an estimate of the heating.
- **Summary:** The elimination argument supports "suggesting" at most; "must" is not shown, and heating and depth inhomogeneity are not excluded.

### G-04: The polarization rotates towards c while its magnitude is unchanged

**Claim (verbatim).** "we infer that the polarization vector rotates towards the c axis while its magnitude remains largely unchanged" (p. 21)

**Internal evidence.** No measurement in the paper probes the c-axis component of the polarization or the polarization magnitude. The inference runs from a partial reduction of the in-plane SHG (about 25% in intensity), assuming that the interlayer valence imbalance remains unchanged. Ref. 22 measured c-axis SHG in LuFe2O4 and found it first decreases and then increases by about 3% (d33), which the authors there attribute to an increase of the c-axis correlation length or to a change of the structure; that is a different compound, bulk crystals and a change of a few per cent (C-002). The paper's own later statements (p. 21-22) have the c-axis component decreasing with the interlayer randomization. Fig. 4b draws the rotation as a result.

**Literature.** C-002: related but not the same system or the same quantity.

**Alternatives.** A reduction of the in-plane polarization component only (no rotation of a vector); a change of the magnitude; a change of the correlation of domains.

**Standard practice.** A measurement of the other tensor components (ac-plane SHG, as in ref. 22) on the same film in the pumped state.

**Strongest reading.** The in-plane SHG intensity falls by about 25%; any statement about the polarization vector is a hypothesis.

- **Headline:** no (settled in this phase: the abstract and title do not state it, it is the inference shown in Fig. 4b; the registry is changed to match)
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: p. 21, Fig. 4b; C-002
- **Would settle it:** Time-resolved SHG in the ac-plane (c-axis component) on the same film.
- **Summary:** The rotation and constant magnitude are inferred; no probe of the c-axis polarization is used.

### G-05: The disordered picture is more likely than a homogeneous Fe2.5+ state

**Check.** The paper says the superlattice intensity "alone cannot distinguish" the two, and that a probe with direct sensitivity to local valence (X-ray absorption, resonant scattering) or femtosecond diffuse scattering is needed ("left for future work"). The preference rests on the equilibrium analogue of ref. 25 (C-001). It is a plausibility judgement the paper marks as such; the abstract's "suggesting charge hopping" holds in either case (hopping would also produce a homogeneous state). What depends on it is the description of Fig. 4d (local dipoles retained, cancellation across layers), which the paper presents as the likely picture and not as a result. It is not shown by the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** G-03
- **Basis:** paper: p. 22; C-001
- **Would settle it:** Resonant scattering or X-ray absorption at the Fe K edge at 1 ns, or diffuse scattering.
- **Summary:** A stated preference without a discriminating measurement, which the paper acknowledges.

### G-06: The lattice cannot rate-limit charge-order melting

**Claim (verbatim).** "Because the electronic pathway continues to evolve on its own timescale, well after the lattice distortion has begun to relax, the lattice cannot rate-limit charge-order melting." (p. 23)

**Internal evidence.** The comparison is between the c-axis strain (maximum at 15 ps, partial recovery afterwards) and the superlattice intensity (maximum suppression at about 1 ns). It shows that the c-axis strain wave is not the rate-limiting step of the superlattice suppression at 1 ns, and that the prompt part of the response (D-01, D-02) is complete long before the strain wave has crossed the film. It does not examine other lattice processes: thermalization of the absorbed energy into the phonon bath, which sets the lattice temperature on tens of ps to 100 ps and is not what Δq measures once the strain pulse has left; in-plane strain and internal coordinates; the population of optical phonons; or the 1.4-THz mode. The paper's identification of "the lattice" with the c-axis strain is the narrowing the claim needs. The recovery of both signals together (G-02) and the thermal alternative (G-02, G-03) are not addressed. "Cannot" is stronger than the data.

**Literature.** C-003 (a two-temperature treatment separating the thermal and electronic parts in a conventional ferroelectric); the V2O3 comparison (ref. 51, record only, C-015) is a different system.

**Alternatives.** Lattice heating as a rate-limiting or contributing process on 100-ps scale.

**Standard practice.** A statement of which lattice degrees of freedom were measured, with an estimate of the heating (P-24).

**Strongest reading.** The c-axis strain wave does not pace the 1-ns suppression of the superlattice intensity; other lattice processes are not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2, p. 23; C-003
- **Would settle it:** The temperature rise at each delay (from an absorbed energy estimate or a thermometer reflection) compared with the superlattice suppression.
- **Summary:** True for the c-axis strain wave; the claim as worded (the lattice) covers degrees of freedom that were not measured.

## Group G summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-02, G-03, G-06 (H-01)
- Registry changes made in this phase: G-04 headline changed to no
