# Phase 3: Group E — Headline interpretation and significance

Passages re-read: abstract (p. 1–2); Sec. 3 p. 6, 8, 10–14; Conclusion p. 14; Fig. 8 (values in `00_extraction.md`).

### E-01: Low-dimensionalization boosts SnS performance

**Claim (verbatim).** "Our results confirm that low-dimensionalization effectively boosts the thermoelectric performance of SnS" (Abstract, p. 1; Conclusion, p. 14)

**Internal evidence.** The paper offers two comparisons. (1) Films against the He et al. crystal (Fig. 8). This confounds dimension with everything else that differs between a sputtered film and a hole-doped single crystal: doping, composition, microstructure and measurement direction (B-02, D-13, A-03). (2) The thickness series is the direct test of the effect of dimension at fixed preparation route, and it goes the wrong way. In Fig. 8 the thinnest film (82 nm) has the lowest ZT of the four at 300, 350, 450 and 500 K (e.g. 0.62 against 0.78–0.93 at 500 K), and it is below the 813 nm film at every temperature, by 8–33 %. The 199 nm film has the highest ZT at 350–450 K, but only 1–7 % above the 813 nm film, within the estimated ±15 % (D-11). The two thickest films have the highest ZT from 500 K upward (0.90–1.015). Thinning lowers PF at least as much as κ (D-08). The paper itself describes the 616 and 813 nm films as having "carrier transport mechanisms [that] more closely resemble those of bulk materials" (p. 8) and κ "close to those of bulk materials" (p. 13), and these are the films that carry the largest gain over the crystal. On the paper's own account, then, the best performance comes from the films with the least low-dimensional character.

**Literature.** For films far thicker than the carrier de Broglie wavelength, theory expects no confinement gain and possibly a loss [C-004]. The paper's own earlier SnTe study [9] reports an optimum at an intermediate thickness (224 nm), not a gain from thinning [C-006, abstract].

**Alternatives.** The gain over the crystal is accounted for by a lower carrier concentration in the films (B-02, C-02) and by combining in-plane PF with cross-plane κ (D-13).

**Standard practice.** P-6: the natural control, a thick or bulk sample made the same way and measured with the same instruments and in the same direction, is missing. P-13: the claim rests on one external dataset.

**Strongest reading.** Sputtered SnS films of 199–813 nm give a larger mixed-direction S²σT/κ than one hole-doped crystal. Within the series, reducing thickness does not raise ZT; at 450–500 K it lowers it.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 8 (82 nm lowest ZT at 300, 350, 450, 500 K); p. 8 and p. 13 (thick films bulk-like); Figs. 5, 7 (D-08)
- **Would settle it:** A thick film (several μm) or bulk pellet made by the same sputtering route and measured with the same instruments and directions, compared with the thin films at equal carrier concentration.
- **Summary:** Within the thickness series, thinner films do not perform better, and the best films are those the paper itself calls bulk-like.

### E-02: ZT depends strongly on thickness and temperature

**Check.** Fig. 8: ZT rises from 0.33–0.37 at 300 K to 0.77–1.0 at 550–600 K, and at 500 K ranges from 0.62 (82 nm) to 0.93 (813 nm). Both spreads exceed a ±15 % uncertainty (D-11). The dependence holds for the plotted mixed-direction product (D-13), and it is mostly the explicit factor T for the temperature part (D-10).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 8 shows ZT varying by a factor 2.5 with temperature and by 50 % with thickness at 500 K.

### E-03: All four films markedly superior to bulk SnS

**Claim (verbatim).** "All four SnS thin films exhibit thermoelectric performance that is markedly superior to that of bulk SnS." (Abstract, p. 1; Conclusion 1), p. 14)

**Internal evidence.** Fig. 8 against the He et al. curve (interpolated at film temperatures): 616 and 813 nm exceed it by 20–55 % at 450–600 K (e.g. 0.92–0.93 vs 0.605 at 500 K); 199 nm by 4–33 %. The 82 nm film is within 2–16 % of it at every temperature: 0.33 vs 0.31 (300 K), 0.40 vs 0.385 (350 K), 0.555 vs 0.53 (450 K), 0.62 vs 0.605 (500 K), 0.715 vs 0.665 (550 K), 0.825 vs 0.71 (600 K). With an estimated ZT uncertainty of about ±15 % (D-11) the 82 nm film cannot be distinguished from the crystal at most temperatures, so "markedly superior" does not hold for it. PF of the 82 nm film is below the crystal's everywhere (Fig. 5). The comparison itself is with one hole-doped crystal, not bulk SnS in general [C-001], and the film ZT is a mixed-direction product (D-13).

**Literature.** C-001 (hole-doped benchmark); C-003 (anisotropy).

**Alternatives.** Directional mismatch: an in-plane κ 1.7–2.5× the cross-plane value would remove the advantage (D-11). Lower carrier concentration (B-02).

**Standard practice.** P-4, P-21: no ZT uncertainty; P-22: choice of a single benchmark; P-26.

**Strongest reading.** The 199, 616 and 813 nm films give a mixed-direction S²σT/κ 4–55 % above that of one hole-doped SnS crystal between 350 and 600 K; the 82 nm film is indistinguishable from that crystal within the likely uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; Fig. 5; C-001; C-003
- **Would settle it:** ZT with uncertainties from same-direction measurements, compared with an undoped bulk SnS reference along the same direction.
- **Summary:** Holds in a narrower form for three films against one doped crystal; the 82 nm film is within 2–16 % of the crystal, and the inputs mix directions.

### E-04: Enhancement due to quantum confinement

**Claim (verbatim).** "This enhancement is primarily attributed to the quantum confinement effect, … induced by the low-dimensional structural characteristics." (Abstract, p. 1)

**Internal evidence.** No measurement of the electronic structure is offered. The films are 82–813 nm thick, about 9–220 times the hole thermal de Broglie wavelength (3.7–9.4 nm at 300 K; B-04). The paper's own thickness trend is the opposite of a confinement effect: S, PF and ZT are lowest in the thinnest film (Figs. 3, 5, 8), and the largest gains appear in the films the paper calls bulk-like (p. 8). The temperature dependence of S in the thick films equals the fixed-carrier-concentration estimate for an ordinary nondegenerate semiconductor (B-07).

**Literature.** The cited theory requires L < Λ for any confinement gain and says bulk may do better when L > Λ [C-004].

**Alternatives.** Lower carrier concentration (B-02); directional mismatch (D-13).

**Standard practice.** P-28, P-12: no comparison of length scales, no band-structure evidence.

**Strongest reading.** None.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 8 (lowest values in the 82 nm film); p. 8; Fig. 1 (thicknesses); C-004
- **Would settle it:** A thickness-dependent optical gap or S above the Pisarenko line that grows as thickness falls toward the de Broglie wavelength.
- **Summary:** Films about 9–220 times the hole de Broglie wavelength, with performance lowest in the thinnest, cannot show a confinement enhancement.

### E-05: Enhancement due to energy filtering

**Claim (verbatim).** "This enhancement is primarily attributed to the … energy filtering effect, … induced by the low-dimensional structural characteristics." (Abstract, p. 1)

**Internal evidence.** The abstract repeats B-03, which no measurement tests (no p, μ, barrier height or grain size), and the evidence offered for it (higher S than a doped crystal) is what a lower carrier concentration gives (B-02). Strong grain-boundary filtering would be largest in the finest-grained, thinnest films and would make σ rise with T; S is lowest in the thinnest film (Fig. 3) and σ falls with T in all films (Fig. 4).

**Literature.** C-001 (doped benchmark).

**Alternatives.** Lower carrier concentration (B-02, C-02).

**Standard practice.** P-8, P-27.

**Strongest reading.** Energy filtering is a hypothesis compatible with some of the data and not tested by any of it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Figs. 3, 4; p. 6
- **Would settle it:** Hall p and μ against temperature for each film, placing S on a Pisarenko plot with bulk SnS.
- **Summary:** Restates B-03, which no measurement tests and which a lower carrier concentration explains as well.

### E-06: Enhancement due to intensified phonon scattering

**Claim (verbatim).** "This enhancement is primarily attributed to the … intensified phonon scattering, all of which are induced by the low-dimensional structural characteristics." (Abstract, p. 1)

**Internal evidence.** The thinner films have lower cross-plane κ than the thicker ones (D-03), and all films are below the plotted crystal at 300–450 K (D-02). For the two best films, however, κ equals the crystal's at ≥ 500 K (D-07), so their ZT gain there comes from PF, not from suppressed κ. The proposed mechanism, thickness-limited boundary scattering, does not fit the SnS phonon MFP spectrum or the κ(T) shape (D-04, D-05).

**Literature.** C-003 (MFPs 1–30 nm); C-008 ([52] is an in-plane model).

**Alternatives.** Grain size, porosity or phase varying with thickness; TDTR input errors (A-06); directional mismatch (D-13).

**Standard practice.** P-8, P-26.

**Strongest reading.** Lower κ in the two thinner films, and in all films below 450 K relative to the crystal, is consistent with some extra phonon scattering in the films; it does not explain the gain of the best films at high T, and its low-dimensional origin is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. 8; p. 13; C-003
- **Would settle it:** Grain size and in-plane κ for each film, with a phonon-transport estimate using a calculated SnS MFP spectrum.
- **Summary:** Lower κ supports some extra phonon scattering in the thinner films, but not for the best films at high T and not by the mechanism stated.

### E-07: Dimensionality reduction proven efficient

**Claim (verbatim).** "In conclusion, reducing material dimensionality has been proven to be an efficient approach to breaking through the bottleneck of SnS thermoelectric performance by synergistically optimizing electron and phonon transport properties." (Sec. 3, p. 13)

**Internal evidence.** This restates E-01, E-04 and E-05. "Synergistically optimizing electron and phonon transport" is contradicted by D-08: thinning lowers PF as much as κ.

**Literature.** As for E-01.

**Alternatives.** As for E-01.

**Standard practice.** P-14.

**Strongest reading.** None beyond E-03's narrower form.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-04, E-05, D-08
- **Basis:** paper: Figs. 5, 7, 8
- **Would settle it:** As for E-01.
- **Summary:** Rests on E-01, E-04 and E-05, and the synergy it names is contradicted by Figs. 5 and 7.

### E-08: Foundational framework of significant value

**Claim (verbatim).** "but also establishes a foundational framework for the development of high-efficiency, eco-friendly medium-temperature thermoelectric materials, thereby holding significant scientific value and practical implications." (Abstract, p. 2)

**Internal evidence.** No framework (model, design rule or prediction) is stated in the paper beyond the mechanisms judged in E-04 to E-06. As written, the statement cannot be tested. It would become testable if a design rule (e.g. an optimal thickness for a given carrier concentration) were stated and checked on a new sample.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-14.

**Strongest reading.** The paper reports thickness- and temperature-dependent transport data for sputtered SnS films.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: abstract; Conclusion p. 14
- **Would settle it:** A stated design rule derived from the data and tested on a new film.
- **Summary:** A statement of significance with no framework stated or tested.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
