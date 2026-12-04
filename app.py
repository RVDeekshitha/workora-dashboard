
elif page == "Data Quality & Notes":

    st.header("Data Quality & Documentation")

    rows = []

    for name, df in datasets.items():

        rows.append({
            "Dataset": name,
            "Raw Rows": len(df),
            "Columns": len(df.columns),
            "Exact Duplicate Rows": int(df.duplicated().sum()),
            "Missing Cells": int(df.isna().sum().sum()),
        })

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Customer Data Cleaning")

    st.write(
        f"Raw customer rows: **{len(raw_customers):,}**"
    )

    st.write(
        f"Exact duplicate rows removed from retention analysis: "
        f"**{duplicates_removed:,}**"
    )

    st.write(
        f"Missing cells in raw customer dataset: "
        f"**{missing_customer_cells:,}**"
    )

    st.write(
        "Missing values are not automatically imputed. "
        "Potential outliers are retained until they are investigated "
        "and a justified exclusion rule is documented."
    )

    st.subheader("Expected Dataset Keys")

    st.write(
        "- Website traffic: SessionID is described as unique."
    )

    st.write(
        "- Customer retention: CustomerID is described as unique, "
        "but the raw data contains intentional quality issues."
    )

    st.write(
        "- Regional market: RegionID is described as unique."
    )

    st.write(
        "- Checkout experiment: VisitorID is described as unique."
    )

    st.subheader("Joins and Assumptions")

    st.write(
        "These datasets describe different entities: sessions, customers, "
        "regions and experiment visitors. They are analysed separately "
        "unless a valid shared key and relationship can be confirmed."
    )

    st.write(
        "Total revenue and average ticket size are not calculated from "
        "regional search demand or acquisition cost. They are shown only "
        "if a suitable field exists in the relevant dataset."
    )

    st.write(
        "Churn rate is calculated from records with recognized churn "
        "outcomes. Conversion rate uses recognized conversion outcomes."
    )

    st.subheader("Synthetic Data Notice")

    st.warning(
        "All records are synthetic and intended only for learning. "
        "Do not present these values as real Workora business results."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Workora Dashboard Pack | Interactive Business Intelligence "
    "| Synthetic Data Only"
)
