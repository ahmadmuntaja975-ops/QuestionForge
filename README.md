# QuestionForge

Assemble a reproducible quiz with difficulty quotas and a separate answer key.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Each bank entry contains difficulty, prompt and answer. Sampling is without replacement within each difficulty.

## Example input

```json
{
  "seed": 42,
  "quota": {
    "easy": 1,
    "hard": 1
  },
  "bank": [
    [
      "easy",
      "2 + 2",
      "4"
    ],
    [
      "hard",
      "Binary 1011 in decimal",
      "11"
    ],
    [
      "easy",
      "5 squared",
      "25"
    ]
  ]
}
```

## Example result

```json
{
  "questions": [
    "2 + 2",
    "Binary 1011 in decimal"
  ],
  "key": [
    "4",
    "11"
  ]
}
```

## Reference check

The built-in test evaluates `len(output["questions"]) == 2 and "11" in output["key"]` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
