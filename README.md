# Zillow Scraper API

Scrape Zillow with a JSON API. This repo has working Python examples for DataGuru's Zillow scraper APIs: Zillow Property Search, Zillow Real Estate Agents and Zillow Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Zillow APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Zillow Property Search](#zillow-property-search) | Search homes for sale, for rent or recently sold on Zillow by city, neighborhood, or ZIP code. | $0.0012 | [https://dataguru.cc/apis/zillow-search/](https://dataguru.cc/apis/zillow-search/) |
| [Zillow Real Estate Agents](#zillow-real-estate-agents) | Search top real estate agents and brokers on Zillow with ratings and recent sales. | $0.0012 | [https://dataguru.cc/apis/zillow-agents/](https://dataguru.cc/apis/zillow-agents/) |
| [Zillow Property Details](#zillow-property-details) | Scrape comprehensive Zillow home details, Zestimate, price history, property taxes, and school data. | $0.0022 | [https://dataguru.cc/apis/zillow-property-details/](https://dataguru.cc/apis/zillow-property-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/zillow-scraper-api.git
cd zillow-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py zillow-search
```

## Examples

Every example covers all 3 Zillow APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O zillow.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Zillow Property Search

Search homes for sale, for rent or recently sold on Zillow by city, neighborhood, or ZIP code.

- Endpoint: `POST https://api.dataguru.cc/api/v1/zillow/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/zillow-search/
- Documentation: https://dataguru.cc/documentation/zillow-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `listing_type` | string | no | Listing type: sale, rent or sold Default: `sale`. Allowed: `sale`, `rent`, `sold`. |
| `query` | string | yes | City, State or ZIP, e.g. Austin, TX |

**Response fields:** `query`, `url`, `region`, `listing_type`, `total_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zillow/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Austin"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "Austin",
  "url": "https://www.zillow.com/homes/Austin_rb/",
  "listing_type": "sale",
  "total_results": 41,
  "results": [
    {
      "zpid": "29503576",
      "url": "https://www.zillow.com/homedetails/7706-Cloudberry-Cir-Austin-TX-78745/29503576_zpid/",
      "price": "$375,000",
      "unformatted_price": 375000,
      "address": "7706 Cloudberry Cir, Austin, TX 78745",
      "beds": 3,
      "baths": 2,
      "area_sqft": 1090,
      "property_type": "SINGLE_FAMILY",
      "status_text": "Active",
      "img_src": "https://photos.zillowstatic.com/fp/9fc796e9cfd9a01c0d711f93bc21a056-p_e.jpg",
      "broker_name": "eXp Realty, LLC",
      "latitude": 30.185076,
      "longitude": -97.790596,
      "zestimate": 370000,
      "rent_zestimate": 2188
    },
    {
      "zpid": "29434579",
      "url": "https://www.zillow.com/homedetails/1101-Silverton-Ct-Austin-TX-78753/29434579_zpid/",
      "price": "$312,000",
      "unformatted_price": 312000,
      "address": "1101 Silverton Ct, Austin, TX 78753",
      "beds": 3,
      "baths": 3,
      "area_sqft": 1328,
      "property_type": "SINGLE_FAMILY",
      "status_text": "Active",
      "img_src": "https://photos.zillowstatic.com/fp/8c39775c61383a44fe29c4878a34efbf-p_e.jpg",
      "broker_name": "Sprout Realty",
      "latitude": 30.384905,
      "longitude": -97.66158,
      "zestimate": 308600,
      "rent_zestimate": 2121
    },
    {
      "zpid": "339448019",
      "url": "https://www.zillow.com/homedetails/8817-Whitter-Dr-84-Austin-TX-78747/339448019_zpid/",
      "price": "$325,000",
      "unformatted_price": 325000,
      "address": "8817 Whitter Dr #84, Austin, TX 78747",
      "beds": 3,
      "baths": 3,
      "area_sqft": 1844,
      "property_type": "CONDO",
      "status_text": "Active",
      "img_src": "https://photos.zillowstatic.com/fp/58b44dbc2b0d59b6ec45fdfcde48b7b3-p_e.jpg",
      "broker_name": "Christies Intl Real Estate Lone Star",
      "latitude": 30.154953,
      "longitude": -97.7573,
      "zestimate": 320200,
      "rent_zestimate": 1868
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Zillow Property Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Zillow Real Estate Agents

Search top real estate agents and brokers on Zillow with ratings and recent sales.

- Endpoint: `POST https://api.dataguru.cc/api/v1/zillow/agents`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/zillow-agents/
- Documentation: https://dataguru.cc/documentation/zillow-agents/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | City, State, or ZIP code, e.g. Austin, TX |

**Response fields:** `url`, `title`, `description`, `profile_photo`, `name`, `email`, `phone`, `cell_phone`, `office_phone`, `broker_phone`, `business_name`, `rating`, `review_count`, `is_top_agent`, `address`, `service_areas`, `licenses`, `specialties`, `languages`, `website`, `about_me`, `query`, `total_agents`, `agents`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zillow/agents" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "Austin, TX"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "type": "directory",
  "location": "Austin, TX",
  "url": "https://www.zillow.com/professionals/real-estate-agent-reviews/austin-tx/",
  "total_agents": 15,
  "agents": [
    {
      "name": "Status: TEAM 5.0 stars (3,146) Realty Austin Compass Realty Austin Compass $17K - $5M team price range 284 team sales last 12 months 11,685 team sales in Austin",
      "profile_url": "https://www.zillow.com/profile/Realty%20Austin",
      "phone": "",
      "email": ""
    },
    {
      "name": "Status: TEAM 5.0 stars (2,247) Eric Bramlett Bramlett Partners $99K - $9M team price range 722 team sales last 12 months 3,372 team sales in Austin",
      "profile_url": "https://www.zillow.com/profile/ericbramlett",
      "phone": "",
      "email": ""
    },
    {
      "name": "Status: TEAM 5.0 stars (831) Lindsay Neuren Compass RE $150K - $12M team price range 346 team sales last 12 months 1,454 team sales in Austin",
      "profile_url": "https://www.zillow.com/profile/speedandneurengroup",
      "phone": "",
      "email": ""
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Zillow Real Estate Agents",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Zillow Property Details

Scrape comprehensive Zillow home details, Zestimate, price history, property taxes, and school data.

- Endpoint: `POST https://api.dataguru.cc/api/v1/zillow/property-details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/zillow-property-details/
- Documentation: https://dataguru.cc/documentation/zillow-property-details/

The examples find the `target_input` with [Zillow Property Search](#zillow-property-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target_input` | string | yes | Zillow property URL or ZPID |

**Response fields:** `url`, `title`, `description`, `primary_photo`, `zpid`, `price`, `zestimate`, `rent_zestimate`, `bedrooms`, `bathrooms`, `living_area_sqft`, `year_built`, `home_type`, `home_status`, `days_on_zillow`, `address`, `latitude`, `longitude`, `photos`, `price_history`, `tax_history`, `schools_and_neighborhood`, `schools`, `neighborhood`, `shopping_centers`, `hoa_fee`, `lot_size`, `heating`, `cooling`, `parking`, `agent`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zillow/property-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target_input": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "url": "https://www.zillow.com/homedetails/8817-Whitter-Dr-84-Austin-TX-78747/339448019_zpid/",
  "title": "8817 Whitter Dr #84, Austin, TX 78747 | MLS #2117803 | Zillow",
  "description": "Zillow has 36 photos of this $325,000 3 beds, 3 baths, 1,844 Square Feet condo home located at 8817 Whitter Dr #84, Austin, TX 78747 built in 2020. MLS #2117803.",
  "primary_photo": "https://photos.zillowstatic.com/fp/58b44dbc2b0d59b6ec45fdfcde48b7b3-cc_ft_1536.jpg",
  "zpid": "339448019",
  "price": 325000,
  "zestimate": 320200,
  "rent_zestimate": 1868,
  "bedrooms": 3,
  "bathrooms": 3,
  "living_area_sqft": 1844,
  "year_built": 2020,
  "home_type": "CONDO",
  "home_status": "FOR_SALE",
  "days_on_zillow": 6,
  "address": {
    "street": "8817 Whitter Dr #84",
    "city": "Austin",
    "state": "TX",
    "zipcode": "78747"
  },
  "latitude": 30.154953,
  "longitude": -97.7573,
  "photos": [
    "https://photos.zillowstatic.com/fp/58b44dbc2b0d59b6ec45fdfcde48b7b3-cc_ft_1536.jpg",
    "https://photos.zillowstatic.com/fp/9808bd984c8b802985f518d40d6ab3c4-cc_ft_1536.jpg",
    "https://photos.zillowstatic.com/fp/8f8ac7b14ccde7cb280fce6831229d76-cc_ft_1536.jpg",
    "https://photos.zillowstatic.com/fp/45d2631939b2050b1c27ade81ef9f29f-cc_ft_1536.jpg",
    "https://photos.zillowstatic.com/fp/84561cf5b977aebe61692074e9ebc3bb-cc_ft_1536.jpg"
  ],
  "price_history": [
    {
      "date": "2026-12-09",
      "time": 1796774400000,
      "price": 325000,
      "pricePerSquareFoot": 176,
      "priceChangeRate": 0,
      "event": "Listed for sale",
      "source": "Unlock MLS",
      "buyerAgent": null,
      "sellerAgent": null,
      "showCountyLink": false,
      "postingIsRental": false,
      "attributeSource": {
        "infoString1": "2117803",
        "infoString2": "Unlock MLS",
        "infoString3": "https://photos.zillowstatic.com/fp/410aa80cbd8a38ab49e64bd71d94162b-zillow_web_logo_inf_11.jpg"
      }
    }
  ],
  "tax_history": [
    {
      "time": 1765804896761,
      "taxPaid": 9277.02,
      "taxIncreaseRate": -0.129247,
      "value": 395362,
      "valueIncreaseRate": -0.15323724
    },
    {
      "time": 1734268896761,
      "taxPaid": 10654.02,
      "taxIncreaseRate": -0.03331234,
      "value": 466910,
      "valueIncreaseRate": -0.106419705
    },
    {
      "time": 1702646496761,
      "taxPaid": 11021.16,
      "taxIncreaseRate": -0.013393883,
      "value": 522516,
      "valueIncreaseRate": 0.01732614
    }
  ],
  "schools_and_neighborhood": {
    "neighborhood": "Bluff Springs",
    "assigned_schools": [
      {
        "level": "Primary",
        "name": "Blazier Elementary School",
        "grades": "PK-6",
        "distance_miles": 0.4,
        "greatschools_rating": 6
      },
      {
        "level": "Middle",
        "name": "Paredes Middle School",
        "grades": "6-8",
        "distance_miles": 3.3,
        "greatschools_rating": 2
      }
    ],
    "shopping_centers": [],
    "walk_score": null,
    "transit_score": null,
    "bike_score": null,
    "flood_hazard_score": null
  },
  "schools": [
    {
      "level": "Primary",
      "name": "Blazier Elementary School",
      "grades": "PK-6",
      "distance_miles": 0.4,
      "greatschools_rating": 6
    },
    {
      "level": "Middle",
      "name": "Paredes Middle School",
      "grades": "6-8",
      "distance_miles": 3.3,
      "greatschools_rating": 2
    },
    {
      "level": "High",
      "name": "Akins High School",
      "grades": "9-12",
      "distance_miles": 2.6,
      "greatschools_rating": 4
    }
  ],
  "neighborhood": "Bluff Springs",
  "shopping_centers": [],
  "hoa_fee": "$60 monthly",
  "lot_size": "4,255 sqft",
  "heating": [
    "Central"
  ],
  "cooling": [
    "Ceiling Fan(s)",
    "Central Air"
  ],
  "parking": [
    "Detached",
    "Driveway",
    "Garage",
    "Garage Door Opener"
  ],
  "agent": {
    "name": "Brooke Roeder",
    "phone": "+1 555-0100",
    "email": null,
    "broker_name": "Christies Intl Real Estate Lone Star",
    "broker_phone": "+1 555-0100",
    "mls_id": "2117803",
    "mls_name": "Unlock MLS"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Zillow Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
