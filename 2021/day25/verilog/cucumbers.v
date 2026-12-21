// 2021 Day 25: Sea Cucumber, as a circuit.
//
// Every row of the sea floor is two W-bit registers: E marks the east-facing
// herd (>) and S the south-facing herd (v); bit c is column c. One clock cycle
// is one whole step:
//
// 1. The east herd looks first. A cucumber moves if the cell to its right
//    (wrapping round) is empty: movers = E & (empty rotated by one). Movers
//    leave their cell and arrive one to the right.
// 2. Then the south herd looks, at the floor *after* the east moves: a
//    cucumber moves if the cell below it (wrapping to the top row) is empty.
// 3. Both herds update together on the clock edge. `moved` says whether
//    anything moved in the step about to happen; the answer is the first
//    step on which it is 0.

module cucumbers #(
    parameter W = 10,
    parameter H = 9,
    parameter E_FILE = "e.mem",
    parameter S_FILE = "s.mem"
) (
    input  wire clk,
    output wire moved
);
    reg  [W-1:0] E [0:H-1];
    reg  [W-1:0] S [0:H-1];

    initial begin
        $readmemb(E_FILE, E);
        $readmemb(S_FILE, S);
    end

    wire [W-1:0] e_go  [0:H-1];  // east-facing cucumbers moving this step
    wire [W-1:0] e_new [0:H-1];  // the east herd after its move
    wire [W-1:0] s_go  [0:H-1];  // south-facing cucumbers moving this step
    wire [W-1:0] s_new [0:H-1];  // the south herd after its move
    wire [H-1:0] row_moved;

    genvar r;
    generate
        for (r = 0; r < H; r = r + 1) begin : row
            // step 1: bit c of empty_right is the cell at column c + 1
            wire [W-1:0] empty       = ~(E[r] | S[r]);
            wire [W-1:0] empty_right = {empty[0], empty[W-1:1]};
            assign e_go[r]  = E[r] & empty_right;
            assign e_new[r] = (E[r] & ~e_go[r]) | {e_go[r][W-2:0], e_go[r][W-1]};

            // step 2: the row below, after the east herd has moved
            wire [W-1:0] empty_below = ~(e_new[(r + 1) % H] | S[(r + 1) % H]);
            assign s_go[r]  = S[r] & empty_below;
            assign s_new[r] = (S[r] & ~s_go[r]) | s_go[(r + H - 1) % H];

            assign row_moved[r] = |e_go[r] | |s_go[r];

            always @(posedge clk) begin  // step 3
                E[r] <= e_new[r];
                S[r] <= s_new[r];
            end
        end
    endgenerate

    assign moved = |row_moved;
endmodule
