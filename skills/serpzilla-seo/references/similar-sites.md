# Finding Sites Similar to a Prospect List

**Goal:** from a list of sites the user would like links from (usually found by analysing competitors' backlinks), find publishers on Serpzilla that are alike in language, domain zone and metric profile. Only part of such a list is ever on sale; similar sites turn the rest of it into options.

## 1. Reference Profile

For each listed domain collect, in this order of preference:

1. **Serpzilla:** use the matching format search with `donor_domain=<domain>` for a single domain, or check the user’s Favorites list as described in the skill. Read available metrics from the result or `get_site_info`.
2. **The user's connected data tools** (DataForSEO, Ahrefs, Semrush, RankParse): DR, organic traffic, spam score. Label the source.
3. **Nothing available:** keep only language (from the page) and zone (from the domain).

Then summarise the list:

| Dimension | How |
|---|---|
| Language | the most common language; if the list mixes languages, split it and run per language |
| Zones | set of domain suffixes (`.com`, `.co.uk`, `.de`…); treat `.com`/`.net`/`.org`/`.io`/`.co` as "global" |
| DR corridor | from max(0, min − 10) to max + 10 over listed sites with known DR |
| Traffic floor | half of the median known organic traffic (not below 500) |
| Spam ceiling | the highest known spam score in the list, capped at 10 |
| Topic keywords | 3–5 words describing what the listed sites write about |

State the profile to the user in two lines before searching.

## 2. Search

For one-time placements, use the search below. For rentals, use `search_rent_sites` or `search_context_sites` with `url_id`, the available filters and the required `keywords` for Contextual Links.

```
search_sites(project_id, link_type, language=<numeric ID from languagesPermanent>, ahrefs_dr_from, ahrefs_dr_to,
             traffic_ahrefs_from=<floor>, moz_spam_score_to=<ceiling>,
             keywords=<topic keywords>, limit=1000, order_by="trafficAhrefs")
```

- Resolve filter values with `get_configuration`. For one-time placements, match the language code to a title in `languagesPermanent` and pass its numeric ID in `language`. For rentals, use `languagesRent` and pass IDs in `site_languages`. In all three searches, pass zone IDs from `domainZones` in `domain_zones`; when a region or category is requested, use `worldwideRegions` for `regions` and `worldwideCategories` for `categories`.
- If optional `keywords` empty the result, retry without them and rank by topic match. For Contextual Links, try a broader relevant keyword.
- `order_type` is deprecated upstream; don't rely on it — sort on your side if the order matters.
- Remove the listed sites themselves and anything in the project blacklist.

## 3. Rank

Score each candidate by closeness to the profile:

- same zone group: +2; same exact zone: +1
- DR inside the corridor: +2; within 5 of a listed site's DR: +1
- traffic at or above the median of the list: +2; above the floor: +1
- topic keywords match the site's name, description or categories: +2
- placement probability ≥ 80% and publish time ≤ 7 days: +1

Show the top 10–20 with: domain, zone, DR, traffic (with source), price for the chosen format, publish time, and "similar to: site-a.com, site-b.com — same zone, DR 45 vs 42–50, tech blog".

Use the metric and price fields the current result provides. Mark unavailable values as unknown.

## 4. Report Honestly

- How many listed sites were on sale, how many similar were found, and which filters were applied on Serpzilla's side versus on yours.
- If the list had no usable metrics, say the similarity is by language and zone only.
- An empty result means "nothing matched these settings" — name the setting to relax.
