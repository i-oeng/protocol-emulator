# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


async def start(dut, period):
    """Start a 100 kHz clock, set the blink period on ui_in, and reset."""
    cocotb.start_soon(Clock(dut.clk, 10, unit="us").start())
    dut.ena.value = 1
    dut.uio_in.value = 0
    dut.ui_in.value = period
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    dut.rst_n.value = 1


async def led_runs(dut, cycles):
    """Sample the LED every clock; return how many clocks it stayed at each level."""
    samples = []
    for _ in range(cycles):
        await ClockCycles(dut.clk, 1)
        samples.append(int(dut.uo_out.value) & 1)
    runs, n = [], 1
    for a, b in zip(samples, samples[1:]):
        if a == b:
            n += 1
        else:
            runs.append(n)
            n = 1
    return runs[1:]  # the first run may have started before sampling did


@cocotb.test()
async def test_blink_period(dut):
    for period in (1, 3, 8, 0):
        await start(dut, period)
        expected = period or 256  # ui_in = 0 means the longest period
        runs = await led_runs(dut, expected * 6 + 2)
        assert len(runs) >= 3, f"LED barely toggled with ui_in={period}: {runs}"
        assert all(r == expected for r in runs), f"ui_in={period}: runs {runs}"


@cocotb.test()
async def test_lower_period_applies_at_once(dut):
    await start(dut, 200)
    await ClockCycles(dut.clk, 50)  # the counter is now far past the new period
    dut.ui_in.value = 3
    runs = await led_runs(dut, 20)
    assert len(runs) >= 3 and all(r == 3 for r in runs), f"runs {runs}"
