# Base Drill

Practice number conversions and check your reasoning after each question. The quiz runs offline and keeps score until you change modes or reload.

## Start a quiz

[Download Base Drill](https://github.com/ghostgamer098/base-drill/archive/refs/heads/main.zip), extract the ZIP and open `index.html` in a browser. Choose a mode, enter your answer and select **Check**.

| Mode | Example | Answer |
| --- | --- | --- |
| Mixed bases | Convert hexadecimal 3B to decimal | `59` because 3 × 16 + 11 = 59 |
| 5-bit unsigned | Write decimal 16 in binary | `10000` |
| 5-bit two’s complement | Write decimal 16 in five signed bits | `X` because the range is −16 through 15 |
| 5-bit two’s complement | Write decimal −9 in five signed bits | `10111` because 32 − 9 = 23 |

Questions are random. In five-bit modes, include leading zeros and enter `X` for any value outside the range.

## First contribution idea

Add a four-bit two’s complement mode. Keep the existing modes working and test −9, −8, 7 and 8. The expected answers are `X`, `1000`, `0111` and `X`.

## Contributing

[Report a problem or propose a change](https://github.com/ghostgamer098/base-drill/issues/new). Include the mode, question and answer you entered, what you expected and what happened. Corrections to explanations are welcome.

For a code change, fork the repository, edit `index.html` and add a case to `test.py`. Run these commands from the project folder with Python 3 in a virtual environment.

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

Open a pull request describing the change and the checks you ran. Python is only needed for automated browser tests.

[MIT license](LICENSE) · Initial version created with ChatGPT.
