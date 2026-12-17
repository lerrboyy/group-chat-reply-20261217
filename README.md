# The One Reply That Ends Any Group-Chat Argument

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/lerrboyy/group-chat-reply-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/lerrboyy/group-chat-reply-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

A make.fun entry: one program that writes a single message (25 words or
fewer) designed to end a heated group chat cold, to `/output/entry.txt`.

## The idea

Pleas to calm down invite replies. This line instead makes the next message
itself expensive: whoever types next volunteers to host Christmas, pay for
the turkey, and read the whole thread aloud to Grandma. Silence becomes
everyone's safest move, so the argument ends whatever it was about.

## Run

```sh
python3 -P -s main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=./out python3 -P -s main.py
```

Deterministic, no dependencies. The program self-checks the entry
(1-25 words, 1-280 characters, single line, UTF-8) before writing it
atomically, clearing only the output directory's contents.

## License

MIT
