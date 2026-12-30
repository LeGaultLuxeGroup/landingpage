# legaultluxegroup.com

Static HTML site. Every push to `main` deploys live through Vercel.

## Whenever you add, rename, redirect or remove a page
1. Give the page exactly one `<link rel="canonical" href="https://legaultluxegroup.com/SLUG">` (no `.html`) and one meta description.
2. Add its card to `blog.html` and `resources.html`, as existing posts do.
3. Run `python3 .github/scripts/update_sitemap.py` from the repo root and commit `sitemap.xml` in the same commit. It adds missing pages, drops redirected or noindex ones, and warns about canonical problems. Fix any warning before pushing.
4. Close every HTML comment with `-->`. An unclosed comment in `index.html` once hid the homepage's canonical, description and robots tags from Google.
