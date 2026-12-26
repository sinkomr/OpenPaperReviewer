# Group C: Air exposure and surface chemistry (XPS)

### C-01: Black patches after more than 10 min in air

**Check.** Fig. 1(a) shows dark patches on grey flakes and the caption says silver-white with some blackish spots. The photograph is low resolution, without scale or reference, and "t > 10 min" is a lower bound with no time series. The visual change is credible and consistent with the XPS after exposure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Photograph and text agree on dark patches after more than 10 min in air.

### C-02: Ti 2p peak positions and oxide components

**Check.** Fig. 8(a) shows Ti 2p3/2 at ≈ 455 eV with Ti-O components near 458 and 464 eV (low signal-to-noise); the text values (455, 461.07; 457.9, 463.6 eV) match the figure within the reading uncertainty (± 0.5 eV). The text calls the oxide doublet "satellite peaks"; these are chemically shifted oxide components. The scale is not charge-referenced: the C 1s envelope peaks at ≈ 288 eV in Fig. 7(a), about 3 eV above the usual 284.8 eV (P-21), and no fit parameters are given. And this "before" spectrum is not a clean reference, since the sample "was exposed to air for a few minutes while preparing the sample for XPS mounting" (p. 5; P-22).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(a), p. 14; Fig. 7(a); Sec. IV.iv p. 5
- **Would settle it:** a charge-referenced spectrum from a surface cleaved in UHV, with fit parameters.
- **Summary:** Peaks match the figure; no charge reference and the "before" sample was already briefly in air.

### C-03: Te 3d peak positions and oxide components

**Check.** Fig. 8(b) shows the Te 3d doublet near 572 and 582.5 eV with weak oxide components near 575.6 and 586.4 eV, as in the text (572.14, 582.53; 575.64, 586.41 eV; the 3d spin-orbit splitting 10.39 eV is the usual value for Te, recalled, unverified). The same caveats apply as in C-02 (no charge reference, no fit parameters, the "before" sample already briefly in air). The assignment "TeO2/Te(OH)6" cannot be split into the two by XPS alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(b), p. 14; Sec. IV.iv p. 5
- **Would settle it:** a charge-referenced Te 3d spectrum with fit parameters.
- **Summary:** Peaks match the figure; no charge reference, and TeO2 and Te(OH)6 are not separable.

### C-04: Ti core-level intensity falls in favour of TiO2

**Check.** Fig. 8(c) (after > 10 min) shows the Ti 2p intensity concentrated in the oxide components near 458.5 and 464 eV and a weak metallic-telluride 2p3/2 near 455-456 eV, whereas Fig. 8(a) is mostly the telluride component. The change is visible. The panels have different noise and y-scales and no normalisation, so "reduction in peak intensity" cannot be quantified; the oxide fraction is not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(a),(c), pp. 14-15
- **Would settle it:** oxide-to-telluride area ratios from a constrained fit, with uncertainties.
- **Summary:** Ti is visibly oxidised after exposure; the amount is not quantified.

### C-05: Oxygen prefers Ti to Te; TiO2-rich surface

**Check.** Comparing Fig. 8(c) with 8(d): Ti 2p is mostly oxide while the Te 3d doublet is still mostly telluride, with Te-O components that grew "but not to the extent where they dwarf the core Te 3d peaks". This supports a stronger oxidation of Ti than Te at this stage. "A TiO2 rich surface" is not quantified, "surface reconstruction" is not shown by XPS, and the reason given ("TiO2 is more thermodynamically stable than TeO2") is a general statement without a citation (recalled; not relied on). XPS probes several nm, so the oxide thickness is also not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 8(c),(d), p. 15
- **Would settle it:** quantified Ti/Te/O atomic ratios and an angle-resolved or depth-profile measurement of the oxide thickness.
- **Summary:** Ti is oxidised preferentially in Fig. 8; the oxide fraction and the mechanism are not quantified.

### C-06: The surface is not pure TiTe2 but has oxides and hydroxides

**Claim (verbatim).** "So, we can conclude that the surface is not pure TiTe2 but has oxides and hydroxides of transition metals present." (Sec. IV.iv, p. 5)

**Internal evidence.** Fig. 8(c) shows the Ti 2p signal dominated by Ti-O components after more than 10 min in air; Fig. 8(d) shows grown Te-O/OH components; Fig. 7(b) shows O 1s components at ≈ 530.5 eV (labelled TiO2 by the paper) and ≈ 532-534 eV (labelled M-O/OH). Together these establish that the exposed surface carries oxidised Ti and Te. The point that the surface is "not pure TiTe2" is, if anything, helped by the weaknesses noted in C-02 to C-04 (the "before" sample was already partly oxidised; if charging shifts occurred they affect all lines alike). Hydroxide is not distinguished from adsorbed water or oxide by the O 1s features, and the O 1s spectrum is dominated by components at 535.8 and 537.5 eV that are not assigned to a chemical species (C-09). "Of transition metals" is loose: Te is not a transition metal.

**Literature.** The cited handbook [41] (not opened) is a standard binding-energy reference; no outside claim is needed beyond the paper's own spectra.

**Alternatives.** Oxide on the tape-mounted sample due to the handling in air (this is the exposure the paper is studying); carbon contamination does not explain the Ti-O components.

**Standard practice.** An air-exposure XPS comparison uses a UHV-cleaved reference with a charge reference and constrained fits (P-21, P-22). These gaps affect the amount but not the presence of oxide.

**Strongest reading.** After a few tens of minutes in air, the TiTe2 surface contains oxidised Ti (dominant in the Ti 2p signal) and a smaller oxidised Te component; the presence of hydroxide is plausible but not separated from oxide and water.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(c),(d), Fig. 7(b), pp. 14-15
- **Summary:** XPS after exposure shows Ti-O dominated Ti 2p and grown Te-O components, so the surface is not pure TiTe2.

### C-07: Auger emission plays a significant role in relaxation

**Check.** Auger lines are present in any XPS survey, since a core hole relaxes by Auger emission or fluorescence; their presence says nothing about the "role" of Auger emission in the "relaxation process of the sample", and it is not an observation about the sample. The statement is not tested and no conclusion rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.iv p. 5, Fig. 6
- **Would settle it:** deleting the statement.
- **Summary:** Auger lines are intrinsic to XPS and carry no information about the sample relaxation.

### C-08: New Auger peaks appear after exposure

**Check.** In Fig. 6 (read at 300 dpi) the features near 820 and 870 eV are present in both traces, so they are not "new"; the blue trace has a steeply rising background and Te MNN-like lines at about 745-775 eV that are not clear in the red trace at this scale, so the two traces were probably not acquired or scaled alike. The arrow "Ti LMM" at ≈ 870 eV points at a feature that is also present before exposure; (recalled, unverified: Te 3p1/2 lies near 870 eV). The assignment of Auger lines to "Ti and Te" is not backed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, p. 14
- **Would settle it:** survey scans acquired and scaled identically, with the Auger lines assigned by kinetic energy.
- **Summary:** Some features differ between the traces; "new" Ti and Te Auger peaks are not established.

### C-09: Auger lines show oxygen bonding to the metals

**Check.** An Auger line is not evidence of chemical bonding. The O 1s spectrum (Fig. 7(b)) is dominated by components at 535.76 and 537.51 eV, about 5-7 eV above the 530.50 eV oxide component the paper assigns to TiO2; these are attributed to "Auger lines" and "charging", neither of which is tested. The C 1s envelope peaks at ≈ 288 eV (Fig. 7(a)), which points to a charging or reference problem on the tape-mounted sample, or to carbonate or ester species. Therefore the oxide fraction cannot be read from the O 1s spectrum, but the Ti 2p evidence (C-06) does not depend on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7(a),(b), p. 14; Sec. IV.iv p. 5
- **Would settle it:** a charge-referenced O 1s spectrum and a statement of what the 536-538 eV components are.
- **Summary:** The Auger and charging explanation of the O 1s peaks is asserted, and the main O 1s components are unassigned.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06 (E-01, E-05), C-04
- Registry changes made in this phase: none
