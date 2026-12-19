# Group E: Cross-scale integration and mechanism

### E-01: plasma non-uniformity as the cause of the radial effect

**Claim (verbatim).** "wafer-scale plasma non-uniformity defines the dominant axis of device variability by spatially modulating local a-SiOx stoichiometry and the ion-to-deposited-particle ratio across the substrate." (Section III, p. 16; Section IV, p. 18)

**Internal evidence.** What is shown: (i) the regime yields depend mostly on r_wafer (B-07); (ii) a simulation at one condition gives a composition and an Ar⁺ flux that fall beyond about 20 mm (Fig. 7); (iii) the onset radius of the simulated fall (≈ 20 mm) is close to the onset of the rise in ⟨n_VO⟩ at 125 W (≈ 20 mm; C-09). What is not shown: any measured composition, flux, energy, film stress or thickness profile on these wafers; the radial profile of Γ_Si and so of the "ion-to-deposited-particle ratio" (D-04); any simulation at a second power, O₂ fraction or deposition time. The paper's own data are in tension with a stoichiometry mechanism: the simulation at 5 % O₂ (inside the 5–25 % window explored) already gives a strongly sub-stoichiometric film (x = 1.25–1.7), so a mechanism driven by x(r) would be expected to respond to a five-fold change of the O₂ fraction; Fig. 9 and Table II show no response (B-08). The authors explain the insensitivity by a "poisoned-mode" window (p. 25); my inference, from general knowledge of reactive sputtering and not from a source opened here (C-014 is record only), is that a poisoned mode would give x near 2 at 5 % O₂, not 1.7 to 1.25, so the explanation and the simulation sit uneasily together. The simulated x(r) rests on a Si flux that is about ten times low (D-02, D-03). The onset radii in the experiment depend on power (≈ 20 mm at 125 W, ≈ 35 mm at 200 W, C-09), and the simulation is at one condition, so this part of the picture is not predicted. The step at 20 mm in the simulated flux and energy (Fig. 7b,c) is not explained.

**Literature.** C-003 (abstract): in NbOx double-barrier devices, plasma parameters were correlated with I–V characteristics and with the oxidation state of the layers by TEM; that is a measured link, which the present paper does not have for SiOx/Cu. C-007 (abstract): the same stack's response depends on Cu and oxide thickness, which both vary across a wafer in a deposition.

**Alternatives.** Any cause that varies with radius: the Cu sputter step (a separate target and geometry, sub-monolayer so very sensitive), the TiN depositions, thickness of each SiOx layer, substrate temperature, lithography and etching (devices exist only inside an octagon, Fig. S2, so r > 37 mm is reached at the corners), the thermal history after deposition. The paper says that effects of the underlying layers are "implicitly contained in the reverse-engineering approach" (p. 28), which means they cannot be separated.

**Standard practice.** P-6, P-8, P-12, P-13, P-31, P-33: a causal attribution to one process step needs that step varied alone, a measured composition or flux profile, or a prediction tested at another condition.

**Strongest reading.** Regime yields vary mostly with radius (B-07), and a simulation of the SiOx plasma step at one condition predicts radial gradients in composition and Ar⁺ flux whose onset (≈ 20 mm) is close to that of the reconstructed landscape at 125 W. That the gradients cause the yield pattern is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 7, Fig. 9, Table II, pp. 12–13, 25, 28; C-003; C-007
- **Would settle it:** a measured radial profile of SiOx composition (for example XPS, RBS or ellipsometry) on a wafer with the yield map, or wafers in which only the SiOx step is varied across the same radial positions.
- **Summary:** A radial effect and a simulated radial gradient coincide qualitatively; the cause is not tested, and the gas-ratio data are in tension with a stoichiometry mechanism.

### E-02: power regulates the onset and severity

**Claim (verbatim).** "power regulates where and how strongly the defect-state transition develops, with lower power enabling earlier and more pronounced radial defect amplification, whereas higher power shifts its onset outward and suppresses its severity." (Section III, p. 16)

**Internal evidence.** The dependence on power is the experimental one of Fig. 6b (C-09). No simulation was run at a second power, so the forward model does not predict it. In the paper the explanation of the power dependence is not developed beyond the statement (the paper does not discuss how sputtering power would alter the ion flux, energy or stoichiometry profile). The experimental dependence is based on two main powers, with a smoothing of ± 16 W (BW 0.16 on a 100–200 W range) and no uncertainty (B-09).

**Literature.** None cited.

**Alternatives.** Other variables that co-vary with power across the three years of runs.

**Standard practice.** P-31, P-33.

**Strongest reading.** In the yield-derived landscape the radius at which ⟨n_VO⟩ begins to rise is smaller, and the edge value higher, at 125 W than at 200 W. The cause is not modelled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: Fig. 6b, pp. 11, 16
- **Would settle it:** a simulation at 200 W against 125 W, compared with measured composition.
- **Summary:** The power dependence is empirical; the causal reading "regulates" is not modelled.

### E-03: growth regimes define the landscape that governs Cu redistribution

**Claim (verbatim).** "These growth-induced atomistic regimes subsequently define the effective defect-state landscape governing copper redistribution within the SiOx matrix." (Section III, pp. 16–17)

**Internal evidence.** The sentence joins the MD regimes of Section II C (an ion-bombarded a-SiOx model, without Cu) to Cu movement after deposition. No simulation or measurement in the paper contains Cu in the MD, and no Cu quantity is measured (C-07). The next paragraph adds "although the underlying atomistic transport mechanisms remain to be resolved" (p. 17). The evidence cited is [45], a DFT study of Cu in stoichiometric a-SiO₂ whose abstract reports a wide distribution of Cu formation and migration energies depending on the amorphous structure (C-006), and [31], whose abstract describes thermal evolution into Cu pancakes (C-002). Both support that Cu behaviour depends on the matrix and on temperature and time; neither links Cu to a vacancy or ion-bombardment regime.

**Literature.** C-006, C-002 (as above); C-001 (Cu is a time-dependent post-deposition process: "capacitive-like characteristics immediately after room-temperature deposition" and pancake formation upon annealing).

**Alternatives.** Thermal diffusion of Cu in the as-grown matrix, independent of ion-bombardment defects.

**Standard practice.** P-8, P-12, P-13.

**Strongest reading.** Cu behaviour in amorphous silica depends on the local structure, and Cu evolves after deposition into pancakes; a connection to the simulated growth regimes is a proposal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-07, D-09
- **Basis:** paper: pp. 16–17, Section II C; C-006; C-002; C-001
- **Would settle it:** Cu distribution measured on devices from regions of different simulated composition, or MD/DFT with Cu in the same structures.
- **Summary:** No Cu appears in the MD and none is measured; the cited works support only a general matrix dependence.

### E-04: a "self-limiting redistribution"

**Claim (verbatim).** "The observed saturated exponential coupling between this effective defect state and copper density suggests a defect-enabled but self-limiting redistribution process" (Section III, p. 17)

**Check.** The saturation is the plateau that the companion paper sets by assumption (C-03; C-001) in a parameter table, so it is not an observation of Cu behaviour. The inference to a "self-limiting redistribution process" has no support other than that plateau. [45] (C-006) gives no uptake limit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 6a, p. 17; C-001; C-006
- **Would settle it:** Cu content against vacancy-related measures in devices.
- **Summary:** The saturation is an input assumption, so it cannot indicate a self-limiting process.

### E-05: device size against correlation lengths

**Claim (verbatim).** "the lateral dimensions of the investigated devices exceed plausible defect-correlation lengths by several orders of magnitude"

**Check.** Devices of 100–2500 µm² have lateral sizes of 10–50 µm. The paper gives no correlation length and no reference. For the scale of Cu pancakes, "of the order of 100 nm" (p. 4, citing [31]), the ratio is 100–500, which is two to 2.7 decades; for atomic-scale defects it is about four. "Several" holds for nm-scale defects and is two to three for the Cu pancakes. A correlation length that governs the regime (for instance a smooth thickness or composition field over millimetres) would be larger than either and is not considered.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 17; Methods p. 20
- **Would settle it:** the correlation length of the property in question (conductance or barrier height) from local probing.
- **Summary:** Devices are 2–4 decades larger than defect or pancake scales; which correlation length matters is unspecified.

### E-06: ensemble integration over heterogeneous subdomains

**Claim (verbatim).** "macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices." (Abstract, p. 2; Section III, p. 17)

**Internal evidence.** The argument is that devices exceed defect-correlation lengths (E-05), so they are "better understood as ensemble-integrated responses of heterogeneous local subdomains", and that shifts in the "statistical occupation of local states" lead to the capacitive, memristive and resistive classes. No spatially resolved measurement (conductive AFM, local probing) or area-scaling of variance is shown. The one area result, Fig. 9, gives a yield change of about 1 % over a 25-fold range of area (B-10). I think that result argues against the proposed explanation. If the response of a device integrates N independent subdomains with N proportional to the area, the spread of the device response should narrow with area (as 1/√N), so the class probabilities at fixed position should concentrate with increasing area. A flat dependence over a factor of 25 is what area-independent classes (a single dominant local path, or a wafer-scale determinant) give. The authors' reply is that all studied devices already lie above the correlation scale (E-07), so flatness is expected. That does not explain the class mixture at fixed position: devices that self-average over many independent subdomains would be nearly identical at one position, yet they fall into several classes. The companion paper states that filamentary-type behaviour (three of the seven classes) does not depend on area (C-001, Section 1). Also, the spread at fixed r, P and t is not shown to originate in the devices (B-03). What does support an ensemble picture is the abstract of [31], which describes analog switching in this stack through progressive recruitment of pancake pathways "into a parallel conduction ensemble" (C-002), found with area-scaling analyses; this is for the analog regime and is not used by the paper for this claim (it cites [4], [5], [32], [46]).

**Literature.** C-002 (abstract only) supports ensemble conduction in analog devices of this system; [46] (C-018, record only; not opened; its record title concerns observing a conductive filament) is cited by the paper for the localized nature of filaments, which is a different picture.

**Alternatives.** (i) Localized conduction paths in a smooth, position-dependent matrix; (ii) hidden deterministic variables (B-03); (iii) a few dominant subdomains (a parallel sum is dominated by the most conductive paths, which is not an average).

**Standard practice.** P-6, P-8, P-12, P-13: an area-scaling analysis of the within-wafer variance, or a local probe measurement, is the usual test.

**Strongest reading.** For analog switching in this stack, an independent study (abstract level) describes a parallel ensemble of Cu-pancake pathways. For the paper's claim, that this ensemble integration explains the variability of large devices, no test is shown and the one area result does not favour it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Fig. 9, pp. 17–18; C-002; C-001 (Section 1)
- **Would settle it:** the variance of the regime class and of the current across devices at one wafer position as a function of device area, or conductive-AFM maps of a device.
- **Summary:** An ensemble picture is supported for analog devices at abstract level; it is not tested as the explanation of the variability, and the flat area dependence is not what averaging predicts.

### E-07: weak area dependence and correlation scales

**Claim (verbatim).** "suggests that even the smallest studied geometries remain above characteristic defect-correlation scales [31]."

**Check.** Weak area dependence of the class yields (Fig. 9, B-10) is the premise. As argued in E-06, a flat yield with area is not the prediction of ensemble averaging, and it is equally the pattern of localized, area-independent conduction. The inference from a flat dependence to "above the correlation scale" is therefore not a consequence of the data. The abstract of [31] reports area-scaling analyses (C-002) but nothing is reachable on a correlation length.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-10, E-05
- **Basis:** paper: Fig. 9, p. 18; C-002
- **Would settle it:** area-scaling of the variance across devices.
- **Summary:** A flat area dependence does not tell where the correlation scale lies.

### E-08: how to control the devices

**Claim (verbatim).** "functional control in sputtered SiOx/Cu/SiOx-based systems is best achieved not by targeting individual defect species, but by tuning the distribution of accessible defect-topology configurations across scales."

**Check.** A recommendation compared with an alternative ("targeting individual defect species") that the paper does not test; no process change is made to control the outcome, and the "distribution of accessible defect-topology configurations" is not measured (C-05). The empirical content is that position, power and time shift regime yields (Fig. 5), which the data support (C-09, C-10).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: p. 18
- **Would settle it:** a demonstration that a process change chosen from the model shifts the regime yields as predicted.
- **Summary:** A design principle compared with an untested alternative; no control is demonstrated.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate. (E-01, E-02, E-05, E-06 Partially Supported; E-03, E-04, E-07, E-08 Unsupported.)
- Claims that other groups depend on: E-01, E-06
- Registry changes made in this phase: none
