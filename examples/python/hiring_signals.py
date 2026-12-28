"""Shows which of your target companies posted new jobs since the last run."""

import os
from collections import Counter, defaultdict

from apify_client import ApifyClient

COMPANIES = ['linear.app', 'tibber.com', 'huggingface.co']  # names, websites or careers page URLs

client = ApifyClient(os.environ['APIFY_TOKEN'])

run = client.actor('scrape-flow/company-jobs-scraper').call(
    run_input={
        'companies': COMPANIES,
        'includeDescription': False,
        'onlyNewJobs': True,
        'monitorName': 'python-example',
    },
)

jobs_by_company = defaultdict(list)
for job in client.dataset(run.default_dataset_id).iterate_items():
    jobs_by_company[job['company']].append(job)

for company, jobs in sorted(jobs_by_company.items(), key=lambda pair: -len(pair[1])):
    departments = Counter(job['department'] or 'Other' for job in jobs).most_common(3)
    print(f"{company}: {len(jobs)} new jobs, mostly {', '.join(name for name, _ in departments)}")
