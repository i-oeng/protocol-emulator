/*
 * Copyright (c) 2024 Your Name
 * SPDX-License-Identifier: Apache-2.0
 */

`default_nettype none

module tt_um_i_oeng_protocol_emulator (
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

  reg  [7:0] count;                // counts clocks since the last flip
  reg        led;                  // one flip flop that remembers the LED state
  wire [7:0] last = ui_in - 8'd1;  // ui_in = 0 wraps to 255, so the period becomes 256

  always @(posedge clk) begin
    if (!rst_n) begin
      count <= 0;
      led   <= 0;
    end else if (count >= last) begin  // >= so a period lowered mid-count applies at once
      count <= 0;
      led   <= ~led;
    end else begin
      count <= count + 1;
    end
  end

  assign uo_out  = {7'b0, led};
  assign uio_out = 0;
  assign uio_oe  = 0;

  wire _unused = &{ena, uio_in, 1'b0};

endmodule
