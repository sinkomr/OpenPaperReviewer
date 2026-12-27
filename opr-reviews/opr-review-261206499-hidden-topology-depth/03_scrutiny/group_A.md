# Group A: Model and parameters

Re-read before writing: Sec. II A–C (pp. 2–3), Table I, Eq. (3); Ref. [26] (C-001) and Ref. [27] (C-002).

### A-01: Ms = 4.2×10^5 A/m represents DyCo3 at 90 K

**Claim (verbatim).** "The saturation magnetization is set to Ms = 4.2×10^5 A/m to represent the DyCo3 system under the experimental conditions at 90 K [26]." (Sec. II A, p. 3)

**Internal evidence.** The value is given with a citation only; no conversion, measurement or uncertainty is shown.

**Literature.** The version of Ref. [26] read in this run (arXiv:2008.00725v1, full text) does not state a magnetization in A/m. It gives "The saturation magnetization per DyCo3 cluster is 2.5-3.5 µB below 150 K" [C-001]. Turning this into A/m needs a formula-unit density, which neither paper gives. Ref. [27], on the same 50 nm film at 26 K, used "saturation magnetization M s = 600 kA m −1" in its own simulations [C-002]. 4.2×10^5 A/m is plausible for 90 K as lying between a lower-temperature value and the drop that [26] reports at higher temperature, but the paper does not show where the number comes from. The published Nanoscale version of [26] could not be opened (publisher host blocked), so it may give a value that the preprint does not.

**Alternatives.** The value may come from magnetometry in [25] or from unpublished data. Nothing in the paper says which.

**Standard practice.** Simulation parameters said to represent a specific sample are normally traced to a measurement with its uncertainty, and the sensitivity of the results to them is tested (P-21, P-14). Neither is done here.

**Strongest reading.** Ms = 4.2×10^5 A/m is consistent in magnitude with the moment range reported in [26]. That it is the 90 K value of this film is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II A; C-001; C-002
- **Would settle it:** the measured Ms(90 K) of the film, with its source (e.g. SQUID data in [25] or [26]), stated in the paper.

### A-02: µ0Hz = −0.110 T is the field at which isolated skyrmions were seen

**Check.** Ref. [26] reports that "the nucleation of multiple isolated ferrimagnetic skyrmions is observed at a field of -0.110 T" in STXM at 90 K [C-001]. The citation supports the value.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Ku = 1.68×10^5 J/m³ gives Keff ≈ 57 kJ/m³

**Check.** µ0Ms²/2 = (4π×10⁻⁷ × (4.2×10⁵)²)/2 = 1.108×10⁵ J/m³, so Keff = 1.68×10⁵ − 1.108×10⁵ = 5.72×10⁴ J/m³ ≈ 57 kJ/m³. The arithmetic is right. Where the value of Ku comes from is not stated; that is taken up under H-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: ℓex ≈ 7.3 nm; 1 nm in-plane cells are well below it

**Check.** ℓex = sqrt(2A/(µ0Ms²)) = sqrt(1.2×10⁻¹¹ / 2.217×10⁵) = sqrt(5.41×10⁻¹⁷ m²) = 7.36 nm. The value agrees, and a 1 nm cell is well below it, which is the usual criterion [C-008]. The claim is about the in-plane cell only. The 5 nm thickness cell (0.68 ℓex) is treated under A-05.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: ten 5 nm layers resolve the through-thickness variation

**Claim (verbatim).** "The ten computational layers resolve the variation of the magnetization and derived quantities through the film thickness, in particular the depth-dependent helicity." (Sec. II B, p. 3)

**Internal evidence.** The paper asserts this and shows no test. The z cell (5 nm) is 0.68 ℓex, which meets the common rule of thumb (cell below the exchange length). The fitted helicity in Fig. 4(f) changes by about 0.08π–0.1π per layer, which is smooth. Two features are not shown to be resolved, however. First, the surface layers carry the strongest variation (w rises from about 7.6 to 10.2 nm over the outer two layers, Fig. 4(e)). Second, the type 2 state's layer-resolved Q jumps from about 0 to about 1 between the first and second layers at each surface (Fig. 2), a change that in a continuous field needs a Bloch point. A point singularity is never resolved by a finite mesh, and its position and energy depend on the cell size.

**Literature.** MuMax3's verification paper notes that accurate exchange energies need "a sufficiently small cell size compared to the exchange length" and spin–spin angles below about 20–30° [C-008]. That is necessary, not sufficient: it does not replace a convergence test for the quantity that is reported.

**Alternatives.** A coarse z mesh could change the surface helicity, the surface wall width and, most of all, the stability and position of Bloch points in the type 2 state. Nothing in the paper rules this out.

**Standard practice.** Depth-resolved micromagnetic claims are normally checked by repeating the key runs with a finer z discretisation, e.g. 2.5 nm or 1.25 nm cells (P-19). The paper does not report one.

**Strongest reading.** Ten layers give a smooth, plausible γ(z) for the type 1 bubble. That this discretisation has converged for the helicity span, the surface wall widths and the type 2 surface topology is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II B; Fig. 2; Fig. 4(e,f); C-008
- **Would settle it:** repeating the D = 0 type 1 and type 2 relaxations with 2.5 nm (or finer) z cells, and reporting γ(z), w(z), layer Q(z) and the energies.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02 (H-02); A-05 (C-05, B-03)
- Registry changes made in this phase: none
