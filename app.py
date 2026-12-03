
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------
st.set_page_config(
    page_title="Investment Robo Advisor",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Investment Robo-Advisor")
st.subheader("Smart Investment Planning & Portfolio Recommendations")

st.write(
    "A basic robo-advisor that evaluates investor risk tolerance "
    "and generates an illustrative investment portfolio."
)

st.warning(
    "Disclaimer: This is an educational prototype, not professional "
    "financial advice. Returns are hypothetical and not guaranteed."
)

# --------------------------------
# INVESTMENT INPUTS
# --------------------------------
st.sidebar.header("Investor Information")

name = st.sidebar.text_input("Investor Name", "Investor")

investment = st.sidebar.number_input(
    "Investment Amount ($)",
    min_value=100.0,
    value=10000.0,
    step=500.0
)

years = st.sidebar.slider(
    "Investment Horizon (Years)",
    min_value=1,
    max_value=40,
    value=10
)

monthly = st.sidebar.number_input(
    "Monthly Additional Investment ($)",
    min_value=0.0,
    value=200.0,
    step=50.0
)

st.header("1. Risk Assessment")

st.write("Answer the following questions to determine your investment profile.")

q1 = st.radio(
    "How would you react if your portfolio lost 15% of its value?",
    [
        "Sell my investments immediately",
        "Wait and monitor the market",
        "Invest more during the decline"
    ]
)

q2 = st.radio(
    "What is your primary investment objective?",
    [
        "Preserve my capital",
        "Balanced growth and income",
        "Maximum long-term growth"
    ]
)

q3 = st.radio(
    "What is your investment experience?",
    [
        "Beginner",
        "Intermediate",
        "Experienced"
    ]
)

q4 = st.radio(
    "When would you need your invested money?",
    [
        "Within 2 years",
        "Within 3-7 years",
        "After 7 years"
    ]
)

q5 = st.radio(
    "How much investment risk can you tolerate?",
    [
        "Low risk",
        "Moderate risk",
        "High risk"
    ]
)

# --------------------------------
# RISK SCORING
# --------------------------------
risk_score = 0

scores = {
    q1: {
        "Sell my investments immediately": 1,
        "Wait and monitor the market": 2,
        "Invest more during the decline": 3
    },
    q2: {
        "Preserve my capital": 1,
        "Balanced growth and income": 2,
        "Maximum long-term growth": 3
    },
    q3: {
        "Beginner": 1,
        "Intermediate": 2,
        "Experienced": 3
    },
    q4: {
        "Within 2 years": 1,
        "Within 3-7 years": 2,
        "After 7 years": 3
    },
    q5: {
        "Low risk": 1,
        "Moderate risk": 2,
        "High risk": 3
    }
}

risk_score = sum(scores[q][answer] for q, answer in [
    (q1, q1),
    (q2, q2),
    (q3, q3),
    (q4, q4),
    (q5, q5)
])

# --------------------------------
# PORTFOLIO ALLOCATION
# --------------------------------
if st.button("Generate Investment Recommendation"):

    # Risk profile
    if risk_score <= 7:
        profile = "Conservative"
        expected_return = 0.04
        allocation = {
            "Stocks": 20,
            "Bonds": 50,
            "Gold": 10,
            "Cash": 20
        }

    elif risk_score <= 11:
        profile = "Moderate"
        expected_return = 0.07
        allocation = {
            "Stocks": 50,
            "Bonds": 30,
            "Gold": 10,
            "Cash": 10
        }

    else:
        profile = "Aggressive"
        expected_return = 0.10
        allocation = {
            "Stocks": 75,
            "Bonds": 10,
            "Gold": 10,
            "Cash": 5
        }

    # --------------------------------
    # RESULTS
    # --------------------------------
    st.header("2. Your Investment Profile")

    col1, col2, col3 = st.columns(3)

    col1.metric("Investor", name)
    col2.metric("Risk Score", f"{risk_score}/15")
    col3.metric("Risk Profile", profile)

    st.success(f"Your suggested investor profile is: {profile}")

    # --------------------------------
    # ASSET ALLOCATION
    # --------------------------------
    st.header("3. Recommended Portfolio Allocation")

    allocation_df = pd.DataFrame({
        "Asset": list(allocation.keys()),
        "Allocation (%)": list(allocation.values())
    })

    col1, col2 = st.columns(2)

    with col1:
        fig = px.pie(
            allocation_df,
            names="Asset",
            values="Allocation (%)",
            hole=0.4,
            title="Portfolio Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        allocation_df["Investment Amount"] = (
            investment * allocation_df["Allocation (%)"] / 100
        )

        st.dataframe(
            allocation_df.style.format({
                "Allocation (%)": "{:.1f}%",
                "Investment Amount": "${:,.2f}"
            }),
            use_container_width=True,
            hide_index=True
        )

    # --------------------------------
    # INVESTMENT PROJECTION
    # --------------------------------
    st.header("4. Estimated Investment Growth")

    st.write(
        f"Illustrative annual return assumption: "
        f"{expected_return * 100:.1f}%"
    )

    # Monthly compounding and contributions at month-end
    monthly_rate = (1 + expected_return) ** (1 / 12) - 1

    balance = investment
    projection = []

    for month in range(1, years * 12 + 1):
        balance = balance * (1 + monthly_rate) + monthly

        if month % 12 == 0:
            projection.append({
                "Year": month // 12,
                "Portfolio Value": balance,
                "Total Contributions": investment + monthly * month
            })

    projection_df = pd.DataFrame(projection)

    col1, col2 = st.columns(2)

    total_invested = investment + monthly * years * 12
    final_value = balance
    estimated_gain = final_value - total_invested

    col1.metric(
        "Estimated Future Value",
        f"${final_value:,.2f}"
    )

    col2.metric(
        "Estimated Investment Gain",
        f"${estimated_gain:,.2f}"
    )

    fig_growth = px.line(
        projection_df,
        x="Year",
        y=["Portfolio Value", "Total Contributions"],
        title="Investment Growth Projection",
        markers=True
    )

    st.plotly_chart(fig_growth, use_container_width=True)

    # --------------------------------
    # RECOMMENDATIONS
    # --------------------------------
    st.header("5. Investment Strategy")

    if profile == "Conservative":
        st.write("""
        - Focus on capital preservation.
        - Consider diversified high-quality bonds.
        - Maintain adequate liquidity.
        - Use limited equity exposure.
        """)

    elif profile == "Moderate":
        st.write("""
        - Balance equity and fixed-income investments.
        - Consider diversified stock index funds.
        - Maintain some gold and cash exposure.
        - Review portfolio allocation periodically.
        """)

    else:
        st.write("""
        - Focus on long-term capital appreciation.
        - Consider diversified equity index funds.
        - Maintain some bonds and cash for diversification.
        - Be prepared for higher portfolio volatility.
        """)

    # --------------------------------
    # DOWNLOAD REPORT
    # --------------------------------
    st.header("6. Download Investment Report")

    report_df = allocation_df.copy()

    csv = report_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Portfolio Report (CSV)",
        data=csv,
        file_name="investment_report.csv",
        mime="text/csv"
    )

    st.caption(
        "This prototype uses simplified risk scoring and fixed return "
        "assumptions. It does not evaluate taxes, inflation, fees, "
        "currency risk, liquidity needs, or individual securities."
    )

st.divider()

st.caption(
    "Investment Robo-Advisor | Educational Python Application"
)

