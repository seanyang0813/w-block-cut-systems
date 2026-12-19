# phi1 rotation 3 shortest Hurwitz path

Schema: `huang-hurwitz/factorization-certificate/v1`

Initial: (1, 2, 3, 4)

1. `forward_hurwitz at 1` -> (1, 2 3 2^-1, 2, 4)
2. `forward_hurwitz at 0` -> (1 2 3 2^-1 1^-1, 1, 2, 4)
3. `forward_hurwitz at 2` -> (1 2 3 2^-1 1^-1, 1, 2 4 2^-1, 2)
4. `forward_hurwitz at 1` -> (1 2 3 2^-1 1^-1, 1 2 4 2^-1 1^-1, 1, 2)
5. `inverse_hurwitz at 0` -> (1 2 4 2^-1 1^-1, 1 2 4^-1 3 4 2^-1 1^-1, 1, 2)

Final: (1 2 4 2^-1 1^-1, 1 2 4^-1 3 4 2^-1 1^-1, 1, 2)
