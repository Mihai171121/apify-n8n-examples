"""Prints the new 1 and 2 star reviews of your apps. Run it once a day: only new reviews are returned (and charged)."""

import os

from apify_client import ApifyClient

client = ApifyClient(os.environ['APIFY_TOKEN'])

run = client.actor('scrape-flow/app-store-google-play-reviews').call(
    run_input={
        'apps': ['Notion', 'com.duolingo'],  # names, store URLs or ids
        'countries': ['us', 'gb'],
        'maxRating': 2,
        'maxReviewsPerApp': 50,
        'onlyNewReviews': True,
        'monitorName': 'python-example',
    },
)

for review in client.dataset(run.default_dataset_id).iterate_items():
    print(f"{review['rating']}/5  {review['date'][:10]}  {review['appTitle']} ({review['store']})")
    print(f"    {review['text']}")
