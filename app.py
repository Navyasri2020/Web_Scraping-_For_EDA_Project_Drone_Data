import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page Settings
st.set_page_config(
    page_title="Drone Market Analysis Dashboard",
    page_icon="🚁",
    layout="wide"
)

# Load Dataset
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "drone_data.csv")

df = pd.read_csv(CSV_FILE)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "🏠 Home",
        "📄 Dataset Overview",
        "📊 Univariate Analysis",
        "📈 Bivariate Analysis",
        "📉 Multivariate Analysis",
        "💡 Business Insights",
        "📋 Conclusion"
    ]
)

st.write(page)


if page == "🏠 Home":

    st.title("🚁 Drone Market Analysis Dashboard")

    st.markdown("""
    Welcome to the **Drone Market Analysis Dashboard**.

    This project analyzes the drone market to identify:
    - 📈 Price Trends
    - ⭐ Rating Analysis
    - 🔋 Battery Performance
    - 🎯 Market Insights
    - 💰 Business Recommendations
    """)

    st.divider()

    st.subheader("📊 Dataset Summary")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Rows", df.shape[0])

    with col2:
        st.metric("Total Columns", df.shape[1])

    with col3:
        st.metric("Missing Values", df.isnull().sum().sum())

    with col4:
        st.metric("Duplicate Rows", df.duplicated().sum())
        st.divider()

    st.subheader("📄 Dataset Preview")

    st.dataframe(df.head())
    st.divider()

    st.subheader("📌 Dataset Information")

    info = pd.DataFrame({
        "Column Name": df.columns,
        "Data Type": df.dtypes.astype(str),
        "Missing Values": df.isnull().sum().values
    })

    st.dataframe(info)


elif page == "📄 Dataset Overview":

    st.title("📄 Dataset Overview")

    st.write("This page provides complete information about the dataset.")

    st.divider()

    # Dataset Shape
    st.subheader("📌 Dataset Shape")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])

    st.divider()

    # Dataset Preview
    st.subheader("📄 First 10 Rows")

    st.dataframe(df.head(10))

    st.divider()

    # Data Types
    st.subheader("📊 Data Types")

    dtype_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str)
    })

    st.dataframe(dtype_df)

    st.divider()

    # Missing Values
    st.subheader("❓ Missing Values")

    missing_df = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum()
    })

    st.dataframe(missing_df)

    st.divider()

    # Duplicate Rows
    st.subheader("📌 Duplicate Rows")

    st.write(df.duplicated().sum())

    st.divider()

    # Statistical Summary
    st.subheader("📈 Statistical Summary")

    st.dataframe(df.describe())

    st.divider()

    # Column Names
    st.subheader("📝 Column Names")

    st.write(df.columns.tolist())

elif page == "📊 Univariate Analysis":

    st.title("📊 Univariate Analysis")

    st.write("Analyze one variable at a time.")

    st.divider()

    # Select Column
    column = st.selectbox(
        "Select a Column",
        df.columns
    )

    st.write("### Selected Column:", column)

    st.divider()

    # Show Value Counts
    st.subheader("📋 Value Counts")

    value_counts = df[column].value_counts()

    st.dataframe(value_counts)

    st.divider()

    # Bar Chart
    st.subheader("📊 Bar Chart")

    fig, ax = plt.subplots(figsize=(8,5))

    value_counts.plot(kind="bar", ax=ax)

    ax.set_xlabel(column)

    ax.set_ylabel("Count")

    st.pyplot(fig)

    st.divider()

    # Pie Chart
    st.subheader("🥧 Pie Chart")

    fig, ax = plt.subplots(figsize=(6,6))

    value_counts.plot(
        kind="pie",
        autopct="%1.1f%%",
        ax=ax
    )

    ax.set_ylabel("")

    st.pyplot(fig)
    st.divider()

    if pd.api.types.is_numeric_dtype(df[column]):

        st.subheader("📈 Histogram")

        fig, ax = plt.subplots(figsize=(8,5))

        ax.hist(df[column], bins=20)

        ax.set_xlabel(column)

        ax.set_ylabel("Frequency")

        st.pyplot(fig)
        st.divider()

        st.subheader("📦 Box Plot")

        fig, ax = plt.subplots(figsize=(6,4))


        ax.boxplot(df[column].dropna())

        ax.set_ylabel(column)

        st.pyplot(fig)
        st.divider()

        st.subheader("📈 Statistics")

        st.write(df[column].describe())
        st.divider()

    st.subheader("❓ Missing Values")

    st.write(df[column].isnull().sum())
    st.divider()

    st.subheader("📝 Unique Values")

    st.write(df[column].nunique())

elif page == "📈 Bivariate Analysis":

    st.title("📈 Bivariate Analysis")

    st.write("Analyze the relationship between two variables.")

    st.divider()

    # Select Columns
    col1, col2 = st.columns(2)

    with col1:
        x_column = st.selectbox(
            "Select X-axis",
            df.columns,
            key="x_axis"
        )

    with col2:
        y_column = st.selectbox(
            "Select Y-axis",
            df.columns,
            key="y_axis"
        )
        st.divider()

    st.subheader("📊 Scatter Plot")

    if (
        pd.api.types.is_numeric_dtype(df[x_column])
        and
        pd.api.types.is_numeric_dtype(df[y_column])
    ):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.scatter(df[x_column], df[y_column])

        ax.set_xlabel(x_column)

        ax.set_ylabel(y_column)

        st.pyplot(fig)

    else:

        st.warning("Please select two numeric columns.")
        st.divider()

    st.subheader("📈 Line Chart")

    if (
        pd.api.types.is_numeric_dtype(df[x_column])
        and
        pd.api.types.is_numeric_dtype(df[y_column])
    ):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.plot(df[x_column], df[y_column])

        ax.set_xlabel(x_column)

        ax.set_ylabel(y_column)

        st.pyplot(fig)
        st.divider()

    st.subheader("📋 GroupBy Analysis")

    if (
        not pd.api.types.is_numeric_dtype(df[x_column])
        and
        pd.api.types.is_numeric_dtype(df[y_column])
    ):

        result = df.groupby(x_column)[y_column].mean()

        st.dataframe(result)

    else:

        st.info("Select a categorical column for X and a numeric column for Y.")
        st.divider()

    st.subheader("📌 Correlation")

    if (
        pd.api.types.is_numeric_dtype(df[x_column])
        and
        pd.api.types.is_numeric_dtype(df[y_column])
    ):

        corr = df[x_column].corr(df[y_column])

        st.metric("Correlation", round(corr,3))
        st.divider()

    st.subheader("📝 Interpretation")

    if (
        pd.api.types.is_numeric_dtype(df[x_column])
        and
        pd.api.types.is_numeric_dtype(df[y_column])
    ):

        corr = df[x_column].corr(df[y_column])

        if corr > 0.7:
            st.success("Strong Positive Correlation")

        elif corr > 0.3:
            st.info("Moderate Positive Correlation")

        elif corr > -0.3:
            st.warning("Weak or No Correlation")

        else:
            st.error("Negative Correlation")
            st.divider()

    st.subheader("💡 Business Insight")

    st.info("""
Choose a categorical column on the X-axis (such as Battery System or Type)
and a numeric column on the Y-axis (such as Price or Rating) to compare
average values.

For two numeric columns, the dashboard calculates their correlation to help
understand whether they are related.
""")
    
elif page == "📉 Multivariate Analysis":

    st.title("📉 Multivariate Analysis")

    st.write("Analyze relationships among multiple variables.")

    st.divider()
    st.subheader("🔥 Correlation Heatmap")

    numeric_df = df.select_dtypes(include="number")

    fig, ax = plt.subplots(figsize=(10,6))

    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="coolwarm",
        ax=ax
    )

    st.pyplot(fig)
    st.divider()

    st.subheader("📊 Pivot Table")

    category = st.selectbox(
        "Select Categorical Column",
        df.select_dtypes(include="object").columns,
        key="pivot_cat"
    )

    value = st.selectbox(
        "Select Numeric Column",
        numeric_df.columns,
        key="pivot_num"
    )

    pivot = df.pivot_table(
        values=value,
        index=category,
        aggfunc="mean"
    )

    st.dataframe(pivot)
    st.divider()

    st.subheader("📋 Crosstab")

    cat1 = st.selectbox(
        "First Category",
        df.select_dtypes(include="object").columns,
        key="cat1"
    )

    cat2 = st.selectbox(
        "Second Category",
        df.select_dtypes(include="object").columns,
        key="cat2"
    )

    cross = pd.crosstab(df[cat1], df[cat2])

    st.dataframe(cross)
    st.divider()

    st.subheader("📈 Correlation Table")

    st.dataframe(numeric_df.corr())
    st.divider()

    st.subheader("💡 Business Insights")

    st.info("""
• Use the Heatmap to identify strong positive or negative relationships.

• Use the Pivot Table to compare average values across categories.

• Use the Crosstab to compare frequencies between two categorical variables.

• Strong correlations may indicate important business trends.
""")
    
elif page == "💡 Business Insights":

    st.title("💡 Business Insights")

    st.write("Key business findings from the Drone Market Analysis.")

    st.divider()
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Products", len(df))

    with col2:
        st.metric("Average Price", f"₹ {df['Price'].mean():.0f}")

    with col3:
        st.metric("Average Rating", round(df["Rating"].mean(),2))

    with col4:
        st.metric("Highest Price", f"₹ {df['Price'].max():.0f}")
        st.divider()

    st.subheader("💰 Price Insights")

    avg_price = df.groupby("Battery System")["Price"].mean()

    st.dataframe(avg_price)

    st.success("""
• Lithium Battery drones have a higher average price.

• Premium drones generally use Lithium batteries.

• Battery type has a significant impact on pricing.
""")
    st.divider()

    st.subheader("⭐ Rating Insights")

    avg_rating = df.groupby("Battery System")["Rating"].mean()

    st.dataframe(avg_rating)

    st.info("""
• Ratings are similar across battery systems.

• Higher prices do not necessarily lead to better customer ratings.

• Customers evaluate drones based on multiple factors.
""")
    st.divider()

    st.subheader("🚁 Product Type Insights")

    type_count = df["Drone Type"].value_counts()

    st.dataframe(type_count)

    st.success("""
• Professional drones dominate the market.

• Consumer drones represent a smaller share.

• The market focuses strongly on professional applications.
""")
    st.divider()


    st.subheader("📈 Correlation Insight")

    corr = df["Price"].corr(df["Rating"])

    st.metric("Price vs Rating Correlation", round(corr,3))

    st.warning("""
The correlation between Price and Rating is very weak.

Increasing price alone does not improve customer satisfaction.
""")
    st.divider()

    st.subheader("📌 Business Recommendations")

    st.markdown("""
### Recommendations

   ✅ Focus on Lithium Battery drones.

   ✅ Improve features rather than increasing price.

   ✅ Introduce affordable professional drones.

   ✅ Improve battery life and flight range.

   ✅ Increase product variety in the consumer segment.

   ✅ Maintain competitive pricing.

   ✅ Focus on customer reviews and ratings.
""")
    st.divider()

    st.subheader("🎯 Final Business Summary")

    st.success("""
    The Drone Market Analysis indicates that:

    ✔ Professional drones dominate the market.

    ✔ Lithium Battery models generate higher revenue.

    ✔ Ratings have little relationship with price.

    ✔ Customers value product quality more than price.

    ✔ Future business growth depends on improving features, battery technology, and pricing strategy.
""")
   

elif page == "📋 Conclusion":

    st.title("📋 Project Conclusion")

    st.write("Final summary of the Drone Market Analysis Dashboard.")

    st.divider()
    st.subheader("📌 Project Summary")

    st.markdown("""
This dashboard analyzes the Drone Market dataset to understand:

- 🚁 Drone Types
- 🔋 Battery Systems
- 💰 Price Distribution
- ⭐ Product Ratings
- 📏 Control Range
- ⚡ Power Consumption
- 🎯 Business Trends
""")
    st.divider()

    st.subheader("📊 Key Findings")

    st.success("""
✔ Lithium Battery drones have higher average prices.

✔ Professional drones dominate the market.

✔ Ratings show only a weak relationship with price.

✔ Most drones weigh around 400 grams.

✔ Battery system is an important factor affecting price.
""")
    st.divider()

    st.subheader("💡 Business Recommendations")

    st.info("""
• Focus on improving battery performance.

• Expand the range of professional drones.

• Offer competitive pricing for entry-level users.

• Improve product quality to increase customer ratings.

• Continue innovating in battery technology and flight performance.
""")
    st.divider()

    st.subheader("🛠️ Skills Demonstrated")

    st.markdown("""
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Business Insights
- Data Visualization
""")
    st.divider()

    st.subheader("📂 Dataset Information")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])
        st.divider()

    st.success("🎉 Thank you for exploring the Drone Market Analysis Dashboard!")