# Data Cleaning and Preparation Report

## AI-Powered E-Commerce Sales Analytics

### 1. Introduction

This report documents the data inspection, cleaning, validation, and preparation process performed on the Olist Brazilian E-Commerce Public Dataset.

The primary objective was to assess data quality, identify inconsistencies, handle missing values appropriately, and prepare reliable datasets for exploratory data analysis and business insights.

The original datasets were preserved. Cleaned and processed versions were saved separately to maintain data integrity and reproducibility.

### 2. Datasets Used

The project used six primary datasets:

1. Orders
2. Order Items
3. Payments
4. Products
5. Customers
6. Sellers

These datasets were inspected individually and subsequently combined to create a consolidated sales dataset for analysis.

### 3. Data Quality Assessment

#### 3.1 Duplicate Records

Duplicate checks were performed across all six datasets.

The following checks were conducted:

- Full-row duplicate checks.
- Primary key duplicate checks.
- Composite key duplicate checks where applicable.

Results:

| Dataset | Duplicate check | Result |
|---|---|---|
| Orders | `order_id` | 0 duplicates |
| Customers | `customer_id` | 0 duplicates |
| Products | `product_id` | 0 duplicates |
| Sellers | `seller_id` | 0 duplicates |
| Order Items | `order_id`, `order_item_id` | 0 duplicates |
| Payments | `order_id`, `payment_sequential` | 0 duplicates |

No duplicate records were identified in the six datasets.

**Decision:** No duplicate records required removal.

#### 3.2 Missing Values

A total of 7,356 missing values were identified across the six original datasets.

Missing values were investigated to understand their meaning before deciding how to handle them.

**Orders dataset**

Missing values were identified in several order date columns:

| Column | Missing values |
|---|---:|
| `order_approved_at` | 160 |
| `order_delivered_carrier_date` | 1,783 |
| `order_delivered_customer_date` | 2,965 |

The missing values were examined against order status.

Important observations:

- Missing approval dates were mainly associated with canceled orders.
- Missing carrier dates were associated with unavailable, canceled, invoiced, processing, and other non-delivered orders.
- Missing customer delivery dates were primarily associated with orders that had not been delivered, including shipped, canceled, and unavailable orders.

A small number of delivered orders also had missing dates.

**Decision:** Missing dates were not filled with estimated values. Relevant missing-value indicators were created to support data quality monitoring.

**Products dataset**

The following product attributes contained missing values:

- Product category name
- Product name length
- Product description length
- Product photo quantity
- Product weight
- Product dimensions

A total of 610 product records were missing category name, name length, description length, and photo quantity. Two records also had missing weight and all dimension fields.

**Decision:** Original missing values were retained. For category-level analysis, missing product categories were represented as `Unknown` in a separate analysis column rather than changing the original category field.

#### 3.3 Date Consistency Checks

Date columns were examined to identify chronological inconsistencies.

The following checks were performed:

| Validation | Anomalies identified |
|---|---:|
| Approval date before purchase date | 0 |
| Carrier date before approval date | 1,359 |
| Customer delivery date before carrier date | 23 |

Further investigation showed:

- Of the 1,359 carrier-before-approval cases, 1,350 were delivered orders and 9 were shipped orders.
- All 23 customer-delivery-before-carrier cases belonged to delivered orders.

**Decision:** Original date values were preserved. Anomaly flags were created instead of automatically changing dates because the underlying cause of these inconsistencies could not be established.

#### 3.4 Numeric Data Validation

Numeric columns were checked for zero, negative, or otherwise potentially invalid values.

| Field | Finding | Count |
|---|---|---:|
| Order item price | Values less than or equal to zero | 0 |
| Freight value | Values less than or equal to zero | 383 |
| Payment value | Values less than or equal to zero | 9 |
| Product weight | Values less than or equal to zero | 4 |
| Product dimensions | Values less than or equal to zero | 0 |
| Payment installments | Values less than 1 | 2 |
| Order item ID | Values less than 1 | 0 |

Additional investigation:

- All 383 non-positive freight values were exactly zero.
- All 9 non-positive payment values were exactly zero.
- All 4 non-positive product weights were exactly zero.
- Two credit card payment records had zero installments, with payment values of R$58.69 and R$129.94.

**Decision:** These records were retained rather than deleted because zero values may represent valid business situations or require further investigation. Quality flags were created for relevant anomalies.

#### 3.5 Payment Type Validation

Payment methods were examined to identify unusual or undefined values.

| Payment type | Record count |
|---|---:|
| Credit card | 76,795 |
| Boleto | 19,784 |
| Voucher | 5,775 |
| Debit card | 1,529 |
| Not defined | 3 |

The three `not_defined` payment records had zero payment values.

**Decision:** These records were retained and flagged for data quality monitoring.

### 4. Referential Integrity Validation

Relationships between the datasets were checked using their corresponding identifiers.

| Validation | Missing references |
|---|---:|
| Order items without matching orders | 0 |
| Order items without matching products | 0 |
| Order items without matching sellers | 0 |
| Orders without matching customers | 0 |
| Payments without matching orders | 0 |

One delivered order did not have a corresponding payment record.

The order had:

- 3 order item records.
- Item price of R$44.99 per item.
- Freight value of R$2.83 per item.
- Total item price of R$134.97.
- Total freight of R$8.49.

The combined item and freight value was R$143.46, but no payment record was available to verify the actual payment amount.

**Decision:** The order was retained. Its missing payment information was not inferred from item prices or freight values. A `missing_payment_flag` was created to identify this issue.

### 5. Data Cleaning and Preparation

After the quality assessment, the datasets were prepared for analysis.

#### 5.1 Data Type Preparation

Date columns were converted to appropriate datetime formats during analysis.

Numeric and categorical columns were checked to ensure they could be used correctly in calculations and grouping operations.

#### 5.2 Data Quality Flags

The following flags were created to preserve information about identified data quality issues.

**Orders dataset**

| Quality flag | Records flagged |
|---|---:|
| `missing_approval_flag` | 14 |
| `missing_carrier_flag` | 2 |
| `missing_delivery_flag` | 8 |
| `carrier_before_approval_flag` | 1,359 |
| `delivery_before_carrier_flag` | 23 |

**Order Items dataset**

| Quality flag | Records flagged |
|---|---:|
| `zero_freight_flag` | 383 |

**Payments dataset**

| Quality flag | Records flagged |
|---|---:|
| `zero_payment_flag` | 9 |
| `invalid_installments_flag` | 2 |

**Products dataset**

| Quality flag | Records flagged |
|---|---:|
| `zero_weight_flag` | 4 |

These flags allow potentially problematic records to remain available for investigation without silently removing or modifying their original values.

#### 5.3 Consolidated Sales Dataset

A consolidated sales dataset was created by combining order items with related information from orders, products, customers, sellers, and payments.

The dataset was prepared at the **order-item level**, meaning each row represents an individual item within an order.

Payment values were first aggregated at the order level before being merged into the sales dataset.

Left joins were used to preserve order item records, and many-to-one merge validation was applied where appropriate.

A `missing_payment_flag` was also added to identify the delivered order without payment records.

**Important analytical consideration:**

The `order_payment_total` field is repeated across item rows belonging to the same order. Therefore, it must not be summed directly from the item-level sales dataset, as doing so would double-count payment amounts for orders containing multiple items.

### 6. Delivered Sales Dataset

A separate delivered sales dataset was created by filtering the consolidated sales dataset to include only orders with the `delivered` status.

The resulting datasets contained:

| Dataset | Rows | Columns |
|---|---:|---:|
| Consolidated sales dataset | 112,650 | 39 |
| Delivered sales dataset | 110,197 | 39 |

The delivered dataset was used for sales performance, product category, and customer analysis.

The delivered sales dataset still includes the one delivered order with missing payment records. Its revenue contribution is based on item prices and should not be interpreted as verified payment revenue.

### 7. Processed Data Files

The cleaned datasets were saved separately in the `data/processed/` directory.

| File | Description |
|---|---|
| `sales_cleaned.csv` | Consolidated item-level sales dataset |
| `delivered_sales.csv` | Delivered orders and their item-level records |
| `orders_cleaned.csv` | Cleaned orders dataset |
| `order_items_cleaned.csv` | Cleaned order items dataset |
| `payments_cleaned.csv` | Cleaned payments dataset |
| `products_cleaned.csv` | Cleaned products dataset |

The original CSV files were left unchanged.

### 8. Data Validation After Cleaning

After saving the processed datasets, they were loaded again to verify that the saved files retained their expected structure and data quality information.

The following checks were completed:

- Row counts were preserved after reloading.
- Duplicate key checks returned zero duplicates.
- The delivered dataset contained only delivered orders.
- Data quality flags were preserved.
- Processed datasets were successfully reloaded for subsequent analysis.

These checks helped ensure that the prepared datasets were suitable for further exploratory analysis.

### 9. Key Data Cleaning Decisions

The following decisions guided the preparation process:

1. Original datasets were preserved.
2. No duplicate records required removal.
3. Missing values were investigated rather than automatically replaced.
4. Date inconsistencies were flagged instead of silently corrected.
5. Zero values were retained when they could represent valid business situations.
6. The order without payment records was retained without inventing a payment amount.
7. Consolidated sales data was maintained at the order-item level.
8. Payment totals were aggregated at the order level to avoid incorrect calculations.
9. A separate delivered sales dataset was created for delivered-order analysis.
10. Processed files were reloaded and validated after saving.

### 10. Conclusion

The data cleaning and preparation process established a reliable foundation for the AI-Powered E-Commerce Sales Analytics project.

The six original datasets were examined for duplicate records, missing values, date inconsistencies, numeric anomalies, and referential integrity issues.

Rather than automatically deleting or replacing questionable records, the preparation process prioritized preserving original information and creating quality flags where necessary.

The consolidated sales dataset and delivered sales dataset were successfully created and validated.

These processed datasets were subsequently used for exploratory analysis of sales performance, product categories, and customer purchasing behavior.

Although several data quality issues were identified, they were documented and handled transparently to reduce the risk of misleading business conclusions.

---

**Report:** Data Cleaning and Preparation Report  
**Project:** AI-Powered E-Commerce Sales Analytics  
**Dataset:** Olist Brazilian E-Commerce Public Dataset  
**Notebook:** `01_data_inspection.ipynb`