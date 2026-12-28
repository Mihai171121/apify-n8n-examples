// Prints the new 1 and 2 star reviews of your apps. Run it once a day: only new reviews are returned (and charged).
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const run = await client.actor('scrape-flow/app-store-google-play-reviews').call({
    apps: ['Notion', 'com.duolingo'], // names, store URLs or ids
    countries: ['us', 'gb'],
    maxRating: 2,
    maxReviewsPerApp: 50,
    onlyNewReviews: true,
    monitorName: 'javascript-example',
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const review of items) {
    console.log(`${review.rating}/5  ${review.date.slice(0, 10)}  ${review.appTitle} (${review.store})`);
    console.log(`    ${review.text}`);
}
