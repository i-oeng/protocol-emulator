## How it works

An LED on `uo[0]` blinks at a rate set by the inputs. An 8 bit counter counts clock cycles; when it reaches the period on `ui[7:0]`, the LED flips and the counter starts again. So the LED changes every `ui_in` clocks, and `ui_in = 0` means 256 clocks. Lowering the period while the counter is running takes effect on the next clock.

This is the first step toward a programmable protocol emulator: the hardware stays the same, and the inputs decide what it does.

## How to test

Set the period on `ui[7:0]`, release reset, and watch `uo[0]`. At normal clock speeds the blink is far too fast to see, so use a very slow clock or a logic analyzer.

In simulation: `cd test && make -B`.
