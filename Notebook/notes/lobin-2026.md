# LOBIN (Hong et al., 2026): in-network market prediction

**Citation:** X. Hong, C. Zheng, J. Lilley, S. Zohren and N. Zilberman, "In-network market prediction using machine learning and limit order books," arXiv:2608.02424v1, 3 Aug 2026. University of Oxford.
**Read:** 2–13 Nov 2026 (full read); facts rechecked 16 Nov
**Role in my project:** closest prior work and main comparison; source of my gap.

> Numbers marked *(check)* were noted while reading. Confirm the page or table before quoting them.

## Summary (3 sentences)
LOBIN builds a limit order book and runs a small machine-learning model inside a programmable network switch, so a price-direction prediction comes out while the market-data packet passes through. It is written in P4 for an Intel Tofino switch (plus Tofino 2 emulation and the BMv2 software switch) and evaluated on one day of Nasdaq ITCH data for three stocks. Tree models on the switch keep reasonable accuracy relative to a server, at latency over 10% lower than a Nasdaq order-matching server benchmark.

## Data and set-up
| Item | Detail |
|---|---|
| Data | Nasdaq Historical TotalView-ITCH sample (same source as my project) |
| Day | Single day, 30 Jan 2020: no consecutive days in the source |
| Stocks | FANG (energy), EXC (utilities), AZN (healthcare); ~440K entries |
| Pre-processing | An open-source tool extracts one stock's messages from the binary file |
| Hardware | APS-Networks BF6064T-X (Intel Tofino), 100G links; Tofino 2 emulated; BMv2 |
| ML deployment | Planter framework (trained scikit-learn models → switch tables) |
| Task | Predict mid-price direction (up / down / stationary) over a fixed horizon *(check: 100 events)* |
| Metrics | Macro precision, recall, F1, accuracy; SMOTE for class imbalance |

## How the design works
- **Switch pipeline (PISA / match-action):** fixed number of stages, no loops, one register access per pass. Loops are unrolled; read-modify-write uses **recirculation** (packet passes through twice).
- **Order book:** a few price levels per side *(check: 3 on Tofino, 10 on BMv2)*; matching runs on add orders that cross the book (Sec. III).
- **Models:** tree-based (switch tables cannot multiply, so no neural networks on the switch).
- **Hybrid deployment:** switch answers when confident, otherwise forwards to a server model.

## Key numbers
| Result | Value | Where |
|---|---|---|
| Latency | >10% lower than Nasdaq order-matching server benchmark; microsecond-level | Abstract |
| Hybrid | ~45% of traffic, ~38% of transaction value handled in the switch; ~3% average change in error rate | Abstract |
| Tofino vs server | ~63.5% of server F1, ~71.6% of accuracy *(check)* | Results |
| BMv2 vs server | ~88–93% *(check)* | Results |
| Per stock | FANG lost little accuracy on Tofino; AZN lost much more *(check)* | Results |
| Latency reporting | Relative only (Tofino timings under NDA) | Results |

## Limitations
**Stated by the authors**
- Does not store MBO (per-order) state; cancellations/updates would need "minor changes" (Sec. VI).
- Book initialised with equal volume at each price level before messages are applied.
- One trading day only.
- Latency given as ratios, not absolute values.

**My critique**
- Without per-order state, ITCH cancels, executes and replaces (which give only a reference number) cannot be applied, so the book drifts from the real one.
- Re-runs matching that the exchange has already done; crossings probably come from that drift (my reading; verify against the ITCH spec).
- Switch input appears to be pre-extracted messages, not the raw ITCH byte stream (from the dataset paragraph; confirm).
- Tree models only; numerical precision is never varied as an experiment.
- No absolute latency, so not comparable with FPGA designs.

## What I reuse
- Same data source and task framing: up / down / stationary mid-price labels, macro-F1, class-imbalance handling.
- Report per-stock results, since they vary.

## How my project differs
| | LOBIN | Mine |
|---|---|---|
| Platform | Programmable switch | FPGA |
| Book | Price levels only | Order table + price levels, bit-exact vs golden model |
| Model | Trees | Logistic regression + small MLP |
| Precision | Not studied | 8 → 2-bit sweep |
| Latency | Ratios | Cycles and ns |

## Bibliography line
The main comparison: it builds the book and predicts on a switch from the same Nasdaq data, but keeps no per-order state, runs only tree models and reports latency only as ratios.
