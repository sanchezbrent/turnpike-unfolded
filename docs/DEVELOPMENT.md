# Development

Edit `source/index.html`, `source/styles.css` and `source/app.js`. Rebuild with
`python3 source/build.py`, then run `python3 scripts/check.py`. Commit source
and generated `dist/` files together.

Builds need Python 3. Checks also need Node.js on `PATH`, or `NODE_BIN` set to
its executable. No package installation is required.

`source/build_data.py` selects complete features from the retained NJDOT
response. Its milepost windows and exceptions produce an inspectable crosswalk
and provenance. Read [Data and methods](DATA.md) before changing it.

Inspect map, search, gallery, unfolding, details, rankings, adoption and My ramps
on desktop and phone in both themes. Check keyboard selection, dialog dismissal,
readability, overflow and selected-drawing URLs through reload/navigation.
Use the current Parkway site as the appearance/UI/UX reference.

## GitHub Pages

The build source is GitHub Actions. `pages.yml` checks the project, stages
`dist/` into `_site/`, uploads it and deploys from `main`. Pull requests check
without publishing. No secrets, backend or custom domain are required.

Verify deployment success and the returned URL before reporting it live.
Official workflow reference:
https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages
