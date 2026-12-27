# Phase 0: Extraction

## 1. Bibliographic header

- Title: Experimental realization of loss-induced quadrupole topology from a gapped trivial insulator in RLC circuits
- Authors as printed: Wenxue He, Chen Wang, Fan Yang, Hechen Ren (Tianjin University, Tianjin, China)
- Venue: arXiv preprint, cond-mat.mes-hall, 2 Nov 2026 (PDF dated 3 November 2026); 7 pages (6 pages of text and figures, references on pp. 6-7)
- Identifier and version reviewed: arXiv:2611.02435v1, https://arxiv.org/abs/2611.02435v1
- Publicly available: yes (arXiv)
- Notices: the arXiv abstract page (opened 2026-12-18) shows no comments field, no ancillary files, no correction, withdrawal or retraction notice. No published version was found or sought beyond that page.
- Supplementary Material: cited as Ref. [76], "[URL will be inserted by publisher]"; not supplied (see section 5).

## 2. Abstract (verbatim; the arXiv listing abstract is identical to the one in the PDF)

"Non-Hermitian topological transitions offer a route to controlling topology through dissipation, but their experimental signatures depend on how loss modifies the system's response. Here, we experimentally realize loss-induced quadrupole topology in a square-octagon RLC circuit whose ideal Hermitian limit is a gapped trivial insulator. Patterned grounding resistors introduce on-site loss while the conservative couplings remain fixed. Band spectra and biorthogonal nested Wilson loops identify a loss-driven topological transition accompanied by closure and reopening of the real line gap. Impedance spectroscopy and spatial maps reveal corner-localized responses consistent with the predicted quadrupole phase. Comparing two finite-loss configurations, we observe enhanced corner contrast at stronger patterned loss within the same predicted phase. These results connect dissipation-driven topology to observable boundary responses in RLC circuits."

## 3. Figures, tables and equations

Fig. 1 (p. 1): (a) eight-site square-octagon lattice (sites a-h), pi flux per square, hoppings t2 (orange), t1, -t1; purple sites (b, c, f, g) carry on-site loss -i*gamma. lambda = t2/t1, gamma_bar = gamma/t1. (b) Phase diagram of q_xy in the (lambda, gamma_bar) plane: dashed theory boundary, orange diamonds = simulated corner-response threshold, purple circles A-D = the four experimental configurations of Fig. 4 (filled = corner enhancement resolved, open = unresolved).
- Read from Fig. 1b: A at (0, 0) filled; B at (10, 0) open; C at (10, ~1.5e2) filled; D at (10, ~2.3e3) filled. Simulated diamonds at lambda = 4, 5, 6 lie below the dashed curve and those at lambda = 8, 10 above it; at lambda = 10 the diamond is at gamma_bar ~ 30 +/- 3 (read from the plot, log axis) against the analytic boundary 19.8 (text, p. 2). No simulated points for lambda < 4.

Eq. (1) (p. 2): H(k) = H0(k) - i*gamma*P_in. Eq. (2): U^dagger J(omega_c) U = i*omega_c*C1*H/t1. Eq. (3): Z_i(omega) = sum_n psi_n^R(i) [psi_n^L(i)]^* / j_n. Eq. (4) (p. 4): P(omega) = sum_i w_i^2 = sum_i |Z_i|^2 / [sum_i |Z_i|]^2, w_i = |Z_i| / sum_j |Z_j|, N = 128 nodes.

Text values (p. 2): Hermitian critical ratio lambda_c = sqrt(2); for lambda > sqrt(2), gamma_bar_c = 2*sqrt(lambda^2 - 2); at lambda = 10, gamma_bar_c ~ 19.8; gamma_bar = 1/(omega_c * R * C1); omega_c = [(2*C1 + C2)*L1]^(-1/2); numerical regularisation conductance eta*omega_c*C1 with eta = 1e-3 (not fitted).

Fig. 2 (p. 3): Hermitian LC circuit, lambda = 0.1 (C1 = 100 nF, C2 = 10 nF, L1 = 200 nH; nominal f_c ~ 0.777 MHz; 4x4 cells). (a) board photo, (b) schematic, (c) aggregate impedance ln Z versus omega/omega_c (experiment, LTspice, theory; shaded finite-circuit corner-mode window ~0.83-1.15 omega_c, read from plot +/- 0.02), (d)-(g) local |Z_i| maps at f = 0.241, 0.552, 0.839, 0.272 MHz (omega/omega_c = 0.311, 0.710, 1.080, 0.350).
- Fig. 2c: theoretical sharp resonance near omega/omega_c = 1; measured peak labelled (f) at omega/omega_c = 1.080, ln Z ~ 8.0 +/- 0.1; simulation peak near 1.08-1.09 at ln Z ~ 10.8 +/- 0.2 (read from plot); measured peaks (d), (e) at ln Z ~ 7.6 and 6.7.
- Fig. 2f (read from 300 dpi crop, +/- ~50 ohm): corners top-left, top-right, bottom-right ~ 850-900 ohm; bottom-left ~ 150 ohm; all other nodes < ~10 ohm on a 0-900 scale. Colour scales independent per map (d: 100, e: 25, f: 900, g: 18 ohm).

Fig. 3 (p. 4): lambda = 10 RLC circuit, R = 6.61 mohm (measured mean), f_c = 1.027 MHz. (a)-(c) local |Z_i| at f = 0.88, 0.96, 1.04 MHz (omega/omega_c = 0.857, 0.935, 1.013): bulk, edge, corner. (d) aggregate ln Z; (e) normalized P-tilde = P/P_max for experiment, simulation, theory; shading = theoretical corner-mode window 0.961 < omega/omega_c < 1.038.
- Fig. 3c (300 dpi crop, +/- 4 ohm): corners ~ 58 (top-left), 55 (top-right), 52 (bottom-left), 40 (bottom-right); one right-edge node ~ 33; all other ungrounded nodes < ~ 20; the 64 nodes in the 2x2 clusters (sublattices b, c, f, g) are at the bottom of the scale.
- Fig. 3a (scale 0-30): interior nodes up to ~ 28 ohm. Fig. 3b (scale 0-25): edge nodes up to ~ 22 ohm.
- Fig. 3e (read, +/- 0.03): experimental P-tilde baseline ~ 0.5 over 0.4-1.6 omega_c; markers (a) ~ 0.86 at omega/omega_c ~ 0.86, (b) ~ 0.89 at ~ 0.94, (c) ~ 0.98 at ~ 1.01; simulation and theory baseline ~ 0.05-0.09 with a single narrow peak to 1 at omega/omega_c ~ 1.
- Fig. 3d: measured aggregate ln Z peaks at ~ 6.8 (two broad maxima near 0.9 and 1.05 omega_c) against theory/simulation maxima ~ 8.0-8.4 near 0.95 and 1.05.

Fig. 4 (p. 5): (a) (lambda, gamma_bar) = (0.1, 0); (b) (10, 0); (c) lambda = 10, gamma_bar ~ 1.5e2, R = 100 mohm; (d) lambda = 10, gamma_bar ~ 2.3e3, R = 6.61 mohm. Spectrum (ln Z) plus map at omega = omega_c; C1 = 100 nF in (a), 10 nF in (b)-(d).
- Text values (pp. 5-6): corner-to-noncorner mean |Z| ratio at omega_c: 2.677 (c) and 7.671 (d); ratio against noncorner nodes without intentional grounding: 1.452 (c) and 3.870 (d). Simulated corner-response threshold in Fig. 1b: ratio >= 1.1 at omega = omega_c. No ratio is quoted in the main text for (a) or (b).
- Fig. 4a map (scale 0-150 ohm): bottom-left corner ~ 150, bottom-right ~ 100, top corners lower/olive; rest ~ 0 (read, +/- 15).
- Fig. 4b map (scale 0-1.5 ohm): no node stands out; many nodes 0.3-1.2.
- Fig. 4c map (scale 0-10 ohm, 300 dpi crop, +/- 1 ohm): corners ~ 7-9; edge and interior ungrounded nodes ~ 3-10 (several interior nodes at ~ 9-10); the 64 clustered nodes ~ 0-1.
- Fig. 4d map (scale 0-60 ohm, 300 dpi crop, +/- 5 ohm): corners ~ 52 (bottom-left), ~ 38 (top-left), ~ 38 (top-right), ~ 33 (bottom-right); other ungrounded nodes ~ 5-20; clustered nodes at the bottom of the scale.
- Fig. 4 spectra: (c) measured ln Z ~ 6.1 maximum near 0.9 omega_c, broad; (d) measured maxima ~ 6.8 near 0.9 and 1.05 omega_c, local dip at omega_c.

Disorder simulation (p. 5, values in SM figures not supplied): W up to 20% for Hermitian, R = 10 mohm loss-induced circuit with W = 10%: corner/noncorner ratio 12.007; "single selected realization at each relative disorder strength W".

## 4. Methods (as stated)

- Samples: 4 x 4 unit cells (128 nodes), open boundaries (p. 3, 4). Three nominal configurations: lambda = 0.1 (C1 = 100 nF, C2 = 10 nF, L1 = 200 nH; Fig. 2, Fig. 4a); lambda = 10 without grounding resistors (C1 = 10 nF, C2 = 100 nF, L1 = 200 nH; Fig. 4b); same lambda = 10 board with grounding resistors on b, c, f, g: R = 6.61 mohm measured mean (Fig. 3, Fig. 4d), R = 100 mohm (Fig. 4c) (pp. 3-5). "After characterizing the circuit without intentional resistive grounding, we connect resistors" (p. 3-4), so (b) and (d) are the same board; whether (c) is the same board and whether the lambda = 0.1 board is separate is not stated. Number of boards built is not stated.
- Components: capacitors and inductors "within 4% of their nominal values" (measured values); L2, L3 values and capacitor/inductor types not given in the main text. Grounding resistors: "measured mean resistance R = 6.61 mohm"; spread, count and measurement method not given in the main text.
- Measurement: TH2826A precision LCR meter, node-to-ground impedance probed one node at a time, after open- and short-circuit calibration (p. 3). Frequency range of the scans, number of frequency points, test-signal level, test-fixture/lead arrangement, averaging and repeat measurements: not stated in the main text (SM Sec. S5).
- Simulation/theory: full frequency-dependent circuit-Laplacian calculation; LTspice with 10 mohm series resistance on each capacitor and inductor (p. 3); theory includes a uniform conductance eta*omega_c*C1, eta = 1e-3.
- Topology: biorthogonal nested Wilson loops over the four-band subspace with Re eps < 0 (p. 2); numerical details in SM Sec. S2-S3 (not supplied).
- Stated loss values are "component-based estimates rather than direct loss measurements" (p. 4); gamma_bar evaluated at f_ref = 1.05 MHz for Fig. 1b markers; f_c = 1.027 MHz for scans.
- Not stated in the main text: the circuit's reference (what "ground" and the node-to-ground connection are at the probed nodes), the values of L2 and L3, the total parasitic/contact resistance per node, the uncertainty of any plotted impedance, any repeat measurement or second sample, the criterion for "bulk", "edge" and "corner" dominated, the measured corner/noncorner ratios for Fig. 4a-b, and the frequency at which each sample's corner peak sits.

## 5. Supplementary material

Supplied: none. Referred to and not supplied: SM Sec. S1 (flux and symmetry), S2 (nested Wilson loops), S3 (spectra, phase boundary), S4 (circuit matching conditions), S5 (measurement/processing procedures, corner-mode windows, ratios, Fig. S5), S6 (component nonidealities, loss conventions, modal analysis, critical resistance), S7 (disorder simulations, Figs. S3, S4). Ref. [76] reads "[URL will be inserted by publisher]". The arXiv abstract page lists no ancillary files; there is no published version to check. The data/code repository named under "Data availability" was not reachable from this run (codeocean.com is not allowed by this session's network settings), so the supplementary and raw data were not seen.

## 6. Data and code availability

"The raw data and the data-analysis code supporting the findings of this Letter are openly available in Code Ocean at https://doi.org/10.24433/CO.6211221.v1." (p. 6). The DOI resolver answered with a redirect; the target page could not be opened in this run.

## 7. Headline claims

1. Title/abstract: experimental realization of loss-induced quadrupole topology in a square-octagon RLC circuit whose ideal Hermitian limit is a gapped trivial insulator (p. 1; p. 6). Tier 2.
2. Abstract: patterned grounding resistors introduce on-site loss while the conservative couplings remain fixed (p. 1). Tier 1.
3. Abstract: band spectra and biorthogonal nested Wilson loops identify a loss-driven topological transition with closure and reopening of the real line gap (p. 1-2; SM). Tier 2.
4. Abstract: impedance spectroscopy and spatial maps reveal corner-localized responses consistent with the predicted quadrupole phase (p. 4-5). Tier 2.
5. Abstract: enhanced corner contrast at stronger patterned loss within the same predicted phase (p. 5-6). Tier 2.
6. Abstract/conclusion: these results connect dissipation-driven topology to observable boundary responses; "loss-controlled higher-order boundary responses" (pp. 1, 6). Tier 2.

## 8. Open questions

- Q-1: Both loss samples (gamma_bar ~ 1.5e2 and 2.3e3) lie 8 and 120 times above gamma_bar_c = 19.8; is there a lossy sample below threshold (a trivial lossy control) so that a transition, not only the presence of grounding, is seen? (p. 5, Fig. 1b)
- Q-2: At R = 6.61 mohm (1/R ~ 150 S against omega_c*C1 ~ 0.065 S) are the grounded sublattices effectively shorted to ground, and what is the response of a Hermitian circuit with those nodes simply grounded? (p. 3-4)
- Q-3: How was a 6.61 mohm mean resistance measured, with what spread, and how does it relate to contact, trace and series resistance of the board? (p. 4)
- Q-4: Measured |Z| at the clustered (grounded) nodes in Figs. 3-4 appears well above R; is a measurement offset or lead resistance present? (Figs. 3-4; derived in Phase 3)
- Q-5: Which ratio is the corner-response threshold of 1.1 applied to, and does it include grounded nodes whose |Z_i| is ~ 0? (p. 5, Fig. 1b)
- Q-6: Corner amplitudes are unequal in Fig. 2f (one corner ~ 6x lower) and Fig. 4d (52 vs 30 ohm); is the four-fold corner pattern of a quadrupole phase observed? (Fig. 2, 4)
- Q-7: What are the uncertainties of the ratios 2.677, 7.671, 1.452, 3.870 (repeat measurement, second board, component tolerance)? (p. 5-6)
- Q-8: Does P-tilde in Fig. 3e discriminate corner from bulk or edge responses, given markers (a) and (b) lie at ~ 0.86-0.89 of the peak? (p. 4)
- Q-9: What are the ratios for Fig. 4a and 4b, and the corner-to-noncorner ratio of the Hermitian trivial circuit? (p. 5)
- Q-10: The disorder results rest on one realization per W and on SM figures; what do ensembles give? (p. 5)
- Q-11: The paper reports measured features broader and lower than theory (Figs. 2c, 3d, 3e, 4); what linewidth/quality factor and parasitics set this? (pp. 3-4)
- Q-12: The Fig. 1b simulated threshold is given only for lambda >= 4, lies below the analytic boundary at lambda = 4-6 and above it from lambda of about 7 (~ 30 against 19.8 at lambda = 10); what sets the offset? (Fig. 1b)
- Q-13: Is the bulk topology (gap closing, edge dipole moments) probed experimentally in any way, or only the corner impedance? (p. 4-6)
- Q-14: The text and Fig. 4 labels give the same R = 6.61 mohm for the same board in Figs. 3 and 4d, but Fig. 3a-c use f = 1.04 MHz while Fig. 4d uses omega_c = 1.027 MHz; are these separate measurements? (Figs. 3, 4)
- No text addressed to a reviewer or to an AI system was found in the paper.
