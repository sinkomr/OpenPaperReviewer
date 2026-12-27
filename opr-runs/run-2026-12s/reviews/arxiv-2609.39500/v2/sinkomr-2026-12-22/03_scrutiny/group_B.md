# Group B: commensurability

### B-01: H1 antidot peak

**Check.** Fig. 3b shows the outer peak at about ±2 for all six traces (150 to 400 nm period); Fig. 3c peak fields follow Eq. (1) with a = 200 nm (0.8 T at 0.5e12, 1.8 T at 2.25e12). No Θ = 300 nm trace is shown (Methods lists it).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3b, 3c
- **Summary:** Peaks sit at a/Rc about ±2 in every region shown.

### B-02: Resolved H1, H2, H4, H9

**Claim (verbatim).** "Specifically, we resolve higher-order geometric paths corresponding to H1, H2, H4, and H9 configurations across various carrier densities and patterned regions." (§2.2, p.5)

**Internal evidence.** In Fig. 2 (vector trace read directly) maxima are at a/Rc = ±2.0 and broadly at ±0.5 to ±0.7; ±1.2, where H2 is drawn, is a minimum (about 0.81 kOhm), and nothing separate appears near H9. H2 and H9 exist only as components of the inset fit, whose parameters, residuals and field-symmetry constraints are not given. Fig. 3b shows the same two-maximum structure; the 50 nm trace has no inner maxima. §2.2 itself says visibility of a peak is not required for a trajectory family.

**Literature.** Power et al. [C-008] simulate commensurability from states around single antidots and groups, so such families are expected in principle.

**Alternatives.** A smooth background plus two broad maxima describes the data; extra Lorentzians can be absorbed into a background of unknown shape.

**Standard practice.** P-9, P-17, P-20: resolving a family needs a feature in the data.

**Strongest reading.** H1 and an inner broad maximum consistent with multi-antidot (H4-like) orbits.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. 3b
- **Would settle it:** Traces over several densities and regions showing distinct maxima or shoulders at the H2 and H9 fields, or a fit with uncertainties showing those components are required.
- **Summary:** H1 and one broad inner maximum are resolved; H2 sits at a resistance minimum and H9 is not visible.

### B-03: Broadening by multiple orbits

**Claim (verbatim).** "cyclotron orbits with comparable radii that follow multiple classical trajectories, resulting in broadened resistance peaks beyond the conventional single-orbit picture." (Abstract)

**Internal evidence.** Widths come from an empirical Lorentzian decomposition the paper calls an approximation. No single-orbit prediction of width is given, so 'beyond' it is not quantified. No trajectory calculation is shown.

**Literature.** [C-008] finds that simple skipping or pinned orbits are insufficient and that states bound to antidots or groups are needed, which supports the plausibility.

**Alternatives.** Width can also come from disorder, finite temperature, density inhomogeneity and antidot-size spread; none is excluded.

**Standard practice.** P-7: no test separates these.

**Strongest reading.** Broad commensurability maxima, compatible with multiple trajectory families.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 inset; §2.2 p.6; C-008
- **Would settle it:** Semiclassical or quantum simulation of these geometries with trajectory analysis, compared with measured peak widths.
- **Summary:** Peaks are broad; attribution to several comparable-radius trajectories is consistent with simulations in the literature but untested here.

### B-04: Kac mechanism

**Check.** Kac's lemma relates mean return time to the measure of a set; conservation of phase-space volume is Liouville's theorem (standard mechanics, recalled). Reference [36] is a 1947 article on Brownian motion [C-009, record only]; the text was not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §2.2 p.6; C-009
- **Would settle it:** Cite the source that states the lemma, and attribute volume conservation to Liouville.
- **Summary:** Phase-space competition is textbook, but conservation of phase volume is Liouville's theorem, not Kac's; the cited 1947 article was not read.

### B-05: Shubnikov-de Haas fan

**Check.** Dark minima above about 2 T lie along the drawn lines from the origin. The cyclic colour map (both ends dark) makes maxima and minima look alike.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Minima follow lines through the origin in Fig. 3a.

### B-06: Dashed H1 line in Fig. 3a

**Claim (verbatim).** "The center of the primary commensurability H1 peak is tracked across densities by the dashed line following Eq. (1)." (§2.2, p.7)

**Internal evidence.** Read from Fig. 3a: (n, B) = (1.0e12, 1.18 T), (2.0e12, 1.68 T), (2.3e12, 1.80 T). Eq. (1) with Rc = a/2: at 1.0e12, ħ(πn)^0.5/e = 1.17e-7 T m, so B = 1.18 T means Rc = 99 nm, a = 198 nm. For a = 150 nm B would be 1.56 T. Also, Fig. 3a spans 4–8 kOhm (about 6 kOhm near n = 1.8e12, B = 0), while Fig. 2, the same region at 1.81e12, reads 0.83 kOhm.

**Literature.** Eq. (1) is standard.

**Alternatives.** A two-terminal or differently configured measurement could explain the resistance scale; the caption says Rxx. It does not explain the line.

**Standard practice.** P-15, P-17.

**Strongest reading.** The H1 scaling itself is shown by Figs. 2, 3b and 3c (B-01).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Eq. (1); Fig. 2
- **Would settle it:** Correct the line, or the region label, and state which device Fig. 3a shows.
- **Summary:** The plotted line corresponds to a = 200 nm, not the 150 nm of the stated region.

### B-07: Zero-field peak as weak localization

**Check.** The sharp peak is in the 50 nm trace only. Weak localization is the ordinary reading, but no temperature dependence or fit is shown, and the density of the trace is unstated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Temperature dependence and a weak-localization fit for the 50 nm region.
- **Summary:** A zero-field peak is seen at 50 nm; its origin is not tested by temperature or phase-coherence analysis.

### B-08: Peaks down to 0.45e12

**Check.** Fig. 3d shows H1 at about ±0.8 T at n = 0.45e12 (Θ = 100 nm, so D = 100 nm). For Θ = 50 nm only Fig. 5a shows data down to about 0.48e12.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d; Fig. 5a
- **Summary:** H1 is clearly present at 0.45e12 cm^-2 in the Θ = 100 nm region.

### B-09: Breakdown criterion

**Claim (verbatim).** "where this inequality clearly no longer holds." (§2.2, p.7; Summary)

**Internal evidence.** With the paper's λF = 2(π/n)^0.5 at n = 4.5e15 m^-2: λF = 52.8 nm and λF/2π = 8.4 nm, one sixth of D = 50 nm. The data at 0.45e12 are also from the 100 nm region (Fig. 3d), where the ratio is 1/12.

**Literature.** Sandner et al. [C-001] write the classical condition as λF/2π ≪ l, then report empirically that the classical regime sets in when λF ≈ a − d, with peaks vanishing where λF exceeds it. It also shows the main peak in a = 100 nm samples down to 2.2×10^11 cm^-2 (λF = 75 nm). The present λF/D ≈ 1.06 is at the reported onset, not beyond the inequality.

**Alternatives.** None: arithmetic.

**Standard practice.** P-14, P-16, P-27.

**Strongest reading.** Peaks are visible where λF is about equal to D (50 nm case) or half of it (100 nm), in line with [C-001].

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: §2.2 p.7 formula; C-001
- **Would settle it:** Compare λF (not λF/2π) with D over a density sweep down to disappearance of H1 in each region.
- **Summary:** At 0.45e12, λF/2π is 8.4 nm, far below D = 50 nm, so the quoted inequality still holds.

### B-10: More gradual quantum-classical transition

**Claim (verbatim).** "we demonstrate that the transition between the quantum and classical transport regimes is significantly more gradual than previously reported" (Summary, p.13)

**Internal evidence.** No onset or disappearance density is measured in any region, so no width of the transition is obtained.

**Literature.** [C-001] already reports peaks appearing once λF ≈ a − d, and in a = 100 nm samples down to λF = 75 nm, longer than the 53 nm reached here.

**Alternatives.** Not applicable.

**Standard practice.** P-11, P-13.

**Strongest reading.** Peaks persist at λF comparable to the neck width.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-09
- **Basis:** paper: Summary p.13; C-001; C-007
- **Would settle it:** Measured disappearance density of H1 per region compared with [4].
- **Summary:** It rests on B-09, which fails; no density at which peaks vanish is determined.

### B-11: Ballistic limit and suppressed edge scattering

**Claim (verbatim).** "the structural cleanliness of the patterned regions suppresses diffusive edge scattering and keeps carriers firmly within the ballistic limit" (§2.2, p.8)

**Internal evidence.** The only evidence is that commensurability maxima exist. No patterned-region mobility, specularity or roughness is given; the 50 nm region shows a zero-field peak the paper assigns to edge intervalley scattering.

**Literature.** Jessen et al. [C-007] report 12–15 nm features with a transport gap and name edge disorder as the past limit; they do not contradict ballistic motion at 50 nm.

**Alternatives.** Antidot peaks can survive partly diffuse edges.

**Standard practice.** P-6, P-12.

**Strongest reading.** Carriers complete orbits about one antidot at 50 nm scale.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.2 p.8; Fig. 3b; C-007
- **Would settle it:** Patterned-region mean free path and an edge specularity estimate.
- **Summary:** H1 shows ballistic single-antidot orbits; suppression of diffusive edge scattering is not measured.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-09, B-02
- Registry changes made in this phase: none
