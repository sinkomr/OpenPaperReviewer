# Group F: Cross-scale link and significance

### F-01: A multiscale framework connecting deposition conditions to device function

**Claim (verbatim).** "we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality" (Abstract, p. 2; Sec. IV p. 18)

**Internal evidence.** The paper contains four pieces of work, each real: a statistical analysis of about 50,000 I-V curves from 50 wafers giving class yields against eight process parameters (Group B); a device model that reproduces the normalized shapes of the class centroids (A-04); a plasma simulation of one deposition condition (Group D); and an MD map of defect counts against composition and ion dose (Group E). Fig. 3 draws arrows between them. The claim is that they are connected. The connections, taken one at a time: (1) Device function to defect state: the vacancy values are chosen per class, not inferred (C-01), and the resulting map is the yields re-encoded (C-07). (2) Deposition conditions to growth conditions: one plasma condition was simulated; the quantities that the experiment varies and that Fig. 5 and Fig. 6b resolve (two powers, three deposition times) were not simulated, so the forward model makes no statement about them (F-08); its composition output is unvalidated and its rate is off by a factor of ten (D-01, D-03). (3) Growth conditions to defects: the MD map exists, at an ion energy above the simulated one (E-08). (4) Forward to reverse: the only comparison is an overlap of ranges; along the simulated radial path the MD defect counts are flat while the reverse map rises three- to ninefold (E-03, F-04). No quantity is passed through the whole chain to predict something that was then compared with data: there is no predicted yield curve, no predicted class for a held-out wafer, and no measured film property (composition, thickness, defect density) at any point of the chain (P-12).

**Literature.** The individual links were measured against the device-study and plasma benchmarks in Groups C and D [C-012], [C-013]. The companion device-model paper [C-001] and the present paper cite each other for the vacancy trend.

**Alternatives.** The same four analyses joined only by a shared qualitative picture: both the simulated oxygen content and the measured fraction of insulating devices fall towards the wafer edge. A common direction along one coordinate is weak evidence of a causal chain, because many film properties vary monotonically with radius in a sputtering system (F-03).

**Standard practice.** A cross-scale framework is normally shown by passing outputs of one level as inputs to the next and testing the end result against data not used to build it (P-12, P-13). The claim needs at least one such closed test.

**Strongest reading.** The paper assembles a statistical description of device classes, a device model, a plasma model and an atomistic model for the same device system, and proposes how they could be linked. The statistical description stands on its own (A-05, B-01, B-06). The links that would make it a framework connecting deposition conditions to function are proposed, not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01, C-07, D-01, E-03
- **Basis:** paper: Fig. 3; Fig. 5; Fig. 6b; Fig. 7; Fig. 8a; Sec. II C p. 13-14; C-001
- **Would settle it:** One closed test: class yields against radius predicted from the plasma and MD outputs through the device model for a wafer not used in setting any parameter, compared with that wafer's measured yields.
- **Summary:** Four separate analyses of the same devices are presented; the links between them are chosen, untested or flat where the data rise, so the connection is proposed, not established.

### F-02: Probabilistic cascade instead of a deterministic mapping

**Claim (verbatim).** "we show that device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence" (Abstract, p. 2; Sec. III p. 16; Sec. IV p. 18)

**Internal evidence.** The first half is the content of B-06 and is supported: the recorded process conditions set class probabilities, not the class of a device. The second half names where the randomness arises: in defect formation, in defect-state evolution and in regime emergence. The paper observes randomness at one level only, the class of a device. The plasma and MD models are run as deterministic maps of mean quantities (composition, flux, mean defect densities; Fig. 7, Fig. 8); neither yields a distribution of local defect states, and the device model is given one parameter set per class. No step shows how a distribution at one level produces the class probabilities at the next. Defect states are not measured at any level.

**Literature.** The cited reviews on stochastic switching were not opened; the claim is about this paper's own demonstration.

**Alternatives.** Class probabilities set by unrecorded but deterministic differences between devices (B-03), or by film thickness and Cu dose (C-08, F-03), without any stochastic defect cascade. Nothing in the paper separates these from the claimed cascade.

**Standard practice.** A cascade is shown by propagating distributions from level to level and comparing the predicted class probabilities with those observed (P-12, P-13).

**Strongest reading.** Device behaviour is not fixed by the recorded process conditions; these shift the probabilities of the response classes. That the probabilities arise from a cascade through defect formation and defect-state evolution is the paper's interpretation, not something it shows.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 5; Fig. S2; Fig. 7; Fig. 8; Sec. II B p. 9
- **Would settle it:** Distributions of local growth conditions and defect states propagated through the device model to predicted class probabilities, compared with Fig. 5.
- **Summary:** The absence of a deterministic mapping from recorded conditions is shown; the cascade through defect formation and evolution is interpretation, since randomness is observed only at the class level.

### F-03: Wafer position acts through stoichiometry and ion-ratio gradients

**Claim (verbatim).** "wafer position emerges as the dominant source of systematic variability through plasma-induced gradients in SiOx stoichiometry and the" (Sec. IV, p. 18; the sentence ends with the ion-to-deposited-particle ratio, power and deposition time; also Sec. III p. 16)

**Internal evidence.** That wafer position is the dominant recorded source of systematic variability is supported (B-01). The mechanism, "through plasma-induced gradients" in composition and ion ratio, rests on the plasma simulation (D-01, D-02) and on nothing else: no composition, ion flux or film property was measured against radius. The paper's own data contain one test of a composition mechanism and it is negative: the oxygen fraction of the process gas, varied fivefold, has no visible effect on the class yields (B-07).

**Literature.** For the same device stack, the abstract of Ref. [30] reports that an off-centre deposition created "a thickness gradient of SiOx and Cu on a 4 inch wafer" and concludes: "The findings highlight the importance of SiOx and Cu thickness in determining switching behavior" [C-002]. Ref. [32]'s parametric study finds that oxide thickness changes the response type [C-001].

**Alternatives.** (a) Radial non-uniformity of the SiOx thickness: sputter deposition from a finite target at 7 cm onto a 100 mm wafer is not uniform, and the paper gives no thickness profile. (b) Radial non-uniformity of the Cu dose, deposited for only 1.3-1.9 s. (c) Radial variation of the TiN electrodes or the evaporated passivation. Each would produce a class mix that depends mainly on radius; prior work on this stack names (a) and (b) as controlling the switching. Nothing in the paper excludes any of them (P-8).

**Standard practice.** Thickness and composition profiles across the wafer, which are routine measurements (P-12). The attribution needs them.

**Strongest reading.** Wafer position is the dominant recorded source of systematic variability. Its mechanism is open: simulated composition and ion-flux gradients are one candidate, thickness and Cu-dose gradients are others.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 9; Fig. 7; Sec. V A p. 20; Sec. V B p. 25; C-001; C-002
- **Would settle it:** Radial profiles of SiOx thickness, composition and Cu dose on the measured wafers, and the class yields compared at equal thickness.
- **Summary:** Position is the dominant recorded variable, but its attribution to composition and ion-ratio gradients rests on an unvalidated simulation, with thickness and Cu-dose gradients not excluded.

### F-04: MD transition as the physical origin of the reconstructed landscape

**Claim (verbatim).** "Atomistic simulations reveal a stoichiometry-dependent transition between distinct material-response regimes, providing a physical origin for the reconstructed" (Sec. IV, p. 18; the sentence ends "defect-state landscape"; also Sec. II C p. 15)

**Internal evidence.** The first half is judged in E-04; this entry judges "providing a physical origin". The landscape to be explained is Fig. 6b: low and similar values inside about 20 mm, a rise by a factor of 3-9 to the edge, stronger at 125 W than at 200 W and weaker at longer deposition time. The forward results are a simulated composition falling from 1.7 to 1.25 (D-01) and an MD crossover near x ≈ 1.7 (E-04). Along the simulated radial path (E-03) the MD vacancy count is 0.61-0.73 nm^-3 at the centre and 0.49-0.90 nm^-3 at the edge, with dangling bonds and non-bridging oxygen equally flat. The only MD quantity that changes strongly along the path is the Si-Si to Si-O bond ratio, from below 0.1 to 0.5-0.6, which restates the composition. So the forward chain does not produce the radial rise, and it cannot address power or time, since one plasma condition and one ion energy were simulated. The simulated centre composition, 1.71, lies at the crossover, so the wafer does not span the two regimes.

**Literature.** None beyond E-03.

**Alternatives.** The map's rise is the change in class yields (C-07), which any radially varying film property could cause (F-03).

**Standard practice.** The proposed cause, put through the model, should reproduce the effect (P-12, P-16).

**Strongest reading.** Simulated oxygen content falls and the reconstructed map rises towards the wafer edge. No defect quantity computed by the MD follows the map.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01, E-03
- **Basis:** paper: Fig. 6b; Fig. 7; Fig. 8a; Fig. 8b
- **Would settle it:** The MD defect densities plotted against radius using the simulated growth conditions, for both powers, beside Fig. 6b.
- **Summary:** Along the simulated radial path the MD defect counts are flat, and power and time were not simulated, so the reconstructed landscape is not derived from the atomistic results.

### F-05: Ensemble integration as the explanation of variability

**Claim (verbatim).** "macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices" (Abstract, p. 2; Sec. III p. 17-18)

**Internal evidence.** An argument, not a measurement: devices are said to exceed "plausible defect-correlation lengths by several orders of magnitude" (p. 17); no length is estimated. Not marked headline: the abstract presents it as argued and no result depends on it. Two forms of the argument can be tested. (a) If a device averages over N independent subdomains, device-to-device spread falls as 1/sqrt(N): averaging makes large devices more alike, a 2500 µm^2 device five times more so than a 100 µm^2 one. The paper reports strong variability (B-02). (b) If rare local regions dominate (p. 17: "Localized high-defect regions may further bias global device behavior"), the chance of a device containing one is 1 - exp(-pA). An 8 % resistive fraction at the smallest area gives pA = 0.083, hence 1 - exp(-2.08) = 88 % at 25 times the area. Fig. 9 shows a maximum yield change with area of about 0.8 points.

**Literature.** The one length scale of heterogeneity that could be found is the Cu-particle density of about 0.30 µm^-2 in Ref. [32] [C-001]: a spacing of 1.8 µm, against which device sides of 10-50 µm are larger by a factor of 5-27. For atomic-scale defect correlations (nanometres) the paper's "several orders of magnitude" would hold, but N in (a) is then so large that averaging leaves almost no spread between devices. Ref. [31]'s abstract describes a "parallel conduction ensemble" of Cu-particle pathways [C-003]: conduction within a device, not variability between devices.

**Alternatives.** Variability set at whole-device scale (thickness, Cu dose, contacts), independent of area as observed.

**Standard practice.** Variability against device area (P-24).

**Strongest reading.** Devices contain many Cu particles and local configurations; that this explains the variability is not shown, and both simple forms of the argument predict area dependences absent from Fig. 9.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 17-18; Fig. 9; Fig. S2; C-001
- **Would settle it:** The spread of class labels, and of low-voltage current, among neighbouring devices as a function of device area.
- **Summary:** Averaging over many subdomains reduces device-to-device spread and rare-region dominance predicts strong area scaling; the paper reports neither.

### F-06: Smaller devices expected to be more deterministic

**Claim (verbatim).** "Large-area devices therefore naturally exhibit probabilistic multifunctionality, whereas scaling toward smaller active volumes is expected to reduce ensemble averaging and promote more deterministic functional specialization." (Sec. III, p. 18)

**Internal evidence.** A prediction that follows from F-05; nothing in the paper tests it. The smallest devices studied (100 µm^2) show the same class mix as the largest (Fig. 9). Less averaging means each device samples fewer local configurations, which would make devices differ more from one another, not less; "deterministic" would apply only if a small device could be placed on a known configuration.

**Literature.** None opened.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable to a forecast.

**Strongest reading.** An untested expectation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-05
- **Basis:** paper: Sec. III p. 18; Fig. 9
- **Would settle it:** Class statistics for devices well below 100 µm^2.
- **Summary:** An untested forecast resting on the ensemble argument; the area range studied shows no trend towards specialization.

### F-07: A framework for understanding and controlling variability

**Claim (verbatim).** "These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design and establish a physically grounded framework for understanding and controlling functional variability" (Abstract, p. 2; Sec. IV p. 19)

**Internal evidence.** For understanding: the statistical result that conditions set class probabilities (B-06), with radial position dominant (B-01), is a real contribution to understanding these devices. For controlling: no experiment in the paper uses the framework to choose a condition and obtain a predicted class mix, and no prediction is tested on wafers left out of the analysis (P-6). The yields of Fig. 5 do give an empirical guide (for instance, more capacitive devices at the centre at 200 W), which is process optimization by observed statistics and does not need the physical framework. The "physically grounded" part rests on F-01.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** A claim of control is normally backed by a designed run that hits a predicted outcome (P-13).

**Strongest reading.** The paper gives an empirical, probabilistic map from recorded process settings to class yields that can guide process choices; a physically grounded means of control is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Fig. 5; Sec. IV p. 18-19
- **Would settle it:** A wafer made at a setting chosen from the framework, with predicted and measured class yields.
- **Summary:** The probabilistic yield map aids understanding and process choice; control through the physical framework is not demonstrated by any designed or held-out test.

### F-08: Power regulates where the defect-state transition develops

**Claim (verbatim).** "power regulates where and how strongly the defect-state transition develops, with lower power enabling earlier and more pronounced radial defect amplification" (Sec. III, p. 16)

**Internal evidence.** The pattern is the one in the constructed map (C-06): about 1.7-1.9 times higher edge values at 125 W than at 200 W. The sentence places it "within this framework", that is, as an effect of power on the plasma-defined growth conditions and the MD transition. The plasma simulation was run at a single condition (Fig. 7 caption) and the MD at a single ion energy, so the forward models contain no power dependence at all. Which sputter power the simulated Vrf = 250 V represents is not stated.

**Literature.** None.

**Alternatives.** Power changes deposition rate, and with it film thickness at fixed time; that alone could shift the class mix (C-08).

**Standard practice.** A second simulated power (P-12).

**Strongest reading.** The reconstructed map differs between the two powers; why is not addressed by any model in the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b; Fig. 7 caption; Sec. V C p. 27, 29
- **Would settle it:** Plasma simulations at the 125 W and 200 W conditions, carried through the MD map.
- **Summary:** The map differs between the two powers, but only one plasma condition was simulated, so no model in the paper explains a power effect.

## Group F summary

- Verdicts: 0 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
