# Dr Shahid Latif — personal academic website

Live at **https://shahidlatif126.github.io** once published (see below).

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
name, role, professional summary, badges, profile links, key numbers and current project.

1. Open `_data/profile.yml` on GitHub and click the pencil icon.
2. Change the text. Keep the spaces at the start of each line exactly as they are.
3. Click **Commit changes**. The site updates in 1–2 minutes.

If something is mistyped, GitHub emails you, and the previous version of the site stays online.

## Add a job or a degree

Open `_data/experience.yml` (jobs) or `_data/education.yml` (degrees) on GitHub and click the pencil icon.
Copy one whole block, from `- role:` (or `- degree:`) down to the line before the next `-`, paste it at the top,
and change the text. To add a new university logo, upload it to `assets/logos/institutions/` and put its file
name after `logo:`. Click **Commit changes**.

## Folder guide

| Path | What it is |
| --- | --- |
| `_config.yml` | Site title, description, address |
| `_data/profile.yml` | Your profile content |
| `_data/experience.yml` | Professional experience (newest first) |
| `_data/education.yml` | Education (newest first) |
| `_data/navigation.yml` | Menu links (each appears when its section is built) |
| `_includes/` | Page sections: `header.html`, `hero.html`, `experience.html`, `footer.html`, `icon.html` |
| `assets/logos/institutions/` | University logos |
| `_layouts/default.html` | The page frame |
| `assets/brand/` | Logo (light and dark), favicon, link-sharing image |
| `assets/css/main.css` | Colours, fonts and layout |
| `assets/js/main.js` | Theme switch, menu, name in the top bar on scroll, counting numbers, tabs |
| `assets/img/` | Your profile photo |

## Credits

Brand icons: [Simple Icons](https://simpleicons.org) (CC0) and [Font Awesome Free](https://fontawesome.com) (CC BY 4.0).
Fonts: Space Grotesk and Inter, stored in `assets/fonts/` (SIL Open Font Licence).
