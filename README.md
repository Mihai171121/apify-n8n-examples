# Apify + n8n examples: app reviews, hiring signals, documents to Markdown

Three free n8n workflows and small Python and JavaScript scripts that use my public Apify Actors. Copy them, change the inputs and use them for anything (MIT license).

## n8n workflows

| Workflow | What it does | Cost on Apify |
|---|---|---|
| [New 1-2 star app reviews to Slack](workflows/1-new-low-star-app-reviews-to-slack.json) | Every morning, posts only the new 1 and 2 star reviews of your apps from the App Store and Google Play | $0.10 per 1,000 reviews |
| [Weekly hiring signals for target accounts](workflows/2-target-accounts-hiring-signals-to-google-sheets.json) | Every Monday, reads your account list from Google Sheets and adds one row per company that posted new jobs | $1 per 1,000 jobs + $0.10 per 1,000 companies |
| [Scanned PDFs and Office files to Markdown](workflows/3-scanned-pdf-and-office-links-to-markdown-in-drive.json) | Paste links in a form and get clean `.md` files in Google Drive, with OCR for scans | $0.50 per 1,000 pages, $3 with OCR |

Prices are from December 2026; the current ones are on each Actor's page. Every workflow has a maximum cost per run, which you can change in the Apify node.

### How to import a workflow

1. In n8n, install the community node `@apify/n8n-nodes-apify` (**Settings > Community nodes**).
2. Download the `.json` file, then choose **Import from file** in a new workflow.
3. Add your Apify API key (Apify Console > **Settings > API & Integrations**) and your Slack or Google account.
4. Follow the yellow note in the workflow.

Apify has a free plan with monthly credit, enough to try all three.

### Good to know

- **The first run is different.** "Only new" workflows have nothing to compare with yet, so the first run returns recent reviews or all open jobs. Changes show from the second run.
- **Hiring signals** works for companies on Greenhouse, Lever, Ashby, Workable, Recruitee, SmartRecruiters, Personio, Teamtailor, Pinpoint and BambooHR. Workday is not supported.
- **App Store** gives at most 500 recent reviews per country. Google Play has no public API for this, so the Actor reads the public store pages and may need an update when Google changes them.
- **OCR** is good on clean scans. Check the result on handwriting, bad photos and complex tables.

## Scripts

| Task | Python | JavaScript |
|---|---|---|
| New low-star app reviews | [new_app_reviews.py](examples/python/new_app_reviews.py) | [new-app-reviews.mjs](examples/javascript/new-app-reviews.mjs) |
| Which companies posted new jobs | [hiring_signals.py](examples/python/hiring_signals.py) | |
| Documents to Markdown files | [documents_to_markdown.py](examples/python/documents_to_markdown.py) | |

```bash
pip install "apify-client>=3"      # Python 3.11+; or: npm install apify-client (Node.js 22.15+)
export APIFY_TOKEN=your_token     # never commit your token
python examples/python/new_app_reviews.py
```

## The Actors

- [App Review Monitor](https://apify.com/scrape-flow/app-store-google-play-reviews): App Store and Google Play reviews.
- [BambooHR, Personio, Teamtailor & Recruitee Jobs Scraper](https://apify.com/scrape-flow/company-jobs-scraper): open jobs from company career pages on 10 platforms.
- [Scanned PDF OCR & Document Parser](https://apify.com/scrape-flow/document-to-markdown): PDFs, scans, Word, Excel and PowerPoint to Markdown.

I build and maintain these Actors and earn money when they are used. Found a bug or missing something? Open an issue here or on the Actor's page.
