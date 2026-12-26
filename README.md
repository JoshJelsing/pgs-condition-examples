# PGS Home Loans Condition Examples

This is a static website of loan condition examples for borrowers, title and escrow, and real estate agents.

Live site: [https://joshjelsing.github.io/pgs-condition-examples/](https://joshjelsing.github.io/pgs-condition-examples/)

## What is on the site

- Home page with search and three group tabs: Borrower, Title & Escrow, and Real Estate Agents
- Account summary and transaction history example, with a sample PDF and an 8-step checklist
- Business tax return (Form 1120S) example, with a 2-page sample PDF
- Title vesting form, with Josh's approved wording, a fillable PDF, and the vesting guide on the page
- Title & Escrow tab with the 9 approved escrow conditions, exact wording, timing, processor notes, and a Copy wording button

Sample PDFs use example data only. They are not real client records.

## Add a new condition later

1. Add the PDF to `pdfs/` if you have one.
2. Add a page folder under `examples/your-condition-name/index.html`. Copy an existing example page and change the text.
3. Add one object to `data/conditions.json`.
   - `parties` can include `borrower`, `title-escrow`, and `agents`
   - `page` should match the folder path, such as `examples/your-condition-name/`
   - `pdf` should match the file in `pdfs/`
   - `video` can stay `null`, or use `{ "title": "...", "status": "coming-soon" }`
4. Commit and push to `main`. GitHub Pages will publish the update.

To rebuild the sample bank and tax PDFs:

```bash
python3 scripts/build_pdfs.py
```

Do not rebuild `pdfs/pgs-title-vesting-form.pdf`. That file is the Josh-approved fillable vesting form and must stay byte-for-byte the same.

## Preview locally

From the repo folder:

```bash
python3 -m http.server 8080
```

Then open [http://localhost:8080/](http://localhost:8080/).

The live GitHub Pages site is served from `/pgs-condition-examples/`. Internal links use relative paths, so the same files work locally and on GitHub Pages.

## GitHub Pages setup

Pushing to `main` runs `.github/workflows/pages.yml`. That workflow uses `actions/configure-pages`, `actions/upload-pages-artifact`, and `actions/deploy-pages`.

In the GitHub repo, Pages should use **GitHub Actions** as the source.

## Contact

PGS Home Loans, Inc.  
Company NMLS #1665909  
Josh Jelsing, NMLS #296707  
josh@pgshomeloans.com
