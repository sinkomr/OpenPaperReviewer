# Scrutiny, Group D: Thermal conductivity

### D-01: TDTR fits

**Claim (verbatim).** "The experimental data exhibit excellent agreement with the theoretical model, confirming the reliability of the adopted heat transport model and the extracted thermal conductivity values." (Sec. 3, Fig. 6)

**Internal evidence.** Fits follow the 616 and 813 nm data closely. The 82 and 199 nm data scatter by about 0.02-0.05 at short delays, especially at 600 K. Only 4 of 7 temperatures are shown. Modulation frequency, spot size, layer properties, substrate, interface conductances and free parameters are not stated. The Al transducer spans 83-142 nm (labels, Fig. 1), and its thickness is subject to A-01.

**Literature.** TDTR accuracy depends strongly on transducer heat capacity times thickness and spot size [C-004].

**Alternatives.** A good fit of a smooth decay can be reached with several parameter sets when kappa and interface conductance trade off.

**Standard practice.** P-4 and P-7: sensitivity curves, parameter table, fitted G.

**Strongest reading.** The model curves can reproduce the data, well for the thick films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Sec. 2; C-004
- **Would settle it:** Parameter table, sensitivity to kappa for each film, fitted G and residuals.
- **Summary:** Curves fit reasonably, but a fit alone does not confirm kappa without inputs and sensitivities.

### D-02: Small electronic kappa

**Check.** Using L = 1.5 + exp(-|S|/116) x1e-8 [C-005] (about 1.55e-8), kappa_e = L sigma T is 0.10-0.17 W m-1 K-1, 6-14% of kappa (calculation; in-plane sigma used for cross-plane kappa).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; paper: Figs. 4, 7
- **Summary:** Recomputed electronic part is 6-14% of the total.

### D-03: kappa below bulk, falls with d

**Claim (verbatim).** "the thermal conductivity of the films is significantly lower than the bulk value and decreases markedly with reduced film thickness" (Sec. 3, Fig. 7)

**Internal evidence.** At 300 K: 2.1, 2.5, 2.8, 2.9 against 3.3 W m-1 K-1. From 500 K the 616 and 813 nm films match the comparator within their bars, and 813 nm is above it at 600 K (1.4 against 1.3). 82 and 199 nm stay lower. 616 and 813 nm are not ordered within error.

**Literature.** Film kappa from TDTR is mainly through-plane [C-004]; the comparator's axis is not stated, and SnS lattice kappa is strongly anisotropic [C-003].

**Alternatives.** Orientation of columnar grains relative to the crystal comparator can lower through-plane kappa without any size effect.

**Standard practice.** P-9, P-14: match direction.

**Strongest reading.** The two thinnest films have lower kappa than the thick ones and than the comparator.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7; C-003
- **Would settle it:** Texture (XRD) and a same-direction bulk or thick reference.
- **Summary:** True for thin films and at 300 K; thick films reach the comparator from 500 K.

### D-04: Phonon size effect

**Claim (verbatim).** "This phenomenon is mainly attributed to the classical phonon size effect: as thickness decreases, boundary scattering of phonons is enhanced due to the polycrystalline nature of the films" (Sec. 3)

**Internal evidence.** Only the thickness trend. Grain size is not measured, and growth, texture and stoichiometry may change with thickness. (The Al thickness also differs between films.)

**Literature.** A first-principles study finds SnS heat carried mainly by phonons with mean free paths of 1-30 nm [C-003], far below 82 nm, so the outer film boundaries would act weakly. Smaller grains could still matter.

**Alternatives.** Thickness-dependent grain size, porosity, phase, orientation, or a fixed interface resistance not separated from the film.

**Standard practice.** P-17: grain-size statistics and an interface-resistance analysis across thickness.

**Strongest reading.** Thinner films have lower kappa; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; paper: Sec. 3
- **Would settle it:** Grain size and texture per film, plus separation of interface resistance from intrinsic kappa.
- **Summary:** No microstructure data; calculated SnS mean free paths are far shorter than the films.

### D-05: kappa falls with T

**Check.** All four films fall monotonically by about a factor 2 from 300 to 600 K, beyond the plotted bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** Monotonic decrease in all films.

### D-06: Phonon-phonon scattering

**Check.** Roughly 1/T behaviour (82 nm: 2.1 to 1.0 over 300-600 K) is the standard signature of Umklapp scattering and agrees with first-principles SnS trends [C-003]. Ref. [55] concerns 2D Si and Ge and is not needed for this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; paper: Fig. 7
- **Summary:** Standard mechanism consistent with the observed trend.

### D-07: Literature MFP spectrum

**Claim (verbatim).** "the phonons contributing most to thermal conductivity in SnS have mean free paths primarily distributed in the 10—300 nm range, with peaks typically concentrated between 50 and 150 nm" (Sec. 3)

**Internal evidence.** Imported; no calculation or measurement in the paper.

**Literature.** Ref. [56] is a study of mono-, bi- layer and bulk SnS that could not be read beyond its record [C-009]. A first-principles study that was read finds SnS heat mainly carried by phonons of 1-30 nm at 300 K, with half of the lattice kappa from below about 5 nm [C-003].

**Alternatives.** Calculations differ with method, and [56] may report longer paths for some direction or layer count.

**Standard practice.** P-17: quote the direction, method and source figure.

**Strongest reading.** Published MFP estimates for SnS include values far shorter than stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** The accumulation curve from [56] with its method, compared with [C-003].
- **Summary:** An opened first-principles study gives SnS phonon mean free paths of 1-30 nm, not 10-300 nm.

### D-08: Truncation at 82 nm

**Claim (verbatim).** "The 82 nm film thickness effectively truncates the portion of phonons that contribute most to thermal conductivity, leading to a significant drop in thermal conductivity." (Sec. 3)

**Internal evidence.** Depends on the imported spectrum (D-07). The observed drop from 813 to 82 nm at 300 K is 2.9 to 2.1 (28%).

**Literature.** With the shorter paths of [C-003] an 82 nm boundary would remove little heat conduction.

**Alternatives.** As in D-04.

**Standard practice.** P-17.

**Strongest reading.** The 82 nm film has the lowest kappa.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** C-003; paper: Fig. 7
- **Would settle it:** As D-04 and D-07.
- **Summary:** Rests on a disputed phonon spectrum with no microstructure evidence.

### D-09: Thick films near bulk

**Claim (verbatim).** "the 616 nm and 813 nm film thicknesses are sufficiently large to allow most heat-carrying phonons to undergo diffusive transport, resulting in thermal conductivity values close to those of bulk materials" (Sec. 3)

**Internal evidence.** 616 and 813 nm are 15% and 12% below the comparator at 300 K and within bars of it from 500 K. This contradicts the earlier 'significantly lower' for these films (D-03).

**Literature.** Diffusive transport at these thicknesses follows from short MFPs [C-003]. Ref. [59] is on graphene nanotubes.

**Alternatives.** Agreement with a crystal comparator may be coincidental given unknown axes.

**Standard practice.** P-9, P-14.

**Strongest reading.** Thick films are close to the comparator, mostly at high T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-003
- **Would settle it:** Same-direction bulk reference.
- **Summary:** Close at high T, 12-15% below at 300 K.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-04
- Registry changes made in this phase: none
