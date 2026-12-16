
import streamlit as st
import pandas as pd
import plotly.express as px




# Page Settings

st.set_page_config(
    page_title="Chennai Job Market Analysis",
    page_icon="img/insight.png",
    layout="wide"
)


# Theme

st.markdown("""
<style>

.stApp {
    background-color: #0B1220;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #111C30;
}

[data-testid="stMetric"] {
    background-color: #172943;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #2455A4;
}

h1, h2, h3 {
    color: #60A5FA;
}

</style>
""", unsafe_allow_html=True)


# Load DS

df = pd.read_csv(
    "dataset/chennai_tech_career_intelligence_2026_1.csv"
)


# Data Cleaning

df['probation_period'] = df['probation_period'].fillna( 'Not Specified')


# Dashboard Title

st.title("Chennai Job Market Analysis")

st.caption("Job Opportunities and Career Insights | 2026")


# Sidebar Filters

st.sidebar.title("Job Market Dashboard")
st.sidebar.subheader("Job Filters")


# Job Category Filter

category_list = ["All"] + sorted(
    df['job_category'].dropna().unique().tolist()
)

selected_category = st.sidebar.selectbox("Select Job Category",category_list)


# Wrk Mode Filter

work_list = ["All"] + sorted(
    df['work_mode'].dropna().unique().tolist()
)

selected_work = st.sidebar.selectbox("Select Work Mode",work_list)


# Experience Level Filter

experience_list = ["All"] + sorted(
    df['experience_level'].dropna().unique().tolist()
)

selected_experience = st.sidebar.selectbox("Select Experience Level",experience_list)


# Location Filter

location_list = ["All"] + sorted(
    df['location_city'].dropna().unique().tolist()
)

selected_location = st.sidebar.selectbox("Select Location",location_list)


# Apply Filters

filtered_df = df.copy()

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df['job_category'] == selected_category
    ]

if selected_work != "All":
    filtered_df = filtered_df[
        filtered_df['work_mode'] == selected_work
    ]

if selected_experience != "All":
    filtered_df = filtered_df[
        filtered_df['experience_level'] == selected_experience
    ]

if selected_location != "All":
    filtered_df = filtered_df[
        filtered_df['location_city'] == selected_location
    ]




# Job Market Overview

st.subheader("Job Market Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    with st.container(border=True):
        img, value = st.columns([1, 2])

        with img:
            st.image("img/briefcase.png", width=50)

        with value:
            st.metric("Total Jobs", len(filtered_df))


with col2:
    with st.container(border=True):
        img, value = st.columns([1, 2])

        with img:
            st.image("img/company.png", width=50)

        with value:
            st.metric("Companies",filtered_df['company_name'].nunique())


with col3:
    with st.container(border=True):
        img, value = st.columns([1, 2])

        with img:
            st.image("img/files.png", width=50)

        with value:
            st.metric("Job Categories",filtered_df['job_category'].nunique())


with col4:
    with st.container(border=True):
        img, value = st.columns([1, 2])

        with img:
            st.image("img/research.png", width=50)

        with value:
            st.metric("Active Jobs",filtered_df['is_active'].sum())





# Common Chart Design

chart_layout = {
    "template": "plotly_dark",
    "paper_bgcolor": "rgba(0,0,0,0)",
    "plot_bgcolor": "rgba(0,0,0,0)",
    "font": {"color": "white"},
    "margin": {"l": 15, "r": 15, "t": 30, "b": 15}
}



# Row 1 - Job Category and Work Mode

col1, col2 = st.columns(2, gap="large")

with col1:
    with st.container(border=True):

        st.subheader("Top 10 Job Categories")

        category = filtered_df['job_category'].value_counts().head(10).reset_index()

        category.columns = ['Job Category', 'Job Count']

        if not category.empty:

            fig_category = px.bar(
                category,
                x='Job Count',
                y='Job Category',
                orientation='h',
                color='Job Count',
                color_continuous_scale='Reds'
            )

            fig_category.update_layout(
                **chart_layout,
                height=380,
                showlegend=False
            )

            fig_category.update_yaxes(autorange="reversed")

            st.plotly_chart(
                fig_category,
                use_container_width=True
            )

        else:
            st.info("No category data available")


with col2:
    with st.container(border=True):

        st.subheader("Work Mode Analysis")

        work = filtered_df['work_mode'].value_counts().reset_index()

        work.columns = ['Work Mode', 'Job Count']

        if not work.empty:

            fig_work = px.pie(
                work,
                names='Work Mode',
                values='Job Count',
                hole=0.55,
                color_discrete_sequence=[
                    '#00C9A7',
                    '#4D96FF',
                    '#845EC2',
                    '#FFC75F'
                ]
            )

            fig_work.update_layout(
                **chart_layout,
                height=380
            )

            fig_work.update_traces(
                textinfo='percent+label'
            )

            st.plotly_chart(
                fig_work,
                use_container_width=True
            )

        else:
            st.info("No work mode data available")




# Row 2 - Experience and Location

col1, col2 = st.columns(2, gap="large")


with col1:
    with st.container(border=True):

        st.subheader("Experience Level Analysis")

        experience = filtered_df[
            'experience_level'
        ].value_counts().reset_index()

        experience.columns = [
            'Experience Level',
            'Job Count'
        ]

        if not experience.empty:

            fig = px.pie(
                experience,
                names='Experience Level',
                values='Job Count',
                color_discrete_sequence=[
                    '#FF9671',
                    '#FFC75F',
                    '#D65DB1',
                    '#845EC2'
                ]
            )

            fig.update_layout(
                **chart_layout,
                height=380
            )

            fig.update_traces(
                textinfo='percent+label'
            )

            st.plotly_chart( fig, use_container_width=True)
        else:
            st.info("No experience data available")


with col2:
    with st.container(border=True):

        st.subheader("Top 10 Job Locations")

        location = filtered_df['location_city'].value_counts().head(10).reset_index()

        location.columns = ['Location', 'Job Count']

        if not location.empty:

            fig = px.bar(
                location,
                x='Job Count',
                y='Location',
                orientation='h',
                color='Job Count',
                color_continuous_scale='Purples'
            )

            fig.update_layout(
                **chart_layout,
                height=380,
                showlegend=False
            )

            fig.update_yaxes(autorange="reversed")

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        else:
            st.info("No location data available")





# Salary Analysis

st.subheader("Salary Analysis")

average_min = filtered_df['salary_minimum'].mean()
average_max = filtered_df['salary_maximum'].mean()

col1, col2 = st.columns(2)

col1.metric(
    "Average Minimum Salary",round(average_min, 2) if pd.notna(average_min) else "N/A")

col2.metric(
    "Average Maximum Salary",  round(average_max, 2) if pd.notna(average_max) else "N/A")


# Salary Comparison Chart

salary_data = pd.DataFrame({
    'Salary Type': [ 'Average Minimum Salary','Average Maximum Salary' ],'Salary': [average_min,average_max]}).dropna()

if not salary_data.empty:

    fig = px.bar(
        salary_data,
        x='Salary Type',
        y='Salary',
        color='Salary Type',
        color_discrete_sequence=[
            '#4D96FF',
            '#00C9A7'
        ]
    )

    fig.update_layout(
        **chart_layout,
        height=350,
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )




# Row 3 - Company and Skills

col1, col2 = st.columns(2, gap="large")


with col1:
    with st.container(border=True):

        st.subheader("Top 10 Companies")

        company = filtered_df['company_name'].value_counts().head(10).reset_index()

        company.columns = ['Company', 'Job Count']

        if not company.empty:

            fig = px.bar(
                company,
                x='Job Count',
                y='Company',
                orientation='h',
                color='Job Count',
                color_continuous_scale='Blues'
            )

            fig.update_layout(
                **chart_layout,
                height=380,
                showlegend=False
            )

            fig.update_yaxes(autorange="reversed")

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        else:
            st.info("No company data available")


with col2:
    with st.container(border=True):

        st.subheader("Top 10 Required Skills")

        skills = (
            filtered_df['skills_extracted']
            .dropna()
            .str.split(',')
            .explode()
            .str.strip()
        )

        top_skills = skills[
            skills != ""
        ].value_counts().head(10).reset_index()

        top_skills.columns = ['Skill', 'Count']

        if not top_skills.empty:

            fig = px.bar(
                top_skills,
                x='Count',
                y='Skill',
                orientation='h',
                color='Count',
                color_continuous_scale='Teal'
            )

            fig.update_layout(
                **chart_layout,
                height=380,
                showlegend=False
            )

            fig.update_yaxes(autorange="reversed")

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        else:
            st.info("No skills data available")




# Job Search

st.subheader("Search Job")

job_name = st.text_input("Enter Job Title")

if job_name:

    result = filtered_df[
        filtered_df['job_title'].str.contains(
            job_name,
            case=False,
            na=False
        )
    ]

    st.write("Search Results:", len(result))

    st.dataframe(
        result,
        use_container_width=True
    )


# Job Details

st.subheader("Job Details")

st.dataframe( filtered_df.head(20), use_container_width=True)


# Download Filtered Dataset

st.subheader("Download Data")

st.download_button(
    "Download Filtered CSV",
    filtered_df.to_csv(index=False),
    file_name="chennai_job_data.csv",
    mime="text/csv"
)


st.divider()

st.caption("Chennai Job Market Analysis | 2026")

