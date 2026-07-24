import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="YouTube Analysis Dashboard", layout="wide")

st.title("📊 YouTube Channel Analysis Dashboard")
st.markdown("---")

@st.cache_data
def load_data():
    return pd.read_csv('youtube_analysis_completed.csv')

df = load_data()

st.sidebar.header("Filters")

years = sorted(df['Year'].dropna().unique())
selected_year = st.sidebar.selectbox("Publication Year", years)

channels = df['Channel_Name'].unique().tolist()
selected_channels = st.sidebar.multiselect("Select Channels", channels, default=channels[:5])

filtered_df = df[(df['Year'] == selected_year) & (df['Channel_Name'].isin(selected_channels))]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Videos", len(filtered_df))
col2.metric("Total Views", f"{filtered_df['Views'].sum():,.0f}")
col3.metric("Total Likes", f"{filtered_df['Like_count'].sum():,.0f}")
col4.metric("Total Comments", f"{filtered_df['Comment_Count'].sum():,.0f}")

st.markdown("---")

row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.subheader("Top Channels by Engagement (Like Ratio)")
    if not filtered_df.empty:
        ratio_summary = filtered_df.groupby('Channel_Name')['Like_Ratio'].mean().reset_index()
        top_engaged = ratio_summary.sort_values(by='Like_Ratio', ascending=False).head(5)
        
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.barplot(data=top_engaged, x='Like_Ratio', y='Channel_Name', palette='magma', ax=ax)
        ax.set_ylabel("")
        ax.set_xlabel("Average Like Ratio")
        st.pyplot(fig)
    else:
        st.write("No data available for selected filters.")

with row1_col2:
    st.subheader("Views vs Likes Distribution")
    fig2, ax2 = plt.subplots(figsize=(8, 4))
    sns.scatterplot(data=filtered_df, x='Views', y='Like_count', alpha=0.6, color='teal', ax=ax2)
    ax2.set_title("Correlation")
    st.pyplot(fig2)

st.markdown("---")
st.subheader("Quick Overview & Summary Stats")
if not filtered_df.empty:
    st.dataframe(filtered_df[['Channel_Name', 'Title', 'Published_date', 'Views', 'Like_count', 'Like_Ratio']].head(10), use_container_width=True)
else:
    st.write("No records match the current filters.")
    