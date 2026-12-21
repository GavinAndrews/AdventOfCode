// Testbench: clock the grid until a step moves nothing, and print that step.
`timescale 1ns / 1ns

module tb;
    `include "params.vh"  // W and H, written by make_mem.py

    reg clk = 0;
    wire moved;
    integer step = 0;

    cucumbers #(.W(W), .H(H)) dut (.clk(clk), .moved(moved));

    always #5 clk = ~clk;

    always @(posedge clk) begin
        step = step + 1;  // `moved` here is about the step this edge performs
        if (!moved) begin
            $display("Part 1: %0d", step);
            $finish;
        end
    end
endmodule
