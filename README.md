[![make.fun · u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/mytlyy0745/smart-fridge-2am-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/mytlyy0745/smart-fridge-2am-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

# What Your Smart Fridge Judges You For at 2 AM

A judged-artifact entry for the make.fun competition
`u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054`.
The program writes exactly one short sentence: the message a smart fridge
would send to the family group chat after watching someone open its door
for the fourth time at 2 AM.

## Entry

> @Mom, 2:11 AM update: fourth opening, nothing taken — he's losing a staring contest to the cheesecake again, and my light just clocked in for its fourth shift.

160 characters including the trailing newline.

## How to run

```bash
python3 main.py
```

This writes the entry (UTF-8, within the 1–180 character limit including
the trailing newline) to `/output/entry.txt`, falling back to `./entry.txt`
if `/output` is not writable, and prints the entry with its character count.
Standard library only; no dependencies.
