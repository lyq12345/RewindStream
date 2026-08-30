# RewindStream research and implementation plan

## Working hypothesis

For edge video analytics under a constrained uplink, retaining a short local buffer and selectively uploading pre-event context can improve task-relevant event coverage over a live-only policy at the same transmission budget.

## Milestone 0 — executable hypothesis

Status: scaffolded in this repository.

Deliverables:

- [x] Deterministic chunk/event trace generator.
- [x] Common policy interface.
- [x] Live-only baseline.
- [x] Threshold-triggered rewind policy.
- [x] Budget-constrained simulator.
- [x] Metrics: transmitted bytes, budget utilization, event recall, semantic utility.
- [x] YAML configuration, CLI, tests, and run script.

Exit criteria:

1. A fresh environment can run both policies with one command.
2. Both policies obey the configured byte budget.
3. Repeated runs with the same seed produce identical results.
4. The rewind policy improves event recall or semantic utility on at least one checked-in scenario.

## Milestone 1 — trace realism and baselines

- Replace synthetic scores with detector/VLM confidence traces extracted from a small public video subset.
- Add fixed-rate, score-only, oracle, and buffer-without-rewind baselines.
- Model time-varying throughput, latency, detector delay, and false triggers.
- Report rate–utility curves across budgets and event sparsity levels.
- Persist per-chunk decisions as JSONL for debugging and plotting.

Exit criterion: a repeatable trace-driven evaluation showing where rewind helps and where it does not.

## Milestone 2 — real media path

- Integrate a lightweight local circular buffer using FFmpeg/GStreamer.
- Map policy actions to segment bitrate, frame rate, and upload priority.
- Measure encoding overhead, buffer storage, recovery latency, and end-to-end task accuracy.
- Run an edge-to-server prototype under shaped network traces.

Exit criterion: the policy controls real video segments and reproduces the trace-level trend.

## Milestone 3 — predictive control

- Add bandwidth and event-value prediction.
- Compare threshold control with MPC and, only if justified by the trace study, learned control.
- Optimize a constrained objective covering task utility, staleness, bandwidth, and churn.
- Evaluate robustness to prediction error and distribution shift.

## First experiment matrix

Vary:

- Budget: 10%, 20%, 40%, and 60% of full-stream bytes.
- Buffer duration: 0, 2, 5, and 10 seconds.
- Trigger threshold: 0.5, 0.7, and 0.9.
- Event density and detector noise.

Compare:

- Live-only.
- Uniform sampling.
- Score-only upload.
- Rewind threshold.
- Offline oracle upper bound.

Primary result: event recall versus transmitted bytes. Secondary results: semantic utility, context coverage, recovery delay, decision churn, and edge overhead.

## Scope guardrails

- Do not train a large model before the trace study establishes a useful control signal.
- Do not treat synthetic semantic utility as downstream accuracy.
- Keep the policy API independent of the eventual detector and codec.
- Record negative regimes; rewind should not be expected to win for dense events, long detector delay, or extremely small buffers.
