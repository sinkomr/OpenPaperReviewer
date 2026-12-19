# Group B: Structure and stoichiometry

Passages re-read: §II "X-ray and Neutron Powder Diffraction" (p. 3), §III first three paragraphs (pp. 3–4), Fig. 2 (viewed at 250 dpi), Table I.

### B-01: Rocksalt structure

**Claim (verbatim).** "Combined synchrotron X-ray and neutron diffraction measurement verifies a rocksalt structure" (Abstract)

**Internal evidence.** Fig. 2a (synchrotron) and Fig. 2b (neutron, Q up to ~15 Å⁻¹) are fitted with an Fm3̄m rocksalt model; the difference curves are flat apart from a small misfit at the strongest neutron reflection (Q ≈ 2.37 Å⁻¹). Reading Fig. 2b, the observed peaks fall at Q ≈ 2.37, 3.35, 4.1, 4.74, 5.3, 5.8 Å⁻¹, i.e. (200), (220), (222), (400), (420), (422) for a = 5.299 Å, while the all-odd positions such as (111) at Q ≈ 2.05 Å⁻¹ carry tick marks but no visible intensity. Near-extinction of the odd reflections in neutrons is what a rocksalt with nearly equal La and N scattering lengths gives (reviewer's reasoning from recalled scattering lengths, not verified in this run [C-013]); in X-rays, where La dominates, the same lattice is seen.

**Literature.** Rocksalt LaN has been reported since 1952 [42]; the record was confirmed but the text not read [C-009].

**Alternatives.** FCC La has the same La lattice; it is addressed under B-05.

**Standard practice.** Two probes with full-pattern refinement exceed what is normally needed (P-34, P-35).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b; Table I

### B-02: Stoichiometry LaN0.94 from the neutron refinement

**Claim (verbatim).** "However the neutron data was able to determine a small percentage of N vacancies and establish the stoichiometry of the reacted sample as LaN0.94." (§III, pp. 3–4; Table I: N1 Occ 0.943(2))

**Internal evidence.** Table I gives N occupancy 0.943(2) with La fixed at 1.000 and isotropic U for both sites. The refinement software, refined parameter set, absorption correction, background model and correlations among occupancy, scale factor and U are not reported (P-2, P-40). Because the odd reflections are nearly extinct in neutrons (B-01), the N occupancy is carried mainly by the intensities of the even reflections relative to the scale factor and the Debye–Waller factors, which are typically strongly correlated with an occupancy; the quoted ±0.002 is a fit standard uncertainty and does not include that correlation or systematic terms (P-3). Table I and the Fig. 2 caption give different χ² (3.27 vs 3.35) for what is described as the same refinement (P-13). Fixing La at full occupancy is an assumption; La vacancies or O on the N site (LaN1−xOy) would change the inferred composition. No independent N or O analysis (gas fusion, combustion) is reported (P-30). The refined powder is not stated to be from the same melt as the pieces used for transport, Cp and magnetization (P-31).

**Literature.** No source is cited for the refinement approach.

**Alternatives.** (i) Occupancy–U–scale correlation biasing the value; (ii) O substitution on the N site; (iii) partial decomposition to amorphous hydroxide, which does not affect the occupancy but affects the phase fraction. Nothing in the paper tests these.

**Standard practice.** A stoichiometry claim from diffraction normally reports the correlated parameters, refinements with U fixed or constrained, and ideally an independent chemical analysis (P-30, P-40, P-42).

**Strongest reading.** The neutron refinement of the 0.479 g powder is consistent with a few per cent N deficiency in that powder; the precision 0.943(2) and its transfer to the measured pieces are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2b; §III p. 3–4; C-013
- **Would settle it:** the full refinement report (parameter correlations, refinement with U fixed at plausible values) plus an independent N/O gas-fusion analysis of the same batch.

### B-03: Phase purity (neutron) and ≈1% hexagonal La (XRD)

**Claim (verbatim).** "The larger volume neutron sample is fully described by phase-pure LaN0.94 , while the synchrotron pattern is modeled by a rocksalt pattern of LaN with a trace fraction of (≈ 1%) of hexagonal La metal" (§III, p. 3)

**Internal evidence.** Fig. 2b's single-phase fit leaves no unindexed peak visible at the plotted scale; Fig. 2a includes "La (HCP)" ticks and the caption gives ≈1 wt.%. The two descriptions are of different specimens (capillary vs 0.479 g vanadium can), so "phase-pure" applies only to the neutron powder, and the XRD shows that an La-metal phase does occur in this material. No detection limit is given for either probe (P-34). Hexagonal La is itself a superconductor near 5 K [C-001], so its presence is directly relevant to the superconductivity claim. The conclusion's "Phase-pure polycrystalline samples were obtained" generalises beyond what is shown. Amorphous decomposition products would not appear in either pattern.

**Literature.** none needed.

**Alternatives.** Minor phases below an unstated detection limit; amorphous hydroxide/oxide surface layers.

**Standard practice.** Purity claims normally carry a detection limit and are made on the measured specimens (P-23, P-31, P-34).

**Strongest reading.** The neutron powder shows no crystalline secondary phase at the visible level; the synchrotron specimen contains ~1 wt.% hexagonal La; the property-measurement pieces were not characterised.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b and caption; §III p. 3; §V
- **Would settle it:** a stated detection limit for La-metal phases in the neutron data, and diffraction on the same pieces used for ρ, Cp and χ after those measurements.

### B-04: Nitride model fits XRD better than FCC La

**Check.** The χ² values (5.99 vs 22.85) are quoted but the FCC-La refinement is not shown. In X-rays the N contribution is weak, so a better fit for the nitride is expected if the sample is LaN; the claim is a comparison of two refinements and is plausible as stated, but rests on a fit not displayed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: No FCC La in neutron data or in Ar-melted trial runs

**Claim (verbatim).** "This pure FCC La structure can be cleanly differentiated from LaN in the neutron diffraction data ... No trace of FCC La was observed in our LaN samples as well as in trial runs where La metal was melted and quenched within the floating zone furnace using an argon environment." (§III, p. 4)

**Internal evidence.** The argument is sound in principle and the data support it: in Fig. 2b the (111) position at Q ≈ 2.05 Å⁻¹ and other all-odd positions show no visible peak, while an FCC-La admixture would contribute at those positions with intensity comparable to its even reflections. The residual at the (200) peak is the only visible misfit. However, no detection limit is stated, no two-phase refinement is reported, and the "trial runs" are not shown (P-7, P-42). The specimens used for ρ, Cp and χ were not examined by neutron diffraction.

**Literature.** none needed.

**Alternatives.** FCC La below the (unstated) detection limit, or present in the property-measurement pieces but not in the diffraction powder. Thin FCC-La or La surface layers formed during handling would also escape a bulk powder pattern.

**Standard practice.** Quantified upper limit on the competing superconducting phase in the same specimen (P-23).

**Strongest reading.** The neutron powder contains no FCC La at a level visible in Fig. 2b (by eye, likely below a few per cent); trial-run results are asserted only.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; §III p. 4; C-013
- **Would settle it:** a two-phase refinement of the neutron data giving an upper limit on FCC La, and the trial-run patterns.

### B-06: Lattice parameter a = 5.2990(2) Å

**Check.** Table I and Fig. 1 agree (5.299 Å), and the value is close to the PBE value (5.308 Å) given in §II.D. The χ² for this refinement differs between Table I (3.27) and Fig. 2 caption (3.35), a reporting inconsistency that does not affect the lattice parameter. No angular-scale calibration is described, so the uncertainty is a fit statistic only (P-3); this is a note.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (C-04, G-04, A-03), B-03 and B-05 (F-02, G-03)
- Registry changes made in this phase: none
