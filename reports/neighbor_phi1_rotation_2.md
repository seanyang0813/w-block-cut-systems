# phi1 rotation 2 shortest Hurwitz path

Schema: `huang-hurwitz/factorization-certificate/v1`

Initial: (1, 2, 3, 4)

1. `forward_hurwitz at 0` -> (1 2 1^-1, 1, 3, 4)
2. `forward_hurwitz at 1` -> (1 2 1^-1, 1 3 1^-1, 1, 4)
3. `forward_hurwitz at 2` -> (1 2 1^-1, 1 3 1^-1, 1 4 1^-1, 1)
4. `inverse_hurwitz at 0` -> (1 3 1^-1, 1 3^-1 2 3 1^-1, 1 4 1^-1, 1)
5. `inverse_hurwitz at 1` -> (1 3 1^-1, 1 4 1^-1, 1 4^-1 3^-1 2 3 4 1^-1, 1)

Final: (1 3 1^-1, 1 4 1^-1, 1 4^-1 3^-1 2 3 4 1^-1, 1)
