# Phase 3: group C, experiment versus simulation

### C-01: Features quantitatively reproduced

**Claim (verbatim).** "These features are quantitatively reproduced through simulations of nanocrystals, typically a few tens of nanometres in size, using interatomic potentials" (Abstract)

**Internal evidence.** Each simulation is plotted on its own colour range: 18, 7.2 and 2.6 times the experimental ±1.5e-4 (Fig. 5b-d). After multiplying by the size ratio (31.8/650, 79.5/650, 159/650) these become 1.3e-4, 1.3e-4 and 0.96e-4, so amplitudes are of the right order. Sign agreement is not general (Fig. 5 colours): at the centres of (001), (1̄13) and (11̄3) the data are tensile and the simulations compressive. Over facet area, (001) and (11̄3) are about 80 % red in the data and mostly blue in the models, whose lower parts are tensile; (1̄13) is mixed in the data, with the same gradient as the models (compressive toward the apex) but a shifted zero line. (1̄1̄1) is strongly compressive in the data and near zero in the models. (1̄1̄3) and several other facets agree (see figures/fig5_facets.png and Topic 3). No difference map, correlation or per-facet table with uncertainties is in the main text. The imposed in-plane strain in Figs. 5b-d was chosen to give the best agreement, so the match includes one fitted parameter.

**Literature.** Carnis et al. find that artefacts and isosurface choice in BCDI can shift surface strain by amounts of the order of 1e-4 or more, depending on data quality [C-001]. The earlier paper reported a per-facet comparison of the NP650 data with a 200 nm model in a supplementary table [C-002].

**Alternatives.** Agreement of the low facets could come from the strong interface and shape dependence that any reasonable potential reproduces. Disagreements could be experimental (artefacts at ±1e-4, adsorbates, isosurface) or model error.

**Standard practice.** A quantitative claim needs a metric and an uncertainty (P-2, P-5): per-facet means with errors and a correlation or residual map (checklist P-2, P-5, P-9).

**Strongest reading.** After a size rescaling, the models reproduce the order of magnitude and some facet-level features, notably tension on (1̄1̄3) and compression on several upper side facets; agreement is partial and judged by eye.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 7, 8, 10; C-001; C-002
- **Would settle it:** Per-facet experimental and simulated means with uncertainties on one common, stated scaling.
- **Summary:** Some facet patterns match after rescaling; several facets have opposite sign and no metric or uncertainty is given.

### C-02: Trends very well reproduced with Foiles

**Claim (verbatim).** "As seen in Figs. 5b-d, the experimental trends are very well reproduced in simulation, using the potential from Foiles et al.38 , independently of the size of the simulated NC." (p.7, Fig. 5)

**Internal evidence.** Sizes 32-160 nm give similar maps (supported). Against Fig. 5a, the (1̄1̄3) tension is reproduced, but (001) and (11̄3) are mostly of the opposite colour, (1̄13) is opposite at its centre, and (1̄1̄1) is not clearly compressive.

**Literature.** Ref. 38 supports the potential's fitting, not this comparison [C-004].

**Alternatives.** Rotated or mislabelled views would be one explanation of a facet mismatch; facet outlines and scale bars indicate the same view.

**Standard practice.** Per-facet comparison (P-5) (checklist P-5, P-9).

**Strongest reading.** Simulated maps are nearly size-independent after rescaling and reproduce part of the measured pattern.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a-d
- **Would settle it:** Per-facet table for Fig. 5.
- **Summary:** The three simulations agree with each other; with experiment they agree on some facets only.

### C-03: Bottom facet captured only by large model

**Claim (verbatim).** "The agreement with the experimental data is slightly better for the larger simulated NC, for example, the compressive strain on the (1̄ 1̄ 1) facet is captured for the 160 nm NC but not in the 32 nm NC" (p.7, Fig. 5b,d)

**Internal evidence.** Colour at the centre of (1̄1̄1), as a fraction of each panel's full scale: experiment -0.65, 32 nm +0.18, 160 nm +0.04 (shading makes these uncertain by about ±0.2). Over the whole facet, Fig. 5b is more red than blue and Fig. 5d more blue than red (about half the area blue), with a mean near zero; Fig. 5a is about 80 % blue.

**Literature.** Not needed.

**Alternatives.** The sentence may refer to a different region of the facet, such as its lower rim, where 5d is faintly blue.

**Standard practice.** Quote the facet means (checklist P-6).

**Strongest reading.** The 160 nm model is closer than the 32 nm model on this facet and is weakly compressive over part of it, far less than the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b,d
- **Would settle it:** Mean ε111 on this facet for data and both models.
- **Summary:** The larger model is closer, but its facet is near zero where the data are strongly compressive.

### C-04: Tension on {001} and {113} captured

**Claim (verbatim).** "This is probably due to the fact that both {0 0 1} and {1 1 3} facets tend to go into tension during relaxation. This surface strain state is well captured in the simulation." (p.13, Fig. 10)

**Internal evidence.** In Fig. 10 the (113̄) and near-interface facets are tensile in data and models. Elsewhere the statement does not hold throughout: the (100) facet of NC300 is compressive in Fig. 10b, and in Fig. 5 (001) and (11̄3) are mostly tensile in the data and mostly compressive in all three models.

**Literature.** Not needed.

**Alternatives.** Facets of one family are not equivalent under a [111] projection and a substrate, so a family-wide statement does not follow.

**Standard practice.** Report every facet of the family (checklist P-5, P-6).

**Strongest reading.** Some {113} and {001} facets are tensile in both; others disagree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10b; Fig. 5
- **Would settle it:** Per-facet table for both particles.
- **Summary:** Holds for (113̄) in Fig. 10, not for every {001} or {113} facet of Figs. 5 and 10.

### C-05: Bulk strain reasonably reproduced

**Claim (verbatim).** "As shown in Fig. 8b, not only the surface strain but also the bulk strain field can be reasonably well reproduced when using the appropriate potential and boundary conditions." (p.10, Fig. 8)

**Internal evidence.** Fig. 8 has two colour bars: ±2e-4 for the data and ±2.18e-3 for the simulated panels. Rescaled by size (32/320), the model range is 2.2e-4, close to the data. Panels a and b both show weak strain inside, tension near the base and compressive lobes near the upper corners. Panel a's rim saturates and its interior is patchy. No residual or correlation is given.

**Literature.** Reconstruction artefacts of this order are documented [C-001].

**Alternatives.** Another weakly strained model might look as similar; no other Foiles case is shown.

**Standard practice.** A residual map after rescaling (checklist P-2, P-9).

**Strongest reading.** The Foiles model reproduces the order of magnitude and the broad pattern of the measured slice, by eye.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a,b; C-001
- **Would settle it:** A voxel-wise residual after rescaling.
- **Summary:** Scaled amplitudes and broad pattern agree by eye; no residual or metric is given.

### C-06: Best in-plane strain for NC300

**Claim (verbatim).** "Based on the simulated data, it appears that a compressive in-plane tensile strain (resulting in a tensile ε111 out-of-plane strain due to Poisson’s effect) with a magnitude of -0.26% (see Fig. 8b) allows to obtain the best agreement" (p.10, Fig. 8)

**Internal evidence.** In the main text, panel 8b is Foiles at -0.26 %; panels c-f are Zhou at 0, -0.51, -1.02 and +0.51 %, so Fig. 8 alone cannot show that -0.26 % is best: potential and boundary condition change together. p.7 says the same interfacial-strain analysis was done for NC300 (Supplementary Fig. 2b), which was not available. The phrase "compressive in-plane tensile strain" is self-contradictory. No goodness-of-fit is defined.

**Literature.** Not needed.

**Alternatives.** The better look of panel b could come from the potential alone.

**Standard practice.** Vary one factor at a time (P-3) (checklist P-3, P-4).

**Strongest reading.** A Foiles model at -0.26 % resembles the data; whether it is the best value rests on material not read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8 caption; p.7
- **Would settle it:** Supplementary Fig. 2b; a Foiles-only strain series with a residual metric.
- **Summary:** The main text shows one Foiles run; the strain series behind the choice is in the unread supplement.

### C-07: Interfacial strain of NC650

**Claim (verbatim).** "Based on Supplementary Figure 2a, we can therefore estimate that at 450◦ C the experimental NC experiences a compressive strain of the order of -0.025 % with respect to its average heterogeneous strain." (p.7)

**Internal evidence.** Rescaling the three runs: 0.51×31.8/650 = 0.025 %, 0.26×79.5/650 = 0.032 %, 0.1×159/650 = 0.024 %. The spread is about 30 % and rests on visual matching of maps that disagree on several facets.

**Literature.** The earlier paper on the same data imposed -0.05 % on a 200 nm model, which by the same 1/L rule corresponds to 0.05×200/650 = 0.015 % [C-002].

**Alternatives.** A different potential, or a different interface condition (dislocations, partial relaxation), may match as well with another value.

**Standard practice.** Fit criterion and uncertainty (P-2) (checklist P-2, P-5).

**Strongest reading.** Within this model, an in-plane compression of order 1e-4 (factor of about 2) gives a similar-looking map, which is what "of the order of" conveys.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7; Fig. 5; C-002
- **Would settle it:** Residual versus imposed strain, per potential, with Supplementary Fig. 2.
- **Summary:** An order-of-magnitude model parameter fitted by eye, with no uncertainty; an earlier analysis implies a smaller value.

### C-08: Au in-plane strain extrapolation

**Claim (verbatim).** "A 0.9%, 0.5% and 0.3% was applied for a 25 nm, 50 nm and 75 nm NC respectively. When extrapolating to the experimental size of 360 nm, this gives an in-plane tensile strain of 0.06%." (p.12, Fig. 9)

**Internal evidence.** 0.9×25/360 = 0.063 %, 0.5×50/360 = 0.069 %, 0.3×75/360 = 0.063 %. The Fig. 9 caption gives 0.22 % for panel f (50 nm), which would give 0.031 %. No fit criterion, uncertainty or potential is stated.

**Literature.** Not needed.

**Alternatives.** Panel f may be an earlier run.

**Standard practice.** Make caption and text agree (checklist P-2, P-6).

**Strongest reading.** A tensile in-plane strain of a few times 1e-4 is suggested by the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9 caption; p.12
- **Would settle it:** The value used for Fig. 9f and the three patterns.
- **Summary:** The arithmetic is right, but the figure shows the 50 nm model at 0.22 %, not 0.5 %.

### C-09: Potential has a large influence

**Check.** Fig. 7b and c differ only in potential and show different signs on several facets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7b,c
- **Summary:** Two potentials give visibly different maps under the same conditions.

### C-10: Foiles much more consistent than Zhou

**Claim (verbatim).** "In contrast, the simulated strain field with the Foiles86 potential is much more consistent with the experimental one (see Fig. 7b.)" (p.9, Fig. 7)

**Internal evidence.** Fig. 7b matches the tension on (1̄1̄3) that 7c misses. On (1̄1̄1) the data are compressive, 7b near zero and 7c tensile. The upper (001), (1̄13) facets are blue in both where the data are red.

**Literature.** Not needed.

**Alternatives.** A different in-plane strain could improve Zhou; it was fixed at -0.51 %, the value chosen with Foiles.

**Standard practice.** Optimise the boundary condition for each potential (checklist P-5, P-10).

**Strongest reading.** At -0.51 %, Foiles is visibly closer than Zhou, notably on (1̄1̄3) and (1̄1̄1), the two facets p.9 names.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** Per-facet residuals for each potential at its own best strain, including Sheng.
- **Summary:** Foiles is closer at the one common strain; Zhou was not optimised and neither matches the upper facets.

### C-11: Why Foiles does better

**Claim (verbatim).** "Since the Foiles86 potential was fitted to the elastic constants of Pt and validated against surface properties, it may provide a more realistic description of the stress–strain response and surface relaxation in the nanoparticle." (p.9)

**Internal evidence.** The paper gives no value of any property in which the potentials differ.

**Literature.** The abstract of ref. 38 confirms fitting to elastic constants and tests on surface energies [C-004]. To my recollection the Zhou 2004 parameters are also fitted to elastic constants; its full text was not opened, so this is a flag only [C-005].

**Alternatives.** Surface stress, which neither potential is fitted to, is the property that sets surface-driven strain.

**Standard practice.** Tabulate elastic constants and surface stresses for both (P-10) (checklist P-10).

**Strongest reading.** Foiles may be better; the stated reason is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.9; C-004
- **Would settle it:** Surface-stress and elastic-constant values for both potentials against DFT and experiment.
- **Summary:** No elastic constants, surface energies or surface stresses of the two potentials are compared.

### C-12: Cited Pd example of potential failure

**Claim (verbatim).** "a recent study of individual Pd nanocrystals by Atlan et al. showed that the conventional EAM Foiles86 potential developed for fcc metals was unable to reproduce the experimentally measured surface strain of Pd nanoparticles44 . In that work, a machine-learning Atomic Cluster Expansion (ACE) potential" (p.9)

**Internal evidence.** The paper says the ACE potential "was required to achieve quantitative agreement".

**Literature.** Atlan et al. report that the pure-Pd EAM fails, that EAM Pd-H models with hydrogenated layers change the pattern markedly, and that ACE calculations show "subsurface H is necessary" to reproduce the pattern [C-006].

**Alternatives.** Not applicable.

**Standard practice.** State that hydrogen content was the decisive variable (checklist P-6).

**Strongest reading.** A pure-Pd EAM model did not reproduce the measured pattern; a model including subsurface H was needed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** Reword to match the source.
- **Summary:** The cited work attributes the mismatch mainly to missing subsurface hydrogen, not to the potential family.

### C-13: Tensile or free boundary excluded

**Claim (verbatim).** "From the simulated strain distributions, it is obvious that an in-plane tensile strain imposed on its bottom (1̄ 1̄ 1̄) interfacial plane (see Fig. 7d) or a free standing NC (see Fig. 7e) do not correspond to the experimental conditions." (p.10, Fig. 7)

**Internal evidence.** d and e use Zhou, which p.9 says "completely differs from the experimental one" on two facets. In the images the exclusion is not obvious: the free-standing case (e) is bluish on (1̄1̄1), as the data are, where the compressive Zhou case (c) is not.

**Literature.** Not needed.

**Alternatives.** With Foiles the tensile case might match some facets that the compressive case misses (the upper facets).

**Standard practice.** Repeat with the preferred potential (P-3) (checklist P-3).

**Strongest reading.** With Zhou, neither a tensile nor a free boundary matches.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** Foiles runs at +0.51 % and free-standing.
- **Summary:** Tested only with the potential the paper rejects; Foiles was not run tensile or free.

### C-14: Boundary condition acts through the volume

**Check.** Fig. 8c-f share the potential and differ in imposed strain; the interior changes sign between e and f.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8c-f
- **Summary:** Panels c-f vary only the imposed strain and the interior changes throughout.

### C-15: NC650-NC300 difference due to faceting

**Claim (verbatim).** "We have seen that the displacement and strain fields are weakly affected by size effects, hence, the main difference in the strain distribution can be ascribed to the different faceting" (p.13)

**Internal evidence.** Fig. 10c and d are models of the two shapes at nearly equal size and the same voxel size, and they differ visibly, for example on (110) and (111̄), so faceting does change the field. Their potential and imposed strain are not stated. That faceting accounts for the main difference between the measured maps is not shown: the two particles also differ in size, strain magnitude does depend on size (p.7), size independence was shown for displacement of free particles only, and the experimental colour scales differ (±1.5e-4 and ±2.5e-4).

**Literature.** The earlier study lists both size and faceting as possible causes of the different behaviour of these particles [C-002].

**Alternatives.** Size, interface defects, gas history, resolution.

**Standard practice.** Compare the difference of the two models with the difference of the data, under stated equal conditions (checklist P-3, P-7).

**Strongest reading.** Faceting alone can change the simulated distribution at fixed size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10; p.13
- **Would settle it:** Difference maps of models and data, with the model conditions stated.
- **Summary:** The two equal-size models show faceting matters; that it causes the main measured difference is not shown.

### C-16: Faceting improves agreement

**Claim (verbatim).** "Reproducing the experimental faceting/morphology gives a better agreement with the experimental data for both NC650 (see Fig. 10c) and NC300 (see Fig. 10d)." (p.13, Fig. 10)

**Internal evidence.** Fig. 10 shows each particle beside the model of its own shape. Models c and d could serve as each other's unmatched control, but the text makes no such comparison, gives no measure, and the two look alike on most facets. Potential and imposed strain of c, d are not stated.

**Literature.** Not needed.

**Alternatives.** A generic Winterbottom shape might agree as well.

**Standard practice.** Show the comparison model (checklist P-3, P-5).

**Strongest reading.** The matched-shape models resemble the data on several facets.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10
- **Would settle it:** Residuals of each measured map against both 200 nm models.
- **Summary:** No comparison shows that the matched faceting fits better than another.

### C-17: What governs the strain

**Claim (verbatim).** "we show that the 3D strain distribution is governed by the relaxation of free surfaces toward the equilibrium crystal shape, together with interfacial strain arising from thermal mismatch during sample preparation." (Abstract)

**Internal evidence.** The models show that relaxation and an imposed in-plane strain both shape the fields. No expansion coefficients, temperature step or mismatch estimate appears; the imposed strain is chosen to match, with sign compressive for Pt and tensile for Au. Molecular statics at 0 K keeps the facet geometry fixed, so it does not show relaxation "toward the equilibrium crystal shape".

**Literature.** The earlier study states that cooling from 1100 °C induces a thermoelastic interface strain partly relaxed by dislocations, without computing it either [C-002].

**Alternatives.** Lattice (epitaxial) misfit with interface dislocations, adsorbates, and point defects could produce an interface strain. For Pt on c-plane sapphire the two expansion coefficients are, to my recollection, close, so the size and even sign of a mismatch strain need a calculation (hypothesis, not used for the verdict).

**Standard practice.** Compare the fitted strain with (α_film − α_substrate)ΔT and its sign, for each metal (checklist P-3).

**Strongest reading.** In these models the fields are set by surface relaxation at the given shape plus a base constraint; the physical origin of the constraint is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 8; p.10
- **Would settle it:** A thermal-mismatch estimate for both metals, or BCDI of one particle at several temperatures.
- **Summary:** Surface relaxation and an imposed base strain matter in the models; thermal mismatch is never calculated.

### C-18: Au best agreement with substrate

**Claim (verbatim).** "Similarly to the NC300 and NC650 particles, the best agreement with the experimental data is obtained when the NC is constrained by an underlying substrate (Fig. 9f)." (p.12, Fig. 9)

**Internal evidence.** Fig. 9a has a 0.007 Å^-1 scale bar and the models 0.05 Å^-1, a ratio that matches the size ratio; c, d and f are hard to rank by eye. Unrelaxed and free-surface models are clearly worse.

**Literature.** Not needed.

**Alternatives.** The 50 nm free-standing model (c) may do as well.

**Standard practice.** A reciprocal-space residual (checklist P-5).

**Strongest reading.** A relaxed model with a substrate constraint is consistent with the measured pattern.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Would settle it:** R-factor of each model against the data on rescaled q.
- **Summary:** Panels c, d and f look similar; no measure of agreement is given.

## Group C summary

- Verdicts: 2 Supported, 13 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-07, C-09, C-14
- Registry changes made in this phase: none
