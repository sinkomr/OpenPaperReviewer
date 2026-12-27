# Group A: Samples, preparation and field calibration

Re-read: Sec. II.I (pp. 3–7), Table 1 (p. 5), p. 19–20 (residual field), p. 25 (Hall sensor), Sec. IV. Ref. [16] read in full as arXiv:2309.06385 (see `04_references/ref_16.md`, C-005).

### A-01: "completely reproducible" preparation route

**Claim (verbatim).** "We developed a simple, robust and completely reproducible route to prepare a set of very good granular superconducting properties of the system samples Cuxwt%Nb (x = 3, 5, 15, 20)" (Sec. IV, p. 34)

**Internal evidence.** The paper says more than 50 samples were made (p. 5, Table 1 caption) but shows data for two, one per composition (Table 1). No property of a second sample of either composition is reported, and no data at all are shown for x = 3, 5, 15. The paper itself describes the Nb migration to the surface ("cocoon effect") as "a parameter of very difficult" control that "determines the good granularity and homogeneity" (p. 9), and says that below x = 10 the effective composition "differs completely from the nominal concentration" (p. 9). Both statements cut against "completely reproducible". The annealing time is 1–2 h in Sec. II.I (p. 6) and 48 h in Sec. IV (p. 34).

**Literature.** Roberge and Fihey report that the microstructure and superconductivity of as-cast Cu–Nb depend on cooling rate [C-006]; this makes reproducibility something to be shown, not assumed.

**Alternatives.** The two samples shown may be the best of many; nothing in the paper says how they were chosen (P-19).

**Standard practice.** A reproducibility claim needs the same measured property on independent preparations with its spread (P-18, P-19; T-REPRODUCIBILITY-ACROSS-SAMPLES 1–2). None is given.

**Strongest reading.** The route produced at least one Cu-10wt%Nb and one Cu-20wt%Nb sample with Nb grains in Cu and the properties reported here.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1 and caption (p. 5); p. 9; p. 6 vs p. 34 annealing time; C-006
- **Would settle it:** Tc, TcJ and Jc measured on several independently prepared samples of each composition, with their spread.

### A-02: cooling rate ≈ 2800 K/s

**Claim (verbatim).** "∂T/∂l = (ΔT F1+ΔT F2)/(Δl F1+Δl F2) ≈ 2800 K/s" (Eq. 3, p. 5)

**Internal evidence.** The derivation is omitted ("we will not reproduce the algebraic calculations here"). Eq. 3 is written as a spatial gradient ∂T/∂l but given in K/s. The inputs are stated with inconsistent units: Cu "thermal conductivity, which is 3.8 J/cm² °C" (p. 4) and K called "the thermal diffusivity constant" (p. 5); σ is called "the Wien constant (or constant of Stephan-Boltzmann)". The fall time is 0.3–0.5 s here and 0.03–0.05 s in Ref. [16] (C-005, p. 9). The number cannot be recomputed (P-16).

**Literature.** Ref. [16] quotes the same 2800 °C/s [C-005]; it is the same authors' estimate, not an independent one. Roberge and Fihey distinguish regimes below 700 °C/s and above about 1000 °C/s [C-006], so the order of magnitude matters for which microstructure to expect.

**Alternatives.** None needed; the issue is that the value is not derivable from what is given.

**Standard practice.** A cooling-rate estimate needs its inputs and algebra, or a measurement (thermocouple, dendrite-arm spacing).

**Strongest reading.** The authors estimate a rapid quench of order 10³ K/s; the value is not reproducible from the paper.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 1–3 (pp. 4–5); C-005
- **Would settle it:** the full calculation with inputs in consistent units, or a direct measurement.

### A-03: grain statistics d_m, D_m, ρ

**Claim (verbatim).** "d m 1.2 μm, where d mis the distance between grains. D m >2.2 μm, where D m > is the mean diameter of Nb grains. ρ 1.785 grain/ μ m2, where is the mean grain density of Nb in matrix of Cu." (Sec. II.I, p. 6)

**Internal evidence.** No SEM image or histogram is in the paper; all are referred to Refs. [16] or [18]. The three numbers are not mutually consistent: 1.785 grains per µm² of section, each with diameter above 2.2 µm, covers π(1.1 µm)² × 1.785 ≈ 6.8 times the section area, which is impossible. Even with 1 µm grains the covered fraction would be 1.4. For 20 wt% Nb the Nb volume fraction is about 0.21 (densities 8.57 and 8.96 g/cm³), so with D ≈ 2.2 µm one expects about 0.05 grains/µm². The captions say the grains are "smaller than 1 μm" (p. 6), the text says "D m > 2.2 μm" (p. 6), and the conclusion says "⟨D m⟩ ≈ 1.0475 μm" (p. 34).

**Literature.** Ref. [16] (C-005, Fig. 7) gives a histogram for the same sample with ⟨D⟩ = 2.2 µm, diameters 1–4 µm, d_m ≈ 1.2 µm "Grains Average Distance" and ρ ≈ 1.785 grains/µm²; its text says "Dm < 2.2 μm". The source therefore has the same inconsistency between ρ and D, and it disagrees with this paper's ">".

**Alternatives.** ρ may have been counted per a different area unit, or d_m may be a different spacing (edge to edge, centre to centre); the paper does not define either.

**Standard practice.** Grain-size statistics need the images, the number of grains counted, the area examined and definitions (P-24; T-ELECTRON-MICROSCOPY 5).

**Strongest reading.** SEM in Ref. [16] shows Nb particles of roughly 1–4 µm diameter in Cu, mean about 2.2 µm. The triplet as stated is self-contradictory.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6 (values and captions), p. 34; C-005 (Fig. 7 and p. 9)
- **Would settle it:** the SEM images with the counting area, the number of grains, and defined d_m and ρ.

### A-04: very regular grain spacing, not found in the literature

**Claim (verbatim).** "the distribution of Nb grains in the copper matrix is quite adequate, as there is a very good regularity in the spacing between the grains of Nb in the Cu matrix, and again, we did not find results similar to these in the literature." (p. 6)

**Internal evidence.** No image or spacing distribution is in the paper.

**Literature.** The SEM image of the same sample in Ref. [16] (C-005, Fig. 6) shows a dense, apparently random dispersion of particles of varied size; no spacing distribution or order parameter is given. Roberge and Fihey already describe "a controlled cooling technique … to provide homogeneous distributions of niobium in the copper" [C-006].

**Alternatives.** A homogeneous random dispersion can look regular to the eye; only a measured spacing distribution (nearest-neighbour or pair correlation) distinguishes it.

**Standard practice.** P-24.

**Strongest reading.** The annealed sample has a fairly uniform dispersion of micrometre Nb particles.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-005; C-006
- **Would settle it:** a nearest-neighbour or pair-correlation analysis of the SEM images compared with a random distribution of the same density.

### A-05: below x = 10 the effective granularity differs from nominal

**Claim (verbatim).** "we understand that for concentrations of Nb in wt % less than x=10, the effective granularity of the system is strongly affected and differs completely from the nominal concentration." (p. 9)

**Internal evidence.** No measurement on x = 3 or 5 is shown, and no composition analysis is reported.

**Literature.** Roberge and Fihey find "a critical concentration for the observation of superconductivity … at 10–12 wt% Nb", explained by percolation of Nb chains [C-006]. That gives a different, measurable reason why samples below 10 wt% would behave differently.

**Alternatives.** Percolation threshold (C-006); Nb loss to the surface "cocoon".

**Standard practice.** Composition by EDS or chemical analysis on x < 10 samples, with their superconducting response.

**Strongest reading.** An expectation of the authors, not a result.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; C-006
- **Would settle it:** measured composition and M(T) or R(T) of the x = 3 and 5 samples.

### A-06: micro-Hall sensor calibrates the applied field

**Claim (verbatim).** "A micro-Hall sensor with ten transverse voltage bridges (5.0 × 0.2 × 0.01 mm³) was used to calibrate the magnetic field actually applied to the sample." (Abstract; pp. 19–20, 25)

**Internal evidence.** Two residual-field readings, 0.19 and 0.23 Oe, mean 0.21 Oe, are given (p. 19); the mean is correct. The calibration data are said to be "elsewhere or at the supplementary material", which was not supplied. The sensor is said to be "connected in series" with the sample (p. 25), and its sensitivity, calibration reference and the field history before each reading are not stated. Nothing shows the field calibration under the history of the Ic(H) runs, which followed excursions to high field (P-29).

**Literature.** None cited.

**Alternatives.** The trapped field of a superconducting magnet depends on the last large field and can reach tens of Oe (T-SAMPLE-ENVIRONMENT 1); two readings of about 0.2 Oe do not show that it was small during the Ic(H) runs.

**Standard practice.** P-5, P-29: the remanent field measured under the same field history as the data.

**Strongest reading.** At two times, a Hall sensor read about 0.2 Oe at nominal zero field.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 19–20, 25
- **Would settle it:** the Hall-sensor calibration data and the measured field at the sample before and during the Ic(H) runs.

## Group A summary

- Verdicts: 0 Supported, 0 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03 (E-08, F-03, F-04), A-06 (E-01)
- Registry changes made in this phase: none (headline flags were set at the end of Phase 2)
