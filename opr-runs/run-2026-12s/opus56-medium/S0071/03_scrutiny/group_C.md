# Group C: Se edge and hole transfer

Plot values were read from panels cropped at 330 dpi. "Digitized" and "refit" refer to work done for this review.

### C-01: Se spectra change with delay

**Check.** Fig. 3b shows a dip at 57.9 eV at 0.07 ps that is gone at 2.3 ps, and a maximum at 57.6 eV at 2.3 ps. The dashed line at 58.1 eV sits on the flank of the early dip, a small mismatch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b
- **Summary:** Both changes are visible; the early minimum is nearer 57.9 eV.

### C-02: assignment of the Se features

**Claim (verbatim).** "We assign the transient reflectance changes at ~57.5 eV and ~59.3 eV to an XUV transition from the Se 3d3/2 core-level to the VBs and CBs, respectively" (p. 8)

**Internal evidence.** Spacings are 1.0 eV (56.5 to 57.5) and 1.2 eV (58.1 to 59.3), close to a 3d splitting. The paper's model supports the assignment: at Eh = 1.5 eV it gives separate hole peaks at 56.7 and 57.5 eV (Fig. S5c). One problem remains: 3d5/2 and 3d3/2 transitions into the same valence holes should rise and fall together, yet one falls from 2.1 to 1.0 and the other rises from 0.3 to 1.0 (Fig. 3d). The hole features also lie above the static dip at 54.8 eV (Fig. S3b), which looks odd, but the calculation has the same order (static dip at 55.2 eV), so this is not an objection.

**Literature.** Ref. 36, cited for the splitting, concerns iridium compounds.

**Alternatives.** Overlap of the 3d5/2 bleach at 58.1 eV with the 57.5 eV partner explains part of this. In the model, lowering Eh from 2.5 to 1.5 eV cuts the 56.5 eV signal by about a factor of three and leaves 57.5 eV near 0.4–0.5 (1e-4); it does not give the measured rise. Core-level shifts would also give positive and negative lobes.

**Standard practice.** Partner lines are normally fitted with a fixed ratio and splitting.

**Strongest reading.** Positive features at lower energy and negative ones at higher energy fit holes and electrons; the four-line assignment is reasonable, with overlap that has not been fitted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3d; Fig. S3b; Fig. S5c
- **Would settle it:** A joint fit with a fixed 3d5/2 to 3d3/2 ratio and splitting, on an energy axis tied to the static edge.
- **Summary:** The 1 eV spacing and the model support the assignment, but the two hole partners evolve in opposite directions and their overlap was not fitted.

### C-03: time constants at Se

**Check.** The trace falls from about 2.1 to 1.0 (1e-4) and the curve follows it. The late part of the drawn curve is not monotonic, so more than one exponential was used without saying so. The companion rise at 57.5 eV, 0.7 ± 0.3 ps, has scatter comparable to its amplitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** The decay and its fit are shown; the fit function is not given.

### C-04: Re character at the valence band top

**Claim (verbatim).** "we observe that the hole states have strong Re orbital contributions, particularly near the top of the valence bands" (p. 9)

**Internal evidence.** In Fig. 1c the highest valence band is orange (Se side of the scale) at Γ and blue elsewhere. Ten lines later the text says the VB top at Γ "has increasing contributions from Se atoms". The first statement fails for the valence maximum itself.

**Literature.** Not needed.

**Alternatives.** "Near the top" may mean the upper 1 eV of the VBs, where Re weight is large on average.

**Standard practice.** Projected weights should be given as numbers.

**Strongest reading.** The upper VBs are mixed, with Re weight dominating the highest band along most of the path and Se weight highest at Γ. This reading is the one the transfer argument needs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c; p. 9
- **Would settle it:** State the Re and Se weights of the highest valence band at Γ and along the path.
- **Summary:** The highest valence band is Re-weighted along most of the path in Fig. 1c, but Se-weighted at its maximum at Γ, as the same paragraph later says.

### C-05: hot hole transfer from Re to Se

**Claim (verbatim).** "identify hot hole transfer from Re to Se atoms" (Abstract; pp. 9, 11)

**Internal evidence.** Transfer predicts that hole signal lost at Re appears at Se. At Se the 56.5 eV hole signal halves (2.1 to 1.0) while the 57.5 eV signal grows (0.3 to 1.0). Their sum goes from about 2.4 to 2.0 (1e-4, each ± 0.2), so there is no net growth. The paper's own model reproduces the late Se spectrum by lowering Eh from 2.5 to 1.5 eV with fixed electrons (Fig. S5c), that is, by cooling with no transfer term. In the authors' favour, that model predicts a larger fall of the summed signal (about 2.8 to 1.2) than is measured, so some supply of holes to Se states is possible; since the model removes holes as Eh falls, this is not a test. Page 9 itself says the net effect "is equivalent to" transfer.

**Literature.** No cited work reports this transfer in the material.

**Alternatives.** Cooling within hybridized bands; recovery of the overlapping 58.1 eV bleach; hole loss. None is excluded by a measurement. Similar times at the two edges (0.7 to 0.9 ps) are expected for one shared relaxation and do not single out transfer.

**Standard practice.** A transfer claim needs a population balance between sites (P-11).

**Strongest reading.** Holes relax in about 0.8 ps, and by the calculated bands their orbital weight shifts toward Se near Γ. This is redistribution among mixed states, inferred from theory, not a measured transfer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Fig. S5c; p. 9
- **Would settle it:** Integrated Se-edge and Re-edge hole signals against delay, calibrated by calculated cross-sections.
- **Summary:** A sign change at 57–58 eV fits hole relaxation toward Se-weighted states, but no net gain of holes on Se is shown.

### C-06: transfer slows hole diffusion

**Claim (verbatim).** "this suggests that the hole transfer from Re to Se atoms slows down overall hole diffusion at Se sites, which leads to the observed spectral crossing at the Se edge" (p. 9)

**Internal evidence.** The probe averages over the beam area and has no spatial resolution. The only evidence is that time constants at the two edges agree within error, which does not indicate diffusion or its slowing.

**Literature.** Transport in this material has been imaged for excitons with spatially resolved reflectance [C-009], a different kind of experiment.

**Alternatives.** A common relaxation time.

**Standard practice.** Diffusion needs a length scale.

**Strongest reading.** The Re and Se signals evolve on the same timescale. The word "transport" in the title and "diffusion" in Fig. 4 rest on no transport measurement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: p. 9; Figs 2d, 3d
- **Would settle it:** A spatially or depth-resolved measurement of hole motion.
- **Summary:** No measurement in the paper is sensitive to hole diffusion.

### C-07: 0.6 eV difference in hole cutoff

**Claim (verbatim).** "our BSE theory that requires 0.6 eV higher hole cutoff energies on Re sites than Se sites to agree with experiment" (p. 9)

**Internal evidence.** The values compared are 3.1 and 2.5 eV, adjacent grid points. No goodness of fit is given. Calculated peaks miss the data by 0.9 eV (Re) and 0.5 eV (Se).

**Literature.** Not needed.

**Alternatives.** A grid or alignment effect.

**Standard practice.** An uncertainty on each cutoff.

**Strongest reading.** Different cutoffs were chosen at the two edges.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 2b, 3b, S4, S5
- **Would settle it:** A cutoff fit with uncertainties at each edge.
- **Summary:** The 0.6 eV is one step of a four-point grid, smaller than the 0.5 to 0.9 eV misfit of the calculated peaks.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-05
- Registry changes made in this phase: none
