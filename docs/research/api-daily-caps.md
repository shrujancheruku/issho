# Daily caps for the paid Google APIs

Research for [#717](https://github.com/shrujancheruku/issho/issues/717) (Find how to cap each paid API per day), under map [#713](https://github.com/shrujancheruku/issho/issues/713). It feeds the quota ticket [#718](https://github.com/shrujancheruku/issho/issues/718), where the owner approves the numbers. It decides nothing.

The spec says a cap is "Google's own daily quota plus Issho's daily counter in Postgres, which fails closed" ([operations.md, Cost](../spec/operations.md#cost)). This note checks what Google gives on its side for Places API (New), Routes API, Maps Static API and Vertex AI (Gemini), and proposes starting numbers.

- **Sources checked:** 2026-12-17. Each claim links its primary source.
- **Quota names verified** against the `issho-dev-512213` project, read-only, through the Service Usage API (`GET serviceusage.googleapis.com/v1beta1/projects/issho-dev-512213/services/<service>/consumerQuotaMetrics`). The Cloud Quotas API (`cloudquotas.googleapis.com`) is not enabled there, so its quota IDs were not listed. Nothing was changed in any project.
- **Unverified:** marked **(unverified)**, and gathered at the end.

---

## Summary

| API | A per-day quota Google enforces? | Hitting it |
|---|---|---|
| Places API (New) | **Yes**, per method, per project (`1/d/{project}`), with defaults of 75,000 to 175,000 | Requests fail until the daily reset |
| Routes API | **Yes**, `1/d/{project}` on both methods, default unlimited | Requests fail until the daily reset |
| Maps Static API | **Yes**, `1/d/{project}` on signed and on unsigned requests | Requests fail until the daily reset |
| Vertex AI, Gemini | **No documented cap.** Current Gemini models run on shared capacity ("Standard PayGo") with no per-project limit; a `429` there means contention, not a quota | Issho's counter is the only reliable daily cap |

- **A lowered daily quota is a hard cap.** Google Maps Platform: "To put a hard cap on usage of an API, lower its per-day quota. When your project reaches the limit, requests to that API fail for the rest of the day." Daily quotas "reset at midnight Pacific time" ([manage costs](https://developers.google.com/maps/billing-and-pricing/manage-costs)).
- **A budget only alerts.** "Setting a budget does *not* automatically cap Google Cloud or Google Maps Platform usage or spending" ([manage costs](https://developers.google.com/maps/billing-and-pricing/manage-costs)). The US$150 budget in the spec is an alarm, not a stop.
- **The error is a 429.** When a quota is exceeded, Google Cloud "returns an HTTP `429 TOO MANY REQUESTS` status code or a gRPC `RESOURCE_EXHAUSTED` error (status code 8)"; "some services may return an HTTP `403` instead" ([troubleshoot quotas](https://docs.cloud.google.com/docs/quotas/troubleshoot)). The Maps usage pages say only that "your service stops responding to requests" ([Places](https://developers.google.com/maps/documentation/places/web-service/usage-and-billing), [Routes](https://developers.google.com/maps/documentation/routes/usage-and-billing), [Static](https://developers.google.com/maps/documentation/maps-static/usage-and-billing)). The adapters should treat 429 and 403 from a quota as "capped" **(unverified which one each Maps API returns)**.
- **Day boundaries differ.** Google's daily quotas reset at midnight Pacific; Issho's counter will reset on whatever day it chooses. Keep Google's cap the looser of the two, so Issho's counter is what normally stops a bug.

---

## Quotas found, per API

Values are those of `issho-dev-512213` on 2026-12-17 (default, no override). `9223372036854775807` (int64 max) and `-1` both mean unlimited.

### Places API (New): `places.googleapis.com`

The per-minute limit "is per API method per project. In other words, each API method has a separate quota" ([usage and billing](https://developers.google.com/maps/documentation/places/web-service/usage-and-billing)). The project also shows a **per-day** limit per method, which the usage page does not mention.

| Metric | Per minute (`1/min/{project}`) | Per day (`1/d/{project}`) |
|---|---|---|
| `places.googleapis.com/GetPlaceRequest` (Place Details) | 600 | 125,000 |
| `places.googleapis.com/SearchTextRequest` | 600 | 75,000 |
| `places.googleapis.com/AutocompletePlacesRequest` | 12,000 | 175,000 |
| `places.googleapis.com/SearchNearbyRequest` | 600 | 75,000 |
| `places.googleapis.com/GetPhotoMediaRequest` | 600 | 175,000 |
| `places.googleapis.com/LookupMediaRequest`, `LookupReviewPostsRequest`, `LookupUserContentSummaryRequest` | 600 | 75,000 |
| `places.googleapis.com/SearchMediaRequest`, `SearchReviewPostsRequest` | 600 | unlimited |

**Billing matters for the cap.** A Place Details call is billed at the highest SKU any requested field triggers. `currentOpeningHours` and `regularOpeningHours` are **Enterprise**; `displayName`, `businessStatus` and `googleMapsUri` are Pro; `location` and `formattedAddress` are Essentials; `id` alone is Essentials (IDs Only) ([data fields](https://developers.google.com/maps/documentation/places/web-service/data-fields)). The spec fetches "identity, pin, live hours and closed flag" ([architecture.md](../spec/architecture.md)), so every Place Details call is Enterprise.

| SKU | Free per month | Price per 1,000 (first tier) |
|---|---|---|
| Place Details Enterprise | 1,000 | US$20.00 |
| Place Details Pro | 5,000 | US$17.00 |
| Place Details Essentials | 10,000 | US$5.00 |
| Text Search Essentials (IDs Only) | unlimited | none |
| Text Search Pro | 5,000 | US$32.00 |
| Autocomplete Requests | 10,000 | US$2.83 |
| Autocomplete Session Usage | unlimited | none |

Source: [pricing list](https://developers.google.com/maps/billing-and-pricing/pricing).

### Routes API: `routes.googleapis.com`

| Metric | Per minute | Per day |
|---|---|---|
| `routes.googleapis.com/compute_routes_requests` ("Directions - ComputeRoutes per request quota") | 3,000 | unlimited |
| `routes.googleapis.com/compute_route_matrix_elements` ("DistanceMatrix - ComputeRouteMatrix per-element quota") | 3,000 elements | unlimited |

The docs give only the per-minute figures: "Rate limit of 3,000 QPM" and "3,000 EPM elements per minute, calculated by number of origins times the number of destinations" ([usage and billing](https://developers.google.com/maps/documentation/routes/usage-and-billing)). The per-day limit exists in the project and defaults to unlimited, so it can be lowered.

**Two-wheeler routing is Enterprise.** Essentials uses "only basic features"; Pro is triggered by `TRAFFIC_AWARE` or `TRAFFIC_AWARE_OPTIMAL`; Enterprise by "two-wheel routing or large vehicle routing" ([usage and billing](https://developers.google.com/maps/documentation/routes/usage-and-billing)). Da Nang–Hoi An is an own-transport city, so a ride leg checked as a motorbike route is Enterprise. Compute Routes Essentials is US$5.00 per 1,000 (10,000 free a month), Pro US$10.00 (5,000 free) ([pricing list](https://developers.google.com/maps/billing-and-pricing/pricing)); the Enterprise price was not read **(unverified)**.

### Maps Static API: `static-maps-backend.googleapis.com`

Not enabled in `issho-dev`, but its quota metrics are readable.

| Metric (display name) | Per minute | Per day |
|---|---|---|
| `static-maps-backend.googleapis.com/billable_default` ("Requests with a signature") | 30,000 | unlimited |
| `static-maps-backend.googleapis.com/billable_unsignedbucket` ("Unsigned requests (if URL signing secret is defined)") | 30,000 | 25,000 |

"Quotas for requests to the Maps Static API are limited unless they are signed" ([usage and billing](https://developers.google.com/maps/documentation/maps-static/usage-and-billing)). Static Maps is US$2.00 per 1,000, 10,000 free a month ([pricing list](https://developers.google.com/maps/billing-and-pricing/pricing)). Which bucket an unsigned request lands in when no signing secret is defined was not tested **(unverified)**; capping both buckets avoids the question.

### Vertex AI, Gemini: `aiplatform.googleapis.com`

- **Current Gemini models have no per-project quota.** They run on Standard PayGo, which "runs on shared resources and doesn't reserve dedicated capacity". Its thresholds are organization-level tokens per minute for usage tiers, and "there's no separate requests-per-minute (RPM) limit for each tier". "If you receive a `429` error, it doesn't indicate that you've hit a fixed quota"; it "indicates temporary high contention for a specific shared resource" ([Standard PayGo](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota)).
- **The quotas page lists no per-day token quota** and no way to cap spend; "Quotas have default values, but you can typically request adjustments" ([quotas](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/quotas)).
- **The project does show per-day token buckets.** `aiplatform.googleapis.com/global_generate_content_input_tokens_per_minute_per_base_model` has a `1/d/{project}/{base_model}` limit (despite "per minute" in its name), with buckets for `gemini-2.5-flash-ga` (10,000,000,000), `gemini-2.5-pro-ga` (1,000,000,000) and `-1` (unlimited) for the current models (`gemini-3.x-flash-qcd`, `gemini-4-*-qcd`). Per-minute input and output token buckets exist for the same models, also `-1`. Whether lowering one of these with an override is enforced on a Standard PayGo model is not documented **(unverified)**.

So on Vertex, **Issho's counter is the cap.** A Google-side override on the daily input-token bucket for the chosen model is worth trying, and testing in dev, but not relying on.

### Cloud Translation (milestone 7, for completeness)

`translate.googleapis.com/default` (characters) has a `1/d/{project}` limit, unlimited by default, and 3,000,000 per minute; `default_requests` is 3,000 a minute. A daily cap is possible; its number belongs in milestone 7.

---

## How a per-project cap is set

Two equivalent paths. Both set an override that only applies to the one project.

**Cloud Quotas API** (the current one; needs `cloudquotas.googleapis.com` enabled):

```sh
gcloud beta quotas info list --service=places.googleapis.com --project=PROJECT   # find the quota ID
gcloud beta quotas preferences create \
  --service=places.googleapis.com --project=PROJECT \
  --quota-id=QUOTA_ID --preferred-value=500 \
  --allow-high-percentage-quota-decrease
```

`--preferred-value` "must be greater than or equal to -1" (-1 is unlimited). `--allow-high-percentage-quota-decrease` is needed to lower a limit by more than 10%, and `--allow-quota-decrease-below-usage` to go below current usage ([reference](https://docs.cloud.google.com/sdk/gcloud/reference/beta/quotas/preferences/create)). The REST form is `POST projects/PROJECT_NUMBER/locations/global/quotaPreferences` with `quotaConfig.preferredValue`, `service` and `quotaId`; decreases are allowed for project-level quotas ([common use cases](https://docs.cloud.google.com/docs/quotas/implement-common-use-cases)). The Cloud Quotas quota IDs for these metrics were not listed **(unverified)**; they are not the Service Usage metric names.

**Service Usage consumer override** (alpha command; uses the metric and unit names verified above):

```sh
gcloud alpha services quota update \
  --service=places.googleapis.com --consumer=projects/PROJECT \
  --metric=places.googleapis.com/GetPlaceRequest --unit='1/d/{project}' \
  --value=500 --force
```

`--force` "forces the override update even if the change results in a substantial decrease in available quota" ([reference](https://docs.cloud.google.com/sdk/gcloud/reference/alpha/services/quota/update)). The console path is Google Maps Platform > Quotas > the API > edit the quota ([manage costs](https://developers.google.com/maps/billing-and-pricing/manage-costs)).

Either way the change is config on the production project, so it belongs in the quota ticket's runbook (or Terraform, if the project is managed that way), not in app code.

---

## Expected use, milestones 3 to 9

From the spec: the owner vouches pieces and makes the opening 12 plans in Da Nang–Hoi An from a phone ([build-order.md](../spec/build-order.md)). Places is called by place ID for identity, pin, live hours and closed flag, "only for signed-in readers" ([architecture.md](../spec/architecture.md)); Routes "at review only", comparing each leg's stated minutes "when the plan opens and at the 24-hour mark" ([routes.md](../spec/routes.md)); Maps Static draws the plan's map ([architecture.md](../spec/architecture.md)); the judge scores each submitted or edited plan and checks each translation, and translation runs at approval and after each edit ([plan-bar.md](../spec/plan-bar.md), [languages.md](../spec/languages.md), [plans.md](../spec/plans.md)). Model evals are taken to run outside production. The lead search is built after the Pilot and is not counted.

A daily cap is about the **busiest normal day**, not the total. Assumptions (the owner should correct them in #718):

- A plan has about 4 place stops and 3 legs.
- A heavy vouching day: 15 pieces, each found with about 3 text searches or about 10 autocomplete requests, then 1 Place Details, plus about 1 more Place Details from reopening it in the editor.
- A heavy plan-making day: 3 plans submitted, each run through the checks about 3 times (first try and two edits).
- An accuracy-check day: all 12 plans open a round, and their 24-hour checks fall on the same day.
- The owner reads all 12 plans once on a heavy day, with live hours per stop.

| API | Busiest normal day | Expected |
|---|---|---|
| Places: Place Details | vouching 15 × 2 = 30; checks 12 plans × 4 stops × 2 = 96; reading 12 × 4 = 48 | **≈175** |
| Places: Text Search | 15 pieces × 3 | **≈45** |
| Places: Autocomplete | 15 pieces × 10 | **≈150** |
| Routes: Compute Routes | checks 12 × 3 legs × 2 = 72; plan-making 3 × 3 legs × 3 runs = 27 | **≈100** |
| Maps Static | about 50 map renders (plan pages and stretches; fewer once cached) | **≈50** |
| Gemini requests | judge 3 × 3 = 9; translation 9; judge's translation check 9 | **≈27** |
| Gemini input tokens | 27 calls × about 8,000 tokens (plan, its pieces, the bar or guide) | **≈216,000** |

---

## Proposed starting caps (about 3× the busiest normal day)

| API | Google-side quota (metric, unit) | Google value | Issho daily counter | Arithmetic | Most a capped day can cost |
|---|---|---|---|---|---|
| Places: Place Details | `places.googleapis.com/GetPlaceRequest`, `1/d/{project}` | 500 | 500 | 175 × 3 = 525 → 500 | 500 × US$0.020 = US$10 |
| Places: Text Search | `places.googleapis.com/SearchTextRequest`, `1/d/{project}` | 150 | 150 | 45 × 3 = 135 → 150 | 150 × US$0.032 = US$4.80 (Pro); free if IDs only |
| Places: Autocomplete | `places.googleapis.com/AutocompletePlacesRequest`, `1/d/{project}` | 500 | 500 | 150 × 3 = 450 → 500 | 500 × US$0.00283 = US$1.42 |
| Places: methods Issho doesn't call (`SearchNearbyRequest`, `GetPhotoMediaRequest`, the media and review lookups) | each `1/d/{project}` | 0 | none | unused, so closed | US$0 |
| Routes: Compute Routes | `routes.googleapis.com/compute_routes_requests`, `1/d/{project}` | 300 | 300 | 100 × 3 = 300 | 300 × US$0.010 = US$3 at Pro; Enterprise price unread |
| Routes: Route Matrix | `routes.googleapis.com/compute_route_matrix_elements`, `1/d/{project}` | 0 | none | unused, so closed | US$0 |
| Maps Static | `static-maps-backend.googleapis.com/billable_default`, `1/d/{project}` | 150 | 150 | 50 × 3 = 150 | 150 × US$0.002 = US$0.30 |
| Maps Static, unsigned | `static-maps-backend.googleapis.com/billable_unsignedbucket`, `1/d/{project}` | 0 once requests are signed | n/a | sign every request; refuse unsigned | US$0 |
| Gemini | no enforced Google cap. Try `aiplatform.googleapis.com/global_generate_content_input_tokens_per_minute_per_base_model`, `1/d/{project}/{base_model}`, for the chosen model | 750,000 input tokens (if enforced) | **100 requests** | requests 27 × 3 = 81 → 100; tokens 216,000 × 3 = 648,000 → 750,000 | small; depends on the model chosen by the eval |

Notes on the table:

- **Google's value equals Issho's counter** for the Maps APIs. Because Google resets at midnight Pacific and Issho's counter may reset on another day boundary, a bad day can spend up to about twice the number across the two windows. If that matters, set Google's value higher than the counter (e.g. 2×) and let the counter be the normal stop; the table keeps them equal for simplicity.
- **Per-minute quotas can stay at their defaults** where a per-day quota exists. Lowering them (e.g. Place Details to 60 a minute) only limits a burst within a day.
- **A capped day every day for a month exceeds the budget.** Place Details at 500 a day for 30 days is 15,000 − 1,000 free = 14,000 × US$0.020 = US$280, above the US$150 budget. The daily cap bounds a one-day bug; the budget's 50% alert is what catches a slow one. Fewer fields (dropping hours when the caller only needs the closed flag) would move calls to the Pro or Essentials SKU.
- **The Pilot changes this.** Once members read plans (after milestone 9), Place Details grows with readers × stops. The caps need a second pass then, and the per-day Places default would not be the limit.

---

## Unverified

- Whether each Maps API returns `429` or `403` when its daily quota is hit.
- The Cloud Quotas quota IDs for these metrics (the Cloud Quotas API is off in `issho-dev`).
- Whether a consumer override on a Gemini model's per-day input-token bucket is enforced under Standard PayGo. Test in dev by setting a small value and calling once.
- Which Static Maps bucket an unsigned request counts against when no signing secret is defined.
- The Compute Routes Enterprise price (two-wheeler legs).
- The expected-use assumptions themselves, which are estimates from the spec, not measurements.
