import streamlit as st
import pandas as pd
from data_cleaning import clean_data
from chart_logic import generate_charts
import plotly.express as px
from insights import generate_insights
from report import generate_docx_report

# ================= AI RECOMMENDATION =================
def generate_ai_recommendation(df, charts):
    recommendations = []

    for chart_type, x_col, y_col in charts:

        try:
            if chart_type == "line":
                if df[y_col].iloc[-1] > df[y_col].iloc[0]:
                    recommendations.append(f"{y_col} is increasing 📈 → Good growth trend.")
                else:
                    recommendations.append(f"{y_col} is decreasing 📉 → Needs attention.")

            elif chart_type == "bar":
                max_val = df[y_col].max()
                max_cat = df[df[y_col] == max_val][x_col].values[0]
                recommendations.append(f"{max_cat} is top performer in {y_col}.")

            elif chart_type == "scatter":
                recommendations.append(f"{x_col} & {y_col} may have correlation.")

        except:
            continue

    return recommendations


# ================= UI =================
st.set_page_config(page_title="SmartAnalytics", layout="wide")

st.markdown("""
<style>
h1 {color:#6b3e26; text-align:center;}
h2, h3 {color:#4f6f52;}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>📊 SmartAnalytics</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>AI-powered Data Insights</p>", unsafe_allow_html=True)
st.divider()

# ================= UPLOAD =================
uploaded_files = st.file_uploader(
    "Upload CSV / Excel / JSON",
    type=["csv","xlsx","json"],
    accept_multiple_files=True
)

# ================= MAIN =================
if uploaded_files:

    try:
        dataframes = []

        for file in uploaded_files:
            if file.name.endswith('.csv'):
                df = pd.read_csv(file)
            elif file.name.endswith('.xlsx'):
                df = pd.read_excel(file)
            elif file.name.endswith('.json'):
                df = pd.read_json(file)
            else:
                continue

            df = clean_data(df)
            df["Source_File"] = file.name
            dataframes.append(df)

        final_df = pd.concat(dataframes, ignore_index=True)

        if final_df.empty:
            st.error("Empty dataset")
            st.stop()

        # ✅ Mode
        if len(uploaded_files) == 1:
            st.success("✅ Single File Analysis Ready")
        else:
            st.success("📊 Comparison Analysis Ready")

        charts = generate_charts(final_df)

    except:
        st.error("File error")
        st.stop()

    # ================= FILTERS =================
    st.markdown("## 🔍 Filters")

    cat_cols = final_df.select_dtypes(include=['object']).columns.tolist()

    if cat_cols:
        selected_cat = st.selectbox("Select Category", cat_cols)
        selected_vals = st.multiselect("Select Values", final_df[selected_cat].unique())

        if selected_vals:
            final_df = final_df[final_df[selected_cat].isin(selected_vals)]

    # ================= DASHBOARD =================
    st.markdown("## 📊 Dashboard")

    if not charts:
        st.warning("No charts possible")

    else:
        for chart_type, x_col, y_col in charts[:5]:   # 🔥 LIMIT FIX

            try:
                st.markdown(f"### 📌 {chart_type.upper()}")

                if chart_type == "line":
                    fig = px.line(
                        final_df, x=x_col, y=y_col, color="Source_File",
                        title=f"{y_col} Trend across {x_col}", markers=True
                    )
                    fig.update_layout(legend_title="Dataset", title_x=0.5)
                    st.plotly_chart(fig, use_container_width=True)

                elif chart_type == "bar":
                    fig = px.bar(
                        final_df, x=x_col, y=y_col, color="Source_File",
                        title=f"{y_col} Comparison by {x_col}"
                    )
                    fig.update_layout(legend_title="Dataset", title_x=0.5)
                    st.plotly_chart(fig, use_container_width=True)

                elif chart_type == "pie":
                    fig = px.pie(
                        final_df, names=x_col, values=y_col,
                        title=f"{y_col} Distribution"
                    )
                    fig.update_traces(textinfo='percent+label')
                    st.plotly_chart(fig, use_container_width=True)

                elif chart_type == "area":
                    fig = px.area(
                        final_df, x=x_col, y=y_col, color="Source_File",
                        title=f"{y_col} Trend (Area View)"
                    )
                    fig.update_layout(legend_title="Dataset", title_x=0.5)
                    st.plotly_chart(fig, use_container_width=True)

                elif chart_type == "scatter":
                    fig = px.scatter(
                        final_df, x=x_col, y=y_col, color="Source_File",
                        title=f"{x_col} vs {y_col} Relationship"
                    )
                    fig.update_layout(legend_title="Dataset", title_x=0.5)
                    st.plotly_chart(fig, use_container_width=True)

                elif chart_type == "column":
                    fig = px.bar(
                        final_df, x=x_col, y=y_col, color="Source_File",
                        title=f"{y_col} Column View"
                    )
                    st.plotly_chart(fig, use_container_width=True)

                elif chart_type == "tube":
                    fig = px.bar(
                        final_df, x=y_col, y=x_col,
                        orientation='h',
                        title=f"{y_col} Distribution"
                    )
                    st.plotly_chart(fig, use_container_width=True)

                elif chart_type == "card":
                    if x_col in final_df.columns:
                        st.metric(f"Total {x_col}", round(final_df[x_col].sum(),2))
                        st.metric(f"Average {x_col}", round(final_df[x_col].mean(),2))

                elif chart_type == "table":
                    st.dataframe(final_df.head(20))

            except:
                continue

    # ================= INSIGHTS =================
    st.markdown("## 🧠 Insights")

    all_insights = []

    for chart_type, x_col, y_col in charts[:5]:
        try:
            insights = generate_insights(final_df, chart_type, x_col, y_col)

            for point in insights:
                all_insights.append(point)
                st.markdown(f"<p style='color:#4f6f52;'>○ {point}</p>", unsafe_allow_html=True)

        except:
            continue

    # ================= AI RECOMMENDATION =================
    st.markdown("## 🤖 AI Recommendations")

    ai_tips = generate_ai_recommendation(final_df, charts[:5])

    for tip in ai_tips:
        st.success(tip)

    # ================= DOWNLOAD =================
    st.markdown("## 📥 Download")

    try:
        docx_file = generate_docx_report(final_df, all_insights, charts)

        with open(docx_file, "rb") as file:
            st.download_button(
                label="📄 Download Report",
                data=file.read(),
                file_name="SmartAnalytics_Report.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )

        st.download_button(
            "📊 Download CSV",
            final_df.to_csv(index=False),
            "data.csv"
        )

    except:
        st.error("Report error")

else:
    st.info("Upload data to start")