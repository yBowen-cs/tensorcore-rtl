# tensorcore-rtl
**02 / Next** · An independent educational matrix accelerator

How many cycles and bytes of data movement does a projection require? Compare an RTL implementation against a small integer software model. This project is independent of vendor implementations.

## Offline reference
Python 3.10+ from this folder. No FPGA, simulator or external packages needed for this step.

```sh
python demo.py
python -m unittest discover -s tests -v
```

Expected output matrix: `[[5, -5], [-3, -2]]`. The Python reference uses exact sums. The SystemVerilog file is an unfinished interface.

## First Codex prompt

> Run the Python reference tests. Help me work out the cycle table for the first output element. Then guide me through implementing one signed MAC and a self-checking testbench. Leave the array for later.

## Milestones

1. **One MAC.** Implement rtl/mac.sv. Following a reset edge, accumulate (2, 1), (-1, 3), (3, 2). Expect 2, -1, 5. Check stalls, simultaneous reset and enable, and two consecutive (-128, -128) products. Constrain exact comparisons to sums that fit signed 32 bits.
2. **One tile.** Add a 2×2 systolic array with skewed input streams. Trace fill, compute and drain cycles. Compare randomized outputs against demo.py.
3. **Scale.** Parameterize array size, tile a projection shape from inference-lab and measure utilization, bytes moved and cycle count. Compare dataflows under equal buffer constraints.
4. **Handoff.** Document an input/output contract for a small quantized perception layer for embodied-edge. Keep the Python backend usable without a simulator.

Use original RTL, portable tests and public tools. Record process assumptions alongside synthesis estimates. A first release should include self-checking RTL simulation, a timing diagram and a reproducible comparison.
