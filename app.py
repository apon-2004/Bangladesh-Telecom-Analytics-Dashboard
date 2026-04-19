import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from utils import load_data, churn_risk

st.markdown("""
<style>
/* Main background */
.main {
    background-color: #0f172a;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1e293b, #0f172a);
    color: white;
}

/* Cards */
.metric-card {
    background: linear-gradient(135deg, #1d4ed8, #9333ea);
    padding: 20px;
    border-radius: 15px;
    color: white;
    text-align: center;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
}

/* Titles */
h1, h2, h3 {
    color: #e2e8f0;
}

/* Buttons */
.stButton>button {
    background-color: #22c55e;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="Telecom Dashboard", layout="wide")

st.title("📡 Bangladesh Telecom Analytics Dashboard")

# Load data
df = load_data()
df = churn_risk(df)

# Sidebar
page = st.sidebar.selectbox("Navigation", [
    "Dashboard",
    "Customer Data",
    "Analytics",
    "Recharge",
    "Churn Risk"
])

# ---------------- DASHBOARD ----------------
if page == "Dashboard":
    st.title("📡 Telecom Intelligence Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1.markdown(f'<div class="metric-card">👥<br><h2>{len(df)}</h2>Total Customers</div>', unsafe_allow_html=True)
    col2.markdown(f'<div class="metric-card">💰<br><h2>৳{df["recharge"].sum()}</h2>Revenue</div>', unsafe_allow_html=True)
    col3.markdown(f'<div class="metric-card">📶<br><h2>{df[df["balance"]>0].shape[0]}</h2>Active Users</div>', unsafe_allow_html=True)
    col4.markdown(f'<div class="metric-card">⚠️<br><h2>{df["churn"].sum()}</h2>Churn Risk</div>', unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("📊 Operator Distribution")
    st.bar_chart(df["operator"].value_counts())
elif page == "Customer Data":
    st.title("📋 Customer Management")

    col1, col2 = st.columns(2)

    with col1:
        operator = st.selectbox("Operator", ["All"] + list(df["operator"].unique()))
    with col2:
        search = st.text_input("Search Phone")

    filtered_df = df.copy()

    if operator != "All":
        filtered_df = filtered_df[filtered_df["operator"] == operator]

    if search:
        filtered_df = filtered_df[filtered_df["phone"].str.contains(search)]

    st.dataframe(filtered_df, use_container_width=True)

    st.download_button("⬇ Download Data", filtered_df.to_csv(index=False), "customers.csv")
# ---------------- ANALYTICS ----------------
elif page == "Analytics":
    st.title("📊 Advanced Analytics")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Call Usage by Operator")
        fig, ax = plt.subplots()
        sns.barplot(data=df, x="operator", y="call_minutes")
        plt.xticks(rotation=30)
        st.pyplot(fig)

    with col2:
        st.subheader("Data Usage by Operator")
        fig2, ax2 = plt.subplots()
        sns.barplot(data=df, x="operator", y="data_gb")
        plt.xticks(rotation=30)
        st.pyplot(fig2)

    st.markdown("### 📈 Top 5 Active Users")
    top_users = df.sort_values(by="call_minutes", ascending=False).head(5)
    st.dataframe(top_users)

# ---------------- RECHARGE ----------------
elif page == "Recharge":
    st.title("💳 Smart Recharge System")

    phone = st.selectbox("Select Customer", df["phone"])
    amount = st.slider("Recharge Amount (৳)", 10, 1000, 50)

    if st.button("⚡ Recharge Now"):
        df.loc[df["phone"] == phone, "balance"] += amount
        st.success(f"Recharge successful! ৳{amount} added.")

        st.dataframe(df[df["phone"] == phone])
elif page == "Churn Risk":
    st.title("⚠️ Churn Risk Analysis")

    churn_df = df[df["churn"] == True]

    st.warning(f"{len(churn_df)} customers at risk!")

    st.dataframe(churn_df)

    st.subheader("📉 Risk Distribution")
    st.bar_chart(churn_df["operator"].value_counts())
    
    st.sidebar.markdown("## 📡 Telecom BD")
st.sidebar.markdown("### Analytics System")