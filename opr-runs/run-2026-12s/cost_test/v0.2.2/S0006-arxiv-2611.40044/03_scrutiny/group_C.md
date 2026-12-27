# Group C

### C-01: DW follows the ac excitation

**Check.** Fig. 3a: in twelve frames 236 ps apart the DW contrast boundary (guide line) moves from about 140 nm to about 430 nm along the frame and back, over one period of 2.84 ns, for a sinusoidal current of 4×10^10 A/m² at 352.202 MHz. The Oersted field at the periphery is µ0 J r/2 = 3.1 mT (calculation, r = 122.5 nm), which acts on the azimuthal magnetization. The motion is plainly visible in the frames, though the part of the wire left of the wall is gray in the first two frames (as the paper notes).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 3a; direction and period match the excitation.

### C-02: DW speed of 640 m/s

**Claim (verbatim).** "From this series, the maximum velocity is determined to be v = 640 m/s, reached during around 500 ps when the DW is in its central position." (Sec. 3.2, p. 12; Fig. 3a)

**Internal evidence.** Read in Phase 7 from the 12 embedded frames of Fig. 3a (236 ps apart, time downward; the one 500 nm bar of Fig. 3 stands under panel (b) and fits (a), where the wire is equally wide). Two readings of the contrast boundary (half-contrast edge; tanh fit) give a wall at 180–250 nm in frame 1, near 500 nm in frame 7 and back at 150–180 nm in frame 10: 300–450 nm peak to peak. The largest two-interval (472 ps) average is on the return stroke, frames 8 to 10: 550–570 m/s, ±100 m/s; the out-stroke reaches about 400 m/s at most. So 640 m/s is within about 15 % of the frames if it is an average over about 500 ps near the central position. The authors' dashed guide, however, is a smooth 312 nm curve moving at most 80 nm per frame (about 340 m/s), so it does not carry the quoted speed. No rule for the DW position and no uncertainty is given, and a two-interval average is a lower bound on the peak speed, not the 'maximum velocity'. In the first two frames the wire left of the wall is gray, as the paper says (cancellation or averaging, p. 12; undecided); the wall is visible in every frame.

**Literature.** Schöbitz et al. 2019 (C-006) report DW speeds above 600 m/s in cylindrical nanowires from before and after images, so the magnitude is not new (the paper cites this). The companion paper (C-007) gets about 600 m/s ± 100 m/s from static pulses at 1.1×10^11 A/m² and warns that at larger current coherent reversal 'can lead to unrealistically-large values of DW speed if interpreted as DW motion'; its Fig. 6 shows ptychography at 3×10^10 and 4.9×10^10 A/m² (ac, 352.202 MHz), a range that includes the 4×10^10 A/m² of Fig. 3a here, which the paper does not discuss.

**Alternatives.** Coherent reversal of the circulation along a long segment would look like a fast boundary. In Fig. 3a a sharp boundary moves back and forth through all twelve frames, which fits DW motion; a mixture is not excluded.

**Standard practice.** A velocity determination states how the position is defined, gives an uncertainty, and separates average from peak speed (P-3, P-4, P-22).

**Strongest reading.** The DW moved back and forth by 300–450 nm in one period; the largest average speed I read is about 560 m/s ± 100 m/s over about 470 ps, compatible with 640 m/s; the paper's own guide implies about half, and no position rule or uncertainty is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Sec. 3.2 p. 12; C-006; C-007
- **Would settle it:** A stated DW-position rule with uncertainty, finer delay steps around the central position, and a check that the reversal is not coherent at this current.
- **Summary:** About 560 ± 100 m/s is read as a two-frame average; the quoted 640 m/s is not a measured maximum and has no position rule or uncertainty.

### C-03: Two consecutive DWs move in opposite directions

**Check.** Fig. 3b: the two guide lines diverge: the left DW moves to the left and the right DW to the right over six frames, 250 ps apart (about 1.25 ns), by roughly 250–350 nm each (read from the guide lines, which span about 1.4 ns, and from a 400 dpi crop, ±10 %). This is what an azimuthal Oersted field acting on DWs of opposite circulation gives. The guide lines are drawn by the authors, and the number of frames is not stated in the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in Fig. 3b with the expected symmetry; the guides are the authors'.

### C-04: Exchange-spring origin of the high speed

**Claim (verbatim).** "We believe that the unusually-high speed for field-driven DW motion under these two protocols arises from an exchange-spring effect between the DW at the wire periphery, and magnetization robustly lying along the longitudinal direction on the wire axis." (Sec. 3.2, p. 12)

**Internal evidence.** The sentence is a stated belief ('We believe') and points to a separate analysis. The figures give no speed for Fig. 3b: from the frames, about 180–250 m/s (read ±20 %, 250 ps steps). The sentence refers to 'these two protocols', so the explanation is applied to a case for which no number is given. The companion paper (C-007) proposes and models an exchange-spring delay of Walker breakdown with a speed of about 600 m/s from static pulses at 1.1×10^11 A/m²; Fig. 3b uses 7×10^11 A/m² for 5 ns.

**Literature.** The companion analysis (C-007) supports the mechanism for its own protocol. It also notes that apparent speeds above that regime come from coherent reversal of circulation (see C-02). Schöbitz et al. 2019 (C-006) attribute the >600 m/s to wall topology stabilised by the Oersted field, which is the same family of explanation.

**Alternatives.** A faster Walker-breakdown threshold from a different mechanism (wall type selected by the Oersted field, Bloch-point wall topology) is the explanation of C-006; the exchange-spring picture is the companion's refinement. The paper does not test the alternatives with its own data, and states that the physics is to be reported separately (p. 11).

**Standard practice.** A mechanism claim needs a test; the paper defers it and flags the claim as a belief, which limits the severity (rubric rule on stated limitations).

**Strongest reading.** An exchange-spring explanation for fast DW motion in these wires is proposed and modelled in the companion paper; the data of Fig. 3 neither test it nor give a speed for Fig. 3b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1 p. 11, Sec. 3.2 p. 12; C-006; C-007
- **Would settle it:** A speed for Fig. 3b with uncertainty, and a comparison of the measured speed with the companion paper's model at the same current.
- **Summary:** The mechanism is modelled in the companion paper for static pulses; Fig. 3 does not test it and no speed is given for Fig. 3b.

### C-05: Time-resolved tracking gives a more reliable speed

**Check.** Fig. 3a tracks the DW directly over a period. The paper's argument that before-after estimates can be biased by inertia, pinning and transformations (p. 11–12) is supported by the companion paper's own caution (C-007) that large apparent speeds from static imaging can come from coherent reversal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Direct tracking is shown and the bias argument is supported by C-007.

### C-06: Fine DW structure may be resolved

**Claim (verbatim).** "The high spatial resolution of ptychography may help identifying fine changes in the internal structure of the DW during its dynamics, such as distortion and change of width." (Sec. 3.2, p. 12)

**Internal evidence.** The sentence is hedged ('may help'). No DW width, distortion or shape is quantified in any figure; the frames show the DW boundary only as a contrast step, and the finest measured feature is about 50 nm (B-04).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** A demonstration would show a DW width versus delay with uncertainty.

**Strongest reading.** A possibility, not demonstrated here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2 p. 12, Figs. 3, 4
- **Would settle it:** DW width and shape versus delay extracted from the images, with uncertainty.
- **Summary:** A hedged possibility with no analysis of DW structure shown.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
