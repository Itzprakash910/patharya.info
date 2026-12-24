# Patharya Village Website

A single-page village guide for Patharya (पथरया), Rajnagar tehsil, Chhatarpur district, Madhya Pradesh.

## Files

- `index.html`: page content and structure
- `style.css`: colours, typography, layout and responsive rules
- `script.js`: office-bearer data (edit this), mobile menu and active navigation

## Publish on GitHub Pages

1. Create a public repository, for example `patharya`.
2. Upload `index.html`, `style.css` and `script.js` to the repository root. Do not upload the folder itself.
3. Go to Settings > Pages, set Source to "Deploy from a branch", then choose `main` and `/ (root)`.
4. The site will be live at `https://<your-username>.github.io/patharya/` after a few minutes.

## Updating Sarpanch and Sachiv details

Open `script.js` and fill in the `PANCHAYAT` object: `sarpanch` and `sachiv` for each term, and `phone` for the Gram Panchayat office. Empty fields show as "Pending". Confirm names and term years from the Gram Panchayat office before publishing. Do not add personal mobile numbers.

## Data sources

Population, land use, distances and services are based on Census 2011 and public village records. Verify important details with the local office before relying on them.

## SEO, social preview and footer

- `og-image.png` (1200 x 630): preview image used by WhatsApp, Facebook, Telegram, X and other link previews. Keep the file name, or update the `og:image` and `twitter:image` URLs in `index.html`.
- `robots.txt` and `sitemap.xml`: help search engines find the page. If you publish under a different URL, update the URLs in `index.html`, `robots.txt` and `sitemap.xml`.
- Footer social links (Instagram, GitHub, Telegram, Website) are at the bottom of `index.html`. Edit the `href` values there to change them.
