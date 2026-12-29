# Group A: samples, measurement and subtraction

### A-01: total-scattering PDFs at high energy

**Check.** SI pp. 2-3 gives energies (59, 74 keV), geometry, exposures and software; Fig. S2 shows I(Q), F(Q), G(r). Qmin and Qmax are not stated (P-11), a reporting gap that does not put the extraction itself in doubt.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Measurements and software are described; Q limits are missing.

### A-02: what the double difference leaves

**Claim (verbatim).** "leaving only correlations that change or appear in the solution such as the correlations associated with the NC-solvent interface" (p. 3)

**Internal evidence.** Fig. 1 shows both subtractions. The core is a bulk-PbS PDF with four fitted parameters (scale, stretch, smear, radius; Table S1). The fitted sphere radius is 15.1-17.8 Å. In the diffpy.morph code the parameter is a radius, with the envelope zero beyond twice it [C-011], so the envelope diameter is 30-36 Å against a SAXS size of 59 Å (Fig. S1a). The paper does not discuss this. The radius may be absorbing instrumental damping or disorder; the same package's methods preprint obtains 24.5 Å for a PbS-thiostannate sample, not stated to be this one [C-010]. A reviewer test (core envelope of 59 Å minus fitted envelope, applied to the digitized blue curve of Fig. 1a) predicts a residual of similar size at 3-8 Å but anticorrelated with the ddPDF (PCC -0.34), and 2 to 7 times larger than it between 8 and 20 Å, so a simple size-envelope error is not what the ddPDF is.

**Literature.** A published ddPDF signal attributed to a solvation shell was later traced to ethanol traces and retracted [C-006]. A related study of NCs in molten salts subtracted measured NC powders [C-009], as did an earlier solvent-restructuring study that also showed the powders have no oscillation [C-008].

**Alternatives.** (i) Core-model residuals (surface relaxation, strain, non-bulk structure, size distribution), which carry PbS lattice distances. The core PDF peaks are 0.3-1 Å⁻² and the ddPDF about 0.07 Å⁻², so a misfit of roughly 10% would be as large as the signal. Nothing excludes this: no residual is shown for a ligand-free, differently capped or powder sample. (ii) Solvent-scaling error (scales 0.91-1.33). Fig. S3a-b shows reproducibility, but every dataset uses the same subtraction recipe, so a recipe residual would reproduce too.

**Standard practice.** A measured NC-powder or differently capped reference, or a stated residual bound and sensitivity to morph parameters (P-3, P-6, P-13).

**Authors' best reply.** The paper says the large Pb and Sn cross-sections raise the surface signal above the subtraction residuals (p. 2), and the profile recurs in a second experiment and with added salt (Fig. S3a-b). The first is asserted without a measured residual, and the second shares one subtraction recipe, so the finding stands.

**Strongest reading.** The ddPDF contains ligand correlations (short Sn-S range) plus whatever core and solvent residuals remain; their share is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Table S1, Fig. S1a; C-006; C-011
- **Would settle it:** the same pipeline applied to the same PbS cores with a light ligand, or as a measured powder, plus ddPDFs over a range of morph parameters.
- **Summary:** Core and solvent residuals are not bounded, so "only" interface correlations is not shown.

### A-03: reproduction in a second experiment

**Check.** Fig. S3a overlays APS and NSLS-II ddPDFs (different batch, 15 against 21 mg/mL, different energy); the main features in 3-9 Å recur with similar amplitude. The traces differ in detail, as independent data should (P-9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two beamlines and batches give similar profiles (visual comparison).

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
