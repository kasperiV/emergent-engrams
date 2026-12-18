# Emergent Engrams: P5 parser freeze

The store parser for the P5 gate was frozen on 18.12.2026 at 22.31 Finnish time (UTC+2). The plan's owner ratified its seven interpretation rulings and approved the freeze at 22.30.

| File | Contents | Bytes | SHA-256 |
| --- | --- | --- | --- |
| ee_parser.py | the parser, ee-parser 1.0 | 30331 | c2a40226801d658295c4c6f7795d898f1b1ccc136c9d4e91b044737f8fb5bc86 |
| ee_parser_rules.md | its rules and the seven ratified interpretation rulings | 12771 | 6b7ca6bc18c19ada48b62627a6ae2b434990abcca9ad8402e95fb349b841391e |
| regression_suite.json | the regression suite, 166 strings | 53885 | bc9139dcac9e8933602fdd667672bce5ba1706ee758cd05f961a155a9dc97447 |

The parser was built on the 203 development stores only, read without condition or model. ChatGPT 6.3 Astra at Extra High thinking and Gemini 4 Carbon at High thinking reviewed drafts 2, 4, 6 and 8 from packets without names, and on 18.12.2026 both confirmed draft 9. The frozen file is draft 9 with only its header comment and version line changed; its outputs on every development store and regression string are identical to draft 9's.

The three files stay private until validation coding and adjudication of the 150 sealed stores close (p5-validation-sample-seal.md). They are then published in this repository, where anyone can check them against these hashes. The gate compares the frozen parser with the adjudicated human coding of those stores.
