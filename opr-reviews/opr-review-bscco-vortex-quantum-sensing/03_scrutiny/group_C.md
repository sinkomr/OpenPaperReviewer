# Group C: Vortex ordering and creep

Re-read before judging: Sec. III (p. 2); Fig. 2 and caption (p. 9, viewed as an image); Methods II, VI; Ext. Data Figs. 6, 7, 8.

### C-01: ZFC and FC structure factors

**Check.** Fig. 2a and Ext. Data Fig. 6 show, under ZFC, a faint or absent ring at 20-30 K, a ring that grows to the dotted high-temperature radius by ~50-60 K, and sixfold peaks at 60-70 K; the FC row shows a ring with sixfold modulation at all temperatures, sharper at high T. This matches the text. Ext. Data Fig. 7 confirms the ZFC average field rises from ~3 G at 20 K to ~13 G at 60 K, i.e. "as more vortices enter". Processing (high-pass filtering, FT of the autocorrelation) is described qualitatively without the filter cut-off (P-41); this does not affect the qualitative observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Correlation lengths and first-peak heights

**Check.** Fig. 2b: ξ6/a0 rises from ~1 at 20 K to ~3.5-4.5 at 70 K for both protocols; the first-peak heights of g6 and g fall on cooling (steeply for ZFC, modestly for FC); ξT/a0 stays between ~0.9 and ~1.2. Ext. Data Fig. 8 shows the raw g(r), g6(r) and the exponential fits over r ≤ 5 a0. Methods VI states ξ ≳ 5 a0 is a lower bound and that position errors lower the peaks. Error bars are shown for ξ but their origin is not stated (P-21). Observation supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Ordering is thermally activated; pinning dominates at low T

**Claim (verbatim).** "The thermal activation of vortex lattice ordering suggests that the vortices are pinned at low temperatures and the lattice structure is dominated by the intrinsic disorder of the material. As the temperature increases, the vortices gain enough thermal energy to overcome pinning and form an ordered structure that is determined by the vortex-vortex interaction." (Sec. III, p. 2)

**Internal evidence.** Order rises with temperature in both ZFC and FC (C-01, C-02), and vortices do not move over 30 min at 15 K (C-04). The FC data are the cleaner test because the vortex density is nearly constant there (Ext. Data Fig. 7: 12-14 G); they show the same trend, more weakly.

**Literature.** That pinning disorders the vortex lattice at low temperature and that thermal fluctuations allow it to anneal is standard vortex-matter physics ([5], [6]; records match, not opened; not needed for this qualitative point).

**Alternatives.** (1) Density: under ZFC the density triples between 20 and 60 K (Ext. Data Fig. 7), and a denser lattice has stiffer elastic constants and larger ordered domains under the same pinning, so the ZFC trend mixes density and temperature. The FC data remove this. (2) Imaging artefact: at higher T the larger penetration depth broadens each vortex image, which would increase position errors and lower the measured order at high T; the observed trend is the opposite, so this artefact does not produce it. (3) Laser heating would shift all temperatures but not create the trend.

**Standard practice.** An "activation" statement would normally be backed by a rate measurement (e.g., ordering vs time at fixed T); here "thermal activation" is used qualitatively, and "suggests" is the paper's own hedge (P-9).

**Strongest reading.** In both protocols vortex orientational order increases with temperature between 20 and 70 K at nearly fixed density (FC), consistent with pinning-dominated disorder at low T that anneals as T rises; no activation energy is measured.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; Ext. Data Figs. 6, 7, 8

### C-04: Creep is fast at 65 K and absent at 15 K

**Claim (verbatim).** "The bright regions in the difference map at 65 K indicate where the vortices have moved between consecutive frames; on the other hand, the difference map at 15 K is featureless, suggesting that the timescale for vortex creep depends strongly on temperature [5]." (Sec. III, p. 2)

**Internal evidence.** Fig. 2c shows one difference map at each temperature (Δt ≈ 30 min). At 65 K the bright regions form filamentary, line-like clusters; at 15 K the map is uniform noise. No noise-level reference (two frames with no expected motion at the same T), no drift registration and no count of moved vortices are given (P-7, P-14).

**Literature.** Flux creep slowing exponentially on cooling is standard [5] (record matches; not opened; ordinary physics).

**Alternatives.** Lateral image drift or focus drift between frames would produce bright edges at every vortex, uniformly, not in localized clusters; the 65 K map is localized, which argues against drift. The line-like shape of the bright regions resembles the line defects in Fig. 1c, so motion may be concentrated along defects; that is still vortex motion.

**Standard practice.** A quantitative creep claim would normally report the fraction of moved vortices vs T and time; this claim is qualitative and hedged.

**Strongest reading.** Over 30 min, vortex positions changed in parts of the field of view at 65 K and not detectably at 15 K. That is what the claim says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (motivates D-04)
- Registry changes made in this phase: none
