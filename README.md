# Paged at 3am

[![make.fun bounty](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/nonicon/PagedAt3am/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/nonicon/PagedAt3am/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)

A one-line prediction for the make.fun bounty "Your Job in 2027: The
Sharpest Line". The entry names a specific job, programmers, and pins
the twist to an insider detail of that work: the 3am on-call page.
AI does not remove the programmer; it removes the author, then wakes
a human to answer for production code nobody was awake to write.

## The line

> By 2027, AI won't replace programmers; it will page them at 3am to debug production code no human was awake to write.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=out python3 main.py
```

The program is standard-library only, needs no network, clears only
the contents of the output directory, and writes the line (117
characters, within the 140-character gate) to `entry.txt`.

## License

MIT. See [LICENSE](LICENSE).
