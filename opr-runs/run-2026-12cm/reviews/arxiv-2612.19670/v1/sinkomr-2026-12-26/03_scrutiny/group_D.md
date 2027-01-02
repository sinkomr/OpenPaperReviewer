# Group D: scrutiny

### D-01: Mode softening in amorphous Si

**Claim (verbatim).** "before annealing, the vibrational modes of the amorphous Si region soften by about 5 meV" (p. 10, Fig. 4c)

**Internal evidence.** Fig. 4c: the Si peak moves from ≈61 to ≈56 meV and broadens across the interlayer, matching the text.

**Literature.** Lower optical-mode energy and broadening in amorphous Si are expected.

**Alternatives.** Deconvolution and denoising could alter widths; a 5 meV shift is large against the 0.5 meV channel.

**Standard practice.** Raw spectra and energy resolution (P-8, P-17).

**Strongest reading.** A shift of about 5 meV and broadening.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c
- **Summary:** Seen directly in the spectra series.

### D-02: Softening explains low thermal conductivity

**Claim (verbatim).** "These spectral features explain why it has low thermal conductivity." (p. 10)

**Internal evidence.** No conductivity of this layer is measured or calculated.

**Literature.** The cited amorphous-Si work was read only as an abstract [C-003]; the low κ of amorphous solids is generally ascribed to loss of propagating phonons through disorder.

**Alternatives.** Structural disorder, not the 5 meV shift, can account for the low κ.

**Standard practice.** A calculation linking the spectra to transport (P-6).

**Strongest reading.** The spectra show a disordered layer, which is expected to conduct poorly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** Lattice-dynamics or MD calculation reproducing the spectra and κ.
- **Summary:** Spectral shift alone does not explain κ.

### D-03: Softening no longer resolved after annealing

**Claim (verbatim).** "After annealing, the amorphous-Si mode softening is no longer resolved" (p. 10)

**Internal evidence.** Fig. 4d: the Si peak position stays constant toward the interface.

**Literature.** None.

**Alternatives.** None of weight.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Visible in Fig. 4d.

### D-04: Diamond optical mode softens by ~2 meV

**Claim (verbatim).** "The highest-energy diamond optical phonons extend deeper into the interlayer and soften by approximately 2 meV near the interface" (p. 10)

**Internal evidence.** Fig. 4d: the upper peak moves from ≈157 to ≈155.5 meV near the interface. No uncertainty or energy resolution is stated; a similar shift is not visible in Fig. 4c.

**Literature.** None.

**Alternatives.** Overlap with the interface feature and deconvolution could move the apparent maximum.

**Standard practice.** Fitted peak positions with errors (P-2, P-17).

**Strongest reading.** A small downward shift of order 1–2 meV in the annealed data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 4d
- **Summary:** A small shift is visible; no error is given.

### D-05: Softening reflects C–Si bonds

**Claim (verbatim).** "This softening reflects the changed local bonding environment and reduced effective force constants as some C–C bonds are replaced by C–Si bonds" (p. 10)

**Internal evidence.** No calculation or control supports the assignment.

**Literature.** None.

**Alternatives.** Interfacial mixing of projected spectra, strain, or disorder near the boundary could give the same shift.

**Standard practice.** Simulation of the interface spectrum (P-6).

**Strongest reading.** Consistent with C–Si bonding; not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** Calculated spectra for interfaces with and without C–Si mixing.
- **Summary:** Plausible assignment, untested.

### D-06: New β2 mode at about 70 meV

**Claim (verbatim).** "A new β2 mode emerges at the interface at about 70 meV." (p. 11)

**Internal evidence.** Fig. 4h: a weak positive bump at ≈70 meV beside a negative lobe at ≈60 meV. Fig. 4f: β2 and α2 are brightest near 8 nm, about 1.5 nm on the Si side of the first dashed line (≈9.7 nm), and β2 with the negative 60 meV band extends faintly into the Si toward 0 nm. The as-bonded and annealed residuals both have intensity near 70–75 meV (Fig. 4g,h).

**Literature.** None found that reports this mode.

**Alternatives.** Over-subtraction of the bulk Si peak (a small change in its width, position or weight) leaves positive shoulders on both sides of a negative dip, which would produce both α2 and β2. Nothing in the paper excludes this.

**Standard practice.** Residual should vanish in bulk; show stability to fit choices and raw spectra (P-7, P-16).

**Strongest reading.** The annealed residual has some intensity near 70 meV; that it is a new interfacial mode is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f,h
- **Would settle it:** Refit allowing shift and width of the Si reference; show raw interface and bulk spectra, and reproduce at a second area.
- **Summary:** Feature is not separated from a subtraction artefact.

### D-07: New modes bridge phonons

**Claim (verbatim).** "new modes bridging phonons across Si/diamond" (abstract; title)

**Internal evidence.** Residuals show intensity between the Si and diamond main peaks in both states (α1, γ1 already as-bonded). The one mode called new is β2 (D-06). No transmission or conductance is computed from the spectra.

**Literature.** Simulations find that thin interlayers supply intermediate-energy modes [C-012] [C-011].

**Alternatives.** Residual structure can come from the two-reference fit; bulk SiC-like or mixed-bond intensity need not imply higher transmission.

**Standard practice.** Independent spectrum analysis and a transport calculation (P-9, P-16).

**Strongest reading.** The interface carries vibrational weight at intermediate energies that changes on annealing; that new modes bridge heat flow is a hypothesis consistent with simulations.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e–h; C-012
- **Would settle it:** MD or Green-function transport on the measured structure, plus an artefact-tested spectral decomposition.
- **Summary:** Intermediate-energy weight is seen; bridging is not demonstrated.

### D-08: Annealed features resemble crystalline SiC

**Claim (verbatim).** "The peak positions and line shapes of these annealed interfacial features resemble those of the crystalline SiC reference spectrum" (p. 11)

**Internal evidence.** Peak positions of α2, β2, γ2 (≈45, 70, 95 meV) lie near SiC features (≈43, 67, 98). Reviewer digitization of Fig. 4g,h: over 25–180 meV the correlation with the SiC curve is 0.60 (as-bonded) and 0.41 (annealed); over 25–125 meV with a free amplitude scale the annealed shape fits better (scaled rms 0.17 against 0.36). The annealed residual has a large 145 meV lobe absent from SiC. The paper’s sentence is about the α2, β2 and γ2 features, all below 125 meV, so the lobe qualifies the comparison rather than refuting it.

**Literature.** The reference comes from the authors’ GaAs/SiC study [C-013]; its polytype is not stated here.

**Alternatives.** Resemblance depends on the window and on amplitude scaling.

**Standard practice.** A quantitative similarity measure (P-16).

**Strongest reading.** Below about 125 meV the annealed peak positions are closer to the SiC reference; over the whole range the resemblance is not better.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g,h
- **Would settle it:** State the window and metric, and compare with a-SiC and 3C-SiC references.
- **Summary:** Holds for positions below 125 meV, not for the whole spectrum.

### D-09: Mode A weakens, α and γ shift up

**Claim (verbatim).** "After annealing, mode A weakens, while the interfacial α1 and γ1 modes shift upward in energy" (p. 11)

**Internal evidence.** Fig. 4e–h: mode A disappears and the residual maxima move from ≈39 to ≈45 and ≈90 to ≈95 meV.

**Literature.** None.

**Alternatives.** Positions beside a subtraction dip move with the dip.

**Standard practice.** Fit-robustness test (P-16).

**Strongest reading.** Mode A weakens; residual maxima move up.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 4e–h
- **Summary:** Reads correctly from the residuals as plotted.

### D-10: Atomically resolved STEM-EELS

**Claim (verbatim).** "using atomically resolved STEM-EELS" (p. 10)

**Internal evidence.** Fig. 4a,b are smooth line maps over 16 nm with no lattice-periodic contrast; spectra are accumulated parallel to the interface.

**Literature.** Atomic-scale vibrational EELS is possible (ref. 53, record checked only) [C-024].

**Alternatives.** Not applicable.

**Standard practice.** State step size and resolution.

**Strongest reading.** Spatially resolved, nanometre-scale vibrational EELS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; p. 15
- **Would settle it:** State probe step and show atomic contrast, or drop the word.
- **Summary:** No atomic resolution is shown.

### D-11: Residuals represent interfacial contributions

**Claim (verbatim).** "we fitted two spectra using bulk Si and diamond phonon spectra acquired far from the interface as the basis set and examined the residuals, which represent interfacial contributions" (p. 10)

**Internal evidence.** The residuals have large negative lobes near 60 and 155–160 meV and nonzero values away from the interface (Fig. 4e,f).

**Literature.** None.

**Alternatives.** Residuals also contain misfit from peak shifts, width changes, deconvolution and denoising.

**Standard practice.** Constraints of the fit and a bulk-region null (P-7, P-16).

**Strongest reading.** Residuals contain interface information mixed with subtraction misfit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e–h
- **Would settle it:** Describe the fit, show it returns zero residual in bulk, vary its constraints.
- **Summary:** Residuals are not purely interfacial.

## Group D summary

- Verdicts: 4 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
