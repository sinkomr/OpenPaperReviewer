# Group B: magnetization measurements

### B-01: diamagnetic susceptibility values

**Claim (verbatim).** "The intrinsic diamagnetic susceptibility dia was extracted from high-field linear slope … as-prepared sample exhibits dia = − 9.87 × 10-6 emu g-1 Oe-1" (p. 10)

**Internal evidence.** Recomputed from Fig. 6. The left panels give M(1 T) of about 0.9-1.1 × 10^-3 emu/g, so chi = M/H = 1.0e-3 emu/g / 1.0e4 Oe = 1.0e-7 emu g^-1 Oe^-1. The low-field slope of the air curves (marker coordinates from the PDF) is 0.099e-5 emu/g per mT = 0.99e-6 emu/g / 10 Oe = 9.9e-8 emu g^-1 Oe^-1. Both are about 100 times smaller than the text's 1.07e-5. Either the text or both sets of axis labels are wrong by about 10^2.

**Literature.** HOPG with field along c has chi = -2.4e-5 emu g^-1 Oe^-1 at 300 K, and a randomly oriented graphite target about three times smaller [C-008]. The text values are of that order; 1e-7 is not. This suggests the figure axes are off, which would raise every plotted magnetization, including the trapped moment, about a hundredfold.

**Alternatives.** A unit-label error in the plots; the raw files would show it.

**Standard practice.** One consistent unit system, with calibration (P-2, P-7).

**Strongest reading.** The ratios between samples may hold; the absolute scale is not known from the paper.

**Weight.** The paper's comparisons (pp. 10-13) are between samples plotted on the same axes, so correcting the scale leaves them as they are. It does change the size of the trapped moment and of any impurity bound.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; paper: p. 10; C-008
- **Would settle it:** the raw VSM moments (emu) and sample masses.
- **Summary:** Stated susceptibility and plotted slopes differ by about a factor of 100.

### B-02: cause of the larger diamagnetism

**Claim (verbatim).** "The air-annealed sample on the other hand exhibits flattened and continuous basal planes and experiences defects healing, which enhance electron delocalization and promote extended current pathways, leading to the observed increase in diamagnetic susceptibility." (p. 11)

**Internal evidence.** The increase is 1.07/0.987 = 1.08, one sample each, no uncertainty. The air-sample SAED (Fig. 4) shows diffuse rings, not evident healing.

**Literature.** Graphite susceptibility differs by more than an order of magnitude between field directions [C-008].

**Alternatives.** A small change in preferred orientation of the powder in the holder, or a mass error on 16-20 mg, gives 8%. Neither is excluded.

**Standard practice.** Replicate mounts and orientation control (P-4).

**Strongest reading.** One measurement of the air-annealed powder had a slightly larger slope.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 10-11; C-008
- **Would settle it:** repeated mounts of each powder.
- **Summary:** An 8% difference is within orientation effects that are not controlled.

### B-03: FC loops are offset vertically

**Claim (verbatim).** "the air-annealed sample exhibits a clear asymmetry between the ZFC and FC curves: the FC (+1T) and FC (–1T) loops are clearly displaced vertically in the direction of cooling fields" (p. 11)

**Internal evidence.** From the marker coordinates of Fig. 6 at B = 0, in the figure's units (10^-5 emu/g, ±0.1): loop centres +1.43 (FC +1 T), -1.42 (FC -1 T), +0.06 (ZFC). The as-prepared curves coincide. Fig. S5 gives the same centres. The offset is shown and odd in the cooling field. Because the loops are nearly straight lines, "vertical" is a choice of description: the same data are a horizontal offset of 1.43/0.099 = 14 mT (see B-06).

**Literature.** The same laboratory's earlier paper reports the same kind of displacement [C-002].

**Alternatives.** Field or moment-zero error would not normally be this large and antisymmetric after sweeps to ±1 T; a sample-bound magnetic moment would (C-01).

**Standard practice.** Repeat mounts and a reference sample (P-2, P-3).

**Strongest reading.** As written: in these measurements the FC loops of the air-annealed powder are offset with the sign of the cooling field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The offset and its sign are visible and reproduce from the plotted points.

### B-04: controls trap negligibly

**Claim (verbatim).** "both the as-ground (unannealed) and annealed in the vacuum samples manifest negligible flux trapping" (abstract)

**Internal evidence.** As-prepared: the three curves coincide. Vacuum-annealed, from Fig. 6 marker coordinates: centres +0.26 (FC +1 T) and -0.18 (FC -1 T) against +1.43 and -1.42 for air, so about 15% of the air offset with the same sign pattern. Its loop half-width at B = 0 is 2.8, against 1.1 (ZFC) and 1.6 (FC) for air: the vacuum sample has the largest remanence of the three, which the text calls "slightly enhanced coercivity" (p. 11). No temperature dependence is shown for either control. By the paper's own wording the remnant magnetization is trapped flux (p. 14), and the vacuum sample has the most of it.

**Literature.** The group's earlier work on a CoO-contaminated powder found weak ferromagnetism that grew strongly on vacuum annealing [C-003].

**Alternatives.** The vacuum sample's wide loop points to a magnetically irreversible component whose amount changes with heat treatment; its origin is not examined.

**Standard practice.** Identical analysis of the control, including M(T) (P-3).

**Strongest reading.** The FC centre offset is zero within reading error for as-prepared and several times smaller, but not zero, for vacuum-annealed powder.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; paper: p. 11; C-003
- **Would settle it:** M_trap(T) for all three powders, with the same protocol.
- **Summary:** The vacuum sample has a small offset and the widest hysteresis loop.

### B-05: vertical translation gives full overlap

**Claim (verbatim).** "When FC curves were shifted vertically, they became fully overlapped and coincident with the ZFC curve" (p. 12)

**Internal evidence.** In Fig. S5 (bottom right) the translated FC loops coincide with each other and are centred, but are visibly wider than ZFC. From the marker coordinates the half-width at B = 0 is 1.49 and 1.51 (10^-5 emu/g) for FC against 1.03 for ZFC, 45% wider.

**Alternatives.** None; this is what the figure shows.

**Standard practice.** Residuals after shifting (P-7).

**Strongest reading.** Translation removes the offset of the loop centres; the FC and ZFC loop shapes differ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Would settle it:** a residual plot of shifted FC minus ZFC.
- **Summary:** Shifted FC loops remain about 45% wider than the ZFC loop.

### B-06: horizontal shift cannot explain the offset

**Claim (verbatim).** "applying horizontal translation to the FC curves failed to restore the symmetry … This comparative analysis unambiguously confirmed that the observed displacement originates from trapped magnetic moments" (p. 12)

**Internal evidence.** For M = chi(H - H0) ± w + dM with chi constant, a moment shift dM is identical to a field shift -dM/chi. The plotted loops are nearly straight over ±100 mT, so the two cannot be told apart here. From Fig. S5 marker coordinates the FC (+1 T) centre is +1.43 before and -0.44 after horizontal translation (10^-5 emu/g); zero needs a shift of 1.43/0.099 = 14 mT, and the applied shift corresponds to about (1.43+0.44)/0.099 = 19 mT. The blue loop is over-shifted likewise (-1.41 to +0.25, about 17 mT). The reported failure comes from the size of the shift chosen (a point-by-point check gives 18 and 17 mT). The redrawn figure in the synthesis shows this.

**Authors' reply.** Exchange bias shifts only a ferromagnetic loop, so the test should be made after subtracting the diamagnetic line. The paper does not do that; it shifts the raw signal, which cannot discriminate.

**Literature.** Field-cooled loops of pinned-spin systems can show horizontal and vertical shifts together [C-009]; finding one does not identify superconducting flux.

**Alternatives.** Pinned uncompensated moments give a vertical shift [C-009], so even a proven vertical shift would not separate flux trapping from magnetic remanence.

**Standard practice.** A fit with both shifts as free parameters and their covariance (P-4).

**Strongest reading.** The FC loops are offset; the analysis does not decide the direction or origin of the offset.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S5; paper: Fig. 6; C-009
- **Would settle it:** loops to fields where M(H) is visibly nonlinear, or a measurement of M at H = 0 against cooling field and time.
- **Summary:** For a straight loop the two shifts are equivalent; the horizontal one was overshot.

### B-07: size of the trapped moment

**Claim (verbatim).** "The trapped moment of ≈ 2.1×10-5 emu/g is established upon cooling below 350 K." (p. 13)

**Internal evidence.** In Fig. 7b M_trap is about 2.15 × 10^-5 emu/g at 10 K and about 0.4 × 10^-5 at 350 K. So 2.1 is the value at 10 K, not a value holding at all temperatures below 350 K. Fig. 6 at 10 K gives a loop centre of 1.43 (±0.1) and FC (+1 T) remanence 3.0, where Fig. 7a gives 4.1; the field histories differ (Fig. 6 follows full sweeps).

**Alternatives.** The sentence can be read as "the moment builds up on cooling from below 350 K (Fig. S5 caption) and reaches 2.1". On that reading only the temperature of the value is missing.

**Standard practice.** One value per quantity, with temperature and history stated (P-7).

**Strongest reading.** M_trap at 10 K in the Fig. 7 run was about 2.1 in the figure's units.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7b; paper: Fig. 6
- **Would settle it:** the run list with temperatures and field histories.
- **Summary:** 2.1 holds at 10 K in Fig. 7; another history (Fig. 6) gives 1.4.

### B-08: persistence to 390 K and above

**Claim (verbatim).** "the magnetic flux trapping … that persists up to 390 K and above" (abstract; p. 13)

**Internal evidence.** Fig. 7b shows a non-zero M_trap of the same sign as the cooling field up to about 390 K, falling from 2.1 to 0.4 (10^-5 emu/g). Between about 250 and 390 K it is nearly flat and shows no onset or vanishing point. No data exist above about 390 K. No error bar or zero check is given. With chi about 1e-7 in the figure's units, 0.4e-5 emu/g equals the diamagnetic response to about 40 Oe, well above a plausible field error, and averaging the ±1 T histories cancels a symmetric one; so the non-zero value is unlikely to be a field artefact. For 18 mg it is 7e-8 emu in the figure's units (100 times more if B-01's scale error is in the axes).

**Literature.** The earlier paper by the group reports a displacement not reaching zero at 350 K [C-002].

**Alternatives.** A remanence from a phase with an ordering temperature well above 400 K behaves this way (C-08).

**Standard practice.** Time dependence, a null sample, repeated runs, and data to the vanishing temperature (P-2, P-10).

**Strongest reading.** A cooling-field-dependent remanent offset is measured up to about 390 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b; C-002
- **Would settle it:** M_trap(T) with error bars, with a high-temperature option up to where it vanishes, and a blank run.
- **Summary:** Offset seen to about 390 K; nothing measured above and no uncertainty given.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-08
- Registry changes made in this phase: none
