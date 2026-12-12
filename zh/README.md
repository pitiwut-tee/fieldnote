Files used by `chinese.html` for the character-writing practice.

- `hanzi-writer.min.js`: Hanzi Writer 3.7.3 by David Chanin, MIT licence (`LICENSE-hanzi-writer.txt`).
- `strokes.json`: stroke data for the characters the page practises, copied unchanged from hanzi-writer-data 2.0.1,
  which comes from the Make Me a Hanzi project and the Arphic fonts. Arphic Public License (`ARPHICPL.TXT`).

To add characters: `npm i hanzi-writer-data`, then add `<char>.json` from the package to `strokes.json` (key = the character).
