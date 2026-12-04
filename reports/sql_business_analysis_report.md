# SQL Business Analysis Report
## AI-Powered E-Commerce Sales Analytics

**Dataset:** Olist Brazilian E-Commerce Public Dataset  
**Analysis tool:** SQLite  
**Programming environment:** Python and Jupyter Notebook  
**Notebook:** `05_sql_business_analysis.ipynb`  
**Database:** `olist_analytics.db`

---

## 1. Executive Summary

This report presents a comprehensive SQL business analysis of the Olist Brazilian E-Commerce Public Dataset using SQLite.

The objective was to investigate sales performance, product categories, customer purchasing behavior, seller performance, payment preferences, geographic trends and delivery operations.

A total of 15 business questions were analyzed using SQL techniques such as aggregation, filtering, conditional calculations, Common Table Expressions (CTEs), date functions and multi-level grouping.

### Key findings

- Beauty & Health generated the highest product-category revenue, approximately R$1.23 million.
- November 2017 recorded the highest monthly delivered revenue, approximately R$987,765.
- Credit cards were the dominant payment method, accounting for 76,795 payment records.
- São Paulo accounted for approximately 38.33% of delivered product revenue in the geographic analysis.
- The overall repeat customer rate was approximately 3.00%.
- Approximately 90.01% of delivered orders contained only one item.
- Maranhão recorded the highest late-delivery rate among the analyzed states, at 19.67%.
- Some seller-category combinations generated more than R$190,000 in delivered product revenue.
- Christmas items had the highest freight-to-product-revenue ratio among the categories returned, at 36.52%.
- Some sellers recorded late-delivery rates above 35%, highlighting opportunities for logistics improvement.

Overall, the analysis identified opportunities to improve customer retention, optimize logistics, support high-performing sellers and improve the customer purchasing experience.

---

## 2. Project Objectives

The SQL analysis aimed to answer the following business questions:

1. Which product categories generate the highest revenue?
2. How does revenue change over time?
3. Which payment methods are most frequently used?
4. Which sellers generate the highest revenue?
5. Which customer states generate the most orders?
6. What percentage of customers make repeat purchases?
7. Which product categories have the highest average selling prices?
8. How many new customers are acquired each month?
9. Who are the highest-spending customers?
10. What is the distribution of items per order?
11. Which customer states have the longest average delivery times?
12. Which customer states have the highest late-delivery rates?
13. Which product categories generate the highest revenue per seller?
14. How do freight charges compare with product revenue across categories?
15. Which sellers have the highest late-delivery rates, and how much revenue do they generate?

---

## 3. Database and Methodology

### Database structure

The analysis used six SQLite tables:

| Table | Description |
|---|---|
| `sales` | Combined sales dataset at order-item level |
| `delivered_sales` | Delivered sales records |
| `orders` | Order-level information |
| `order_items` | Individual order-item records |
| `payments` | Payment transaction records |
| `products` | Product information |

The database was created using the cleaned CSV datasets produced during the data preparation phase.

### Analysis methodology

The SQL analysis used:

- Filtering with `WHERE`
- Grouping with `GROUP BY`
- Aggregate functions such as `SUM()`, `AVG()` and `COUNT()`
- Unique counts with `COUNT(DISTINCT)`
- Conditional calculations using `CASE WHEN`
- Group filtering using `HAVING`
- Common Table Expressions (CTEs)
- Date formatting with `strftime()`
- Date calculations with `julianday()`
- Multi-column grouping and sorting
- Subqueries and percentage calculations

### Important metric definitions

**Product revenue:** Sum of delivered item prices, excluding freight.

**Average selling price (ASP):** Average product price per delivered item.

**Average order value (AOV):** Product revenue divided by the number of distinct delivered orders, unless otherwise specified.

**Late-delivery rate:** Late delivered orders divided by analyzed delivered orders, multiplied by 100.

**Repeat customer rate:** Customers with more than one observed delivered order divided by all observed delivered customers, multiplied by 100.

---

# 4. SQL Business Questions and Findings

## Question 1: Which product categories generate the highest revenue?

**Objective:** Identify the product categories contributing the most to delivered product revenue.

**Key findings:**

| Product category | Revenue |
|---|---:|
| Beauty & Health | R$1,233,131.72 |
| Watches & Gifts | R$1,166,176.98 |
| Bed, Bath & Table | R$1,023,434.76 |
| Sports & Leisure | R$954,852.55 |
| Computers & Accessories | R$888,724.61 |

**Business insight:**

Beauty & Health was the highest-revenue category, followed by Watches & Gifts and Bed, Bath & Table.

The top five categories contributed approximately 39.83% of delivered product revenue when measured using the category analysis that included only named categories.

**Business recommendation:**

Prioritize inventory availability, marketing campaigns and seller support in high-revenue categories while identifying opportunities to develop other categories.

**SQL concepts:** `SUM()`, `COUNT()`, `COUNT(DISTINCT)`, `GROUP BY`, `ORDER BY`, `LIMIT`.

---

## Question 2: How does revenue change over time?

**Objective:** Analyze monthly revenue trends and identify the strongest sales months.

**Key findings:**

- Highest monthly revenue: November 2017.
- Revenue in November 2017: R$987,765.37.
- Total delivered orders in November 2017: 7,289.
- November 2017 was the strongest month in the analyzed period.

Other strong months included May 2018, April 2018 and March 2018.

**Business insight:**

November 2017 generated the highest revenue, supported by a high number of delivered orders. This indicates that order volume was an important contributor to the monthly revenue peak.

**Business recommendation:**

Use historical monthly sales patterns to plan inventory, marketing campaigns and operational capacity during high-demand periods.

**SQL concepts:** `strftime()`, `SUM()`, `COUNT(DISTINCT)`, `GROUP BY`, `ORDER BY`.

---

## Question 3: Which payment methods are most frequently used?

**Objective:** Understand customer payment preferences and the value associated with each payment method.

**Key findings:**

| Payment method | Payment records | Payment value |
|---|---:|---:|
| Credit card | 76,795 | R$12,542,084.19 |
| Boleto | 19,784 | R$2,869,361.27 |
| Voucher | 5,775 | R$379,436.87 |
| Debit card | 1,529 | R$217,989.79 |
| Not defined | 3 | R$0.00 |

**Business insight:**

Credit cards were the dominant payment method, followed by boleto.

Voucher transactions had a considerably lower average payment value than credit-card transactions.

**Business recommendation:**

Maintain a reliable credit-card payment experience while continuing to support alternative payment methods. Investigate the three zero-value `not_defined` payment records as a data-quality consideration.

**SQL concepts:** `COUNT()`, `SUM()`, `AVG()`, `GROUP BY`, `ORDER BY`.

**Metric note:** Payment records are not necessarily unique orders because an order may contain multiple payment records.

---

## Question 4: Which sellers generate the highest revenue?

**Objective:** Identify the highest-revenue sellers based on delivered product sales.

**Key findings:**

- The highest-revenue seller generated R$226,987.93.
- The second-highest generated R$217,940.44.
- Nine of the ten highest-revenue sellers were located in São Paulo.
- The seller ranked third sold the highest number of items among the top ten, with 1,949 items.

**Business insight:**

São Paulo had a strong presence among the highest-revenue sellers. However, the seller with the highest item volume was not the highest-revenue seller.

This demonstrates that sales volume and revenue are different performance measures.

**Business recommendation:**

Identify high-performing sellers and investigate their product mix, pricing strategies and operational practices.

**SQL concepts:** `SUM()`, `COUNT()`, `COUNT(DISTINCT)`, `GROUP BY`, `ORDER BY`, `LIMIT`.

---

## Question 5: Which customer states generate the most orders?

**Objective:** Identify the strongest geographic markets based on customer orders and delivered revenue.

**Key findings:**

| State | Delivered orders | Revenue |
|---|---:|---:|
| SP | 40,501 | R$5,067,633.16 |
| RJ | 12,350 | R$1,759,651.13 |
| MG | 11,354 | R$1,552,481.83 |
| RS | 5,345 | R$728,897.47 |
| PR | 4,923 | R$666,063.51 |

São Paulo, Rio de Janeiro and Minas Gerais together contributed approximately 63.38% of delivered product revenue.

**Business insight:**

The Southeast region, particularly São Paulo, represented a major source of business activity.

**Business recommendation:**

Maintain strong operations in high-revenue states while exploring customer acquisition opportunities in states with lower sales contribution.

**SQL concepts:** `COUNT(DISTINCT)`, `SUM()`, `GROUP BY`, `ORDER BY`, `LIMIT`.

---

## Question 6: What percentage of customers make repeat purchases?

**Objective:** Measure customer repeat-purchase behavior.

**Key findings:**

| Metric | Result |
|---|---:|
| Total unique customers | 93,358 |
| One-time customers | 90,557 |
| Repeat customers | 2,801 |
| Repeat customer rate | 3.00% |

**Business insight:**

Approximately 97% of customers made only one observed delivered purchase during the dataset period.

Repeat customers generated approximately 5.51% of total delivered product revenue.

The average revenue per repeat customer was approximately R$260.05, compared with R$138.05 for one-time customers.

**Business recommendation:**

Consider loyalty programs, personalized offers, post-purchase communication and targeted campaigns to encourage repeat purchases.

**SQL concepts:** CTEs, `COUNT(DISTINCT)`, `CASE WHEN`, `SUM()`, percentage calculations.

**Metric note:** This is an overall repeat-purchase rate over the observed dataset period, not a formal cohort-retention metric.

---

## Question 7: Which product categories have the highest average selling prices?

**Objective:** Identify categories with higher average product prices.

**Key findings:**

| Product category | Average selling price |
|---|---:|
| PCs | R$1,098.92 |
| Home Appliances 2 | R$467.33 |
| Agro Industry & Commerce | R$342.55 |
| Musical Instruments | R$283.13 |
| Small Appliances | R$277.74 |

The analysis included categories with at least 100 delivered items.

**Business insight:**

PCs had the highest average selling price, while Watches & Gifts combined a relatively high average

---

---

## Question 8: How many new customers are acquired each month?

**Objective:** Analyze monthly customer acquisition trends and identify the strongest acquisition periods.

**Key findings:**

| Month | New customers |
|---|---:|
| November 2017 | 7,060 |
| January 2018 | 6,842 |
| March 2018 | 6,774 |
| April 2018 | 6,582 |
| May 2018 | 6,506 |

November 2017 recorded the highest number of new customers, with 7,060.

**Business insight:**

Customer acquisition increased substantially during 2017 and remained strong during the first eight months of 2018.

**Business recommendation:**

Investigate the promotions, marketing campaigns and seasonal factors associated with high-acquisition months. Use these findings to plan future customer acquisition campaigns.

**SQL concepts:** CTEs, `MIN()`, `strftime()`, `COUNT()`, `GROUP BY`, `ORDER BY`.

**Metric note:** New customers are identified using their first observed delivered purchase in the available dataset.

---

## Question 9: Who are the highest-spending customers?

**Objective:** Identify customers contributing the highest delivered product revenue.

**Key findings:**

| Customer | Revenue | Orders | Items |
|---|---:|---:|---:|
| Customer 1 | R$13,440.00 | 1 | 8 |
| Customer 2 | R$7,388.00 | 2 | 2 |
| Customer 3 | R$7,160.00 | 1 | 4 |
| Customer 4 | R$6,735.00 | 1 | 1 |
| Customer 5 | R$6,729.00 | 1 | 1 |

The highest-spending customer generated R$13,440 through a single order containing eight items.

**Business insight:**

High customer revenue is not necessarily associated with frequent purchasing. Some customers generated substantial revenue through a single large purchase.

**Business recommendation:**

Consider high-spending customers for personalized offers and retention campaigns. Analyze both spending and purchase frequency when designing customer segments.

**SQL concepts:** `SUM()`, `COUNT(DISTINCT)`, `GROUP BY`, calculated AOV, `ORDER BY`, `LIMIT`.

**Metric note:** Customer revenue represents delivered product prices and excludes freight.

---

## Question 10: What is the distribution of items per order?

**Objective:** Understand typical order sizes and identify opportunities to increase basket size.

**Key findings:**

| Items per order | Number of orders | Order percentage |
|---|---:|---:|
| 1 | 86,843 | 90.01% |
| 2 | 7,392 | 7.66% |
| 3 | 1,306 | 1.35% |
| 4 | 495 | 0.51% |

There were 96,478 delivered orders and 110,197 delivered items.

The average number of items per order was approximately 1.14.

**Business insight:**

Approximately 90% of delivered orders contained only one item. Multi-item orders represented a relatively small share of total orders.

**Business recommendation:**

Explore product bundles, complementary product recommendations, cross-selling and volume-based promotions to encourage larger baskets.

**SQL concepts:** CTEs, `COUNT()`, `GROUP BY`, subqueries and percentage calculations.

---

## Question 11: Which customer states have the longest average delivery times?

**Objective:** Compare delivery speed across customer states using order-level calculations.

**Key findings:**

| State | Orders | Average delivery time |
|---|---:|---:|
| PA | 946 | 23.77 days |
| MA | 717 | 21.57 days |
| CE | 1,279 | 21.27 days |
| PB | 517 | 20.43 days |
| BA | 3,256 | 19.34 days |
| SP | 40,494 | 8.76 days |

Only states with at least 500 analyzed delivered orders were included.

**Business insight:**

Pará had the longest average delivery time at 23.77 days, while São Paulo had the shortest at 8.76 days.

The difference between these states was approximately 15.01 days, highlighting substantial geographic differences in delivery performance.

**Business recommendation:**

Investigate regional carrier performance, transportation routes, seller locations and distribution arrangements in states with longer delivery times.

**SQL concepts:** CTEs, `AVG()`, `julianday()`, `COUNT()`, `GROUP BY`, `HAVING`, `ORDER BY`.

**Methodology note:** Delivery time was calculated at the order level, ensuring each order contributes equally to the state-level average, regardless of the number of items in the order. Orders without actual delivery dates were excluded.

---

## Question 12: Which customer states have the highest late-delivery rates?

**Objective:** Measure delivery reliability across customer states.

**Key findings:**

| State | Orders | Late orders | Late rate |
|---|---:|---:|---:|
| MA | 717 | 141 | 19.67% |
| CE | 1,279 | 196 | 15.32% |
| BA | 3,256 | 457 | 14.04% |
| RJ | 12,350 | 1,664 | 13.47% |
| PA | 946 | 117 | 12.37% |
| PR | 4,923 | 246 | 5.00% |

**Business insight:**

Maranhão had the highest late-delivery rate at 19.67%, while Paraná recorded the lowest rate at 5.00% among the analyzed states.

Rio de Janeiro had 1,664 late orders, demonstrating that absolute late-order volume is also important when evaluating delivery performance.

**Business recommendation:**

Investigate carrier reliability and delivery-estimation accuracy in states with higher late-delivery rates. Monitor both the percentage and absolute number of late orders.

**SQL concepts:** `CASE WHEN`, `COUNT(DISTINCT)`, `GROUP BY`, `HAVING`, `ROUND()` and conditional aggregation.

---

## Question 13: Which product categories generate the highest revenue per seller?

**Objective:** Identify the highest-revenue seller-category combinations.

**Key findings:**

| Product category | Seller state | Revenue |
|---|---|---:|
| Watches & Gifts | SP | R$198,822.03 |
| Watches & Gifts | SP | R$188,967.85 |
| Office Furniture | SP | R$171,605.82 |
| PCs | BA | R$163,322.76 |
| Bed, Bath & Table | SP | R$162,206.95 |

The analysis considered the top 20 seller-category combinations with at least 10 delivered items.

São Paulo accounted for 15 of these 20 combinations.

**Business insight:**

Watches & Gifts had multiple high-performing sellers. São Paulo also had a strong presence among the leading seller-category combinations.

**Business recommendation:**

Investigate the practices of high-performing sellers and identify product categories where additional seller support or inventory investment could increase revenue.

**SQL concepts:** Multi-column `GROUP BY`, `SUM()`, `COUNT()`, `HAVING`, `ORDER BY`, `LIMIT`.

---

## Question 14: How do freight charges compare with product revenue across product categories?

**Objective:** Identify categories where freight charges represent a high proportion of product revenue.

**Key findings:**

| Product category | Product revenue | Freight percentage |
|---|---:|---:|
| Christmas Items | R$8,737.84 | 36.52% |
| Safety & Signaling | R$21,315.05 | 30.39% |
| Electronics | R$155,043.93 | 29.46% |
| Food & Beverages | R$14,942.88 | 29.41% |
| Living Room Furniture | R$67,350.70 | 26.27% |
| Office Furniture | R$268,154.31 | 25.01% |

Only categories with at least 100 delivered items were included.

**Business insight:**

Christmas items had the highest freight-to-product-revenue ratio at 36.52%. Several electronics, food and furniture categories also recorded relatively high freight ratios.

**Business recommendation:**

Investigate product dimensions, weight, seller locations and transportation arrangements in categories with high freight ratios. Consider targeted shipping promotions and logistics improvements.

**SQL concepts:** `SUM()`, `COUNT()`, `GROUP BY`, `HAVING`, `ROUND()` and percentage calculations.

**Metric note:** Freight percentage is calculated as total freight divided by total product revenue, multiplied by 100. It is not a profit margin or a direct measure of the seller's shipping expense.

---

## Question 15: Which sellers have the highest late-delivery rates, and how much revenue do they generate?

**Objective:** Combine seller seller revenue and delivery reliability to identify sellers who may require operational improvement.

Key findings:

Two sellers in São Paulo recorded the highest late-delivery rate of 37.50%.

Each had 9 late orders out of 24 analyzed orders.

Another São Paulo seller recorded a 34.88% late-delivery rate.

A seller in Maranhão had 90 late orders out of 389 analyzed orders.

This Maranhão seller had a 23.14% late-delivery rate and generated R$36,097.98 in delivered product revenue.

Business insight:

Some sellers have high late-delivery rates despite generating revenue. The Maranhão seller is particularly noteworthy because its late-order count is high and its order volume is substantially larger than that of many sellers at the top of the rate ranking.

Business recommendation:

Prioritize investigating sellers with both high late-delivery rates and meaningful order volumes. Review their carrier arrangements, logistics operations and delivery estimates before making partnership decisions.

SQL concepts: CTEs, order-level aggregation, GROUP BY, SUM(), conditional counting with CASE WHEN, ROUND() and multiple sorting conditions.

Methodology note: The analysis uses seller-order level aggregation to avoid counting multiple items from the same seller-order combination as separate orders. Orders involving multiple sellers can contribute once to each participating seller's results. Only sellers with at least 20 analyzed orders are included.


---

# 5. Overall Business Recommendations

Based on the findings from the 15 SQL business questions, the following recommendations could help improve business performance.

### 1. Improve customer retention

The repeat customer rate was approximately 3.00%, indicating that most customers made only one observed delivered purchase.

**Recommended actions:**
- Introduce customer loyalty programs.
- Develop personalized promotions.
- Send post-purchase engagement messages.
- Recommend complementary products based on purchase history.

### 2. Improve delivery reliability

Several states and sellers showed relatively high late-delivery rates.

**Recommended actions:**
- Investigate carrier performance in states with higher late-delivery rates.
- Review delivery estimates and transportation routes.
- Monitor sellers with consistently high late-delivery rates.
- Track both late-delivery percentages and absolute late-order counts.

### 3. Optimize seller performance

Some sellers generated substantial revenue but also experienced delivery challenges.

**Recommended actions:**
- Develop seller performance scorecards.
- Monitor revenue, order volume and delivery reliability together.
- Identify high-performing sellers and investigate their operational practices.
- Provide support to sellers experiencing repeated delivery issues.

### 4. Investigate freight costs

Some product categories had relatively high freight-to-product-revenue ratios.

**Recommended actions:**
- Review shipping arrangements for high-ratio categories.
- Investigate product weight, dimensions and shipping destinations.
- Explore more efficient logistics arrangements.
- Evaluate targeted shipping promotions.

### 5. Increase average order size

Approximately 90.01% of delivered orders contained only one item.

**Recommended actions:**
- Introduce product bundles.
- Recommend complementary products.
- Test volume-based promotions.
- Encourage customers to purchase related items together.

### 6. Strengthen high-performing product categories

Beauty & Health, Watches & Gifts and Bed, Bath & Table were among the leading revenue categories.

**Recommended actions:**
- Monitor inventory availability in high-performing categories.
- Identify opportunities for category-specific campaigns.
- Support sellers operating in important product categories.
- Investigate categories with strong average selling prices.

### 7. Strengthen geographic markets

São Paulo, Rio de Janeiro and Minas Gerais contributed approximately 63.38% of delivered product revenue.

**Recommended actions:**
- Maintain strong operations in high-revenue states.
- Investigate opportunities in lower-revenue markets.
- Consider geographic differences when planning logistics and marketing campaigns.

**Note:** These recommendations are based on observed historical associations and descriptive analysis. Their actual business impact should be evaluated through further investigation and testing.


---


# 7. Conclusion

This SQL business analysis transformed the cleaned Olist e-commerce datasets into meaningful business insights through 15 structured business questions.

The analysis examined product and seller performance, monthly revenue trends, customer purchasing behavior, payment preferences, geographic sales distribution, freight charges and delivery reliability.

The findings revealed several important business opportunities:

- Improve customer retention and encourage repeat purchases.
- Increase average items per order through cross-selling and product bundles.
- Strengthen seller performance monitoring.
- Investigate regional delivery challenges.
- Evaluate freight charges across product categories.
- Maintain strong performance in high-revenue product categories and geographic markets.

From a technical perspective, the project demonstrated practical SQL skills, including data aggregation, conditional calculations, Common Table Expressions, date analysis, subqueries and multi-level grouping.

It also highlighted the importance of selecting the correct data grain when calculating business metrics, particularly for order-level revenue and delivery analysis.

Overall, this SQL phase provides a strong analytical foundation for the next stage of the **AI-Powered E-Commerce Sales Analytics Project: developing an interactive Power BI dashboard** to communicate key performance indicators and business insights effectively.

---

**End of SQL Business Analysis Report**