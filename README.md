# Dr Shahid Latif — personal academic website

Live at **https://shahidlatifawan.com** (custom domain; the repository is `shahidlatif126.github.io`).

**Keep the `CNAME` file.** It tells GitHub Pages to serve the site at shahidlatifawan.com. Deleting it takes the custom domain offline.

Built with Jekyll, which GitHub Pages runs for free. There is nothing to install.

## Publish it (first time, about 5 minutes)

1. Sign in to GitHub as **shahidlatif126**.
2. Create a new repository named exactly **`shahidlatif126.github.io`**, set it to **Public**, and do not add a README.
3. On the new repository's page, click **uploading an existing file**, then drag in **everything inside this folder**
   (`_config.yml`, `_data`, `_includes`, `_layouts`, `assets`, `cv`, `favicon.ico`, `index.html`, `README.md`).
   Keep the folders as they are.
4. Click **Commit changes**.
5. Go to **Settings → Pages**. Under *Build and deployment*, set Source to **Deploy from a branch**, Branch **main**, folder **/ (root)**, then **Save**.
6. After 1–2 minutes the site is live at https://shahidlatif126.github.io. The **Actions** tab shows progress.

Your existing tools (FedSim Studio, FedSim PET Lab) keep their current addresses.

## Your photo and CV

Your photo is already included (`assets/img/profile.jpg`). To change it, upload a new portrait
(about 800 × 1000 px) with the same name.

To add your CV, open the `cv` folder on GitHub, click **Add file → Upload files**, upload it as
**`Shahid_Latif_CV.pdf`**, then **Commit changes**. The **Download CV** buttons appear automatically.

## Update your details

Everything at the top of the page comes from **`_data/profile.yml`**:
name, role, professional summary, badges, profile links, key numbers, current project and technical tools.

1. Open `_data/profile.yml` on GitHub and click the pencil icon.
2. Change the text. Keep the spaces at the start of each line exactly as they are.
3. Click **Commit changes**. The site updates in 1–2 minutes.

If something is mistyped, GitHub emails you, and the previous version of the site stays online.

## Pages and the top menu

Each tab in the top menu is a separate page: **Home** (`index.html`), **Education** (`/education/`),
**Experience** (`/experience/`), **Publications** (`/publications/`), **Research Projects** (`/projects/`),
**Presentations** (`/talks/`), **Service & Awards** (`/service/`) and **Contact** (`/contact/`).
More tabs are listed in `_data/navigation.yml`. Each one appears when its page is built and set to `ready: true`.

## Add a degree or a position

Open `_data/education.yml` (degrees) or `_data/experience.yml` (positions) on GitHub and click the pencil icon. Copy one whole block, from `- degree:` (or `- role:`) down to
the line before the next one, paste it at the top, and change the text. To add a new university logo,
upload it to `assets/logos/institutions/` and put its file name after `logo:`. Every logo is shown at the
same height automatically. Click **Commit changes**.

## Publications

All papers are in **`_data/publications.yml`**, one block per paper. The page groups them by year and by
type (journal, conference, book) automatically, and the publication count on the Home page updates itself.

**Add a paper:** copy one block (from `- id:` down), paste it, and edit it. The comments at the top of the file
explain each field. Put your own name as `**S. Latif**` so it shows in bold. Add `featured: true` to show it in
Featured Publications.

**Abstracts and DOIs** are collected automatically into `_data/pub_meta.yml` by the
**Fetch publication details** tool:

1. On GitHub, open the **Actions** tab. If asked, click **I understand my workflows, go ahead and enable them**.
2. Click **Fetch publication details** on the left, then **Run workflow → Run workflow**.
3. After 2–3 minutes it finishes, saves the abstracts, and the site rebuilds. The run's summary lists any paper
   it could not find; you can paste those abstracts into `_data/pub_meta.yml` by hand.

The tool also runs by itself whenever you change `_data/publications.yml`, so new papers get their abstract
automatically. Papers without an abstract show a link to the publisher's page instead.

## Conference presentations

Talks are in **`_data/talks.yml`**, newest first. To add one, copy a block, paste it at the top and edit it.
Upload a landscape photo of the city to `assets/img/talks/` and put its file name after `photo:` (any size;
it is cropped to the same shape automatically). Without a photo, the card shows the city name instead.
Under `papers:`, put the paper's `id` from `_data/publications.yml` to link the talk to its paper,
or a `title:` for a paper that is not in the list yet.

## Research projects

Projects are in **`_data/projects.yml`**, newest first. Copy a block, paste it at the top and edit it.
Funder and partner logos go in `assets/logos/projects/`; every logo is shown at the same height automatically.

## Service & Awards and Contact

Editorial roles, conference organisation, peer review and awards are in **`_data/service.yml`**, in four sections.
Copy a block in the right section, paste it and edit it. Award photos go in `assets/img/awards/`.

The Contact page uses `emails`, `address_lines` and `map_url` in **`_data/profile.yml`**. Email addresses are put
together by the browser, so spam robots that read the page's source code do not see them.

## Technical skills

The Technical Skills section on the Home page comes from **`_data/skills.yml`**: one card per group.
To add a skill, add a line under `items:` with its name and, optionally, a logo file from `assets/logos/skills/`.

## Google Scholar badge

The Google Scholar badge under the key numbers on the Home page shows your citations, h-index, i10-index and
citations per year. The **Update Google Scholar metrics** tool fills `_data/scholar.yml` every Monday through
SerpApi, using the repository secret `SERPAPI_KEY`. The badge stays hidden until the first update.
To update straight away: **Actions → Update Google Scholar metrics → Run workflow**.
If an update ever fails, the site keeps the last good numbers.

## Folder guide

| Path | What it is |
| --- | --- |
| `_config.yml` | Site title, description, address |
| `_data/profile.yml` | Your profile content |
| `_data/experience.yml` | Professional experience (newest first) |
| `_data/education.yml` | Education (newest first) |
| `_data/publications.yml` | All publications |
| `_data/pub_meta.yml` | DOIs and abstracts (filled automatically) |
| `_data/publishers.yml` | Publisher names and logos |
| `_data/talks.yml` | Conference presentations |
| `_data/projects.yml` | Research projects |
| `_data/service.yml` | Service & Awards |
| `_data/skills.yml` | Technical Skills (Home page) |
| `_data/scholar.yml` | Google Scholar metrics (filled automatically) |
| `_data/navigation.yml` | Tabs in the top menu (each appears when its page is built) |
| `index.html`, `education.html`, `experience.html`, `publications.html`, `projects.html`, `talks.html`, `service.html`, `contact.html` | The pages |
| `_includes/` | Page parts: `header.html`, `hero.html`, `scholar.html`, `skills.html`, `entry.html` (one timeline card), `pub-item.html` (one publication), `footer.html`, `icon.html` |
| `assets/logos/institutions/` | University logos |
| `assets/logos/tools/` | FedSim Studio and FedSim Studio PET logos |
| `assets/logos/publishers/` | Publisher logos |
| `assets/logos/projects/` | Funder and partner logos |
| `assets/logos/skills/` | Skill logos |
| `scripts/`, `.github/workflows/` | The tools that collect abstracts and DOIs, and Google Scholar metrics |
| `_layouts/default.html` | The page frame |
| `assets/brand/` | Logo (light and dark), favicon, link-sharing image |
| `assets/css/main.css` | Colours, fonts and layout |
| `assets/js/main.js` | Theme switch, menu, name in the top bar on scroll, counting numbers |
| `assets/js/publications.js` | Publication filters, search and the detail panel |
| `assets/img/` | Your profile photo; `talks/` holds the landmark photos, `awards/` the award photos |

## Credits

Brand icons: [Simple Icons](https://simpleicons.org) (CC0) and [Font Awesome Free](https://fontawesome.com) (CC BY 4.0).
Fonts: Space Grotesk and Inter, stored in `assets/fonts/` (SIL Open Font Licence).
