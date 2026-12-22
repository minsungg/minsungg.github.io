# Minsung Ryu — Personal Website

Source code for [minsungg.github.io](https://minsungg.github.io).

A minimal, static academic homepage built with plain HTML and CSS. The site is deployed to GitHub Pages from the `main` branch using GitHub Actions.

## Structure

- `index.html` — homepage content
- `assets/css/site.css` — site styles
- `robots.txt` — crawler instructions
- `.github/workflows/deploy.yml` — deployment workflow

## Local preview

Open `index.html` in a browser, or run a local static server:

```bash
python -m http.server 8000
```

Then visit http://localhost:8000.

## Deployment

Pushing changes to `main` that affect the homepage, stylesheet, or deployment workflow triggers the GitHub Actions deployment.

## License

The original al-folio template included an MIT-licensed codebase. The upstream copyright and license notice are retained in [LICENSE](LICENSE).
