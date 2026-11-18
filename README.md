# fpga-itch-orderbook

An FPGA limit order book for Nasdaq TotalView-ITCH 5.0 market data, with a quantised neural network behind it that predicts short-term mid-price moves.

**Research question:** when a small neural network runs behind a hardware order book on one FPGA, how much prediction accuracy is lost as its numbers shrink from 8 to 2 bits, and how much latency and logic does each bit-width save?

Third-year individual project (ELEC0036), Department of Electronic and Electrical Engineering, UCL. Supervisor: Dr Robert Killey.

> **Status:** in progress (started November 2026). Sections marked *planned* are not built yet.

## How it works

```
ITCH 5.0 bytes ─▶ Decoder ─▶ Order table ─▶ Price levels ─▶ Features ─▶ Quantised NN ─▶ Up / down / flat
                                                 │                                         + cycle count
                                                 ▼
                                     Top 5 levels per side
                     (checked bit-exact against the Python golden model)
```

| Block | What it does |
|---|---|
| **Decoder** | Turns raw ITCH bytes into fields for the seven book-changing messages: A, F, E, C, X, D, U |
| **Order table** | Remembers every live order (reference number → side, price, shares). ITCH cancels and executions carry only the reference number, so this lookup comes first |
| **Price levels** | Fixed-tick array of running totals per price, with the best five levels on each side (adapted from He et al., FPL 2017) |
| **Features** | Top-of-book imbalance, order-flow imbalance and five-level depth |
| **Quantised NN** | Logistic-regression baseline and a small multilayer perceptron, quantised to 8, 6, 4, 3 and 2 bits |

## Goals

1. **Order book:** a Python golden model, then the decoder, order table and price levels in SystemVerilog, verified with zero mismatches and running on an FPGA board. Latency is measured in clock cycles.
2. **Model study:** train the models in Python and measure macro-F1 from floating point down to 2-bit fixed point (post-training quantisation).
3. **On-chip inference:** implement the quantised models in RTL behind the order book and measure the added latency and LUT, FF, DSP and BRAM use at each bit-width.

## Repository layout

```
fpga-itch-orderbook/
├── notebook/   # lab notebook, one Markdown file per week
├── golden/     # Python golden model and tests
├── rtl/        # SystemVerilog source
├── tb/         # cocotb testbenches
├── data/       # ITCH sample files (not committed: too large for git)
└── README.md
```

## Getting started

**Requirements:** Python 3.10+, Verilator, cocotb, and AMD Vivado for synthesis and the board.

**Data:** download one day of Nasdaq's public TotalView-ITCH 5.0 sample data and place it in `data/`. The files are several GB compressed and are read directly as `.gz`. The file format is described in Nasdaq's BinaryFILE specification.

**Run the golden model:** *planned*

**Run the testbenches:** *planned*

## Verification

The Python golden model is the reference. It is written independently of the RTL so the two cannot share the same mistake. After every message, the hardware's top five price levels on each side must match the golden model exactly. All prices are kept as ITCH integers (no floating point) so the comparison is bit-exact.

## Results

*Planned.* Per-message latency (cycles and ns), clock frequency, resource use, and macro-F1 against bit-width.

## Key references

- Nasdaq, *TotalView-ITCH 5.0 interface specification*.
- C. He, H. Fu, W. Luk, W. Li and G. Yang, "Exploring the potential of reconfigurable platforms for order book update," FPL 2017.
- X. Hong, C. Zheng, J. Lilley, S. Zohren and N. Zilberman, "In-network market prediction using machine learning and limit order books," arXiv:2608.02424, 2026.
- R. Cont, A. Kukanov and S. Stoikov, "The price impact of order book events," *J. Financial Econometrics*, 2014.
- M. Nagel et al., "A white paper on neural network quantization," arXiv:2106.08295, 2021.

## Academic note

This repository is coursework for an assessed UCL project. Please don't copy it for your own assessed work.
