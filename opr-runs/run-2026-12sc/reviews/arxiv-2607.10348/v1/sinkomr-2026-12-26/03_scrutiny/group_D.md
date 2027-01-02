# Group D: temperature evolution

σsc(H) computed by this review as sqrt(σ² − σn²) from the xH values read off Fig. 2 (σ) and Fig. 3(b) (σn, 28 K), in µs⁻¹:

| T (K) | 0.1 T | 1 T | 2 T | 3 T | 5 T | 8 T | local maximum |
|---|---|---|---|---|---|---|---|
| 4 | .487 | .427 | .551 | .670 | .562 | .393 | 3 T |
| 6 | .487 | .416 | .529 | .625 | .544 | .400 | 3 T |
| 8 | .484 | .402 | .505 | .570 | .501 | .372 | 3 T |
| 10 | .477 | .386 | .488 | .495 | .437 | .305 | 3 T (flat 2–3 T) |
| 12 | .466 | .366 | .457 | .419 | .370 | .262 | 2 T |
| 14 | .449 | .340 | .397 | .337 | .303 | .212 | 2 T |
| 16 | .408 | .310 | .325 | .270 | .239 | .153 | 2 T (0.015 high) |
| 18 | .350 | .266 | .247 | .203 | .173 | .074 | none |
| 20 | .267 | .196 | .161 | .134 | .103 | .052 | none |
| 22 | .164 | .114 | .079 | .049 | .036 | .000 | none |

Phase 7 recovered the Fig. 2 marker positions from the PDF's vector graphics; they agree with this table within 0.007 µs⁻¹ and give the same maxima.

### D-01: ridge moves to lower field on warming

**Claim (verbatim).** "A contour representation of σsc(T, H) further reveals a ridge of local maxima whose field position, Hσ,max(T), shifts to lower fields upon warming" (abstract)

**Internal evidence.** The table shows the sampled maximum at 3 T for 4–10 K and at 2 T for 12–16 K. The neighbouring points move with it: a parabola through the highest point and its two neighbours (this review's estimate) puts the maximum at about 3.5 T at 4–8 K, 2.9 T at 10 K, 2.2 T at 12 K, 2.0 T at 14 K and 1.7 T at 16 K. The shift is therefore shown up to 16 K. The absence of a maximum above 16 K is judged in D-02.

**Literature.** No external source is needed.

**Alternatives.** The grid is coarse and no errors are shown, so the exact path of the ridge is not fixed.

**Standard practice.** σsc(H) cuts at several temperatures, with errors, and maxima located by a stated rule (P-9).

**Strongest reading.** As written, over 4–16 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted data show the maximum moving to lower field between 4 and 16 K; where the ridge ends is judged in D-02.

### D-02: the ridge disappears near Tc

**Claim (verbatim).** "and disappears near Tc." (abstract)

**Internal evidence.** At 18 K (Tc = 23.7 K, T/Tc = 0.76), 20 K and 22 K, σsc from the paper's own Fig. 2 values decreases at every step from 0.1 to 8 T (table above). The dashed line in Fig. 3(f) nevertheless continues through about 1.3 T at 18 K, 1 T at 20 K and 0.25 T at 23.5 K. The contour lines of Fig. 3(f) itself fall steadily with field there. Using the Eq. (1) curve for σn instead gives the same result (18 K: .350, .272, .257, .215). The 1 T versus 2 T difference at 18 K (0.019) is several times the reading uncertainty, and a maximum near 1.3 T would need σsc to rise from 0.1 T to 1 T, where it falls by 0.084.

**Literature.** No external source is needed.

**Alternatives.** A maximum confined between 0.1 and 1 T and missed in Fig. 2 could exist only with unshown 0.5 T data; it would not be the drawn line at 1–1.5 T.

**Standard practice.** A traced ridge should follow identified maxima (P-9).

**Strongest reading.** The maximum fades and is gone by 18 K, well below Tc.

Not counted as a headline claim: the title, the main findings of the abstract and the conclusions (p. 5) do not depend on where the ridge ends; the conclusions do not restate it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: Fig. 2(a–f) values at 18–22 K; Fig. 3(b)
- **Would settle it:** σsc(H) at 16–22 K including 0.5 and 1.5 T.
- **Summary:** The paper's plotted data show no local maximum from 18 K upward, so the ridge and its dashed line to Tc are not there.

### D-03: shift follows Hc2(T)

**Claim (verbatim).** "Since Hc2(T) decreases with increasing temperature, Hσ,max(T) is expected to move to lower values, exactly as observed." (p. 4)

**Internal evidence.** No Hc2(T) is given and no ratio b* is tested. Hc2,1 = 75 T and the fit component with Hc2,2 = 8 T, which alone carries the peak in Fig. 3(d), imply different b* (0.04 or 0.4). The sampled maxima are at 3 and 2 T (interpolated about 3.5 to 1.7 T, D-01), with none above 16 K (D-02).

**Literature.** Hc2(T) for x = 0.25 is not reported by the cited work [C-002].

**Alternatives.** Any field scale that falls on warming (magnetic, pinning-related) would move the maximum down too.

**Standard practice.** Plot Hσ,max against Hc2(T) (P-8).

**Strongest reading.** The direction of the shift is the one expected if the position scaled with Hc2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 4, Fig. 3(f)
- **Would settle it:** Measured Hc2(T) of this sample against the maximum positions.
- **Summary:** Only the direction of the shift is compared; no scaling with Hc2(T) is shown.

### D-04: anomaly belongs to the superconducting state

**Check.** The normal-state σ(H) is monotonic (Fig. 3b) and the maximum appears only on cooling below Tc (Fig. 2), so it is tied to the superconducting state. "Intrinsic" does not by itself select a mechanism, and the contour adds nothing beyond the σ(T) curves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The feature exists only below Tc.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
