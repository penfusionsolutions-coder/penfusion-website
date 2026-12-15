# PenFusion Solutions website

Static marketing site for penfusionsolutions.com: hand-written HTML, Tailwind CSS
compiled to one stylesheet, and a small vanilla JS file. No framework, no server code.

Live test site: https://new.penfusionsolutions.com (GitHub Pages, from the `main` branch).

## Files

- `index.html`: the homepage. Edit copy and sections here directly.
- `privacy.html`, `terms.html`, `legal.css`: Privacy Policy and Terms of Service.
- `js/main.js`: mobile menu, industry tabs, scroll reveal, contact form validation and sending.
  Set `BOOKING_URL` at the top to show a "Book a Discovery Call" calendar button.
- `src/input.css`, `tailwind.config.js`: Tailwind source and theme (brand colors, fonts).
- `css/site.css`: compiled stylesheet. It is committed so the site deploys without a build step.
- `assets/`: favicon, Apple touch icon and the 1200x630 social sharing image.
- `CNAME`: tells GitHub Pages to serve the site at new.penfusionsolutions.com.

## Editing

After changing classes in any HTML or JS file, rebuild the CSS:

```
npm install      # once
npm run build    # or: npm run watch
```

Then commit `css/site.css` along with your change.

## Brand

- Navy `#0F172A` for text and dark sections, slate-50 canvas, slate-200 borders.
- Single accent: violet `#7C3AED` (Tailwind `brand-600`), from the PenFusion logo.
- Headings: Plus Jakarta Sans. Body: Inter.

## Contact form

Submissions go to info@penfusionsolutions.com through FormSubmit (formsubmit.co).
The first submission triggers an activation email from FormSubmit to that inbox;
click its link once and later submissions are delivered.

## Before going live on the main domain

- Replace the illustrative case studies and the metrics strip with real numbers
  (search `index.html` for `TODO`).
- Add the LinkedIn URL in the footer and remove its `hidden` attribute.
- Remove `<meta name="robots" content="noindex, nofollow">` from `index.html`, `privacy.html` and `terms.html`.
- Point `penfusionsolutions.com` at the host and update `CNAME` (or remove it if hosting on Hostinger).
- Have the Privacy Policy and Terms reviewed; they are general templates, not legal advice.
