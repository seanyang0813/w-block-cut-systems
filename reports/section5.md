# Huang Section 5 replay

Every offset below is zero-based and its end is exclusive. Each line is
independently compared using the faithful Artin action of `B_5`; only the
last capped 4-chain step uses `B_5/<(Delta^2)^2>`.

## 1. hamada -> s5.1

Previous: `$alpha D sigma E gamma F G`

- `two_chain_sigma` at tokens `[2:3]`: `sigma` -> `1 2 1 2 1 2 1 2 1 2 1 2`
- `two_chain_gamma` at tokens `[15:16]`: `gamma` -> `3 4 3 4 3 4 3 4 3 4 3 4`

Result: `$alpha D (12)^6 E (34)^6 F G`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 2. s5.1 -> s5.2

Previous: `$alpha D (12)^6 E (34)^6 F G`

- `braid_and_commutation` at tokens `[8:14]`: `1 2 1 2 1 2` -> `2 1 1 2 1 1`
  - `braid_1_2_1` at local token `0`
  - `braid_2_1_2` at local token `3`
  - `braid_2_1_2` at local token `2`
- `braid_and_commutation` at tokens `[15:21]`: `3 4 3 4 3 4` -> `4 4 3 4 4 3`
  - `braid_3_4_3` at local token `0`
  - `braid_4_3_4` at local token `3`
  - `braid_3_4_3` at local token `1`

Result: `$alpha D (12)^3 211 211 E 44 3443 (34)^3 F G`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 3. s5.2 -> s5.3

Previous: `$alpha D (12)^3 211 211 E 44 3443 (34)^3 F G`

- `E_naturality` at tokens `[11:17]`: `2 1 1 E 4 4` -> `4 4 3 2 1 1`

Result: `$alpha D (12)^3 (211)(44)3(211)(3443)(34)^3 F G`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 4. s5.3 -> s5.4

Previous: `$alpha D (12)^3 (211)(44)3(211)(3443)(34)^3 F G`

- `braid_and_commutation` at tokens `[2:8]`: `1 2 1 2 1 2` -> `2 1 1 2 1 1`
  - `braid_1_2_1` at local token `0`
  - `braid_2_1_2` at local token `3`
  - `braid_2_1_2` at local token `2`
- `F_naturality` at tokens `[21:28]`: `3 4 3 4 3 4 F` -> `2 3 4 3 4 3 4`

Result: `$alpha D 2112 11(211)(44)3(211)(3443)2(34)^3 G`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 5. s5.4 -> s5.5

Previous: `$alpha D 2112 11(211)(44)3(211)(3443)2(34)^3 G`

- `D_naturality` at tokens `[1:6]`: `D 2 1 1 2` -> `2 1 1 2 3`
- `braid_and_commutation` at tokens `[22:28]`: `3 4 3 4 3 4` -> `3 4 4 3 4 4`
  - `braid_3_4_3` at local token `2`

Result: `$alpha(2112)3(11)21144321134432(344344)G`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 6. s5.5 -> s5.6

Previous: `$alpha(2112)3(11)21144321134432(344344)G`

- `Gprime_naturality` at tokens `[26:29]`: `4 4 G` -> `Gprime 4 4`

Result: `$alpha211231121144321134432(3443)G'44`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 7. s5.6 -> s5.7

Previous: `$alpha211231121144321134432(3443)G'44`

- `cyclic_rotation_of_central_identity_word` at tokens `[0:29]`: `alpha 2 1 1 2 3 1 1 2 1 1 4 4 3 2 1 1 3 4 4 3 2 3 4 4 3 Gprime 4 4` -> `4 alpha 2 1 1 2 3 1 1 2 1 1 4 4 3 2 1 1 3 4 4 3 2 3 4 4 3 Gprime 4`
- `alphaprime_naturality` at tokens `[0:2]`: `4 alpha` -> `alphaprime 4`

Result: `$alpha'42112311211443211344323443G'4`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 8. s5.7 -> s5.8

Previous: `$alpha'42112311211443211344323443G'4`

- `braid_and_commutation` at tokens `[1:9]`: `4 2 1 1 2 3 1 1` -> `1 1 2 1 1 2 4 3`
  - `commutation_4_2` at local token `0`
  - `commutation_4_1` at local token `1`
  - `commutation_4_1` at local token `2`
  - `commutation_4_2` at local token `3`
  - `commutation_3_1` at local token `5`
  - `commutation_4_1` at local token `4`
  - `commutation_3_1` at local token `6`
  - `commutation_4_1` at local token `5`
  - `braid_1_2_1` at local token `2`
  - `braid_2_1_2` at local token `0`
  - `braid_1_2_1` at local token `3`
  - `braid_2_1_2` at local token `1`

Result: `$alpha'(11211243)211443211344323443G'4`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 9. s5.8 -> s5.9

Previous: `$alpha'(11211243)211443211344323443G'4`

- `alphadoubleprime_naturality` at tokens `[0:4]`: `alphaprime 1 1 2` -> `1 1 2 alphadoubleprime`
- `cyclic_rotation_of_central_identity_word` at tokens `[0:29]`: `1 1 2 alphadoubleprime 1 1 2 4 3 2 1 1 4 4 3 2 1 1 3 4 4 3 2 3 4 4 3 Gprime 4` -> `alphadoubleprime 1 1 2 4 3 2 1 1 4 4 3 2 1 1 3 4 4 3 2 3 4 4 3 Gprime 4 1 1 2`

Result: `$alpha''(11243)211443211344323443G'4(112)`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 10. s5.9 -> s5.10

Previous: `$alpha''(11243)211443211344323443G'4(112)`

- `Gprime_definition` at tokens `[24:29]`: `Gprime 4 1 1 2` -> `1 1 2 3 4`

Result: `$alpha''(11243)211443211344323443(112)34`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 11. s5.10 -> s5.11

Previous: `$alpha''(11243)211443211344323443(112)34`

- `cyclic_rotation_of_central_identity_word` at tokens `[0:29]`: `alphadoubleprime 1 1 2 4 3 2 1 1 4 4 3 2 1 1 3 4 4 3 2 3 4 4 3 1 1 2 3 4` -> `1 1 2 4 3 2 1 1 4 4 3 2 1 1 3 4 4 3 2 3 4 4 3 1 1 2 3 4 alphadoubleprime`
- `braid_and_commutation` at tokens `[19:25]`: `3 4 4 3 1 1` -> `1 1 3 4 4 3`
  - `commutation_3_1` at local token `3`
  - `commutation_4_1` at local token `2`
  - `commutation_4_1` at local token `1`
  - `commutation_3_1` at local token `0`
  - `commutation_3_1` at local token `4`
  - `commutation_4_1` at local token `3`
  - `commutation_4_1` at local token `2`
  - `commutation_3_1` at local token `1`

Result: `$1124321144321134432(11)3443234alpha''`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 12. s5.11 -> s5.12

Previous: `$1124321144321134432(11)3443234alpha''`

- `braid_and_commutation` at tokens `[24:27]`: `3 2 3` -> `2 3 2`
  - `braid_3_2_3` at local token `0`

Result: `$1124321144321134432113442324alpha''`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 13. s5.12 -> s5.13

Previous: `$1124321144321134432113442324alpha''`

- `braid_and_commutation` at tokens `[26:28]`: `2 4` -> `4 2`
  - `commutation_2_4` at local token `0`
- `alpha_double_to_prime` at tokens `[27:29]`: `2 alphadoubleprime` -> `alphaprime 2`
- `cyclic_rotation_of_central_identity_word` at tokens `[0:29]`: `1 1 2 4 3 2 1 1 4 4 3 2 1 1 3 4 4 3 2 1 1 3 4 4 2 3 4 alphaprime 2` -> `2 1 1 2 4 3 2 1 1 4 4 3 2 1 1 3 4 4 3 2 1 1 3 4 4 2 3 4 alphaprime`

Result: `$2112432114432113443211344234alpha'`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 14. s5.13 -> s5.14

Previous: `$2112432114432113443211344234alpha'`

- `braid_and_commutation` at tokens `[24:28]`: `4 2 3 4` -> `2 3 4 3`
  - `commutation_4_2` at local token `0`
  - `braid_4_3_4` at local token `1`

Result: `$211243211443211344321134(2343)alpha'`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 15. s5.14 -> s5.15

Previous: `$211243211443211344321134(2343)alpha'`

- `alpha_prime_to_sigma` at tokens `[27:29]`: `3 alphaprime` -> `sigma 3`
- `cyclic_rotation_of_central_identity_word` at tokens `[0:29]`: `2 1 1 2 4 3 2 1 1 4 4 3 2 1 1 3 4 4 3 2 1 1 3 4 2 3 4 sigma 3` -> `3 2 1 1 2 4 3 2 1 1 4 4 3 2 1 1 3 4 4 3 2 1 1 3 4 2 3 4 sigma`
- `two_chain_sigma` at tokens `[28:29]`: `sigma` -> `1 2 1 2 1 2 1 2 1 2 1 2`

Result: `$3211243211443211344321134234(12)^6`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 16. s5.15 -> s5.16

Previous: `$3211243211443211344321134234(12)^6`

- `braid_and_commutation` at tokens `[23:28]`: `3 4 2 3 4` -> `2 3 4 2 3`
  - `commutation_4_2` at local token `1`
  - `braid_4_3_4` at local token `2`
  - `braid_3_2_3` at local token `0`
  - `commutation_2_4` at local token `2`

Result: `$32112432114432113443211(23423)(12)^6`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 17. s5.16 -> s5.17

Previous: `$32112432114432113443211(23423)(12)^6`

- `abbreviate_W` at tokens `[18:26]`: `4 3 2 1 1 2 3 4` -> `W`

Result: `$321124321144321134W23(12)^6`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 18. s5.17 -> s5.18

Previous: `$321124321144321134W23(12)^6`

- `W_commutes_2` at tokens `[18:20]`: `W 2` -> `2 W`
- `W_commutes_3` at tokens `[19:21]`: `W 3` -> `3 W`

Result: `$3211243211(44321134)(23)W(12)^6`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 19. s5.18 -> s5.19

Previous: `$3211243211(44321134)(23)W(12)^6`

- `braid_and_commutation` at tokens `[10:18]`: `4 4 3 2 1 1 3 4` -> `2 3 4 3 3 2 1 1`
  - `commutation_1_3` at local token `5`
  - `commutation_1_3` at local token `4`
  - `commutation_1_4` at local token `6`
  - `commutation_1_4` at local token `5`
  - `braid_3_2_3` at local token `2`
  - `commutation_4_2` at local token `1`
  - `commutation_4_2` at local token `0`
  - `commutation_2_4` at local token `4`
  - `braid_4_3_4` at local token `2`
  - `braid_4_3_4` at local token `1`

Result: `$3211243211(23433211)23W(12)^6`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 20. s5.19 -> s5.20

Previous: `$3211243211(23433211)23W(12)^6`

- `abbreviate_W` at tokens `[5:13]`: `4 3 2 1 1 2 3 4` -> `W`

Result: `$32112W3321123W(12)^6`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 21. s5.20 -> s5.21

Previous: `$32112W3321123W(12)^6`

- `W_commutes_3` at tokens `[5:7]`: `W 3` -> `3 W`
- `W_commutes_3` at tokens `[6:8]`: `W 3` -> `3 W`
- `W_commutes_2` at tokens `[7:9]`: `W 2` -> `2 W`
- `W_commutes_1` at tokens `[8:10]`: `W 1` -> `1 W`
- `W_commutes_1` at tokens `[9:11]`: `W 1` -> `1 W`
- `W_commutes_2` at tokens `[10:12]`: `W 2` -> `2 W`
- `W_commutes_3` at tokens `[11:13]`: `W 3` -> `3 W`

Result: `$321123321123WW(12)^6`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 22. s5.21 -> s5.22

Previous: `$321123321123WW(12)^6`

- `abbreviate_Wprime` at tokens `[0:6]`: `3 2 1 1 2 3` -> `Wprime`
- `abbreviate_Wprime` at tokens `[1:7]`: `3 2 1 1 2 3` -> `Wprime`

Result: `$W'W'WW(12)^6`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 23. s5.22 -> s5.23

Previous: `$W'W'WW(12)^6`

- `baykur_korkmaz_terminal` at tokens `[0:16]`: `Wprime Wprime W W 1 2 1 2 1 2 1 2 1 2 1 2` -> `1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4`

Result: `$(1234)^10`

Independent equality: `True` in `faithful Artin action of B_5 on F_5` (digest `e7f3977a93431326ab538738a8e79d5acfc83c39a8e84ab06662a0bbb4244251`).

## 24. s5.23 -> identity

Previous: `$(1234)^10`

- `capped_4_chain_(1234)^10=I` at tokens `[0:40]`: `1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4` -> `I`

Result: `$I`

Independent equality: `True` in `genus-2 standard four-chain quotient` (digest `aa53878a2e7ae3bd75685c2569db1befa8b5bf9b4c78dd333e6f41f5dda83b2a`).
