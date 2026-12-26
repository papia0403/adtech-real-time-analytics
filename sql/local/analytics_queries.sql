-- =====================================================
-- PROJECT: AdTech Real-Time Analytics
-- MODULE: Event Analysis
-- DATABASE: adtech_analytics
-- TABLE: ad_events
-- =====================================================

CREATE TABLE ad_events (
    event_id VARCHAR(50) PRIMARY KEY,
    advertiser_id VARCHAR(20) NOT NULL,
    campaign_id VARCHAR(20) NOT NULL,
    publisher_id VARCHAR(20) NOT NULL,
    event_type VARCHAR(20) NOT NULL,
    event_timestamp TIMESTAMPTZ NOT NULL
);

-- Q1. What is the total number of advertising events stored in the database ?

SELECT COUNT(*) AS total_records
FROM ad_events;

-- Q2. What is the distribution of impressions, clicks, and conversions ?

SELECT
    event_type,
    COUNT(*) AS total_events
FROM ad_events
GROUP BY event_type
ORDER BY total_events DESC;

-- Q3. How many unique advertising campaigns appear for each advertiser in the dataset ?
SELECT
    advertiser_id,
    COUNT(DISTINCT campaign_id) AS total_unique_campaigns
FROM ad_events 
GROUP BY advertiser_id
ORDER BY total_unique_campaigns DESC;

-- Q4. Which are the top 10 advertising campaigns generating the highest number of conversions ?
SELECT
    campaign_id,
    COUNT(*) AS total_conversions
FROM ad_events
WHERE event_type = 'conversion'
GROUP BY campaign_id
ORDER BY total_conversions DESC
LIMIT 10;

-- Q5. What are the overall advertising KPIs, including CTR and Click-to-Conversion Rate ?

SELECT
    COUNT(*) FILTER (
        WHERE event_type = 'impression'
    ) AS total_impressions,

    COUNT(*) FILTER (
        WHERE event_type = 'click'
    ) AS total_clicks,

    COUNT(*) FILTER (
        WHERE event_type = 'conversion'
    ) AS total_conversions,

    ROUND(
        COUNT(*) FILTER (
            WHERE event_type = 'click'
        )::NUMERIC
        / NULLIF(
            COUNT(*) FILTER (
                WHERE event_type = 'impression'
            ), 0
        ) * 100,
        2
    ) AS ctr_percentage,

    ROUND(
        COUNT(*) FILTER (
            WHERE event_type = 'conversion'
        )::NUMERIC
        / NULLIF(
            COUNT(*) FILTER (
                WHERE event_type = 'click'
            ), 0
        ) * 100,
        2
    ) AS click_to_conversion_percentage

FROM ad_events;

-- Q6. Which advertising campaign generates the highest number of impressions, clicks, and conversions ?
WITH campaign_stats AS (
    SELECT
        campaign_id,
        COUNT(*) FILTER (WHERE event_type = 'impression') AS impressions,
        COUNT(*) FILTER (WHERE event_type = 'click')      AS clicks,
        COUNT(*) FILTER (WHERE event_type = 'conversion') AS conversions
    FROM ad_events
    GROUP BY campaign_id
),
ranked AS (
    SELECT
        *,
        RANK() OVER (ORDER BY impressions DESC) AS impression_rank,
        RANK() OVER (ORDER BY clicks DESC)      AS click_rank,
        RANK() OVER (ORDER BY conversions DESC) AS conversion_rank
    FROM campaign_stats
)
SELECT *
FROM ranked
WHERE impression_rank = 1
   OR click_rank = 1
   OR conversion_rank = 1;
   
-- Q7. Which publisher generates the highest number of impressions, clicks, and conversions ?
WITH publisher_stats AS (
    SELECT
        publisher_id,
        COUNT(*) FILTER (WHERE event_type = 'impression') AS impressions,
        COUNT(*) FILTER (WHERE event_type = 'click')      AS clicks,
        COUNT(*) FILTER (WHERE event_type = 'conversion') AS conversions
    FROM ad_events
    GROUP BY publisher_id
),
ranked AS (
    SELECT
        *,
        DENSE_RANK() OVER (ORDER BY impressions DESC) AS impression_rank,
        DENSE_RANK() OVER (ORDER BY clicks DESC)      AS click_rank,
        DENSE_RANK() OVER (ORDER BY conversions DESC) AS conversion_rank
    FROM publisher_stats
)
SELECT *
FROM ranked
WHERE 1 IN (impression_rank, click_rank, conversion_rank)
ORDER BY impression_rank, click_rank, conversion_rank;

-- Q8. Daily Advertising Performance
WITH daily_stats AS (
    SELECT
        DATE(event_timestamp) AS event_date,
        COUNT(*) FILTER (WHERE event_type = 'impression') AS impressions,
        COUNT(*) FILTER (WHERE event_type = 'click')      AS clicks,
        COUNT(*) FILTER (WHERE event_type = 'conversion') AS conversions
    FROM ad_events
    GROUP BY DATE(event_timestamp)
)
SELECT
    event_date,
    impressions,
    clicks,
    conversions,
    ROUND(100.0 * clicks / NULLIF(impressions, 0), 2) AS ctr_pct,
    ROUND(100.0 * conversions / NULLIF(clicks, 0), 2) AS conversion_rate_pct
FROM daily_stats
ORDER BY event_date;

-- Q9. Hourly Advertising Performance Analysis

SELECT
    EXTRACT(HOUR FROM event_timestamp) AS event_hour,

    COUNT(*) FILTER (
        WHERE event_type = 'impression'
    ) AS impressions,

    COUNT(*) FILTER (
        WHERE event_type = 'click'
    ) AS clicks,

    ROUND(
        100.0 * COUNT(*) FILTER (WHERE event_type = 'click')
        / NULLIF(
            COUNT(*) FILTER (WHERE event_type = 'impression'), 0
        ),
        2
    ) AS ctr_pct

FROM ad_events

GROUP BY EXTRACT(HOUR FROM event_timestamp)

ORDER BY event_hour;

-- Q10. Publisher Performance Efficiency Analysis

WITH publisher_stats AS (
    SELECT
        publisher_id,

        COUNT(*) FILTER (
            WHERE event_type = 'impression'
        ) AS impressions,

        COUNT(*) FILTER (
            WHERE event_type = 'click'
        ) AS clicks,

        COUNT(*) FILTER (
            WHERE event_type = 'conversion'
        ) AS conversions

    FROM ad_events
    GROUP BY publisher_id
)

SELECT
    publisher_id,
    impressions,
    clicks,
    conversions,

    ROUND(
        100.0 * clicks / NULLIF(impressions, 0), 2
    ) AS ctr_pct,

    ROUND(
        100.0 * conversions / NULLIF(clicks, 0), 2
    ) AS click_to_conversion_rate_pct

FROM publisher_stats
ORDER BY conversions DESC;

-- Q11. What are the CTR and Click-to-Conversion Rates for each advertiser?
SELECT
    advertiser_id,
    COUNT(*) FILTER (WHERE event_type = 'impression') AS total_impressions,
    COUNT(*) FILTER (WHERE event_type = 'click') AS total_clicks,
    COUNT(*) FILTER (WHERE event_type = 'conversion') AS total_conversions,

    ROUND(
        COUNT(*) FILTER (WHERE event_type = 'click') * 100.0 /
        NULLIF(COUNT(*) FILTER (WHERE event_type = 'impression'), 0),
        2
    ) AS ctr_percentage,

    ROUND(
        COUNT(*) FILTER (WHERE event_type = 'conversion') * 100.0 /
        NULLIF(COUNT(*) FILTER (WHERE event_type = 'click'), 0),
        2
    ) AS click_to_conversion_rate_percentage

FROM ad_events
GROUP BY advertiser_id
ORDER BY ctr_percentage DESC; 

-- Q12. Which campaign generates the highest number of conversions for each advertiser?
WITH campaign_performance AS (
    SELECT
        advertiser_id,
        campaign_id,
        COUNT(*) FILTER (
            WHERE event_type = 'conversion'
        ) AS total_conversions
    FROM ad_events
    GROUP BY advertiser_id, campaign_id
),

ranked_campaigns AS (
    SELECT
        advertiser_id,
        campaign_id,
        total_conversions,
        RANK() OVER (
            PARTITION BY advertiser_id
            ORDER BY total_conversions DESC
        ) AS campaign_rank
    FROM campaign_performance
)

SELECT
    advertiser_id,
    campaign_id,
    total_conversions
FROM ranked_campaigns
WHERE campaign_rank = 1
ORDER BY advertiser_id;




