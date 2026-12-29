# Paper I-B — source-repair verification addendum

**Date:** 2026-11-26  
**Current source:** `Paper1B-ExceptionalGeometry-v1_57.tex` in `Paper00-PapersMinimal-v4_036.zip`  
**Current source SHA-256:** `847d44ff479ca8ca80ea30b132da3684e7d0693d7b8a07537faf90055f0c102e`  
**Prior full audit:** v1.52, report v1.10, **619/619** formal objects, 6 issue origins.

## Adjudication

All **six historical issue origins** `BH-IB52-G-0001`…`BH-IB52-G-0006` are **RESOLVED IN THE CURRENT v1.57 SOURCE** within their exact repaired mathematical scopes. Source diff, exact statements/proofs and independent arithmetic or geometry checks were replayed. This is **not** a new full audit of the 634-object current paper. Historical primary-left deck invariance remains false as a mathematical assertion: the corrected source instead uses the separate, I-A-proved opposite form with explicitly transported orientation, circle action and fixed-charge representation. No physical occurrence bridge is claimed.

| Historical origin | Current correction | Current anchor |
|---|---|---|
| G0001 Hopf action/descent | Opposite marked form, negative-right fibre, effective connection, fixed-charge inversion transport and orientation-compatible CS | `p1b:thm:v12-seifert-atlas` L5437; new `p1b:prop:fixed-charge-inversion-transport` L11557 |
| G0002 Gram condition | `κ(G)=2`, `κ(C)=√2` on nonzero image | `p1b:thm:cc20-dual-hopf-incidence` L15721 |
| G0003 all-sign Hurwitz | `P₂=(ε₀ε₁ε₂ε₃)P₁` | `p1:prop:finite-quadratic-covariant-space` L18874 |
| G0004 cosets | nontrivial C₃ cosets in S₃ normalizers, not Klein-four | `p1:thm:v340-reye-70-80` L21888 |
| G0005 vertex figure | icosahedral link, 20 triangular faces | `p1:thm:v365-600-cell-incidence` L23582 |
| G0006 dot product | distinguishes `p·k=c` from `(p·k)²=c²` | `p1:thm:petersen-bisector-simplex` L1831 |

## Evidence and limits

The exact current source is frozen as a one-file snapshot in this audit layer. The portable `Paper1B-TargetedRepairVerification-v1_1.py` runs 31 source and independent finite/algebraic checks (all PASS), including the all-sign Hurwitz domain, full A₅ normalizer census, 600 tetrahedral chambers and rank over F₁₀₁, and Seifert/Gram calculations. The earlier separately verified repair dossier is retained as provenance.

The current paper has **634 formal objects, 480 proof/proofsteps blocks**. Of the 619 objects from the v1.52 audit, 611 statement bodies are byte-identical and 8 statements have changed; **15 formal objects** are new since that audit. Even an identical statement does not prove that its later proof or imported prerequisites are unchanged. The v1.52 object-by-object dispositions remain historical, and a full current-source audit is still required to certify v1.57 exhaustively.

The 30 active peer paper roots were not modified by v4.036. Cross-paper source uses in current II-E and III-A are located, not globally re-audited. No new physical occurrence or constructor authorization, no constitutional change, and no new canonical assumption is inferred.

**Current six-issue disposition:** 6 source-resolved, 0 open *among these six*.  **Whole-paper v1.57 disposition:** `TARGETED_REPAIRS_VERIFIED_FULL_REAUDIT_PENDING`.
