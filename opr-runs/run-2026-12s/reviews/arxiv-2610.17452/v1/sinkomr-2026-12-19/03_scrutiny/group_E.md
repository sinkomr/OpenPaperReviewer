# Group E: Interpretation of the transport results and the minority phase

### E-01: features "indicative of quantum diffusive transport phenomena"

**Claim (verbatim).** "Magnetotransport measurements reveal non-trivial features in the magnetoresistance and Hall response, indicative of quantum diffusive transport phenomena." (Abstract)

**Internal evidence.** The non-trivial features are real and plotted: a sign change of the 9 T MR near 55 K, a minimum near 70 K (−0.5 %), zero-field cusps at 70 and 130 K, cusps at a nearly constant ±3.3 T from 35 to 110 K, a ≈ 25 % dip of the apparent nH at 50 K and an AHE changing sign (Fig. 5b–i). The step to quantum interference is made by assertion (p. 16); no HLN fit, coherence length ℓφ(T), angle or thickness dependence, or test against magnetic scattering is shown. **Calculation (order of magnitude, assumptions stated).** With n = 1.46 × 1021 cm−3 and μ = 129 cm2 V−1 s−1 at 2 K, kF = (3π²n)^(1/3) = 3.5 × 109 m−1 and the mean free path ℓ = ħkFμ/e ≈ 30 nm (kFℓ ≈ 105); scaling μ ∝ 1/ρ with Fig. 5a (ρ(2 K) ≈ 0.032, ρ(50 K) ≈ 0.063, ρ(70 K) ≈ 0.086, ρ(130 K) ≈ 0.184 mΩ cm, ± 0.005, traced from Fig. 5a in Phase 7) gives ℓ ≈ 15, 11 and 5 nm. A three-dimensional weak-localisation correction is at most about (e²/2π²ħ)/ℓ in conductivity, i.e. δσ/σ ≲ 1.4 × 10−4 × (ρ/ρ(2 K))², which is ≈ 0.05 % (50 K), 0.10 % (70 K) and 0.45 % (130 K); the observed MR is −0.27 % (50 K, at 3 T), −0.57 % (70 K) and +0.06 % (130 K). At 50–70 K the negative MR is therefore about 5–6 times the upper bound, within an uncertainty of a factor of a few in the prefactor (the 3D formula is quoted from recall; no source was opened). The cusp field 3.3 T corresponds to a phase-coherence length ℓφ = (ħ/4eB)^(1/2) ≈ 7 nm, below ℓ at 50–70 K (ℓ ≈ 15 and 11 nm), so the diffusive picture is at its limit there. A coherence-limited crossover field would also move with T as ℓφ shortens; a cusp at ±3.3 T that stays put (reading ± 0.3 T at 35–70 K, ± 0.5 T at 110 K) over 35–110 K is not what that gives. **Literature.** Of the three supports cited, [74] is a thin-film topological insulator (C-005) and [72] contains no quantum-interference result (C-006). **Alternatives.** (a) Suppression of spin-disorder and spin-fluctuation scattering by field, which gives negative MR in the neighbourhood of TC and TN with no quantum interference; (b) a field-driven reorientation or transition of the antiferromagnetic matrix or of the ferromagnetic minority phase near 3 T (M(H ∥ c) changes slope at 2–3 T at 2–50 K, Fig. 4b; this was not tested at 70–110 K, where M is linear); (c) classical two-band and Fermi-surface-anisotropy MR (C-006); (d) the ferromagnetic minority phase's own anisotropic MR. The paper excludes none of these by measurement (P-7, P-27, P-28). **Strongest reading.** The MR and Hall responses are non-monotonic in T and H with sign changes; the paper itself says (p. 17–18) that their microscopic origins "remain an open question".

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 5b–i, Fig. 4b, p. 16–18; C-005; C-006
- **Would settle it:** HLN-type fits of the low-field MR with ℓφ(T), a field-angle series (H ∥ c and H ⊥ c), and M(H) with the MR cusp field overlaid at each temperature.
- **Summary:** non-trivial features are shown; their assignment to quantum interference is asserted, and a T-independent 3.3 T cusp field and magnitudes above a 3D estimate favour other origins.

### E-02: WAL at 50 K, WL at 130 K

**Claim (verbatim).** "The magnetoresistance as a function of field exhibits a crossover from weak antilocalization at 50 K to weak localization at 130 K." (Summary, p. 18)

**Check.** The conclusion rests on Fig. 5c, d alone; no model fit is shown. The sign convention in the paper's own source [74] is that WAL gives a positive-MR cusp at zero field and WL a negative-MR cusp at zero field (C-005). In Fig. 5d the 70 K curve (and the low-field part of 50 K) is a negative-MR cusp centred at zero field, WL-like by that convention, and the 130 K curve has a positive V-shaped cusp at zero field (+0.06 % beyond ≈ 3 T, noise ≈ ± 0.005 %), WAL-like by that convention. That is the reverse of the stated order, and the text itself calls 130 K "the mirror image" of 70 K. What the text calls the "weak antilocalization" at 50 K is the upward turn at ±3.3 T, not a zero-field cusp. The physical assignment depends on the line shapes and fits that are absent. The interpretation is also subject to the estimate in E-01.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 5c, d, p. 15–16; C-005
- **Would settle it:** HLN fits of MR(H) between 50 and 130 K with the sign and the coherence field extracted.
- **Summary:** the labelling is not derived from line-shape analysis, and by the sign convention of the cited source the signs point the other way.

### E-03: disorder attributed to the Cr1/3NbS2 intergrowths

**Check.** The attribution rests on C-01 (itself not demonstrated) and on the coincidence of 50–75 K anomalies with TC ≈ 75 K (D-08). The paper presents domain-wall scattering as "one possibility" among several (p. 18) and says the microscopic origins "remain an open question"; it adds that "Disentangling these competing scenarios calls for further studies using local experimental probes" (p. 18), and the Summary closes by saying the work "raises several questions regarding the origin of the unusual features observed in its magnetotransport response and warrants further investigation" (p. 18–19). The sentence of the Summary that gives the attribution is worded as "is attributed to" without that qualification, but the paper states the limitation and its conclusions do not go on to ignore it (Phase 7 re-rating: Major lowered to Minor; see 07_verification.md). The Ta analogue shows that scattering between bulk and minority domains can produce an AHE (C-002), which makes the idea reasonable, with the difference that there the domains were imaged. No measurement here tests it: no samples with different intergrowth fractions, no dependence on the minority fraction, and no local probe.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01, E-01
- **Basis:** paper: Summary p. 18–19, Sec. III E p. 18; C-002
- **Would settle it:** crystals with different intergrowth fractions, or a local probe of transport across a domain.
- **Summary:** a plausible hypothesis, worded in the Summary as an attribution and flagged by the paper itself as open; no test is shown.

### E-04: citations for quantum diffusive transport

**Check.** The sentence cites [72] for disordered metals, [73] for dilute magnetic semiconductors and [74] for topological insulators. [73] (weak localisation in (Ga,Mn)As nanostructures) and [74] (a magnetically doped TI film, C-005) match their descriptions by title and content as far as read; [73] was not opened. [72] is about linear-to-quadratic MR in TmB4 and contains no weak-localisation result (C-006). It is cited again on p. 18 for "weak antilocalization effects in MR as discussed earlier".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 16 and p. 18; C-005; C-006
- **Summary:** two of three citations fit; [72] does not contain the quantum-diffusive result it is cited for.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
