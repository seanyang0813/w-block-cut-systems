# phi1 rotation 1 shortest Hurwitz path

Schema: `huang-hurwitz/factorization-certificate/v1`

Initial: (1, 2, 3, 4)

1. `inverse_hurwitz at 0` -> (2, 2^-1 1 2, 3, 4)
2. `inverse_hurwitz at 1` -> (2, 3, 3^-1 2^-1 1 2 3, 4)
3. `inverse_hurwitz at 2` -> (2, 3, 4, 4^-1 3^-1 2^-1 1 2 3 4)

Final: (2, 3, 4, 4^-1 3^-1 2^-1 1 2 3 4)
