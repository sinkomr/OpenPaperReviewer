# Phase 3: Group A, Device, method and leakage exclusion

### A-01: Vacuum gap removes all leakage channels

**Claim (verbatim).** "separated from the gate by vacuum, eliminating all leakage-driven channels." (Abstract)

**Internal evidence.** Fig. 1a-b shows a milled slot with a 70 nm gap. That removes conduction through solid directly across the gap. It does not remove cold-electron emission across vacuum, which the paper itself treats as a leakage-driven mechanism (p. 6) and argues against only by estimate (App. B).

**Literature.** Rocci et al. describe a suspended gated nanobridge in which field emission through vacuum is the only remaining direct path, and exclude it by a separate simulation [C-002]. Alegria et al. report quasiparticle injection by emission across vacuum [C-008].

**Alternatives.** Field emission from a milled edge; conduction over Ga-damaged sidewalls and around the slot ends, since wire and gate sit on one membrane; phonons through that membrane. The last two are not tested.

**Standard practice.** An elimination claim needs either a construction that closes every path or a measurement at the sensitivity that matters (P-17).

**Strongest reading.** Suspension removes leakage through solid across the gap; it does not by construction eliminate vacuum emission.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 6; App. B; C-002; C-008
- **Would settle it:** A gate-to-wire current measurement with femtoampere resolution and the wiring background removed, or a counter of single emission events.
- **Summary:** The gap removes a direct solid path between facing electrodes; vacuum field emission, which the paper itself discusses, is not removed by construction.

### A-02: Substrate-mediated channels ruled out

**Claim (verbatim).** "diffusive leakage currents, phonon heating, and quasiparticle injection are geometrically ruled out." (Sec. II, p. 2)

**Internal evidence.** The sentence speaks of substrate-mediated channels. The slot separates the two electrodes, but Fig. 1 shows both on the same 100 nm membrane, continuous around the slot ends. App. B itself allows for part of the gate current flowing through the chip and answers with the shape of Γ(I) (D-06) and the ohmic scaling (A-09), not with geometry. A phonon or surface path of micrometre length therefore exists. Ga+ milling of the cut walls is not characterized.

**Literature.** Ritter et al. find that energy from hot electrons is carried by phonons over micrometre distances and that etching a trench only modifies, not removes, the remote action [C-003]. Their substrate is bulk, not a membrane.

**Alternatives.** Phonons generated wherever a stray current dissipates on the membrane; surface conduction; vacuum emission (quasiparticle injection).

**Standard practice.** A dummy gate or remote-heater control on the same membrane (P-19).

**Strongest reading.** Direct diffusion through solid across the gap is ruled out; phonons through the membrane and injection through vacuum are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a-b; App. B; C-003
- **Would settle it:** Bias a second electrode on the same membrane, far from the wire, at the same current and power and look for a change in Γ.
- **Summary:** The membrane still joins gate and wire around the slot, and injection through vacuum is not excluded by geometry.

### A-03: MoGe excludes intergrain coupling

**Claim (verbatim).** "Because this categorically excludes contributions of intergrain Josephson coupling [13], MoGe has emerged as the material of choice" (Sec. I, p. 1)

**Internal evidence.** No structural characterization of the measured wire is shown; it carries a 4 nm Pt cap and was thinned by Ga+ FIB.

**Literature.** Arutyunov et al. [13] review granular and homogeneous wires; I did not find a statement in the preprint that settles 'categorically' for MoGe [C-013].

**Alternatives.** Ion damage, implantation or local crystallization producing weak links.

**Standard practice.** Transmission microscopy of a co-processed wire.

**Strongest reading.** Amorphous MoGe films are widely used to avoid granularity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. I; App. A
- **Would settle it:** Structural imaging of a co-processed wire.
- **Summary:** Amorphous MoGe is the usual choice, but this film's structure after Pt capping and Ga milling is not characterized.

### A-04: Two transitions

**Check.** The two steps at 7.3 K and 2.8 K are visible in Fig. 1d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** The two steps at 7.3 K and 2.8 K are visible in Fig. 1d.

### A-05: Direct rate measurement

**Check.** Fixed-bias waiting times give the rate without inverting a switching-current histogram.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Fixed-bias waiting times give the rate without inverting a switching-current histogram.

### A-06: Poissonian statistics

**Claim (verbatim).** "All observations are consistent with Poissonian statistics" (Sec. II, p. 3)

**Internal evidence.** No survival curve or goodness-of-fit is shown for any setpoint. All rates rest on this assumption.

**Literature.** Not applicable.

**Alternatives.** Drift or two-state switching of the background (the 0 V curve scatters by a factor of about 5 near 15.6 µA).

**Standard practice.** Survival-probability plots on a log scale at representative setpoints, including the 15-17 V plateaus.

**Strongest reading.** The rates are maximum-likelihood estimates under an assumed exponential waiting time.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** Waiting-time distributions with a goodness-of-fit at several setpoints.
- **Summary:** No waiting-time distribution or test is shown, so the assumption behind every rate is asserted.

### A-07: Rate resolution limit

**Claim (verbatim).** "enables us to resolve escape rates up to ∼ 1 kHz." (App. A, p. 8)

**Internal evidence.** Points in Fig. 2a run up to its axis limit near 1.8 kHz, and extracted marker positions reach 2.8 kHz in Fig. 3a and 3.9 kHz in Fig. 3c, above the stated limit; the 5 V fit includes a 2.8 kHz point 4.5 decades above its neighbour at 0.1 µA lower current. Removing all points above 1 kHz moves my refitted b(5 V) from 0.25 to 0.33 and leaves the trend.

**Literature.** Not applicable.

**Alternatives.** Dead time or filter rise time biasing fast rates.

**Standard practice.** State the correction or cut the points (P-4).

**Strongest reading.** Rates up to about 1 kHz are resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. A; Figs. 2a, 3a, 3c
- **Would settle it:** The dead-time correction used, or fits with a stated upper cut.
- **Summary:** Figures show and fits use points up to about 4 kHz without saying how they were obtained.

### A-08: Gate current excludes emission

**Claim (verbatim).** "Its linear dependence on VG (≈ 0.6 TΩ) excludes field emission across the gap, which would grow by many orders of magnitude over this range." (App. B, pp. 8-9)

**Internal evidence.** The current is linear and, per the paper, mostly in the wiring. It therefore only bounds emission at roughly the picoampere level. Calculation: the rates to be explained at low current are about 0.01-1 per second; one electron per second is 1.6e-19 A, eight orders below 15 pA.

**Literature.** Basset et al. attribute gate-induced switching to electrons at a rate corresponding to femtoamperes [C-001]; Ritter et al. see suppression begin below 1 pA [C-003].

**Alternatives.** A small nonlinear emission current hidden under the linear background.

**Standard practice.** Resolution matched to the event rate (P-17).

**Strongest reading.** Emission currents of order picoamperes or larger are excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. B; C-001; C-003
- **Would settle it:** A guarded measurement that resolves femtoamperes, with the open-line background subtracted.
- **Summary:** A 15-30 pA wiring-dominated current cannot show an emission current thousands of times smaller, which would still be enough to cause switching.

### A-09: Discrete leakage events excluded

**Claim (verbatim).** "Discrete leakage-driven events are likewise excluded: their rate would follow the ohmic gate current" (App. B, p. 9)

**Internal evidence.** The plateaus grow by about a factor of 16 from 15 to 17 V (geometric means over 6-9 µA from extracted points: 0.022 and 0.37 Hz), against 13% for the ohmic current. This shows the events are not a fixed fraction of the wiring current. It says nothing about a separate nonlinear emission current. It also assumes that the chance that one electron triggers switching does not change with its energy, eVG; if that chance rises steeply with VG, even events proportional to a linear current grow much faster than the current.

**Literature.** In Basset et al. the switching events follow a gate leakage measured with femtoampere resolution [C-001].

**Alternatives.** Events drawn from a small emission current growing steeply with VG. A rate independent of bias current over 5-10 µA is what an external event source would give.

**Standard practice.** Correlate the plateau rate with a resolved gate current.

**Strongest reading.** The plateau rate does not follow the measured 15-30 pA current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. B; Fig. 2a; C-001
- **Would settle it:** Measure the plateau rate against a resolved gate-to-wire current.
- **Summary:** The argument assumes the events are drawn from the measured wiring current, which the paper says is not the gate-to-wire current.

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
