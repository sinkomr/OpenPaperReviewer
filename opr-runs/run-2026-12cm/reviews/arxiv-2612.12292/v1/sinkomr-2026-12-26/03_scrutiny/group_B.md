# Scrutiny, group B: Segmentation and growth kinetics

### B-01: Agent-built segmentation

**Claim (verbatim).** "an AI agent develops and executes an image segmentation workflow in response to an expert-defined request, enabling quantitative measurement of coverage and growth kinetics" (Abstract)

**Internal evidence.** Note S1 shows the agent writing and running a threshold analysis; Methods gives thresholds; Fig. S4 shows overlays on 17 of 30 frames. Recomputing coverage as count x mean area / 60013 um2 from Fig. S5 reproduces the Fig. 3d values where they are not adjusted (B-05). The mask includes precursor particles, as p. 11-12 says: 8-9.6 % 'coverage' before growth, against 28.4 % at the end.

**Literature.** Overlap with a manual reference is the usual check on a segmentation [C-014].

**Alternatives.** Part of the area change could come from contrast changes, precursor particles shrinking or being consumed, or focus steps. Fig. 4c shows the pre-growth specks fading between 28 s and 960 s.

**Standard practice.** A hand-labelled mask on a few frames with an overlap score, and the sensitivity of coverage to the three thresholds (P-14, P-7). Neither is given. The pipeline was developed on the frames it analyses, and the first frame and display curve were chosen on them (P-5).

**Strongest reading.** An agent produced a classical pipeline, without model training, whose area curve follows the visible growth of domains; absolute coverage and derived kinetics have unknown error.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Note S1; Methods p. 21-22; C-014
- **Would settle it:** Manual annotation of several frames (overlap score) and coverage and rate under varied thresholds.
- **Summary:** An agent-written threshold pipeline runs, but its accuracy is not validated and static precursor particles are counted.

### B-02: Transcript of the agent session

**Claim (verbatim).** "The related prompt given to the agent to develop the segmentation code, as well as an abbreviated transcript of the interaction, is given in Supplemental Note S1." (p. 9)

**Internal evidence.** The transcript (messages 205-219) gives coverage 3.06 % to 21.06 % and a velocity of 0.1006 um/s. Fig. 3 gives 8.7 % to 28.4 % and the text 0.09-0.12 um/s. The thresholds, the first-frame selection, the monotonic adjustment and the Gaussian added to the displayed rate (Methods) do not appear in it.

**Literature.** Not applicable.

**Alternatives.** A later, unprinted session or hand edits could have produced the final pipeline.

**Standard practice.** The final code and the exchange that produced it (P-2).

**Strongest reading.** The transcript shows how a first version was made.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Note S1 p. 29-31; Methods p. 21-22
- **Would settle it:** The final script, with the transcript through to the version used.
- **Summary:** The transcript stops at an earlier analysis whose numbers differ from those reported.

### B-03: Fig. S4 masks

**Claim (verbatim).** "Segmented masks corresponding to raw optical micrographs in Figure S3." (Fig. S4 caption)

**Internal evidence.** In the image embedded in the PDF, the panels from 960.0 to 988.9 s show the same dark specks as Fig. S3 with no overlay; overlays appear from 991.4 s. Fig. S5 reports about 400 components for these frames, and Fig. 3c shows a mask at 960 s.

**Literature.** Not applicable.

**Alternatives.** A figure-assembly error is the simple reading; the numbers in Fig. S5 show masks were computed.

**Standard practice.** Each mask panel shows its mask (P-11).

**Strongest reading.** Fig. S4 shows masks for 17 of the 30 frames.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4; Fig. S3
- **Would settle it:** A corrected Fig. S4.
- **Summary:** Thirteen of the thirty panels (960.0-988.9 s) show the raw frame with no mask.

### B-04: Pre-growth coverage range

**Check.** From Fig. S5, the minimum is near 967 s (398 x 12.2-12.5 um2 / 60013 um2 = 8.1-8.3 %) and the maximum before 994 s is 9.5-9.7 %. Fig. 3d does not show the 8.1 % point (B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5
- **Summary:** Count times mean area from Fig. S5 gives 8.1-9.7 % with about 0.2 % reading uncertainty.

### B-05: Plotted points are adjusted

**Claim (verbatim).** "reported coverage values and mechanistic interpretation were based only on the segmented data points." (Methods, p. 22; Fig. 3d legend "Real data points")

**Internal evidence.** Methods says downward fluctuations of raw coverage were replaced by the preceding value plus a small increment before differentiation. Digitising Fig. 3d and Fig. S5 from the embedded images: the two agree within 0.15 % at most times, but at 967.2 s Fig. 3d plots 9.0 % while Fig. S5 implies 8.1-8.3 %, and at 989.0 s 9.5 % against 9.2 %. From 962 to 977 s Fig. 3d is flat at 9.0 % while the Fig. S5 values fall and rise. So the plotted points are the adjusted series. The values quoted on p. 11 (for example the 8.1 % minimum) do follow the segmented values, and the guide curves are not used as data. Methods also says the first frame was chosen, within +/-60 frames, to target an initial rate of 0.1 percentage points per s; it was taken at 961.03 s and plotted at 960 s. A Gaussian was added to the displayed rate curve at 1009.2 s; that curve is labelled a guide.

**Literature.** Not applicable.

**Alternatives.** Reading error (about 0.2 %) cannot produce a 0.7-0.9 % difference.

**Standard practice.** Raw points plotted as raw; adjusted series marked as such (P-13).

**Strongest reading.** The peak rate is unaffected: from Fig. S5 values, (22.49 - 17.00)/4.8 s = 1.14 % per s at 1008.3 s. The pre-growth baseline and the near-zero early rates in Fig. 3e are partly imposed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d; Fig. S5; Methods p. 22
- **Would settle it:** Replot Fig. 3d,e from the unadjusted per-frame values with the true frame times.
- **Summary:** Quoted values follow the segmentation, but the points labelled real in Fig. 3d follow the monotonicity-adjusted series.

### B-06: Background and the derivative

**Claim (verbatim).** "Because the coverage rate is obtained by differentiation with respect to time, this background does not contribute to the inferred rate of increase in WS2 coverage." (p. 12)

**Internal evidence.** The pre-growth coverage wanders by 1.5 % and the early rate was adjusted (B-05).

**Literature.** None cited.

**Alternatives.** Precursor particles shrinking, wetting or being covered by domains would change their area during growth.

**Standard practice.** Track the pre-growth particle pixels as a separate class.

**Strongest reading.** A constant additive background cancels; its constancy during growth is assumed. The effect on a 1.14 % per s peak is likely small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5; Fig. 4c
- **Would settle it:** Rate computed with pixels of the pre-growth mask excluded.
- **Summary:** True only if the precursor area is constant and not overgrown, which is not measured.

### B-07: Coverage curve

**Check.** Fig. S5 gives 197 x 68.3 um2 = 22.5 % at 1010.7 s and 28.4-28.6 % at 1030 s. These are mask areas that include precursor particles (B-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d; Fig. S5
- **Summary:** Both figures give these values.

### B-08: Monolayer assignment

**Claim (verbatim).** "Ex situ Raman of representative WS2 monolayer from the growth experiment in Figure 3." (Fig. S6 caption; also p. 11-12)

**Internal evidence.** Fig. S6 peaks: 353 +/- 1 and 421 +/- 1 cm-1. No photoluminescence, height or contrast measurement is given.

**Literature.** Monolayer values reported by sources opened here are about 356 and 417 cm-1 [C-010] and 357.7 and 419.2 cm-1, separation 61.5 cm-1, with 2LA(M) at 353.4 cm-1 [C-001].

**Alternatives.** The 353 cm-1 maximum is probably the 2LA(M) composite, so the 68 cm-1 separation overstates the E2g-A1g gap. A1g at 421 is above both monolayer values, as it would be for few layers, strain or doping differences, or a calibration offset.

**Standard practice.** Fit E2g apart from 2LA(M), give the calibration, and add photoluminescence or AFM (P-16).

**Strongest reading.** The spectrum identifies WS2; the layer number is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6; C-010; C-001
- **Would settle it:** Photoluminescence map or AFM of the same domains, and a deconvolved fit with a Si reference.
- **Summary:** Peaks at 353 and 421 cm-1 do not by themselves identify a monolayer.

### B-09: Peak coverage rate

**Claim (verbatim).** "The coverage rate reaches a maximum of approximately 1.14 % s−1 at 1008.3 s before decreasing" (p. 12)

**Internal evidence.** Central difference from Fig. S5: (22.49 - 17.00) % / 4.8 s = 1.14 % per s.

**Literature.** Not applicable.

**Alternatives.** Threshold choice changes mask area and so the rate; see B-01.

**Standard practice.** An uncertainty from threshold variation would be expected (P-3); none is given.

**Strongest reading.** For this mask and field of view the peak area rate is 1.14 % per s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e; Fig. S5
- **Summary:** Recomputed from Fig. S5: 1.14 % per s.

### B-10: Area rate versus lateral rate

**Check.** The coverage rate measures area gained from lateral spreading; it is not the lateral (edge) velocity, which the next paragraph derives by dividing by perimeter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 12
- **Would settle it:** Wording: areal growth rate.
- **Summary:** A rate in % per s is an areal rate; a lateral rate in um per s needs the perimeter.

### B-11: Edge velocity

**Claim (verbatim).** "triangle and circle approximations were 0.092 µm s-1 and 0.118 µm s-1, respectively" (p. 12)

**Internal evidence.** Arithmetic checks: dA/dt = 0.0114 x 60013 = 684 um2/s; circles, P = 228 x 2 sqrt(pi x 51.2) = 5.78 mm, v = 0.118 um/s; equilateral triangles, P = 228 x 32.6 um = 7.44 mm, v = 0.092 um/s. But the 228 components include the precursor specks that made up about 400 components of 14 um2 before growth, whose edges do not advance.

**Literature.** See B-12 to B-14.

**Alternatives (reviewer's estimate, assumed numbers).** If half of the 228 were static 14 um2 specks, the other 114 would have mean area (11674 - 114 x 14)/114 = 88 um2, P = 3.8 mm (circles) and v = 0.18 um/s. Irregular or merged shapes have longer perimeters than either model and would lower v. The bias can run either way, by up to about a factor of 2.

**Standard practice.** Perimeter measured from the masks, or tracked edges of isolated domains (P-3).

**Strongest reading.** The mean edge velocity is of order 0.1 um/s. p. 12 itself says the geometry and active perimeter were not determined, calls the value an ensemble estimate and advises caution in the comparisons; the abstract and conclusion quote no velocity. The paper's placing of it in a 'moderate range' survives a factor of about 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12; Fig. S5
- **Would settle it:** Track edge advance of isolated domains in the existing video.
- **Summary:** The perimeter includes non-growing particles and assumes equal shapes; the quoted range is not an uncertainty.

### B-12: Comparison with operando SEM

**Check.** [C-001] gives 'around 75 nm/s in the inner halo region' at 700 °C under 0.1 mbar DMDS, an extrapolation; on the droplet surface it reports over 1 um/s. The order-of-magnitude comparison holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The source gives about 75 nm/s at 700 °C.

### B-13: Comparison with quartz ribbons

**Check.** [C-006]: abstract read; it gives no rate. Publisher returned 403; OpenAlex lists no open copy and the arXiv title search found none.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006
- **Would settle it:** The full text of ref. 24.
- **Summary:** The full text could not be opened and the abstract gives no rate.

### B-14: Comparison with faster methods

**Check.** [C-007] 14.4 um/min = 0.24 um/s; [C-008] about 30 um/min = 0.50 um/s with K2WS4; [C-009] up to 45 um/s, largest domain, ex situ. The first two were read as abstracts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007; C-008; C-009
- **Summary:** 14.4 um/min, about 30 um/min and up to 45 um/s match.

### B-15: Three intervals

**Check.** Visible in Fig. 3d,e and in Fig. S5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d,e
- **Summary:** The curve shows a plateau, a rise and a plateau.

### B-16: Merging

**Check.** Count falls from about 400 to 150 and mean area rises from 14 to about 115 um2; merged clusters are visible in Fig. S4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5; Fig. S4
- **Summary:** Fig. S5 shows both trends and Fig. S4 shows merged domains.

### B-17: WS2 identification

**Check.** Fig. S6 shows the 2LA(M)/E2g feature, A1g and weaker modes as expected for WS2 [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S6; C-010
- **Summary:** The spectrum shows the WS2 modes.

### B-18: Saved development time

**Claim (verbatim).** "it relegates the code development of the relatively complex analysis pipeline to the agent, reducing the initial development time significantly" (p. 13)

**Internal evidence.** Note S1 time stamps cover a few minutes for a first pipeline; no comparison is made and the final version's history is not shown.

**Literature.** None cited.

**Alternatives.** Time spent tuning and checking the output may offset the gain.

**Standard practice.** State the time to a validated result against a named baseline.

**Strongest reading.** A first working script was produced quickly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13; Note S1
- **Would settle it:** Total time to the final pipeline, against a stated manual baseline.
- **Summary:** No development time or baseline is measured.

## Group B summary

- Verdicts: 8 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
