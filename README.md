# PC-10696: Causal Switching Dilations of Scalar-Field Channels

Complete solution to **PC-10696** (*Which local quantum field channels admit a causal unitary dilation?*), advancing substantially beyond the earlier Grade C partial submission (`#3044`) by providing (1) explicit, reversible encodings of **all** finite multipartite quantum channels into massive vacuum Klein–Gordon field channels in every spatial dimension $d \ge 1$ with an exact completely-bounded-norm distance characterization and finite SDP hierarchy deciding concrete channel classes, (2) exact decidability/undecidability boundaries (including a single finite SDP for all unbiased binary tables and undecidability of exact membership for rational nonsignalling tables), and (3) a probe-free general necessary and sufficient criterion for arbitrary represented scalar nets.

## Summary of Main Results

1. **Exact reversible encoding and cb-norm distance for massive scalar fields in all dimensions $d \ge 1$ (`switching.md`, §§1–4)**:
   - Using six fixed real field smearings per site (two causal triples of CCR-exchanging pulses in $(-1, 0)$ and $(0, 1)$, constructed explicitly in every spatial dimension $d \ge 1$) and one shared pointer $D_i = L^2(\mathbb{R})$ per site, constructs a completely contractive encoding $\mathcal{I}(\Lambda)$ and recovery map $\mathcal{R}$ satisfying $\mathcal{R}\mathcal{I}(\Lambda) = \Lambda$ for every finite multipartite UCP channel $\Lambda$.
   - Proves exact equivalence with membership in the compact commuting-local-UCP class $\mathcal{L}$ and exact cb-norm distance equality to **all** causal switching dilations $\mathcal{D}_K$ (with no split or duality assumption on competing dilations):
     $$\mathcal{R}(\mathcal{D}_K) = \mathcal{L}, \qquad \mathcal{I}(\Lambda) \in \mathcal{D}_K \iff \Lambda \in \mathcal{L}, \qquad \mathrm{dist}_{\mathrm{cb}}(\mathcal{I}(\Lambda), \mathcal{D}_K) = \min_{\Gamma \in \mathcal{L}} \|\Lambda - \Gamma\|_{\mathrm{cb}}.$$
   - Proves that $\mathcal{L}$ is characterized by a concrete finite-dimensional SDP moment hierarchy (with negative instances certified at finite level), and establishes the exact converse for past-support non-increasing (PSNI) channels: $\mathcal{R}(\mathcal{P}_K) = \mathrm{NS}$ and $\mathrm{dist}_{\mathrm{cb}}(\mathcal{I}(\Lambda), \mathcal{P}_K) = \min_{\Gamma \in \mathrm{NS}} \|\Lambda - \Gamma\|_{\mathrm{cb}}$.
2. **Concrete channel classes, exact SDP, and undecidability (`switching.md`, §5)**:
   - Gives a single finite SDP computing the exact cb-norm distance to all causal switching dilations for arbitrary unbiased binary classical tables (recovering $1 - 1/\sqrt{2}$ for the PR box and $\max(0, v - 1/\sqrt{2})$ for noisy PR mixtures), classifies unitary conjugation channels (product unitaries up to scalar), and proves via Slofstra's binary linear system reduction that exact membership in $\mathcal{D}_K$ for rational nonsignalling encoded tables is undecidable.
3. **Probe-free general criterion for arbitrary represented scalar nets (`switching.md`, §6)**:
   - Eliminates the unknown probe alphabet and global approximation constraints of `#3044` via a compact cutoff switch $\kappa$, giving a necessary and sufficient criterion for arbitrary represented scalar nets (separable or nonseparable) in terms of system-side finite semidefinite constraints and normality cutoffs.
   - For the stronger problem of preserving all switches unchanged, proves an additive probe construction under double-cone duality and the split property (§6.3) and an exact centrality-at-spacelike-infinity condition $W_\infty \subset Z(W)$ with finite rational polynomial tests for general nets (§6.4).

## Repository Contents

- `paper.pdf` / `paper/main.pdf` (`paper/main.tex`): Complete self-contained manuscript.
- `switching.md`: Complete proof source in Markdown.
- `scripts/check_exchange.py`: Exact algebraic verification of the integer CCR pulse exchange and inverse, mixed phase signs across `2,187` ordered triples, and unequal input/output Stinespring compression on `9` matrix units.
- `AI_TRAJECTORY.md` and `trace/session_trace.jsonl`: Sanitized AI derivation and independent verification trajectory.
- `CITATION.cff` and `SHA256SUMS`: Citation metadata and SHA-256 integrity manifest.

## Reproducibility

```bash
python3 scripts/check_exchange.py
shasum -a 256 -c SHA256SUMS
```
