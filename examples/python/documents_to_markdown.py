"""Converts PDFs, scans, Word, Excel and PowerPoint links to .md files in the folder ./markdown."""

import os
import re
from pathlib import Path

from apify_client import ApifyClient

LINKS = ['https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf']

client = ApifyClient(os.environ['APIFY_TOKEN'])

run = client.actor('scrape-flow/document-to-markdown').call(
    run_input={'files': LINKS, 'languages': ['eng'], 'ocrMode': 'auto', 'pageMarkers': False},
)

folder = Path('markdown')
folder.mkdir(exist_ok=True)
for doc in client.dataset(run.default_dataset_id).iterate_items():
    if doc['status'] not in ('ok', 'partial'):
        print(f"Skipped {doc['fileName']}: {doc['error'] or doc['status']}")
        continue
    name = re.sub(r'[^\w. -]+', '-', Path(doc['fileName']).stem)
    (folder / f'{name}.md').write_text(doc['markdown'], encoding='utf-8')
    print(f"Saved {name}.md ({doc['pagesProcessed']} pages, {doc['pagesOcr']} with OCR)")
