# Group A: Context and significance

### A-01: Promised gains over current spectrometers

**Claim (verbatim).** "The Superconducting Waveguide Integrated Submillimeter Spectrometer (SWISS) promises significant improvements in spectral resolution, optical efficiency, and frequency coverage over current mm-wave spectrometers by using a free-space rectangular waveguide architecture." (Abstract)

**Internal evidence.** No spectrometer RF data. Fig. 3b gives simulated Q of about 420–1050 (Au) and 550–6400 (Nb) against coupler length. Fig. 4 is a simulated 10-channel WR6 bank; reading widths from the bitmap, Q is about 1.2e2 at 154.8 GHz, 1.8e2 at 149.9 GHz and ≳5e2 at 115 GHz, with peak drop-port power 0.40–0.56. No channel-by-channel comparison with any instrument is made.

**Literature.** DESHIMA 2.0 was designed for F/ΔF ≃ 500 [C-004]; SPT-SLIM for R = 300, limited by dielectric loss [C-006]; a Au-plated Si vacuum waveguide filter measured R = 263 and Qloss = 1116 at room temperature [C-010]. Vacuum removes dielectric loss, so higher loss Q is a sound expectation; the simulated Fig. 4 channels (about 1e2 to ≳5e2) are not clearly above current designs, but the single resonator of Fig. 3b reaches higher values (about 1050 for Au and 6400 for Nb), which is the paper's best evidence for resolution. The Fig. 4 peaks are near the 50 % per-channel limit of a single-ended filter, which a vacuum waveguide shares; summed over overlapping channels a bank can exceed it (about 74 % expected in [C-010]; about 60 % expected for SPT-SLIM's microstrip bank [C-006]). Waveguide feeds reaching ~1 THz are not shown.

**Alternatives.** Gains could be cancelled by sidewall coverage and assembly gaps: [C-010] found sputter-only DRIE waveguides very lossy.

**Standard practice.** Loaded Q, loss Q and efficiency per channel set against named instruments (P-9).

**Strongest reading.** A vacuum-waveguide filterbank removes dielectric loss and, in simulation, can reach loaded Q of order 1e3 or more for some couplings. Improvement in efficiency and coverage is a design aim.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. 4; C-004, C-006, C-010
- **Would settle it:** measured loaded Q, Qloss and channel efficiency of the fabricated resonator, tabulated against current instruments.
- **Summary:** A resolution gain is plausible from simulation; efficiency and coverage gains are design aims with no measurement or comparison.

### A-02: Planar spectrometers are fundamentally limited

**Claim (verbatim).** "Several mm-wave spectrometers exist (DESHIMA, SuperSpec, SPT-SLIM, µ-Spec), but they are fundamentally limited in optical efficiency and spectral resolution due to their planar microstrip architecture." (§1)

**Internal evidence.** Asserted with citations.

**Literature.** SPT-SLIM states its filters are limited by dielectric loss [C-006]. The µ-Spec paper describes a two-dimensional diffractive spectrometer, not a resonator filterbank, with a design efficiency of about 90 % (abstract) [C-007]; that does not fit "fundamentally limited in optical efficiency … microstrip".

**Alternatives.** Limits also come from the 50 % per-channel bound of a single-ended filter, which a vacuum waveguide shares [C-010].

**Standard practice.** A bounded statement: dielectric loss caps Q in microstrip filterbanks.

**Strongest reading.** Dielectric loss limits resolution and efficiency in microstrip filterbanks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006, C-007
- **Would settle it:** a loss budget for each named instrument.
- **Summary:** True of dielectric-loaded filterbanks; too broad for µ-Spec.

### A-03: Earlier vacuum waveguide spectrometers

**Check.** The WSpec (machined waveguide, measured WR5 bank), Nie et al. (Si DRIE, Au) and Koc et al. (Si DRIE, Au-plated, NIST) papers each report a vacuum waveguide filterbank prototype [C-008, C-009, C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The three cited prototypes exist as described.

### A-04: A novel compact on-chip spectrometer design

**Claim (verbatim).** "We present the design and development of a novel, compact integrated on-chip spectrometer operating at millimeter (mm) and submillimeter (sub-mm) wavelengths." (Abstract)

**Internal evidence.** Design drawings (Fig. 2) and simulations. "Operating" refers to the design; nothing has been operated.

**Literature.** Vacuum waveguide filterbanks in Si exist [C-009, C-010], and the paper says so (§1). The combination drawn here (dual-polarization front end, pin-choke transition, E-plane output bend, out-of-plane stack with KID wafer) is not reported in the sources opened.

**Alternatives.** None apply.

**Standard practice.** Novelty stated against prior work, which §1 does briefly.

**Strongest reading.** The specific architecture is new among the sources read.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §1, Fig. 2; C-009, C-010
- **Summary:** A new combination of known elements; "operating" is design intent.

### A-05: Order of magnitude in sensitivity

**Claim (verbatim).** "SWISS's architecture would enable an order of magnitude improvement in sensitivity and a wider frequency range than current on-chip spectrometers like SPT-SLIM, SuperSpec, and µ-Spec." (Fig. 1 caption)

**Internal evidence.** None: no efficiency, noise or sensitivity estimate for SWISS appears. The curves in Fig. 1 are for a hypothetical 64-pixel R = 300 space instrument with 30 % efficiency.

**Literature.** The source of the curves assumes that instrument and does not concern SWISS [C-012]. It states an 8 K telescope; the caption says 8.5 K.

**Alternatives.** At fixed detector and R, point-source time-to-sensitivity scales with efficiency; at the filterbank stage SPT-SLIM already expects about 60 % [C-006], so even a lossless bank would gain a factor of at most about 1.7 there (calculation: 1/0.6; assumes photon-noise-limited detectors). Whole-instrument efficiencies are much lower (DESHIMA 2.0: 8 % baseline, 16 % goal [C-004]), so a larger total gain is not excluded, but the paper gives no budget showing which of those losses SWISS removes. The paper does argue for denser packing (§1, §2), which would raise mapping speed with more pixels, but gives no pixel or channel count.

**Standard practice.** A mapping-speed or NEFD estimate with stated inputs (P-5).

**Strongest reading.** A vacuum design may improve sensitivity by an unquantified amount.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1 caption; C-004; C-006; C-012
- **Would settle it:** a sensitivity calculation giving SWISS and the comparison instruments on the same assumptions.
- **Summary:** A factor-of-ten claim with no calculation behind it.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
