# The Agentic Observatory

Understand a paper in thirty seconds. Click only if it is useful to you.

A public mosaic, in Italian and English, of recent papers, research, company cases, technical posts and books on legacy codebase migration, agentic software factories and new ways of doing software engineering with AI.

Every card explains in plain words what was done, with a detailed description based on examining the full work, not only the abstract. When the full text is not accessible, the card says so. Why it matters is one memorable sentence, a super-summary that makes the work easy to recall. Each card also states the kind of evidence it carries, its limits, and where to read the source.

Live site: https://ltoscano.github.io/synthetici-research-lab-tao/it/ and https://ltoscano.github.io/synthetici-research-lab-tao/en/

## Propose a work

Anyone can propose a work with an issue or a pull request. Read [CONTRIBUTING.md](CONTRIBUTING.md).

## Structure

- `content/works/`: one JSON card per work.
- `scripts/validate.py`: checks on fields, dates, duplicates and languages.
- `scripts/build.py`: generates the static site in `site/`.
- `.github/workflows/deploy.yml`: publishes to GitHub Pages on every push to `main`.

## Privacy

The site uses no cookies, no tracking, and collects and stores no personal data. Heart favourites stay only in your browser.

## License

Observatory descriptions and data: CC BY 4.0. Site code: MIT.
Search and filters always run over the full loaded collection, never only the current page. The most recently added cards always come first, including within search and filters, and the latest batch carries a New badge. Every card in a batch shares the same `added` timestamp. The grid always fills its last row, with no empty cells. New works are loaded only if published within the last two years. Cards are never removed.
