# Group A: Samples, patterning and simulation

Sources opened in this run: [40] (C-001), [52] (C-002), [3] (C-003). Their reference files are in `04_references/`.

### A-01: Films by PLD, c-axis oriented

**Check.** Growth and post-annealing are stated in Sec. IV.A (pp. 6-7); orientation rests on XRD and TEM described in words and deferred to [3, 65]. [3] (C-003) shows XRD and TEM for 49-nm films on LaAlO3, including a c-axis-oriented film with sharp substrate interface, so the statement stands for films made by that recipe. "Optimized" is not defined, which is harmless here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A, p. 7; C-003
- **Summary:** Growth route stated; orientation shown for same-recipe films in the authors' earlier paper, not for chips A and B themselves.

### A-02: "Optimally-doped" bridges

**Claim (verbatim).** "four optimally-doped, 42 nm to 49 nm thick Bi-2212 bridges that were He-FIB-irradiated with different fluences" (Sec. II.B, p. 3)

**Internal evidence.** The paper gives no R(T), Tc, doping measure or oxygen content for chips A and B, before or after patterning. The bridges were annealed in oxygen a second time (p. 7), and ion irradiation changes the oxygen state (the paper's own Sec. II.A). "Optimally-doped" is therefore asserted. Thickness (42 and 49 nm) and bridge dimensions are stated (p. 7).

**Literature.** [3] (C-003) reports for its films that the normal-state resistivity is "strictly linear from room temperature down to approximately 130 K", "representative of optimally doped Bi-2212", and that the films are on LaAlO3 with 42 and 49 nm among them. The present chips are called "similar" (p. 7) to those, so the doping of the as-grown films is plausible, but it is not shown for these chips, and [3]'s criterion (linear ρ(T)) is a rough one.

**Alternatives.** The chips could be slightly over- or underdoped by the second anneal; the claims of the paper (matching, scaling) do not depend on the doping within that range.

**Standard practice.** P-3, P-16: a Tc and an R(T) for each bridge before irradiation, or for an unirradiated bridge of the same chip (Q-1, Q-2, Q-3).

**Strongest reading.** Films grown by the authors' recipe, which [3] reports as optimally doped by the linear-ρ(T) criterion, were patterned; the doping of the particular bridges is inferred, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B p. 3, no R(T) shown; C-003
- **Would settle it:** R(T) of an unirradiated bridge on each chip, with Tc by the paper's inflection criterion.
- **Summary:** Doping inferred from the authors' earlier paper on similar films; no Tc or R(T) for these chips is shown.

### A-03: 30 nm columns from SRIM

**Claim (verbatim).** "40 ki/spot might provide a robust cylindrical pinning site with about 30 nm diameter" (Sec. II.A, p. 3; Fig. 2)

**Internal evidence.** In Fig. 2 (side view, 40 ki/spot) the region with dpa above about 0.3 is a column 30 ± 5 nm wide running through the full 50 nm. That follows from the simulation settings (21 nm FWHM Gaussian, 40,000 ions). The threshold is taken from YBCO ([52]); the paper states that "equivalent data are not available" for Bi-2212. The simulation neglects the substrate and the 42/49 nm film is simulated as 50 nm. No image of the patterned film is shown.

**Literature.** [52] (C-002) derives its threshold from broad-beam irradiation of YBCO (Φ = 1.453 × 10^16 cm^-2 × dpa; full suppression at 4.5 × 10^15 cm^-2) and reports a Tc suppression rate "only 0.3 times the value predicted by a NIEL-based calculation", which it attributes to ion channeling along c. A film with c-axis orientation under normal incidence, as here, may lose damage the same way, and SRIM's amorphous target does not include it.

**Alternatives.** Different threshold dpa for Bi-2212; channeling (less damage than SRIM); dynamic annealing; a different column width. The paper names the threshold and the annealing as open (p. 3).

**Standard practice.** P-25: state the conditions of the borrowed threshold and discuss what SRIM omits; the paper does the first and not the second. Hedged as "might".

**Strongest reading.** SRIM with the YBCO threshold gives a core of about 30 nm at 40 ki/spot; the real width is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, p. 4; C-002
- **Would settle it:** TEM or STEM of a 40 ki/spot spot, or a dose series on a non-patterned broad-field film giving the Bi-2212 dpa threshold.
- **Summary:** The 30 nm column is a SRIM estimate with a YBCO threshold; the paper hedges it ("might") and shows no image.

### A-04: Oxygen disorder as the mechanism

**Claim (verbatim).** "it is reasonable to assume that oxygen disorder within the CuO2 planes constitutes a principal mechanism for the suppression of superconductivity" (Sec. II.A, pp. 2-3)

**Internal evidence.** Asserted, by analogy with YBCO. Two paragraphs later the paper says the displaced species "likely involves displacement of various atoms within the BiO, SrO, and CuO2 layers" and that the mechanism "is yet unknown" (Sec. II.B, p. 3). The binding-energy argument just before the assumption also notes a very low displacement threshold (about 0.15 eV [54]) for the interstitial oxygen that dopes Bi-2212, which is not oxygen in the planes.

**Literature.** [43] (value source) and [54] could not be opened (Phase 4); the YBCO mechanism is carried over from [52], where the suppression is by pair breaking at in-plane defects.

**Alternatives.** Loss of doping oxygen (interstitial) changing hole concentration; cation disorder; plane-oxygen displacement. The measurements in the paper do not distinguish them.

**Standard practice.** P-8: an assumption of mechanism needs a measurement that tests it, or to be stated as an assumption without being used. It is used only to motivate the factor-3 hypothesis, which the data do not test.

**Strongest reading.** An assumption borrowed from YBCO that the paper itself later calls unresolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A p. 3 against Sec. II.B p. 3
- **Would settle it:** a measurement of carrier density (Hall effect or Tc versus oxygen anneal) on irradiated Bi-2212, or a Tc versus dpa series.
- **Summary:** Assumed from YBCO and later called unknown by the paper itself; no conclusion rests on it.

### A-05: Tc shifts

**Check.** The values are stated in the text only (p. 3); no R(T) curve, no reference Tc, no uncertainty, and Tc is "defined by the inflection point". The values do not scale with the ions per spot: per ki/spot they are 0.18, 0.44, 0.28 and 0.36 K (arithmetic from the four values), with the steps from 5 to 10 ki/spot (chip A) and 10 to 20 (chip A to B) not monotonic in proportionality, which fits the chip difference noted in B-02 and not the proportionality argument of [57] that the paper invokes. Whether the values are right cannot be told from the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.A p. 3, no figure; P-3, P-9, P-10
- **Would settle it:** R(T) of each bridge before and after irradiation, with the Tc criterion and an uncertainty.
- **Summary:** Four Tc shifts asserted without a curve, a reference Tc or an uncertainty.

### A-06: Periodic arrays of pinning columns (headline)

**Claim (verbatim).** "to fabricate periodic arrays of columnar defects with 100 nm spacings in … Bi-2212 thin films, thereby creating artificial vortex pinning centers" (Abstract; Sec. III)

**Internal evidence.** The strongest evidence is the position of the matching features, which has no free parameter. Bm = Φ0/a² = 2.0678 × 10^-15 Wb / (100 nm)² = 0.2068 T; the minima in Fig. 3c-d and the Jc peaks in Fig. 6 sit at 0.207 T (read: 0.205 ± 0.01 T) for both signs of B and at 2Bm = 0.414 T. In tilted fields the dips follow Bm / cos α to 75° (Fig. 5a: 60° at 0.41 ± 0.02 T against 0.414 T expected). The dips are deep: at 32 K, R falls to about 3 × 10^-3 Ω (at -Bm) and 2 × 10^-2 Ω (at +Bm) against about 0.08 Ω between them (Fig. 3d, read from the panel, ±30%), a factor of 4 to 25. Ic(Bm) at 75° is within about 12% of its value at 0° (Fig. 5c), which a point-like or planar pinning array would not do. These data establish pinning sites on a square lattice with a = 100 nm, extended along c at least in their effect. No image of the pattern or of the column width is shown; the 30 nm is a simulation (A-03). At 5 ki/spot no matching is seen (Fig. 3a), so "arrays" are established for 10 ki/spot (weak) to 40 ki/spot.

**Literature.** The same He-FIB pinning-array approach is established in YBCO ([40], C-001, matching up to 6 T), and [40] images an array only on a sample with excess dose, as the present paper does not.

**Alternatives.** Matching with some other length (not a = 100 nm) would not land on Φ0/a² with the integer series and the cos α shift. A geometric or contact effect of the bridge would not appear at the a-priori field, in both field signs, and move with cos α.

**Standard practice.** P-27: the field value, both signs and a multiple. All present (the dip depth is not compared with an unpatterned bridge, which is optional for this claim).

**Strongest reading.** Square arrays of pinning sites of period 100 nm, with an effect extended along c, were created at 10 to 40 ki/spot; the column morphology and width are inferred.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c-d, 5a, 5c, 6a; C-001
- **Summary:** Matching at the a-priori field Φ0/a² = 0.207 T, at 2Bm and shifted by cos α, establishes a 100 nm pinning lattice; column shape is inferred.

### A-07: Anisotropy of about 180

**Check.** [3] (C-003) obtains the anisotropy from critical fields: "The results for sample A are B⊥c2(0) ≈ 106 T and B∥c2(0) ≈ 19,000 T", giving γ ≈ 180. The paper writes ξab/ξc = λc/λab, which is the Ginzburg-Landau equality; the value of 180 is the one in [3].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** [3] reports γ ≈ 180 from the ratio of upper critical fields for the authors' similar films.

### A-08: dpa threshold of 0.3 in YBCO

**Check.** [52] (C-002): "At a fluence of 4.5 × 10^15 cm^-2, no signatures of superconductivity are observed down to 2 K", with Φ = 1.453 × 10^16 cm^-2 × dpa, so dpa = 4.5/14.53 = 0.31. The paper cites it for YBCO only and says so.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** [52] gives zero superconductivity at 4.5 × 10^15 cm^-2, which converts to 0.31 dpa in YBCO.

### A-09: Local suppression of Tc demonstrated by matching

**Claim (verbatim).** "The efficacy of this process in locally suppressing the critical temperature was demonstrated by magnetotransport measurements revealing clear vortex matching effects" (Sec. III, p. 6)

**Internal evidence.** Matching shows that the columns pin vortices more strongly than the matrix (B-01). It does not measure Tc inside a column, nor that superconductivity is "fully suppressed" there (the paper's earlier wording: "experimental support for the suggested suppression of Tc at high dpa", p. 3). The only Tc data are the global shifts of A-05, asserted without curves. A column with a depressed gap would pin vortices too, with no full suppression.

**Alternatives.** Pinning by a reduced condensation energy without full suppression; pinning by strain or oxygen change around the track.

**Standard practice.** P-8, P-12: the claim needs a local probe of Tc or the order parameter, or to be worded as "locally modifying superconductivity".

**Strongest reading.** Local pinning contrast at the array sites, consistent with a local depression of superconductivity; its size is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B p. 3, Figs. 3, 6
- **Would settle it:** Tc or gap measured within a column (scanning SQUID or STM), or a dpa series giving the pinning versus damage.
- **Summary:** Matching shows local pinning contrast; it does not measure the local Tc suppression or its extent.

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06 (headline; B-01, D-04 and F-02 rest on it), A-07 (D-05), A-03 (A-09)
- Registry changes made in this phase: none
