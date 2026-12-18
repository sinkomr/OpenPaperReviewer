# Group D: Angular scaling and its interpretation

Sources opened: [63] (C-004), [3] (C-003). Sources that could not be opened and are recorded as unverified: [62] (C-007), [8] (C-006) and Kes et al. (C-008).

### D-01: Scaling with an effective field (Eq. 1)

**Check.** Eq. (1), B* = B sqrt(γ^-2 sin²α + cos²α), is the form that [63] (C-004, Eq. 4) also uses and attributes to the scaling approach of [62]. [62] could not be opened (C-007, record only), so the attribution is checked against the authors' use of the same equation in [63], not against [62].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004, C-007
- **Summary:** Eq. (1) is the standard anisotropic scaling form, used the same way in [63]; the original [62] was not opened.

### D-02: Collapse of R(B) onto one curve in B* (headline)

**Claim (verbatim).** "The entire set of magnetoresistivity curves taken at different angles collapses perfectly onto a single master curve and the matching minima appear at the same B ∗" (Sec. II.C, p. 4; Abstract)

**Internal evidence.** Fig. 5b shows seven curves (0° to 80°, 33 K) on top of each other within the line width in the dips and the plateau (between about 150 and 220 nΩ cm), and Fig. 5d does the same for Ic (0° to 75°, 20 K). The dips fall at B* = 0.207 T in all curves that show them (0°, 15°, 30°, 45°, 60°, 75°). Positions from Fig. 5a agree with Bm / cos α: 60° at 0.41 ± 0.02 T against 0.414 T. The collapse is real and tight. Three limits: "perfectly" is not quantified (no residual, no fit); γ = 12 is a fit with no stated uncertainty; and the collapse is governed by the cos α term. For γ = 12 the dip position lies below the pure B cos α position (γ → ∞) by 4.5% at 75° and 9.6% at 80°, and the 75° dip is read at 0.75 ± 0.02 T (D-03). Between 0° and 60° γ = 12 and γ → ∞ differ by 1.0% or less.

**Literature.** [63] (C-004) reports for YBCO that the same scaling "fails partially"; [62] was not opened.

**Alternatives.** Not applicable to the observation; for what it means, see D-03 to D-06. The collapse is at one temperature for R and one for Ic, on one bridge.

**Standard practice.** P-11: robustness to γ and the angle zero. The collapse is shown for one γ and one angle zero only.

**Strongest reading.** The claim as written, as an observation of a tight collapse on one bridge at one temperature for R and one for Ic, using a single fitted γ.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a-d; C-004
- **Summary:** Fig. 5b and 5d show a tight collapse for 0° to 80° (R, 33 K) and 0° to 75° (Ic, 20 K); "perfectly" is unquantified and the collapse is dominated by the cos α factor.

### D-03: γ = 12 and what it combines

**Claim (verbatim).** "An effective anisotropy parameter, γ = 12, which combines layer and CD anisotropies, provided a consistent description of both datasets" (Sec. III, p. 6; Sec. II.C, p. 4)

**Internal evidence.** γ = 12 is the single fit parameter (p. 4), reported without an uncertainty, a fit method or a comparison with other values. How much γ matters is checkable. For a given α, the dip position is B = Bm / sqrt(cos²α + sin²α / γ²) (Eq. 1 with B* = Bm). At α = 75°: 0.763 T for γ = 12; 0.799 T for γ → ∞ (pure B cos α); 0.799 T for γ = 180, the intrinsic value of [3] (A-07). The 75° dips are read at 0.753 T and 0.762 T (mean 0.757 ± 0.01 T, Fig. 5a), and the Ic maximum at 0.750 T (Fig. 5c). A change of 1° in α moves the pure cos α position by 6.5%, more than the 4.5% that γ = 12 contributes, so the angle zero matters. Fig. 4 shows an offset: the 90° extremum is at 91.0 ± 0.3° (R and Ic), and the high-field dips are at 79.0° and 102.5° (± 0.4°) against 78.1° and 101.9° for γ → ∞, i.e. +0.9° and +0.6°; the offset is about +0.8 ± 0.3° (C-06). For γ = 12 the expected dips are 79.05° and 100.95°, which would need offsets of 0.0° and +1.5°, which does not fit one offset (the text, p. 4, says "∼ 79°" and "∼ 101°"; the points of Fig. 4 lie at 79.0° and 102.5°). With the true angle α − 0.8°, the 75° dip is at 0.759 T for γ → ∞ and 0.729 T for γ = 12, against 0.757 T read. Seven readings of dips and Ic maxima at 30° to 75° (Figs. 5a, 5c; assumed 1% uncertainty) are fitted about as well by γ ≳ 15 with an offset of 0.6° to 0.9° (χ² 2 to 3.5) as by γ = 12 with an offset of 0.3° (χ² 5) or with none (χ² 13); γ ≲ 8 is disfavoured (χ² above 16). So the data do not fix γ between about 10 and infinity, and "12" is a choice within that range. The paper does not say whether the angle was corrected in Fig. 5. The phrase "which combines layer and CD anisotropies" is not derived from anything: no model gives γ(eff) from the layer anisotropy (about 180) and the CD array.

**Literature.** [63] (C-004): "It can be modeled by formally increasing γ to infinity in Equation (4), resulting in B∥ = Ba cos α", i.e. the authors' own description of the pure CD matching condition; they obtain γ = 2.1 for YBCO there.

**Alternatives.** γ → ∞ with an angular offset of about 0.8°; γ = 12 with an offset of 0 to 0.3°; a range between. The 75° dips do not pin the angle scale: at one angle the dip position fixes only a combination of γ and α.

**Standard practice.** P-3, P-11, P-28: a fitted parameter with its interval, the angle zero stated, the fit compared with the limiting case.

**Strongest reading.** The scaling holds with B* ≈ B cos α up to 75° with a finite γ of order 10 or more; the value 12 is not separated from larger ones, and its stated meaning is not derived.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 5a-b; C-003; C-004
- **Would settle it:** the fit of γ with its uncertainty and the angle zero from the Ic maximum and the 90° extremum, plus the same scaling on an unpatterned or off-matching bridge.
- **Severity note (Phase 7):** was Major. The conclusion the paper draws from γ, that the dynamics follow the field component along the defects (Sec. II.C, p. 4: "using γ = 12 as a fit parameter"; "it implies that the vortex dynamics and pinning are predominantly determined by the field component aligned with the columnar defects"; Sec. III), holds for any γ above about 10 and for γ → ∞, and the collapse (D-02) and D-04 stand. What changes is a missing interval for γ and the gloss "which combines layer and CD anisotropies": a caveat and a correction, after which every conclusion stands.
- **Summary:** γ = 12 shifts the 75° dip by 4.5% against 6.5% per degree of angle error (Fig. 4 shows about +0.8°); the readings fit γ ≳ 15 as well as 12, and the "combined anisotropy" reading is not derived.

### D-04: Confinement of pancake vortices along the tracks (headline)

**Claim (verbatim).** "indicating strong confinement of pancake vortices along irradiation-induced tracks" (Abstract; Sec. III; Sec. II.C: "the majority of pancake vortices assemble themselves commensurately along the CDs")

**Internal evidence.** What shows it is the persistence of the matching state under tilt, more than the collapse itself. In Fig. 5a the dips remain at Bm / cos α out to 75° (0.75 ± 0.02 T) with a depth that falls only from about 60 to about 100 nΩ cm against a plateau of about 200. In Fig. 5c the Ic maximum at the matching c-axis component drops from 3.4 to about 3.0 mA between 0° and 75°, a fall of 12 ± 4%, at 20 K; Fig. 4b shows Ic(Bm) at α = 0 equal to 77% of the intrinsic peak. At B = 0.75 T and 75° the in-plane component is 0.72 T, so the state is pinned with a large in-plane field present. A matching minimum needs a vortex lattice that is commensurate with the CD lattice and pinned on it, so in this state the pancakes in each layer sit on the CD sites. That is confinement "of pancake vortices along irradiation-induced tracks" in the sense that the c-axis positions are those of the tracks. The claim as a statement about the vortex state is then reasonable, and the further reading that vortex lines are straight along c while the in-plane field is carried by Josephson segments is not tested: a straight stack tilted at 75° shifts 1.54 nm × tan 75° = 5.7 nm per layer and 180 nm across 32 layers, more than the lattice constant (Q-10, P-12).

**Literature.** [63] (C-004) gives the same reading for YBCO ("magnetic flux is trapped predominantly within the CDs even when an oblique magnetic field is applied") from similar data; the present data are one bridge and one temperature for R and one for Ic. The generic B cos α scaling of dissipation in highly anisotropic layered films (Kes et al., C-008; Raffy et al. [8], C-006) is unverified here (could not be opened), so it is not used against the claim.

**Alternatives.** Layer-by-layer matching of decoupled pancake lattices to the CD array, which is the same statement at the level of pancakes in each layer; thermal averaging at 33 K; matching of the density only, which is geometric and fixes the field but not the vortex orientation. A pure B cos α dependence of the matching field does not by itself distinguish these.

**Standard practice.** P-12, P-13: R and Ic, two measurements, support it (E-05). The tier-3 evidence would include a tilt-sensitive probe or an unpatterned reference; neither is shown, and one bridge is used.

**Strongest reading.** Commensurate, pinned states of the pancake lattice persist to at least 75° of tilt, with the Ic maximum reduced by about 12%, so that pancakes in each layer are located at the CD sites. The word "strong" is relative to the intrinsic pinning (C-05) and is not otherwise scaled.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 5a, 5c
- **Summary:** Matching dips persist to 75° with the Ic maximum down about 12%; that places pancakes at the CD sites in each layer, with straight-line alignment untested.

### D-05: Additional extrinsic anisotropy

**Claim (verbatim).** "This scaling behavior indicates that the CDA introduces an additional extrinsic anisotropy into the system, apart from the intrinsic one defined by the layered structure of Bi-2212." (Sec. II.C, p. 4)

**Internal evidence.** The scaling parameter γ = 12 is smaller than the intrinsic γ of about 180 (A-07), so it describes a weaker anisotropy than the layers do, not an additional one. What the CD array adds is a preferred axis (the c axis) for the matching condition, which is the γ → ∞ limit [63] describes. The step from a scaling with B* that holds with γ = 12 to "an additional extrinsic anisotropy" is not made with any calculation, and D-03 shows that the value of γ is not determined.

**Alternatives.** The scaling follows from the matching condition B∥ = B cos α (C-004), without any additional anisotropy parameter.

**Standard practice.** P-8, P-28.

**Strongest reading.** The array selects the c axis for the matching condition.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Sec. II.C p. 4; C-003; C-004
- **Would settle it:** a model or fit that separates a layer anisotropy from a CD contribution, with the γ interval.
- **Summary:** A γ of 12 is below the intrinsic 180, so it is not "additional"; the array fixes the matching condition to the c component, which the paper does not need an extra anisotropy for.

### D-06: Dynamics set by the field component along the defects

**Check.** In Fig. 5a-b and 5c-d the curves collapse in B* ≈ B cos α for 0° to 75° or 80° over the whole field window, so dissipation and critical current at these fields are controlled by the c-axis component, as the paper writes. The statement is empirical and holds for the data shown (one bridge; R at 33 K, Ic at 20 K). The paper's wording "Since γ enters Eq. (1) squared, it implies" is a restatement of the large value of γ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** R and Ic follow B cos α in the window shown (0° to 75° or 80°), which is what "controlled by the magnetic-field component parallel to the columnar defects" says.

### D-07: Contrast with YBCO

**Check.** [63] (C-004): "An attempt to scale the data to B* using Equation (4) fails partially ... the highfield data Ba > B2 appear to converge" and "the scaled positions of the matching minima remain in place even at large angles α ≤ 70°". That agrees with "only the positions of the matching dips scale, while the overall shapes ... do not collapse as perfectly". The two measurements differ in temperature (84.5 K in [63] against 33 K here), thickness, pitch and material, which the paper's "surprisingly" does not take into account, but the factual statement about [63] stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** [63] reports partial failure of the B* collapse in YBCO and aligned matching positions, as stated.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (D-03, D-04, E-05), D-03 (D-05)
- Registry changes made in this phase: none
