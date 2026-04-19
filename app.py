import streamlit as st
import pandas as pd
from eda_controller import EDAController

st.set_page_config(page_title="AutoEDA Web App", layout="wide")

st.title("AutoEDA Web App")
st.caption("A web-based object-oriented exploratory data analysis tool")

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    if "controller" not in st.session_state or st.session_state.get("file_name") != uploaded_file.name:
        st.session_state.controller = EDAController(uploaded_file)
        st.session_state.file_name = uploaded_file.name

    controller = st.session_state.controller

    st.sidebar.title("Navigation")
    section = st.sidebar.radio(
        "Go to",
        [
            "Overview",
            "Cleaning",
            "Statistics",
            "Visualizations",
            "Correlation",
            "Outliers",
            "Report"
        ]
    )

    if section == "Overview":
        st.header("Dataset Overview")
        info = controller.get_basic_info()

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Rows", info["shape"][0])
        with col2:
            st.metric("Columns", info["shape"][1])

        st.subheader("Preview")
        st.dataframe(info["preview"], use_container_width=True)

        st.subheader("Column Names")
        st.write(info["columns"])

        st.subheader("Data Types")
        dtype_df = info["dtypes"].astype(str).reset_index()
        dtype_df.columns = ["Column", "Data Type"]
        st.dataframe(dtype_df, use_container_width=True)

    elif section == "Cleaning":
        st.header("Data Cleaning")

        missing_df = controller.get_missing_values().reset_index()
        missing_df.columns = ["Column", "Missing Values"]

        st.subheader("Missing Values")
        st.dataframe(missing_df, use_container_width=True)

        st.subheader("Duplicate Rows")
        st.write(controller.get_duplicate_count())

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Remove Duplicates"):
                controller.remove_duplicates()
                st.success("Duplicate rows removed.")

        with col2:
            if st.button("Fill Missing Values"):
                controller.fill_missing_values()
                st.success("Missing values filled.")

        st.subheader("Updated Preview")
        st.dataframe(controller.dataset.head(), use_container_width=True)

    elif section == "Statistics":
        st.header("Statistics")

        num_summary = controller.get_numerical_summary()
        cat_summary = controller.get_categorical_summary()

        st.subheader("Numerical Summary")
        if not num_summary.empty:
            st.dataframe(num_summary, use_container_width=True)
        else:
            st.info("No numerical columns found.")

        st.subheader("Categorical Summary")
        if not cat_summary.empty:
            st.dataframe(cat_summary, use_container_width=True)
        else:
            st.info("No categorical columns found.")

    elif section == "Visualizations":
        st.header("Visualizations")

        numeric_columns = controller.dataset.select_dtypes(include=["number"]).columns.tolist()
        categorical_columns = controller.dataset.select_dtypes(include=["object", "category"]).columns.tolist()

        if numeric_columns:
            selected_numeric = st.selectbox("Select a numeric column", numeric_columns)

            st.subheader("Histogram")
            st.pyplot(controller.visualizer.plot_histogram(selected_numeric))

            st.subheader("Boxplot")
            st.pyplot(controller.visualizer.plot_boxplot(selected_numeric))
        else:
            st.info("No numeric columns available.")

        if categorical_columns:
            selected_cat = st.selectbox("Select a categorical column", categorical_columns)

            st.subheader("Bar Chart")
            st.pyplot(controller.visualizer.plot_bar_chart(selected_cat))

    elif section == "Correlation":
        st.header("Correlation Analysis")

        threshold = st.slider("Correlation threshold", 0.5, 1.0, 0.8, 0.05)

        corr_matrix = controller.get_correlation_matrix()
        if not corr_matrix.empty:
            st.subheader("Correlation Matrix")
            st.dataframe(corr_matrix, use_container_width=True)

            st.subheader("Heatmap")
            heatmap = controller.visualizer.plot_heatmap()
            if heatmap:
                st.pyplot(heatmap)

            st.subheader("Highly Correlated Pairs")
            high_corr = controller.get_high_correlation_pairs(threshold)
            if high_corr:
                st.dataframe(pd.DataFrame(high_corr), use_container_width=True)
            else:
                st.info("No highly correlated pairs found.")
        else:
            st.info("No numeric columns found for correlation analysis.")

    elif section == "Outliers":
        st.header("Outlier Detection")

        outliers = controller.get_outliers()
        if outliers:
            outlier_df = pd.DataFrame(
                [{"Column": col, "Outlier Count": count} for col, count in outliers.items()]
            )
            st.dataframe(outlier_df, use_container_width=True)
        else:
            st.info("No numeric columns found for outlier detection.")

    elif section == "Report":
        st.header("Generated Report")

        report_text = controller.get_report()
        st.text_area("Report Content", report_text, height=400)

        st.download_button(
            label="Download Report",
            data=report_text,
            file_name="eda_report.txt",
            mime="text/plain"
        )
else:
    st.info("Please upload a CSV file to begin.")