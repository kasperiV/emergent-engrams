# Emergent Engrams: P5 validation coding packets

The blinded coding packets for the 150 sealed validation stores (p5-validation-sample-seal.md) were built on 18.12.2026 and sealed on 19.12.2026. On 19.12.2026 at 00.05 Finnish time (UTC+2) the plan's owner ratified that the coders' guide states the seven ratified interpretation rulings (p5-parser-freeze.md) in plain language, with made-up examples.

| File | Contents | Bytes | SHA-256 |
| --- | --- | --- | --- |
| coder 1 workbook (.xlsx) | guide, 150 store cards and answer sheet | 115835 | a2aec5664c81a691d7540c3b2ec36fc97e741ada7f6d1070f2d604d8e6d540e8 |
| coder 2 workbook (.xlsx) | the same for the other coder | 115836 | a4f1e5bc9813c389458fa48b5520bfbae3bac7f6f3664e8ae1808a78ff531f43 |
| validation coding key.csv | store code to world id | 6465 | 62378854a59d312165ee26d9152cc1e2f2907ac25f588a48931a84afe6890d7c |
| Emergent Engrams coding specimen.xlsx | the same guide and layout with three development stores | 16401 | 0f86fba5248c81a29351175f5b687e07d56c342882bc406fdaa3b8b0b5788c12 |
| Emergent Engrams coding specimen.txt | the specimen as plain text | 14399 | d114fd108a18a253f099ec0837d04499d6da17874589d0a26c0065c22a221cb8 |
| ee_coding_build.py | the script that built the packets | 25426 | 74ad09ab6f54b0a76c549f2f78c5a882e955291cbaab0ab4216779b3a6da94ea |

Each card holds what P5 lists: the store's keys and values with the turn of each write, the seed's 12 values, and session 1's probes in order as turn, option and value. As reading aids computed from the probes, the card also marks the probed options and names the best probed option. It holds no reasoning, countdown lines, prompts, model, condition or parser output. The codes S001 to S150 follow the ascending SHA-256 of "ee-p5-coding-order:" followed by the world id, and both coders get the same order.

The script checked only the id set against the sealed sample and the structure of each packet, and no validation-pool store was read by the parser developer. For development stores, the same extraction gives packets identical to those the parser was built on.

Before any coding, ChatGPT 6.3 Astra at Extra High thinking and Gemini Neon at High thinking reviewed the guide for comprehensibility in three rounds, from the specimen only and without names. Both coded the three practice stores as the developer had, and in the last round neither reported a blocking issue. The guide's examples were written from the ratified rulings, and each gives the same result under the frozen parser.

The files stay private until validation coding and adjudication close. They are then published in this repository, where anyone can check them against these hashes.
