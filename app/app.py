
import streamlit as st
import pandas as pd
import numpy as np
import os
from pathlib import Path

# --------------------------------------------------
# 1. APPLICATION CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI E-Commerce Business Analyst",
    page_icon="📊",
    layout="wide"
)

# Professional dashboard styling
st.markdown("""
<style>
    .main {
        background-color: #F5F7FB;
    }

    [data-testid="stSidebar"] {
        background-color: #172554;
    }

    [data-testid="stSidebar"] * {
        color: white;
    }

    h1 {
        color: #172554;
        font-weight: 700;
    }

    h2, h3 {
        color: #1E3A8A;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
    }
</style>
""", unsafe_allow_html=True)

st.title("📊 E-Commerce Business Intelligence")

st.markdown("""
**AI-Powered Sales Analytics Platform**

Explore business performance, customer behaviour,
product trends, delivery operations and sales forecasts.
""")

st.divider()

project_path = Path(__file__).resolve().parent.parent
data_path = project_path / "data" / "processed"


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    sales = pd.read_csv(data_path / "sales_cleaned.csv")
    orders = pd.read_csv(data_path / "orders_cleaned.csv")
    products = pd.read_csv(data_path / "products_cleaned.csv")

    # Add delivery columns from orders if needed
    delivery_columns = [
        "order_id",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    missing_columns = [
        col for col in delivery_columns
        if col not in sales.columns and col in orders.columns
    ]

    if missing_columns:
        order_details = orders[
            ["order_id"] + missing_columns
        ].drop_duplicates("order_id")

        sales = sales.merge(
            order_details,
            on="order_id",
            how="left"
        )

    return sales, orders, products


try:
    sales, orders, products = load_data()

except Exception as error:
    st.error(f"Unable to load datasets: {error}")
    st.stop()


# --------------------------------------------------
# 3. PREPARE DATA
# --------------------------------------------------

if "order_status" not in sales.columns:
    st.error("The order_status column is missing from sales_cleaned.csv.")
    st.stop()

delivered_sales = sales[
    sales["order_status"] == "delivered"
].copy()

delivered_sales["order_purchase_timestamp"] = pd.to_datetime(
    delivered_sales["order_purchase_timestamp"],
    errors="coerce"
)

delivered_sales["category"] = (
    delivered_sales["product_category_name"].fillna("Unknown")
)

delivered_revenue = delivered_sales["price"].sum()
delivered_orders = delivered_sales["order_id"].nunique()
delivered_customers = delivered_sales["customer_unique_id"].nunique()
total_items = len(delivered_sales)

average_order_value = (
    delivered_revenue / delivered_orders
    if delivered_orders else 0
)

average_items_per_order = (
    total_items / delivered_orders
    if delivered_orders else 0
)

customer_order_counts = (
    delivered_sales.groupby("customer_unique_id")["order_id"]
    .nunique()
)

repeat_customers = int(
    (customer_order_counts > 1).sum()
)

repeat_customer_rate = (
    repeat_customers / delivered_customers * 100
    if delivered_customers else 0
)


# --------------------------------------------------
# 4. SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.markdown("""
# 📊 E-Commerce BI
### Business Analytics
---
""")

page = st.sidebar.radio(
    "Explore Dashboard",
    [
        "Sales Overview",
        "Customer Analytics",
        "Geographic Analysis",
        "Delivery Analysis",
        "Sales Forecasting",
        "AI Business Insights",
        "AI Business Analyst",
        "Dataset Overview"
    ]
)

def get_business_context():

    top_categories = (
        delivered_sales.groupby("category")["price"]
        .sum()
        .nlargest(10)
        .to_dict()
    )

    top_states = {}

    if "customer_state" in delivered_sales.columns:

        top_states = (
            delivered_sales.groupby("customer_state")["price"]
            .sum()
            .nlargest(10)
            .to_dict()
        )

    context = {
        "delivered_revenue_brl": round(
            float(delivered_revenue), 2
        ),
        "delivered_orders": int(delivered_orders),
        "delivered_customers": int(delivered_customers),
        "average_order_value_brl": round(
            float(average_order_value), 2
        ),
        "total_items_sold": int(total_items),
        "repeat_customers": int(repeat_customers),
        "repeat_customer_rate_percent": round(
            float(repeat_customer_rate), 2
        ),
        "top_categories_revenue": top_categories,
        "top_states_revenue": top_states
    }

    return str(context)


def get_openai_client():

    try:
        api_key = st.secrets["OPENAI_API_KEY"]
    except Exception:
        api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return None

    from openai import OpenAI

    return OpenAI(api_key=api_key)


# --------------------------------------------------
# 5. SALES OVERVIEW
# --------------------------------------------------

if page == "Sales Overview":

    st.header("Sales Performance Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Delivered Revenue",
        f"R$ {delivered_revenue:,.2f}"
    )

    col2.metric(
        "Delivered Orders",
        f"{delivered_orders:,}"
    )

    col3.metric(
        "Delivered Customers",
        f"{delivered_customers:,}"
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Average Order Value",
        f"R$ {average_order_value:,.2f}"
    )

    col5.metric(
        "Total Items Sold",
        f"{total_items:,}"
    )

    col6.metric(
        "Average Items per Order",
        f"{average_items_per_order:.2f}"
    )

    st.divider()

    # Monthly revenue
    st.subheader("Monthly Delivered Revenue")

    monthly_revenue = (
        delivered_sales.dropna(
            subset=["order_purchase_timestamp"]
        )
        .set_index("order_purchase_timestamp")
        .resample("MS")["price"]
        .sum()
    )

    st.line_chart(monthly_revenue)

    # Monthly orders
    st.subheader("Monthly Delivered Orders")

    monthly_orders = (
        delivered_sales.dropna(
            subset=["order_purchase_timestamp"]
        )
        .set_index("order_purchase_timestamp")
        .resample("MS")["order_id"]
        .nunique()
    )

    st.line_chart(monthly_orders)

    # Top categories
    st.subheader("Top 10 Product Categories by Revenue")

    category_sales = (
        delivered_sales.groupby("category")["price"]
        .sum()
        .nlargest(10)
        .sort_values()
    )

    st.bar_chart(category_sales)

    st.caption(
        "Revenue is based on item prices, excluding freight. "
        "It should not be interpreted as profit."
    )


# --------------------------------------------------
# 6. CUSTOMER ANALYTICS
# --------------------------------------------------

elif page == "Customer Analytics":

    st.header("Customer Analytics")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Unique Customers",
        f"{delivered_customers:,}"
    )

    col2.metric(
        "Repeat Customers",
        f"{repeat_customers:,}"
    )

    col3.metric(
        "Repeat Customer Rate",
        f"{repeat_customer_rate:.2f}%"
    )

    st.divider()

    # Top customers
    st.subheader("Top 10 Customers by Revenue")

    customer_sales = (
        delivered_sales.groupby("customer_unique_id")["price"]
        .sum()
        .nlargest(10)
        .sort_values()
    )

    st.bar_chart(customer_sales)

    # Monthly active customers
    st.subheader("Monthly Active Customers")

    monthly_customers = (
        delivered_sales.dropna(
            subset=["order_purchase_timestamp"]
        )
        .groupby(
            delivered_sales["order_purchase_timestamp"].dt.to_period("M")
        )["customer_unique_id"]
        .nunique()
    )

    monthly_customers.index = monthly_customers.index.astype(str)

    st.line_chart(monthly_customers)

    # Monthly repeat customer rate
    st.subheader("Monthly Repeat Customer Rate")

    monthly_repeat = (
        delivered_sales.dropna(
            subset=["order_purchase_timestamp"]
        )
        .groupby(
            delivered_sales["order_purchase_timestamp"].dt.to_period("M")
        )
        .apply(
            lambda group: (
                group.groupby("customer_unique_id")["order_id"]
                .nunique()
                .gt(1)
                .sum()
                / group["customer_unique_id"].nunique()
                * 100
                if group["customer_unique_id"].nunique() else 0
            ),
            include_groups=False
        )
    )

    monthly_repeat.index = monthly_repeat.index.astype(str)

    st.line_chart(monthly_repeat)

    st.caption(
        "Repeat customers are customers with more than one "
        "distinct delivered order in the available dataset."
    )


# --------------------------------------------------
# 7. GEOGRAPHIC ANALYSIS
# --------------------------------------------------

elif page == "Geographic Analysis":

    st.header("Geographic Sales Analysis")

    if "customer_state" not in delivered_sales.columns:

        st.warning(
            "The customer_state column is not available "
            "in sales_cleaned.csv."
        )

    else:

        state_revenue = (
            delivered_sales.groupby("customer_state")["price"]
            .sum()
            .sort_values(ascending=False)
        )

        st.subheader("Revenue by Customer State")

        st.bar_chart(state_revenue.head(10))

        st.subheader("Top 10 States by Revenue")

        st.dataframe(
            state_revenue.head(10).reset_index().rename(
                columns={
                    "customer_state": "State",
                    "price": "Revenue"
                }
            ),
            use_container_width=True
        )

        state_orders = (
            delivered_sales.groupby("customer_state")["order_id"]
            .nunique()
            .sort_values(ascending=False)
        )

        st.subheader("Delivered Orders by State")

        st.bar_chart(state_orders.head(10))

        state_aov = (
            delivered_sales.groupby("customer_state")
            .apply(
                lambda group: (
                    group["price"].sum()
                    / group["order_id"].nunique()
                    if group["order_id"].nunique() else 0
                ),
                include_groups=False
            )
            .sort_values(ascending=False)
        )

        st.subheader("Average Order Value by State")

        st.bar_chart(state_aov.head(10))


# --------------------------------------------------
# 8. DELIVERY ANALYSIS
# --------------------------------------------------

elif page == "Delivery Analysis":

    st.header("Delivery Performance Analysis")

    required_columns = [
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    if not all(
        col in delivered_sales.columns
        for col in required_columns
    ):

        st.warning(
            "Required delivery date columns are unavailable."
        )

    else:

        delivery = delivered_sales.drop_duplicates(
            "order_id"
        ).copy()

        delivery["actual_delivery"] = pd.to_datetime(
            delivery["order_delivered_customer_date"],
            errors="coerce"
        )

        delivery["estimated_delivery"] = pd.to_datetime(
            delivery["order_estimated_delivery_date"],
            errors="coerce"
        )

        delivery = delivery.dropna(
            subset=[
                "actual_delivery",
                "estimated_delivery"
            ]
        )

        delivery["delivery_days"] = (
            delivery["actual_delivery"]
            - pd.to_datetime(
                delivery["order_purchase_timestamp"],
                errors="coerce"
            )
        ).dt.total_seconds() / 86400

        delivery["late_days"] = (
            delivery["actual_delivery"]
            - delivery["estimated_delivery"]
        ).dt.total_seconds() / 86400

        delivery["late"] = delivery["late_days"] > 0

        total_delivery_orders = len(delivery)

        late_orders = int(delivery["late"].sum())

        late_rate = (
            late_orders / total_delivery_orders * 100
            if total_delivery_orders else 0
        )

        on_time_rate = 100 - late_rate

        average_delivery = (
            delivery["delivery_days"].mean()
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Average Delivery Days",
            f"{average_delivery:.2f}"
        )

        col2.metric(
            "On-Time / Early Delivery",
            f"{on_time_rate:.2f}%"
        )

        col3.metric(
            "Late Delivery Rate",
            f"{late_rate:.2f}%"
        )

        st.divider()

        st.subheader("Late vs On-Time Deliveries")

        delivery_summary = pd.Series({
            "On-Time / Early": total_delivery_orders - late_orders,
            "Late": late_orders
        })

        st.bar_chart(delivery_summary)

        if "customer_state" in delivery.columns:

            st.subheader("Average Delivery Time by State")

            state_delivery = (
                delivery.groupby("customer_state")["delivery_days"]
                .mean()
                .sort_values(ascending=False)
            )

            st.bar_chart(state_delivery.head(10))

            st.subheader("Late Delivery Rate by State")

            state_late = (
                delivery.groupby("customer_state")["late"]
                .mean()
                .mul(100)
                .sort_values(ascending=False)
            )

            st.bar_chart(state_late.head(10))

        st.caption(
            "Delivery metrics use distinct delivered orders. "
            "Late means actual delivery occurred after the estimated date."
        )


# --------------------------------------------------
# 9. SALES FORECASTING
# --------------------------------------------------

elif page == "Sales Forecasting":

    st.header("Machine Learning Sales Forecasting")

    st.write(
        "This page trains a Random Forest model using "
        "historical monthly delivered revenue."
    )

    from sklearn.ensemble import RandomForestRegressor

    monthly = (
        delivered_sales.dropna(
            subset=["order_purchase_timestamp"]
        )
        .set_index("order_purchase_timestamp")
        .resample("MS")["price"]
        .sum()
    )

    if len(monthly) < 6:

        st.warning(
            "Not enough monthly data to train a forecasting model."
        )

    else:

        def make_features(history, date):

            return [
                history[-1],
                history[-2],
                history[-3],
                np.mean(history[-3:]),
                date.month,
                date.year
            ]

        feature_rows = []
        target_values = []

        values = monthly.tolist()

        for i in range(3, len(values)):

            date = monthly.index[i]

            feature_rows.append(
                make_features(values[:i], date)
            )

            target_values.append(values[i])

        X = pd.DataFrame(
            feature_rows,
            columns=[
                "lag_1",
                "lag_2",
                "lag_3",
                "rolling_mean_3",
                "month",
                "year"
            ]
        )

        y = np.array(target_values)

        model = RandomForestRegressor(
            n_estimators=300,
            random_state=42,
            max_depth=5
        )

        model.fit(X, y)

        forecast_months = 3
        history = values.copy()

        future_dates = pd.date_range(
            start=monthly.index[-1] + pd.offsets.MonthBegin(1),
            periods=forecast_months,
            freq="MS"
        )

        predictions = []

        for date in future_dates:

            features = pd.DataFrame(
                [make_features(history, date)],
                columns=X.columns
            )

            prediction = max(
                0,
                float(model.predict(features)[0])
            )

            predictions.append(prediction)
            history.append(prediction)

        forecast = pd.Series(
            predictions,
            index=future_dates,
            name="Forecast Revenue"
        )

        st.subheader("Historical Revenue and Future Forecast")

        combined = pd.concat([
            monthly.rename("Historical Revenue"),
            forecast
        ], axis=1)

        st.line_chart(combined)

        st.subheader("Next Three Months Forecast")

        forecast_table = forecast.reset_index()

        forecast_table.columns = [
            "Forecast Month",
            "Predicted Revenue"
        ]

        forecast_table["Forecast Month"] = (
            forecast_table["Forecast Month"].dt.strftime("%B %Y")
        )

        st.dataframe(
            forecast_table,
            use_container_width=True
        )

        st.metric(
            "Total Forecast Revenue",
            f"R$ {forecast.sum():,.2f}"
        )

        st.caption(
            "This is an illustrative retrained forecast, not the "
            "exact walk-forward evaluation from Notebook 06. "
            "Only 24 historical months are available, so predictions "
            "should be treated cautiously."
        )


# --------------------------------------------------

# --------------------------------------------------



# --------------------------------------------------
# 11. AI BUSINESS INSIGHTS
# --------------------------------------------------


elif page == "AI Business Insights":

    st.header("AI-Powered Business Insights")

    st.write(
        "Generate business observations and recommendations "
        "using your actual e-commerce analytics."
    )

    st.info(
        "AI-generated insights are temporarily paused because "
        "your OpenAI API account currently has no available credits. "
        "All other dashboard features remain available."
    )

    st.subheader("Business Analytics Available")

    business_context = get_business_context()

    st.write(business_context)


# --------------------------------------------------
# 12. AI BUSINESS ANALYST CHAT
# --------------------------------------------------


elif page == "AI Business Analyst":

    st.header("Ask Your AI Business Analyst")

    st.write(
        "Ask questions about sales, customers, categories, "
        "and geographic performance."
    )

    st.info(
        "The AI Business Analyst is temporarily paused because "
        "your OpenAI API account currently has no available credits. "
        "AI chat responses will become available when API credits "
        "are added."
    )

    st.subheader("Available Business Data")

    business_context = get_business_context()

    st.write(business_context)



# --------------------------------------------------
# 13. DATASET OVERVIEW
# --------------------------------------------------

elif page == "Dataset Overview":

    st.header("Dataset Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Sales Records", f"{len(sales):,}")
    col2.metric("Order Records", f"{len(orders):,}")
    col3.metric("Product Records", f"{len(products):,}")

    st.divider()

    st.subheader("Sales Data Preview")

    st.dataframe(
        sales.head(20),
        use_container_width=True
    )

    st.subheader("Orders Data Preview")

    st.dataframe(
        orders.head(10),
        use_container_width=True
    )

    st.subheader("Products Data Preview")

    st.dataframe(
        products.head(10),
        use_container_width=True
    )


# --------------------------------------------------
# 14.PROFESSIONAL FOOTER
# --------------------------------------------------

# --------------------------------------------------
# PROFESSIONAL FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
<div style="text-align:center; padding:15px; color:#64748B;">

    <h4>📊 E-Commerce Business Intelligence Platform</h4>

    <p>
        Built using Python | Streamlit | Pandas |
        Scikit-learn | Machine Learning
    </p>

    <p>
        Data Analytics Portfolio Project | 2026
    </p>

</div>
""", unsafe_allow_html=True)