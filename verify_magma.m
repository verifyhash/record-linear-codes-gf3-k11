// Standalone Magma verification script for Release 126 (GF(3) [n, 11, d]_3 codes)
// Run: magma verify_magma.m
F := GF(3);

procedure CheckCode(fname, n, exp_d, exp_Ad)
    lines := Split(Read(fname), "\n");
    entries := [];
    for r in [1..11] do
        toks := Split(lines[r], " ");
        for c in [1..n] do
            Append(~entries, F!StringToInteger(toks[c]));
        end for;
    end for;
    G := Matrix(F, 11, n, entries);
    C := LinearCode(G);
    assert Dimension(C) eq 11;
    d := MinimumWeight(C);
    assert d eq exp_d;
    Ad := NumberOfWords(C, d);
    assert Ad eq exp_Ad;
    printf "[MAGMA PASS] [%o, 11, %o]_3 verified (A_%o = %o)!\n", n, d, d, Ad;
end procedure;

CheckCode("codes/gf3_n243_k11_d153_parent_G.txt", 243, 153, 58806);
CheckCode("codes/gf3_n223_k11_d135_G.txt", 223, 135, 276);
CheckCode("codes/gf3_n211_k11_d126_G.txt", 211, 126, 222);
CheckCode("codes/gf3_n197_k11_d116_G.txt", 197, 116, 168);
CheckCode("codes/gf3_n187_k11_d109_G.txt", 187, 109, 132);
quit;
