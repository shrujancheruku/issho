# Fonts for every language (#654)

Throwaway build files for the font boards on the "Issho v2 screens" canvas.

- `fontcheck.py <dir>`: script coverage (Vietnamese, Cyrillic, Greek, Thai, kana, Han, Arabic, Hangul, Devanagari) and licence of every TTF in `<dir>`.
- `subset.py <dir> <out>`: subsets the candidate faces to Latin, Latin Extended and Vietnamese as TTF and woff2, to measure app size.
- `build.py <root>`: writes the Font* boards and notes into a canvas folder pulled with Artifact read; `sticky.txt` is the board's note text.

The TTFs came from the google/fonts repo (all SIL OFL 1.1) and are not committed.

Outcome: M PLUS 2 for text, Dela Gothic One for display, every other script from the device. See the resolution on #654.
