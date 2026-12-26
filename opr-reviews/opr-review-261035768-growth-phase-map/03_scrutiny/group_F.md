# Group F: Crystallite size, microstrain and surface morphology

Passages re-read: II.B.3 (pp. 7–8), II.C (p. 8), III.D (pp. 10–11), III.F (p. 12), IV.C (pp. 14–16), Fig. 7, Fig. 9 (viewed at 220 dpi), Fig. 2(a).

Fig. 9 panel identification. The caption names panels (a)–(f), but the image has (a)–(h): topographs (a) and (e), line profiles (b) and (f), axis-length histograms (c) and (g), and angle histograms (d) and (h). The caption describes no segmentation masks, and none are shown. The left column is the β-Ta film: its height scale is −0.3 to 0.6 nm, its profile spans ±0.25 nm, and its axis histograms peak near 13 and 20 nm, matching 23 ± 14 and 14 ± 9 nm. The right column is the α-Ta(110) film: its height scale is −1.0 to 1.6 nm, its profile spans ±0.75 nm, and its axes peak near 22 and 30 nm. On this reading, (d) is the β-Ta angle distribution and (h) is the α-Ta(110) one.

### F-01: Assigned uncertainties ±20 nm and ±0.75 × 10⁻³

**Check.** The uncertainties are assigned, not derived per peak. The paper says so, and it draws the right consequence (35 vs 45 nm not resolved). The single-line method's model dependence is acknowledged (II.B.3). The supporting citation "[20]" (Schauer & Roschy 1972, on RF-sputtered Ta films) looks like a misnumbered reference for a statement about single-line uncertainty (see Phase 1). Several D values exceed the 100 nm thickness (116, 128 nm), so the corresponding Lorentzian breadths are close to the instrumental resolution (P-34). The ±20 nm is if anything optimistic there. The claim as a statement of the authors' assignment is accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: ε = 93 × 10⁻³ for α(111) at 300 °C, ratio 0.087

**Claim (verbatim).** "For α-Ta (110), ε = 4.0 × 10⁻³ at 2ΦO₂/ΦTa = 3.5 × 10⁻³; for α-Ta (111), ε = 93 × 10⁻³ at 2ΦO₂/ΦTa = 0.087." (III.D, p. 10)

**Internal evidence.** Inverting Eq. (2) at 2θ = 108.2° (tanθ = 1.38): ε = 0.093 requires a Gaussian integral breadth βG = 4 tanθ ε ≈ 0.51 rad, about 29° in 2θ. In Fig. 2(a) the gold trace (1 × 10⁻⁶ Torr, ratio 0.087) has a clear α(222) peak only a few degrees wide, which is inconsistent with a 29° breadth. A 9.3% microstrain is also far beyond the elastic range of a metal (C-EVIDENCE 4, P-11). The Fig. 7(c) colour scale ends at 5.0 × 10⁻³, so the tile is saturated and cannot show the value. A value of 9.3 × 10⁻³ (βG ≈ 3°) would fit the trace in Fig. 2(a). The α(110) value of 4.0 × 10⁻³ is within the plotted scale.

**Literature.** Not needed.

**Alternatives.** A typographical slip, or a poorly constrained Voigt fit to a weak peak with a sloping background.

**Standard practice.** Report fitted breadths with uncertainties (P-32). Check values against physical limits (P-11).

**Strongest reading.** At 300 °C and ratio 0.087 the α(111) component has the largest microstrain on the map. Its value is not 93 × 10⁻³.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a) gold trace near 108°; Eq. (2); Fig. 7(c) scale
- **Would settle it:** the fitted Gaussian and Lorentzian breadths of that α(222) peak

### F-03: D = 116 nm for α(110) vs 20 nm for α(111) at 300 °C, 0.087

**Check.** In Fig. 7(b) the 300 °C, −1.1 tile is the brightest (top of scale), and in Fig. 7(d) the same position is dark (≈ 20 nm), as stated. The difference of ≈ 96 nm exceeds the assigned ±20 nm. D = 116 nm exceeds the nominal 100 nm thickness, and the paper notes it agrees within uncertainty. It is one film and the α(110) component there is a minority (Fig. 4(a) second bar, ≈ 3 of 153), so its peak is weak. The values are reported as measured.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-04: D–ε change opposes the Voigt covariance

**Check.** In a Voigt fit of fixed total width, the Gaussian and Lorentzian breadths trade off, which would make D and ε change in the same direction. Here D falls (larger Lorentzian breadth) while ε rises (larger Gaussian breadth), so both breadths grew. That excludes the specific trade-off artefact, which is all the claim says ("solely from this fitting effect"). Other causes of a broad weak peak are not addressed (F-02).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-05: Oxygen produced orientation-dependent size and microstrain changes (headline)

**Claim (verbatim).** "Oxygen also produced orientation-dependent changes in crystallite size and microstrain." (Abstract)

**Internal evidence.** The evidence is one film: 300 °C, ratio 0.087. There, α(110) has D = 116 nm against ≈ 30–50 nm at the lower doses at 300 °C (Fig. 7(b)), while α(111) has D ≈ 20 nm and the largest microstrain (F-02, F-03). Elsewhere the paper itself finds "no systematic dependence of D on texture coefficient" (III.D). It finds the microstrain "comparatively insensitive to the growth variables" outside the elevated values, and at 700–900 °C insensitive to oxygen dose (IV.C). The microstrain extreme is misreported (F-02). The α(110) size is measured on a minority component with a weak peak. No replicate film exists (P-15).

**Literature.** Not needed.

**Alternatives.** Single-film scatter. Poor size/strain separation for weak peaks (II.B.3 acknowledges model dependence). Changes driven by the change of dominant orientation, not by oxygen as such.

**Standard practice.** A dose series at fixed temperature with replicates, and multi-line (Williamson–Hall or Warren–Averbach) analysis where two orders are available. For α(110), (110) and (220) are both available but were not combined (P-24).

**Strongest reading.** At 300 °C and the 0.087 dose, the α(110) and α(111) components of one film differ strongly in coherent-domain size and apparent microstrain. A general oxygen-driven, orientation-dependent effect is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(b,d); III.D p. 11; IV.C p. 14
- **Would settle it:** replicate films at 300 °C across the 0.019–0.087 doses, with multi-line size/strain analysis of α(110)/(220)

### F-06: Preferential oxygen retention in α(111) grains

**Claim (verbatim).** "These opposing trends are consistent with preferential oxygen retention in or near α-Ta (111) grains, which could limit their coherent growth and introduce nonuniform strain, while α-Ta (110) retains larger coherent domains." (IV.C, p. 15)

**Internal evidence.** Oxygen content and location were not measured (stated, IV and IV.C). The interpretation rests on F-05, which is one film.

**Literature.** Oxygen-rich grain boundaries in α-Ta are cited [3] (not opened).

**Alternatives.** At this condition α(111) is the majority component (Fig. 4(a) second bar). The large-D α(110) signal may come from a few large grains nucleated differently, and small D in the majority (111) may reflect nucleation density rather than oxygen. Nothing distinguishes these.

**Standard practice.** Oxygen depth profiling (SIMS, APT) or orientation-resolved TEM/EELS would test it (P-29).

**Strongest reading.** A hypothesis compatible with one film.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-05
- **Basis:** paper: IV.C p. 15 ("The location and chemical state of the oxygen, however, have not been determined.")
- **Would settle it:** orientation-resolved oxygen mapping (atom-probe tomography or STEM-EELS) of the 300 °C, 0.087 film

### F-07: No-O₂ films: lowest microstrain at 300 °C

**Check.** Fig. 7(a), column −5.3: the 300 °C tile is dark red (≈ 0.5 × 10⁻³), the 500 and 700 °C tiles are blue (≈ 2–3 × 10⁻³), and the 900 °C tile is darker blue (≈ 1.5–2 × 10⁻³). The lowest value is at 300 °C and the values are larger at 700 and 900 °C, as stated. Differences are a few times the ±0.75 × 10⁻³ assigned.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-08: α(110) grains larger and more uniform than β-Ta grains

**Check.** The means 30 ± 8 / 22 ± 6 nm versus 23 ± 14 / 14 ± 9 nm, and histograms (c) and (g) with several hundred grains, show larger and narrower distributions for α(110). The tip radius is not stated, and the grains are of the order of typical tip radii (P-31). The paper calls the sizes apparent. Tip broadening affects both films alike, so the comparison holds. Only one image per film (P-37).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-12: α(110) grains "more elongated" than β-Ta grains

**Claim (verbatim).** "Thus, α-Ta (110) exhibits larger, more uniform, and more elongated surface grains than β-Ta." (III.F, p. 12)

**Internal evidence.** From the paper's own means, the major/minor axis ratio is 30/22 = 1.36 for α(110) and 23/14 = 1.64 for β-Ta. By this measure the β-Ta grains are the more elongated.

**Literature.** Not needed.

**Alternatives.** "Elongated" might mean the major axis in absolute terms, which is longer for α(110), but that is "larger", already stated.

**Standard practice.** Report the aspect-ratio distribution (P-36).

**Strongest reading.** α(110) grains are larger and more uniform; they are not more elongated by axis ratio.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: III.F p. 12 (axis means)
- **Would settle it:** the aspect-ratio distributions for both films

### F-09: Three preferred α(110) grain directions 60° apart

**Claim (verbatim).** "For α-Ta (110), the fitted major-axis angles span approximately −85° to +85° and exhibit three preferred directions separated by about 60°." (III.F, p. 12)

**Internal evidence.** Fig. 9(h) shows a broad maximum (≈ 33 counts) between about −15° and +5°. There are small bumps near −65° (≈ 14) and +65° (≈ 17) against neighbours of ≈ 8–10, and a shoulder near +25°. No fit, binning test or counting-error estimate is given. With counts of 10–17, Poisson errors are ±3–4, so the side bumps are at most about 2σ. Both films' distributions peak near −20° to 0° (F-10). That is what a scan-direction, drift or tip-shape artefact common to both images would produce, and no rotated-scan check is reported (P-35).

**Literature.** Three in-plane variants of α-Ta(110) on c-plane sapphire are well documented by pole figures for laser-evaporated films at 1050–1150 °C [C-002]. That makes the interpretation plausible, but the AFM histogram is not shown to detect them.

**Alternatives.** Scan-direction or tip artefacts; segmentation bias along the fast-scan axis.

**Standard practice.** In-plane orientation from φ scans or pole figures (P-26); for AFM, images rotated relative to the scan direction (P-35).

**Strongest reading.** The α(110) grain-axis distribution is anisotropic, with one broad maximum. Three directions 60° apart are not resolved.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(h); C-002
- **Would settle it:** an XRD φ scan of a {110}-family off-axis reflection (for example {200} or {211}) on that film

### F-10: β-Ta grain axes without resolved peaks

**Claim (verbatim).** "By contrast, β-Ta exhibits a broad major-axis distribution spanning approximately −70° to +70° without resolved peaks. The present AFM analysis therefore reveals … no comparable in-plane alignment for β-Ta (001)." (III.F, p. 12)

**Internal evidence.** Fig. 9(d), which belongs to the β-Ta film by its height scale and axis histograms, shows a single, clearly resolved peak. It reaches ≈ 68 counts near −20°, falls to ≈ 25 by ±40°, and to ≈ 10 at ±80°. This is a stronger alignment than in the α(110) histogram (h), and it contradicts "without resolved peaks". The caption's panel letters do not match the figure, so a swap of panels cannot be excluded. If (d) and (h) were swapped, the α(110) claim F-09 would fail instead.

**Literature.** Not needed.

**Alternatives.** The peak may be a scan artefact (see F-09), in which case it reflects the imaging, not β-Ta. Either way the text does not describe the panel.

**Standard practice.** P-5, P-35.

**Strongest reading.** The β-Ta grain-axis distribution, as plotted, has one strong preferred direction. Whether it is crystallographic or instrumental is untested.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(d) and caption
- **Would settle it:** correctly labelled panels and an image of the same film taken with the scan rotated by 90°

### F-11: Columnar morphology

**Check.** D exceeds the mean minor axis for both films: 48 vs 22 nm and 39 vs 14 nm, each by about 1.2 standard deviations of the assigned errors. Tip broadening inflates lateral sizes, so the true lateral dimensions are if anything smaller, which strengthens the inequality. Columnar growth at Tₕ ≤ 0.36 is the expected zone-T/zone-I structure [45]. The claim is stated as "consistent with", which the data support.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group F summary

- Verdicts: 6 Supported, 1 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05 (F-06)
- Registry changes made in this phase: F-08 split into F-08 ("larger, more uniform") and F-12 ("more elongated"); registry updated
