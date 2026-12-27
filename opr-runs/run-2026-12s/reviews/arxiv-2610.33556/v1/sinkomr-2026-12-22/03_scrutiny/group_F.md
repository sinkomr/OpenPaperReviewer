# Group F: Mechanism and conclusions

### F-01: Decoupling from processing influences
**Check.** Gas atomization with annealing avoids grinding damage, a real design advantage. It does not remove all processing effects: the paper reports size-dependent (224) broadening that it links to internal stress (p. 7), and single particles are glued with varnish. These are not examined (P-5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2; paper: p. 7
- **Would settle it:** Restate as avoiding milling-induced defects.
- **Summary:** Avoids grinding damage, not every size-correlated processing effect.

### F-02: Size and crystallinity contributions disentangled

**Claim (verbatim).** "the individual contributions of particle size and crystallinity to the transformation characteristics were disentangled." (Sec. 5, p. 15)

**Internal evidence.** Grain size is roughly fixed (13-19 µm above 20 µm), so grains per particle scales roughly as the cube of d/g. Particle volume, surface-to-volume ratio and grain number therefore change together. No set of particles of equal size and different grain number, or equal grain number and different size, is reported; the measured particles have no grain counts.

**Literature.** The paper cites size-dependent hysteresis in particles it describes as single crystals (Zhang et al., p. 15) [C-001] and thin-film hysteresis that depends on thickness, not grain size [C-004]; both show that size can act without a change of grain number.

**Alternatives.** Surface area, number of potent nuclei per volume, and elastic constraint all vary with size in the same direction.

**Standard practice.** A comparison separating the two variables is what the word "disentangled" requires (P-4).

**Strongest reading.** Trends of both particle size and grain content with transformation behaviour are documented. Grain size was roughly constant across the coarser fractions, and single-particle measurements separate the intrinsic particle behaviour from powder-ensemble broadening; neither separates particle size from grain number.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: Table S1; paper: Fig. 8; C-001; C-004
- **Would settle it:** Vary grain size at fixed particle size (different anneals) and measure the same particles by EBSD and magnetometry.
- **Summary:** The two variables are confounded in this design.

### F-03: Size dependence primarily governed by the crystallinity transition

**Claim (verbatim).** "these results demonstrate that the size dependence of the FOMST in Ni-Mn-Sn is primarily governed by the transition from polycrystalline to single-crystalline particles" (Sec. 5, p. 16; Abstract)

**Internal evidence.** The change from multi-grain to few-grain particles overlaps the size range where widths collapse, which is suggestive. Hysteresis also varies over 40-127 µm (17 to about 24 K), where grain number changes too, so this range does not discriminate between size and grain number; jump-like particles up to 54 µm may be single-grain, as the paper suggests (p. 10), but were not checked. The paper also states that particle size alone does not fix the pathway and that nucleation and friction contributions cannot be separated (p. 13).

**Literature.** Size effects not tied to grain size are in the cited literature: thin-film hysteresis follows thickness, attributed to film/substrate friction [C-004], and particle hysteresis in [C-001], whose particles the paper describes as single crystals (p. 15; the abstract does not say so). Chen and Schuh found size effects in bamboo-grained microwires and listed several possible origins [C-005].

**Alternatives.** Volume scaling of the number of potent nucleation sites; surface pinning; elastic constraint release at free surfaces. None is excluded.

**Standard practice.** A causal "primarily" needs a control that changes grain number at fixed size (P-4, P-5).

**Strongest reading.** The size dependence coincides with, and is plausibly partly caused by, the change in grain content.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: p. 13; C-001; C-004
- **Would settle it:** As F-02.
- **Summary:** Correlation is shown; primacy of the grain transition over other size effects is not.

### F-04: Grain boundaries as barriers

**Claim (verbatim).** "In polycrystalline particles, multiple grains transform gradually over an extended temperature interval because grain boundaries act as barriers to the progression of transformation." (Abstract)

**Internal evidence.** Multi-grain particles transform over an extended range (Figs. 5a, 8). Fig. S4 shows plates appearing and growing in large particles over about 20 K, but it does not mark grain boundaries, and no front is shown arrested at one. The barrier role is an inference from width versus grain content, which is confounded with size (F-02).

**Literature.** The paper cites Taubel et al. for a bulk alloy where large grains accompanied a sharp transition (p. 13); not opened here. Grain constraint in shape-memory wires is a familiar idea, so the mechanism is plausible.

**Alternatives.** A spread of local nucleation temperatures from many independent sites, composition gradients, or elastic strain accumulation between variants would also broaden a large particle.

**Standard practice.** EBSD registered to in-situ images of the same particle would test arrest at boundaries (P-8).

**Strongest reading.** Multi-grain particles transform gradually, with martensite nucleating at several places.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4; paper: Figs. 5a, 8
- **Would settle it:** Register in-situ microscopy to EBSD maps and show where transformation fronts stop.
- **Summary:** Gradual transformation is shown; boundary blocking is not observed.

### F-05: Single grains lack nucleation sites, raising hysteresis

**Claim (verbatim).** "single-grain particles lack preferred nucleation sites, resulting in larger hysteresis" (Abstract)

**Internal evidence.** Larger hysteresis in small particles is shown (C-14). Site density or potency is not measured. "Lack" also conflicts in wording with Fig. S5, where martensite nucleates at several places in a 12 µm particle before the jump, and with p. 15, which says small particles contain fewer preferential sites.

**Literature.** Zhang et al. attribute size dependence to scarce potent sites and to friction [C-001]; the Lago et al. abstract reports larger, more variable undercooling in smaller volumes [C-002]. Both are consistent with fewer potent sites in smaller volumes; neither abstract gives grain boundaries that role.

**Alternatives.** Surface friction and elastic constraint (E-05); volume statistics of potent defects independent of grains.

**Standard practice.** Undercooling and superheating statistics over many particles of known grain number (P-13).

**Strongest reading.** Small particles have larger hysteresis, plausibly because they hold fewer potent nucleation sites.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b; paper: Fig. S5; paper: p. 13; C-001; C-002
- **Would settle it:** Ms and As statistics against volume for particles with measured grain number.
- **Summary:** Larger hysteresis is shown; absence of sites and the grain link are inferred.

### F-06: Grain boundaries with surface grains as nucleation sites

**Claim (verbatim).** "the presence of grain boundaries, combined with free interfaces of the surface grains, serves as a preferential nucleation site" (Sec. 5, p. 15)

**Internal evidence.** The in-situ observations report nucleation at particle surfaces and edges "rather than at internal defects" (supplement S5). No nucleation at a grain boundary is shown. The discussion says boundaries "may act" as sites (p. 14); the conclusion states it as fact. The sentence is also in tension with F-04's barrier role only in part, since a boundary can both seed and block.

**Literature.** Not supported by any cited measurement.

**Alternatives.** Surface nucleation alone, with more surface grains offering more orientations.

**Standard practice.** Direct imaging of nuclei relative to boundaries (P-7).

**Strongest reading.** Martensite first appears at surfaces and edges of sectioned large particles.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: supplement S5; paper: p. 14; paper: p. 15
- **Would settle it:** EBSD-registered in-situ imaging of first nuclei.
- **Summary:** Nucleation at grain boundaries is not observed.

### F-07: Entropy, Tt and magnetic properties unaffected
**Check.** Δst, Tt and TcA show no trend beyond errors (B-10, C-04). Saturation magnetization was not measured: Fig. S2 gives M at 1 T, and the supplement says M does not saturate (P-9).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2; paper: supplement S3
- **Would settle it:** Say magnetization at 1 T.
- **Summary:** Holds for Δst, Tt, TcA and M at 1 T; "saturation magnetization" was not measured.

### F-08: Trends in powder and single particles
**Check.** Fig. 8 shows the same directions for widths and hysteresis in both.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both data sets show the trends.

### F-09: Sensing outlook
**Check.** A hedged suggestion that follows from the abrupt steps (Figs. 5b, 6); the paper names hysteresis and reproducibility as caveats.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hedged and tied to observations.

## Group F summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
