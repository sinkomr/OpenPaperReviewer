# Phase 3, group D: Surface population and charge transfer

### D-01: Size of the population rise

**Claim (verbatim).** "the total surface state population which is seen to initially increase by almost 30% up to ~1 ps" (Sec. IIIB, p. 11, Fig. 3D)

**Internal evidence.** The Fig. 3D curve peaks at 1.37 (0.6 ps; points about 1.36) and is about 1.33 at 1 ps. Integrating the digitized Fig. 4 spectra from -0.35 to 0.6 eV against the -2 ps spectrum gives about +40 percent at 0.6 ps, +22 at 2 ps, +8 at 4 ps, +2 at 6 ps and 0 at 9 ps, close to Fig. 3D. No uncertainty is given. The axis is labelled N/Nmax although values exceed 1.

**Literature.** Not needed.

**Alternatives.** The sum includes all momenta, hence bulk intensity (B-05).

**Standard practice.** Uncertainty and a surface-only mask (P-9, P-27). (P-9, P-27)

**Strongest reading.** Counts between -0.35 and 0.6 eV rise by about 37 percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3D; paper: Fig. 4A
- **Would settle it:** Surface-only counts with uncertainty.
- **Summary:** Fig. 3D peaks near 37 percent at 0.6 ps, and the quantity is total counts in the window, not surface state only.

### D-02: Bulk-to-surface electron transfer

**Claim (verbatim).** "1.5 eV optical excitation leads to a significant electron transfer during the first 0.6 ps from bulk states into the topological surface state." (Sec. IV, p. 14)

**Internal evidence.** The excess is robust (D-01), and at 0.6 ps the gain above EF is several times (about 4-8, depending on normalization) the loss below. A rough budget allows transfer: the surface density between the Dirac point and EF is about kF^2/4pi = 8e12 per cm^2 for kF = 0.1 inverse angstrom, so a 37 percent change is of order 3e12 per cm^2, about 1 percent of the roughly 4e14 per cm^2 photons absorbed at 0.2 mJ/cm^2 (reflectivity assumed 0.5).

**Literature.** Bulk-to-surface transfer in Bi2Se3 is reported by Sobota et al. [C-001] (p-type) and Wang et al. [C-003] (n-type, 300 K); Hajlaoui et al. [C-004] in Bi2Te3.

**Alternatives.** (1) Counts are |M|^2 times density of states times f. If |M|^2 is larger above EF than below, moving electrons up raises the count with no transfer. To explain all of the excess this way |M|^2 would have to be several times larger for the states filled than for those emptied: large, but untested. The paper ignores temporal changes of matrix elements, not their energy dependence. (2) Bulk conduction-band electrons seen by the probe add counts. The paper argues from Fig. 3B that the spectra are not very sensitive to bulk states (p. 9), without separating them.

**Standard practice.** Surface-only momentum masks and a matrix-element check, e.g. against photon polarization or energy (P-27). (P-21, P-27)

**Strongest reading.** Momentum-integrated counts rise by about 37 percent, consistent with bulk-to-surface filling as reported before.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3D, 4A; C-001; C-003
- **Would settle it:** Counts inside a surface-state mask compared with bulk regions, and a bound on the energy dependence of the matrix element.
- **Summary:** The count excess is real; reading it as transferred surface electrons assumes energy-independent matrix elements and no bulk intensity, neither tested.

### D-03: Dynamics dominated by charge transfer

**Claim (verbatim).** "on the fs to ps timescale it is dominated by electronic charge transfer processes between bulk and surface states" (Abstract, p. 1)

**Internal evidence.** From the digitized Fig. 4 spectra, the part of the gain above EF not matched by loss below is about 85 percent at 0.6 ps, 80 at 2 ps, 50 at 4 ps and 20 at 6 ps. The values depend on normalization (a 6 percent rescaling of the pre-pump curve gives about 75, 60 and 15 percent at 0.6, 2 and 4 ps).

**Literature.** Wang et al. [C-003] attribute surface-bulk exchange at 300 K to phonon-mediated scattering.

**Alternatives.** As D-02: matrix-element energy dependence and bulk intensity.

**Standard practice.** As D-02. (P-21, P-27)

**Strongest reading.** If counts measure surface electrons, net transfer is the larger part of the signal up to about 2-3 ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3D, 4A; C-003
- **Would settle it:** As D-02.
- **Summary:** Under the counting assumption transfer dominates only the first couple of ps; the assumption itself is untested.

### D-04: No direct population of the surface state

**Check.** Sobota et al. find the surface state filled indirectly from higher states at 1.5 eV. Source: [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Sobota et al. find the surface state filled indirectly from higher states at 1.5 eV.

### D-05: Change not reported before

**Claim (verbatim).** "To our knowledge, such a huge change in population has not been reported before." (Sec. IIIB, p. 11)

**Internal evidence.** No comparison is made.

**Literature.** Wang et al. [C-003] report a strong increase of surface carrier density at 300 K from conduction-band transfer. Sobota et al. [C-001] fill an initially empty surface state in p-type Bi2Se3, where the relative change has no finite value.

**Alternatives.** Not applicable.

**Standard practice.** Compare with stated prior values. (P-22)

**Strongest reading.** The rise is large for this window and sample; novelty is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-003
- **Would settle it:** A comparison of transferred density (per cm^2) with refs. 41-43.
- **Summary:** Large surface-state filling from the bulk was already reported; a percentage depends on doping and window.

### D-06: Population returns by about 6 ps

**Check.** The Fig. 3D points are within about 1 percent of the pre-pump level at 6 ps and later.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3D
- **Summary:** The Fig. 3D points are within about 1 percent of the pre-pump level from 6 ps on.

### D-07: Decay is not exponential

**Claim (verbatim).** "The decay of the surface state electron population on the ps time scale also does not follow an exponential behavior." (Sec. IIIB, p. 11)

**Internal evidence.** The black curve in Fig. 3D is a fit: after 2 ps it follows a single exponential with the Table 1 time (1.96 ps), so its shape cannot test the claim. The plotted points can (about 125 digitized). After 5.5 ps they lie about 0.01 below the curve and are back at the pre-pump level. A single exponential ending at that level, fitted to the points from 0.8 to 9.7 ps, leaves residuals that are high at 2-3 ps and low after 6 ps (rms 0.012 against a pre-pump scatter of 0.007). A compressed exponential brings the rms to 0.0075.

**Literature.** Not needed.

**Alternatives.** A single exponential fits better (rms 0.008) if its baseline is let fall about 0.02 below the pre-pump level, which would need intensity drift or a real deficit. Point-to-point correlation would weaken the test.

**Standard practice.** The paper shows the fit without residuals (P-13). (P-9, P-13)

**Strongest reading.** The count excess falls more slowly than an exponential at first and faster later, returning to baseline by about 6 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D; paper: Table 1
- **Summary:** The digitized points depart systematically from a single exponential that returns to the pre-pump level, although the paper plots such a fit and shows no residuals.

### D-08: Back transfer inferred from non-exponential decay

**Claim (verbatim).** "We therefore associate the deviation from a purely exponential surface state population decay to electronic back transfer to bulk states that are not probed in our experiment." (Sec. IIIB, p. 11)

**Internal evidence.** The deviation is visible in the points (D-07). A fall in electron number, exponential or not, needs a channel out of the counted window if counts measure electrons. The shape of the decay does not identify that channel.

**Literature.** Refs. 40 and 42 concern electronic temperature and energy relaxation; Wang et al. [C-003] treat particle number separately, through the chemical potential.

**Alternatives.** Electrons cooling to energies where the matrix element is smaller (D-02); a change in the bulk intensity included in the sum. Recombination with surface holes does not change the count.

**Standard practice.** As D-02. (P-21, P-27)

**Strongest reading.** The excess counts disappear non-exponentially by about 6 ps; transfer back to the bulk is a plausible explanation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D; C-003
- **Would settle it:** Surface-only counts together with bulk-region counts versus delay.
- **Summary:** The excess does vanish non-exponentially; that it returns to bulk states is plausible but rests on the untested counting assumption.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
