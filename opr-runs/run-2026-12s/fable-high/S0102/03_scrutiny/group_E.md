# Group E: Muon-site and dipolar-field calculations

Ref. [35] was read in both arXiv versions [C-005]: v1 (15 September 2026), the version that existed when the paper was posted, and v2 (9 December 2026). Frequencies are field × 13.55 kHz/G [C-003].

### E-01: Two muon sites in the Ho compound with fields of 1678.3 G and 1447.8 G

**Claim (verbatim).** "the algorithm identifies two stable muon stopping sites: the first at fractional coordinates (0.269, 0.356, 0.275) corresponding to the Wyckoff 24l position with a calculated dipolar field of 1678.3 G, and the second at (0.368, 0.272, 0.250) on the Wyckoff 12j position with a field of 1447.8 G" (p. 9)

**Internal evidence.** The result is stated, with Fig. 9 showing the positions in a cell in which only Ho and Ru are drawn. The paper gives no input structure, site energies, muon-oxygen distances, moment directions or uncertainties; the fields are quoted to five figures. The K1 structure doubles the cell, so the equivalent positions of each site are not all magnetically equivalent and will see several fields; one value per site is given. The size is plausible: a 5 µB moment at 3 Å gives (µ0/4π)m/r³ = 10⁻⁷ × 4.64 × 10⁻²³ A m² / 2.7 × 10⁻²⁹ m³ ≈ 0.17 T.

**Literature.** Ref. [35] is an electrostatic-potential search seeded by a neural network. Its v1 was benchmarked on MnSi and four fluorides, no oxide, lists "explicit host-lattice relaxation" among future developments, and for CoF2 reports 0.277 T against a measured 0.228 T, "approximately 20%" off [C-005]. The unperturbed-potential approach "works reasonably well in materials in which atomic displacements don't play a major role in stabilising a diamagnetic muon site" [C-002].

**Standard practice.** Candidates are normally relaxed with the lattice, ranked by energy, and the field computed at every magnetically inequivalent position (P-24, P-26), with code or inputs available (P-2); none is given.

**Strongest reading.** An electrostatic model returns two candidate sites, where point-dipole sums give fields of order 1–2 kG.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 9; C-005; C-002
- **Would settle it:** The input files, the energies of all candidate sites and the fields at every magnetically inequivalent position, checked against a relaxed first-principles calculation.
- **Summary:** Kilogauss fields at candidate sites are plausible, but the sites come from an unrelaxed electrostatic model not validated on oxides, with no inputs or uncertainties.

### E-02: Moments used for the dipolar calculation

**Claim (verbatim).** "we calculated the dipolar fields for both scenarios using their respective saturation effective magnetic moments. For the K1 phase (Ho = 4.952 µB, Ru = 0.524 µB)" (p. 9)

**Internal evidence.** The paper gives the moment sizes for K1 and, in the next sentence, for K2 (Ho = 4.127 µB, Ru = 1.105 µB), with Ref. [18] as the source of the structures.

**Literature.** Table 1 of Ref. [18] lists exactly these values for T = 8.1 K: K1, Ho 4.952 and Ru 0.524 µB; K2, Ho 4.127 and Ru 1.105 µB. They are not the saturation values. At 1.5 K the same table gives K1, Ho 5.856 and Ru 0.574 µB; K2, Ho 4.920 and Ru 0.995 µB [C-004]. The Ho moments at 1.5 K are 18–19 % larger, and the fields at 2–5 K, where the comparison with the 5 K data is made, would be larger in about that proportion. Ref. [18] does not give volume fractions of the two phases, which a domain picture needs in order to convert refined moments into moments per atom within a domain.

**Alternatives.** Not applicable.

**Standard practice.** Inputs stated and sourced, at the temperature of the comparison (P-26).

**Strongest reading.** The calculation uses the moments refined in Ref. [18] at 8.1 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; paper: p. 9
- **Would settle it:** The calculation repeated with the 1.5 K moments and with the moment directions of Ref. [18] stated.
- **Summary:** The moments are those of Ref. [18] at 8.1 K, not saturation values; the 1.5 K Ho moments are 18–19 % larger.

### E-03: Two sites in the Gd compound with fields of 3247.9 G and 5095.2 G

**Claim (verbatim).** "utilizing the saturation moments of Gd = 7.94 µB and Ru = 1.7 µB, the model also predicts two distinct stopping sites. Both are located at general 24l Wyckoff positions, with coordinates at (0.250, 0.375, 0.260) and (0.322, 0.300, 0.362), yielding much larger static dipolar fields of 3247.9 G and 5095.2 G, respectively." (p. 9)

**Internal evidence.** A dipolar field needs a magnetic structure. The paper states none for Ba3GdRu2O9 and cites no determination of one. The moment 7.94 µB is the paramagnetic effective moment of Gd3+, g√(S(S+1)) = 2√(3.5 × 4.5) = 7.94 µB; the saturation (ordered) moment is gS = 7 µB, so the fields are about 13 % too high on that count alone. No source is given for Ru = 1.7 µB. The two isostructural compounds are given different second sites (off the mirror plane in Gd, on it in Ho) without comment. The gaps listed under E-01 apply.

**Literature.** Ref. [22] says of the Gd and Tb compounds that "the ordering of both R and Ru moments are speculated" [C-007], so no measured magnetic structure exists to put into the calculation. The later version of Ref. [35] lists the input for this compound as "k1 = (0.5, 0, 0)" [C-005], the K1 vector of the Ho compound; that is an assumption, and the paper under review does not state it.

**Alternatives.** Another antiferromagnetic structure would give different fields.

**Standard practice.** P-26.

**Strongest reading.** For an assumed magnetic structure borrowed from the Ho compound and a moment of 7.94 µB, the model gives fields of 3–5 kG at two candidate sites.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; C-007; C-005
- **Would settle it:** The magnetic structure of Ba3GdRu2O9 (from neutron diffraction on an isotope-enriched sample or another probe), and the calculation repeated with it and with 7 µB.
- **Summary:** The Gd fields rest on a magnetic structure the paper does not state and no experiment has determined, and on the effective moment 7.94 µB in place of 7 µB.

### E-04: Calculated Gd field scale "aligns perfectly" with the Gaussian relaxation

**Claim (verbatim).** "This larger and more discrete field scale aligns perfectly with the homogenous, quasi-static Gaussian relaxation observed experimentally in the Gd system." (p. 9)

**Internal evidence.** The measured Gaussian rate is σ ≈ 0.13 µs⁻¹ at 5 K and at most ≈ 0.26 µs⁻¹ (Fig. 3d). As a static width (the paper's own reading: "the Gaussian term represents a static distribution of local magnetic fields", p. 4) that is σ/γµ ≈ 1.5 G and at most ≈ 3.1 G. The calculated fields are 3247.9 G and 5095.2 G, larger by a factor of about 1000 to 3400. Static fields of 3.2 and 5.1 kG would make the muon precess at 44 and 69 MHz, invisible at a pulsed source; they would appear in these data only as missing asymmetry, which is what Fig. 3c shows (C-03). They cannot appear as a Gaussian decay with a rate of 0.13 µs⁻¹. Two discrete fields would in any case give two frequencies, not a Gaussian envelope. The calculation and the Gaussian term therefore describe different things, and the comparison offered does not hold. (The calculated fields are consistent with the loss of asymmetry, which the paper does not mention here.)

**Literature.** γµ from C-003.

**Alternatives.** Not applicable.

**Standard practice.** A calculated static field is compared with a measured precession frequency or static width (P-27).

**Strongest reading.** Kilogauss fields at the muon are consistent with the loss of about two thirds of the asymmetry below the transition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Fig. 3d (σ); p. 4; p. 9 (calculated fields); Fig. 3c; C-003
- **Would settle it:** A measured precession frequency or static line width for the Gd compound to set beside the calculated fields.
- **Summary:** The Gaussian rate of 0.13–0.26 µs⁻¹ is a width of 1.5–3 G; the calculated fields are 3.2–5.1 kG, a thousand times larger.

### E-05: Two sites (24l, 12j) explain the two-component relaxation

**Claim (verbatim).** "The identification of multiple stopping sites with structural multiplicities 24l and 12j in the Ho compound naturally explains the baseline origin of the two-component exponential relaxation." (p. 9)

**Internal evidence.** Two sites are an ordinary and reasonable origin for two components, and two components in the paramagnetic state (B-02) favour such an origin over a magnetic one. The paper's own test speaks against the specific assignment, though: if the components were the 24l and 12j sites populated according to multiplicity, A1/A2 would be 2 (or 1/2) wherever the sample is uniform, and Fig. 4 shows 1.0–1.7 at 50–100 K and 0.3–0.8 at 25–48 K. On p. 5 the paper uses exactly this departure from 2:1 to argue that the components are not geometric; on p. 9 it says geometry "dictates the presence of the two relaxation channels". Both cannot be held. Muon site populations need not follow multiplicity, and the calculation gives no energies from which populations could be estimated. The Gd compound is also fitted with two components although its two sites are both 24l and one of its components is Gaussian.

**Literature.** C-002 for site determination generally.

**Alternatives.** A distribution of rates at one site, fitted as two exponentials: not excluded (B-02).

**Standard practice.** P-21.

**Strongest reading.** Two muon sites are a possible origin of the two components.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 4; p. 5; p. 9
- **Would settle it:** Site energies and expected populations from the calculation, and a fit with the amplitude ratio fixed to the predicted value in the paramagnetic state.
- **Summary:** A two-site origin is plausible, but the 2:1 ratio it implies is not held over any temperature range, and p. 5 argues against the same geometric origin.

### E-06: "Excellent quantitative agreement" between calculated fields and the Redfield Hloc

**Claim (verbatim).** "The calculated dipolar fields across the coexisting K1 and K2 domains span a broad range (from ∼ 776 G to ∼ 1678 G), providing excellent quantitative agreement with the dynamic root-mean-square local field (Hloc ∼ 1412–1488 G) extracted from our Redfield LF decoupling analysis." (p. 9)

**Internal evidence.** (1) The measured side of the comparison does not stand: the Hloc values of Table I do not follow from Eq. (4) and the plotted rates, which correspond to about 45–70 G (D-07). Against that, the calculated 777–1678 G are larger by a factor of 11 to 38. (2) The two quantities are of different kinds. The calculation gives the static field of the ordered moments; Hloc in Eq. (4) is the amplitude of the fluctuating part, so the two are not expected to be equal. (3) At face value, four numbers spanning a factor of 2.2 are said to agree with a range 5 % wide; two of them (776.8 and 1273 G) lie 10–48 % below it. (4) Table I gives Hloc of 1102–781 G at 30–60 K, where there is no K2 phase and, at 50–60 K, no order. (5) The fields use 8.1 K moments (E-02).

**Literature.** The later version of Ref. [35] lists, for one LaFeAsO site, 1011 G calculated against 220 G measured; v1 reports a 20 % difference for CoF2 [C-005].

**Alternatives.** Coincidence of scale: not excluded.

**Standard practice.** Like compared with like, with uncertainties on both sides (P-27, P-4).

**Strongest reading.** The calculation gives static fields of order 1 kG; no measured quantity in the paper is of the same kind to compare them with.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: p. 9; Table I; Eq. (4); Fig. 7; C-005
- **Would settle it:** Measured precession frequencies below TN2 at a continuous source, compared with the calculated fields at all magnetically inequivalent positions.
- **Summary:** The Hloc side fails its own equation (D-07), and a static dipolar field is not the same quantity as a fluctuating-field amplitude.

### E-07: Calculations confirm that the broad field distribution comes from muons sensing coexisting domains

**Claim (verbatim).** "machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites" (Abstract, p. 1)

**Internal evidence.** To confirm an origin for a measured distribution, there must be a measured distribution. The paper has none: no precession is resolved, the static signal is outside the time window (B-05), and the only experimental number set beside the calculation is the Redfield Hloc, which fails (D-07, E-06). The "broad field distribution" is inferred from the absence of oscillations, which the calculated fields themselves explain without any breadth, since 10.5–22.7 MHz is beyond what the paper says the ISIS pulse resolves (p. 3). What the calculation does provide is conditional: if the muon sits at the two candidate sites, and if K1 and K2 regions both exist, then the static dipolar field takes at least four values between about 0.8 and 1.7 kG for 8.1 K moments. Four discrete values (more, counting magnetically inequivalent positions) are a set of lines, not a broad distribution, and the calculation cannot say whether the phases are separate domains (A-06). The method's validation at the time did not include oxides and its sites are unrelaxed (E-01). The later version of Ref. [35] cites the present paper as the experimental reference for its Ba3HoRu2O9 and Ba3GdRu2O9 entries [C-005], so for these compounds the method and the experiment each lean on the other.

**Literature.** C-005 (method, its validation and the cross-citation); C-002 (standard approach); C-004 (the two magnetic structures).

**Alternatives.** A homogeneous two-k structure, or a single-phase K1 state at the muon, with kilogauss fields: equally consistent with missing asymmetry and no oscillations.

**Standard practice.** A second, independent line of evidence for a headline claim (P-12): here it would be measured frequencies. Validation of the site method independent of the data it is used to explain (P-25).

**Strongest reading.** A point-dipole calculation at two candidate sites gives static fields of order 1 kG that differ between the two reported magnetic structures; fields of that size are consistent with the missing asymmetry and with the absence of resolved precession at ISIS.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-06
- **Basis:** paper: p. 9; p. 3; Fig. 3a; Table I; C-005; C-004
- **Would settle it:** ZF spectra at a continuous source below TN2: the number, values and widths of the observed frequencies against the calculated fields for K1 and K2.
- **Summary:** The calculation yields kilogauss fields that differ between K1 and K2, but there is no measured field distribution for it to confirm, and its one comparison fails.

### E-08: Distributed fields and incomplete decoupling up to 46 K as consequences of K1–K2 coexistence

**Claim (verbatim).** "the heavily distributed internal fields and the incomplete LF decoupling up to 46 K are direct microscopic consequences of muons sampling these coexisting K1 and K2 magnetic phases" (p. 9)

**Internal evidence.** On the same page the paper states that the two structures coexist "below TN2", that is below 10 K. Between 10 K and 46 K there is, by that account, only K1. Features that extend "up to 46 K" therefore cannot be consequences of muons sampling both phases. The LF behaviour at 30 K (Figs. 5c, 6c, 7c) is in fact close to that at 50 and 60 K, in the paramagnetic state, and unlike that at 5 K.

**Literature.** Ref. [18]: K2 peaks "disappear" above TN2 while the K1 peak persists to about 50 K; "two different magnetic phases coexist" only below TN2 [C-004].

**Alternatives.** Incomplete decoupling between 10 and 46 K from fast fluctuations, as in the paramagnetic state: consistent with Fig. 7c–e.

**Standard practice.** P-7.

**Strongest reading.** None beyond E-07: below 10 K the two phases would give different static fields.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9 ("below TN2"); Figs. 5c, 7c–e; C-004
- **Would settle it:** Restriction of the statement to T < TN2, with LF data at several temperatures on both sides of 10 K showing a change at TN2.
- **Summary:** K1 and K2 coexist only below 10 K, by the paper's own statement and Ref. [18], so effects up to 46 K cannot be consequences of that coexistence.

### E-09: Machine-learning-assisted site prediction as a novel and cutting-edge approach

**Claim (verbatim).** "The integration of machine-learning-assisted algorithms for muon site prediction and internal field modelling represents a novel and cutting-edge approach in modern µSR spectroscopy." (p. 11)

**Internal evidence.** Asserted. As Ref. [35] describes it, the physics of the site search is an electrostatic-potential model; the neural network proposes starting points for a conventional minimization, and the fields are classical point-dipole sums [C-005]. The paper shows no comparison in which the learned component changes or improves a result. "Novel and cutting-edge" is not stated in a form that can be tested.

**Literature.** Electrostatic-potential site searches and dipole-field tools are established and are listed in Ref. [35] itself and in C-002.

**Alternatives.** Not applicable.

**Standard practice.** A claim of methodological novelty is supported by a comparison with existing tools on the same problem (P-25).

**Strongest reading.** A recently described in-house code was used for the site search.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11; C-005
- **Would settle it:** A statement of what the learned component contributes, tested against an established site-search tool on these compounds.
- **Summary:** Too vague to test; the method is an electrostatic search with a neural-network seeding step and no comparison with existing tools is shown.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-07 (F-01)
- Registry changes made in this phase: none
