# The Next Forty website

GitHub Pages hosts the static site at https://thenextforty.co/. The production source is the root of `main` in `thenextforty/website`. The `CNAME` file configures the custom domain. The site has no local build step.

| Route | Source |
| --- | --- |
| `/` | `index.html` |
| `/servicios-emprendedoras/` | `servicios-emprendedoras/index.html` |
| `/12-semanas-una-meta/` | `12-semanas-una-meta/index.html` |
| `/aplicar/` | `aplicar/index.html` |

- HTML, styling, and browser JavaScript live in the page files. The homepage also loads Tailwind from a CDN. Shared images are in `assets/`.
- On bilingual pages, update both `data-en` and `data-es` and any fallback text or translated title affected by the edit. Language selection uses the `tnf-language` local storage key.
- Some calls to action use Systeme.io. The intake form sends submissions to a live Google Apps Script endpoint, including from localhost. Check its layout and client-side validation without submitting.
- Preview from the repository root over HTTP so root-relative paths work. Check changed routes, navigation, and edited copy in both languages where available.

Use a feature branch for website edits. The contributor flow is **feature → edit → preview → publish → deploy**. Follow the project skills for branch creation, preview, review, and release. Publishing pushes the feature branch and returns a pull request. Deployment requires separate explicit approval for the displayed pull request revision. Protect existing edits and use GitHub's normal merge controls for production.
