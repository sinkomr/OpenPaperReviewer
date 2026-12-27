# Group C: controls and quantification

### C-01: ambient to N2 changes separation by 0.5 cm-1

**Check.** Fig. 5 shows this on a separate, unannealed flake (1L about 19.0 to 18.5; 2L 21.9 to 21.3; bulk unchanged). It is a statement about that exchange of gas, on one flake.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 5.

### C-02: NHC-induced change about 1.5 cm-1 for monolayers

**Claim (verbatim).** "this contribution of ≈ 0.5 cm−1 is contained in the shifts discussed above; the NHC-induced change thus amounts to ≈ 1.5 cm−1 for monolayers." (p.7)

**Internal evidence.** 2 minus 0.5. The subtraction assumes that the only non-NHC difference between the two states is the gas. The treated flakes were also held at 1e-5 mbar and 190 °C for an hour and never re-exposed to air.

**Literature.** Vacuum alone moves monolayer A1g from ambient values by about 1.2-1.5 cm-1 and broadens it, reversibly, in [C-001] (Table I, p ≤ 5e-6 mbar). The paper's Fig. S2 shows the same sense: vacuum about 402.0, ambient 403.4 cm-1. These vacuum effects include the part an N2 exchange reproduces, so they compare with the total 2 cm-1, not with 1.5.

**Alternatives.** Desorption of water and oxygen by the anneal; annealing-induced changes of the flake or substrate; laser-induced desorption (A-04).

**Standard practice.** An anneal-only flake, handled and measured identically (P-3, P-10).

**Strongest reading.** Of the 2 cm-1, about 0.5 is reproduced by an N2 flush; the split of the rest between NHC and annealing is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Experimental; Fig. S2; C-001
- **Would settle it:** an anneal-only control measured in N2.
- **Summary:** The control omits the vacuum anneal, which alone can move A1g by a comparable amount.

### C-03: electron doping by NHC deposition

**Claim (verbatim).** "We demonstrate efficient electron doping of exfoliated MoS2 through the deposition of N-heterocyclic carbene (NHC) molecules onto its surface." (Abstract)

**Internal evidence.** A1g softens and broadens after the sequence anneal, PVD, N2 cell (B-01), consistent with higher electron density. Attribution to the molecule rests on the N2-flush control (Fig. 5) and on the Au witness (Fig. S12). No measurement shows NHC on MoS2; XPS on the flakes was inconclusive (SI).

**Literature.** [C-001] shows that removing physisorbed molecules in vacuum or by light raises the electron density of the same material, with A1g redshift, broadening, and no E2g shift: the same signature. NHC donation to TMDs has some support elsewhere [C-006].

**Reply from the paper.** The monolayer shift (2-2.2 cm-1) exceeds the vacuum-ambient difference of Fig. S2 (1.4) and of [C-001] Table I on one sample (1.2, 1.5). But light-induced desorption alone reaches 2.3 cm-1 in that table, the treated A1g (about 402.2, Fig. 1b) sits where vacuum-state monolayers sit (402.0-402.6, other flakes), and a 190 °C anneal may remove more than room-temperature vacuum. The excess, on one monolayer without uncertainties, does not establish an NHC share.

**Alternatives.** (i) Adsorbate removal by the 190 °C vacuum anneal: not excluded; the Fig. 5 flake was not annealed. (ii) Laser photodoping with different power before and after: not excluded. (iii) Anneal-induced defects or substrate interaction: not tested. (iv) NHC doping: plausible.

**Standard practice.** Anneal-only control and surface evidence of the adsorbate (P-3, P-10, P-14).

**Strongest reading.** After annealing and exposure to IMe·CO2 vapour, thin MoS2 is more electron-rich than it was in ambient air before. How much, if any, is due to NHC is not established; the rise itself is judged under B-01 and D-01.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Experimental, Sample preparation; Fig. S2; Fig. 5; C-001
- **Would settle it:** the same anneal and transfer without precursor in the crucible, measured in N2 at the same optics and power; a difference between that and the dosed flake would be the NHC effect.
- **Summary:** No anneal-only control, so the signature cannot be assigned to NHC rather than adsorbate removal.

### C-04: density increase of order 1e13 cm-2 in the monolayer

**Claim (verbatim).** "the change in the A1g–E2g frequency separation corresponds, based on established Raman calibrations, to an increase in the electron density on the order of 1013 cm−2" (Conclusions)

**Internal evidence.** Fig. S1c slope is about (19.8 − 16.1)/16 = 0.23 cm-1 per 1e12 cm-2. Then 2.0/0.23 = 8.7e12 and 1.5/0.23 = 6.5e12, matching the quoted 9e12 and 7e12.

**Literature.** Gating gives 4 cm-1 for 1.8e13, 0.22 per 1e12 [C-002]; the slope agrees.

**Alternatives.** The conversion treats the whole shift as uniform doping from one monolayer flake; the gate calibration is from another sample in another environment, with scatter of a few tenths of cm-1 (about ±1-2e12).

**Standard practice.** Uncertainty and calibration details (P-2).

**Strongest reading.** The ambient-to-treated difference of one monolayer corresponds to roughly 7-9e12 cm-2 on a gate calibration; assignment to NHC is open (C-03).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. S1c, Fig. 3c; C-002
- **Would settle it:** an anneal-only control and a Hall or transfer-curve density on a dosed device.
- **Summary:** Arithmetic and slope are sound; attribution and uncertainty are missing, and there is one monolayer.

### C-05: two orders of magnitude in mono- and bilayers

**Claim (verbatim).** "allows us to estimate an increase in the two-dimensional electron density of about two-orders of magnitude in MoS2 mono- and bilayers." (Abstract)

**Internal evidence.** A factor near 100 needs a starting density near 1e11 cm-2 for a final one near 1e13. No starting density is measured, assumed or cited anywhere. Fig. S1c gives only changes relative to its own zero gate. No bilayer calibration is shown in the paper.

**Literature.** [C-001] states that flakes like these are intrinsically n-doped, and reports "almost two orders of magnitude" for the range tunable by laser power, between depleted and cleaned states. It gives no value that fixes the starting density of the present flakes, whose ambient spectra were taken at up to 1 mW, where [64] already sees light-induced doping. [64] has a bilayer gate curve, but the paper shows no bilayer conversion.

**Alternatives.** Not applicable.

**Standard practice.** Quote the initial density and its source (P-2).

**Strongest reading.** An absolute change of order 1e13 (monolayer, C-04); no fold change.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Abstract; Results p.6; Fig. S1c
- **Would settle it:** a measured pristine carrier density on the same flakes.
- **Summary:** A fold change is quoted with no initial density anywhere in the paper.

### C-06: per-layer density scales as Δn/N

**Claim (verbatim).** "the transferred electron-density per layer approximately follows the relation n/N, therefore reducing the doping-induced phonon-frequency shift and making it unresolvable in thicker flakes" (p.5)

**Internal evidence.** Shifts times N are about 2.2 (N=1), 2.8 (N=2), 2.7-3.6 (FL, N taken as 3-4): roughly 1/N.

**Literature.** [C-001] finds 1/N scaling up to four layers for light-induced doping. It does not tie the total to molecular coverage, which is unmeasured here.

**Alternatives.** Screening could concentrate carriers in the top layers; bulk Raman samples many undoped layers. Either also hides the shift.

**Standard practice.** Coverage measurement (P-14).

**Strongest reading.** The observed shifts fall off roughly as 1/N for thin layers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-001
- **Would settle it:** thickness series with layer numbers fixed by AFM.
- **Summary:** Scaling fits roughly; the coverage-limited mechanism is assumed.

## Group C summary
- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
