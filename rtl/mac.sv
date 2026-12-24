// Starter interface. Implement the sequential behavior in milestone 1.
// Synchronous reset wins over enable. Otherwise hold when enable is low.
module mac (
    input  logic clk,
    input  logic reset,
    input  logic enable,
    input  logic signed [7:0] x,
    input  logic signed [7:0] weight,
    output logic signed [31:0] acc
);
    // TODO: on enabled rising edges add the signed product to acc.
endmodule
