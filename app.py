import streamlit as st
import pandas as pd
from datetime import date

# ---------------------------------------------------------
# Page Config
# ---------------------------------------------------------
st.set_page_config(
    page_title="Fintera Co. | OSFI B-10 / B-13 Third-Party & Cyber Risk Tracker",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------
# Synthetic Seed Data (Aligned to OSFI B-10 & B-13)
# ---------------------------------------------------------
def load_initial_vendors() -> pd.DataFrame:
    return pd.DataFrame([
        {
            "Vendor ID": "TPRM-2026-001",
            "Vendor / Platform": "Enterprise Cloud LLM Gateway",
            "Service Category": "AI / Cloud Hosting",
            "Line of Business": "Enterprise Risk & Finance",
            "Criticality (B-10)": "Critical",
            "Data Residency": "Canada (ca-central-1)",
            "SOC 2 Type II": True,
            "Pen Test Current (B-13)": True,
            "DR / BCP Tested": True,
            "Exit Strategy Documented": True,
            "Cyber Risk Rating": "Low",
            "Open Findings": 0,
            "Next Assessment Due": date(2027, 6, 30),
            "Compliance Score": 100,
        },
        {
            "Vendor ID": "TPRM-2026-002",
            "Vendor / Platform": "NICE Actimize Trade Surveillance",
            "Service Category": "RegTech / Compliance SaaS",
            "Line of Business": "Capital Markets",
            "Criticality (B-10)": "Critical",
            "Data Residency": "Canada / US Failover",
            "SOC 2 Type II": True,
            "Pen Test Current (B-13)": True,
            "DR / BCP Tested": True,
            "Exit Strategy Documented": False,
            "Cyber Risk Rating": "Medium",
            "Open Findings": 1,
            "Next Assessment Due": date(2027, 3, 15),
            "Compliance Score": 80,
        },
        {
            "Vendor ID": "TPRM-2026-003",
            "Vendor / Platform": "AML Adverse Media AI Agent",
            "Service Category": "Agentic AI / SaaS",
            "Line of Business": "Financial Crime",
            "Criticality (B-10)": "High",
            "Data Residency": "US (Cross-Border)",
            "SOC 2 Type II": True,
            "Pen Test Current (B-13)": False,
            "DR / BCP Tested": False,
            "Exit Strategy Documented": False,
            "Cyber Risk Rating": "High",
            "Open Findings": 3,
            "Next Assessment Due": date(2027, 1, 31),
            "Compliance Score": 45,
        },
        {
            "Vendor ID": "TPRM-2026-004",
            "Vendor / Platform": "ISO 20022 Trade Repository Feed",
            "Service Category": "Market Infrastructure",
            "Line of Business": "Capital Markets",
            "Criticality (B-10)": "Critical",
            "Data Residency": "EU / UK / Canada",
            "SOC 2 Type II": True,
            "Pen Test Current (B-13)": True,
            "DR / BCP Tested": True,
            "Exit Strategy Documented": True,
            "Cyber Risk Rating": "Low",
            "Open Findings": 0,
            "Next Assessment Due": date(2027, 9, 1),
            "Compliance Score": 100,
        },
        {
            "Vendor ID": "TPRM-2026-005",
            "Vendor / Platform": "Liquidity Data Aggregation Connector",
            "Service Category": "Data Pipeline / ETL",
            "Line of Business": "Treasury",
            "Criticality (B-10)": "High",
            "Data Residency": "Canada",
            "SOC 2 Type II": True,
            "Pen Test Current (B-13)": True,
            "DR / BCP Tested": False,
            "Exit Strategy Documented": True,
            "Cyber Risk Rating": "Medium",
            "Open Findings": 1,
            "Next Assessment Due": date(2027, 4, 30),
            "Compliance Score": 80,
        },
    ])

if "vendors" not in st.session_state:
    st.session_state.vendors = load_initial_vendors()

df = st.session_state.vendors

# ---------------------------------------------------------
# Sidebar Filters & Branding
# ---------------------------------------------------------
with st.sidebar:
    st.title("🔐 Fintera Co.")
    st.caption("OSFI B-10 / B-13 Risk Lab • Synthetic Demo")
    st.divider()

    st.subheader("Filter Vendors")
    crit_filter = st.multiselect(
        "B-10 Criticality",
        options=sorted(df["Criticality (B-10)"].unique()),
        default=sorted(df["Criticality (B-10)"].unique()),
    )
    cyber_filter = st.multiselect(
        "B-13 Cyber Risk Rating",
        options=sorted(df["Cyber Risk Rating"].unique()),
        default=sorted(df["Cyber Risk Rating"].unique()),
    )
    st.divider()
    st.info(
        "**Regulatory Reference:**\n\n"
        "Aligned with **OSFI Guideline B-10** (*Third-Party Risk Management*) and "
        "**OSFI Guideline B-13** (*Technology and Cyber Risk Management*) covering "
        "criticality, data residency, SOC 2 / pen testing, and exit readiness."
    )

filtered_df = df[
    df["Criticality (B-10)"].isin(crit_filter)
    & df["Cyber Risk Rating"].isin(cyber_filter)
]

# ---------------------------------------------------------
# Main Header & KPI Strip
# ---------------------------------------------------------
st.title("Third-Party & Cyber Risk Tracker (OSFI B-10 / B-13)")
st.markdown(
    "Monitor critical AI/SaaS vendors, cross-border data residency, **SOC 2 / penetration testing** "
    "currency, and business-continuity exit readiness."
)

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.metric("Total Vendors", len(filtered_df))
with c2:
    critical_cnt = len(filtered_df[filtered_df["Criticality (B-10)"] == "Critical"])
    st.metric("Critical (B-10)", critical_cnt)
with c3:
    findings_cnt = int(filtered_df["Open Findings"].sum()) if len(filtered_df) else 0
    st.metric("Open Cyber Findings", findings_cnt)
with c4:
    avg_score = int(filtered_df["Compliance Score"].mean()) if len(filtered_df) else 0
    st.metric("Avg Control Score", f"{avg_score}%")

st.divider()

# ---------------------------------------------------------
# Tabs
# ---------------------------------------------------------
tab_reg, tab_add, tab_summary = st.tabs([
    "📋 Vendor Risk Register",
    "➕ Onboard Third-Party Vendor",
    "📊 Cyber & Concentration View",
])

with tab_reg:
    display_cols = [
        "Vendor ID",
        "Vendor / Platform",
        "Criticality (B-10)",
        "Cyber Risk Rating",
        "Compliance Score",
        "Open Findings",
        "Data Residency",
        "Service Category",
        "Line of Business",
        "SOC 2 Type II",
        "Pen Test Current (B-13)",
        "DR / BCP Tested",
        "Exit Strategy Documented",
        "Next Assessment Due",
    ]
    st.dataframe(
        filtered_df[display_cols],
        use_container_width=True,
        hide_index=True,
        column_config={
            "Compliance Score": st.column_config.ProgressColumn(
                "Control Score",
                format="%d%%",
                min_value=0,
                max_value=100,
            ),
            "SOC 2 Type II": st.column_config.CheckboxColumn("SOC 2"),
            "Pen Test Current (B-13)": st.column_config.CheckboxColumn("Pen Test"),
            "DR / BCP Tested": st.column_config.CheckboxColumn("DR/BCP"),
            "Exit Strategy Documented": st.column_config.CheckboxColumn("Exit Plan"),
            "Next Assessment Due": st.column_config.DateColumn("Next Review", format="YYYY-MM-DD"),
        },
    )
    csv_data = filtered_df[display_cols].to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Export Vendor Register (CSV)",
        data=csv_data,
        file_name="fintera_osfi_b10_b13_vendor_register.csv",
        mime="text/csv",
    )

with tab_add:
    st.subheader("Third-Party Intake & Cyber Control Assessment")
    with st.form("add_vendor_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            vendor_name = st.text_input("Vendor / Platform Name *", placeholder="e.g., Cloud Sanctions Screening API")
            service_cat = st.selectbox("Service Category", ["AI / Cloud Hosting", "Agentic AI / SaaS", "RegTech / Compliance SaaS", "Data Pipeline / ETL", "Market Infrastructure"])
            lob = st.selectbox("Line of Business", ["Capital Markets", "Enterprise Risk & Finance", "Financial Crime", "Treasury", "Retail Banking"])
        with col2:
            criticality = st.selectbox("B-10 Criticality", ["Critical", "High", "Medium", "Low"])
            residency = st.selectbox("Data Residency", ["Canada (ca-central-1)", "Canada / US Failover", "US (Cross-Border)", "EU / UK / Canada"])
            next_due = st.date_input("Next Assessment Due", value=date(2027, 6, 30))

        st.markdown("**Mandatory B-10 / B-13 Controls Completed:**")
        k1, k2 = st.columns(2)
        with k1:
            soc2 = st.checkbox("SOC 2 Type II report reviewed & accepted")
            pentest = st.checkbox("Annual penetration test current (B-13)")
        with k2:
            dr_bcp = st.checkbox("DR / BCP failover tested within 12 months")
            exit_plan = st.checkbox("Documented exit & substitution plan (B-10)")

        submitted = st.form_submit_button("Calculate Risk Rating & Add Vendor")
        if submitted:
            if not vendor_name:
                st.error("Please enter a Vendor / Platform Name.")
            else:
                checks = [soc2, pentest, dr_bcp, exit_plan]
                score = 20 + sum(20 for c in checks if c)
                open_findings = sum(1 for c in checks if not c)
                cyber_rating = "Low" if score >= 85 else ("Medium" if score >= 60 else "High")
                new_id = f"TPRM-2026-{len(st.session_state.vendors) + 1:03d}"

                new_row = pd.DataFrame([{
                    "Vendor ID": new_id,
                    "Vendor / Platform": vendor_name,
                    "Service Category": service_cat,
                    "Line of Business": lob,
                    "Criticality (B-10)": criticality,
                    "Data Residency": residency,
                    "SOC 2 Type II": soc2,
                    "Pen Test Current (B-13)": pentest,
                    "DR / BCP Tested": dr_bcp,
                    "Exit Strategy Documented": exit_plan,
                    "Cyber Risk Rating": cyber_rating,
                    "Open Findings": open_findings,
                    "Next Assessment Due": next_due,
                    "Compliance Score": score,
                }])
                st.session_state.vendors = pd.concat([st.session_state.vendors, new_row], ignore_index=True)
                st.success(f"Added **{new_id}: {vendor_name}** — Cyber Risk: **{cyber_rating}** (Control Score: **{score}%**).")
                st.rerun()

with tab_summary:
    s1, s2 = st.columns(2)
    with s1:
        st.subheader("Vendors by B-13 Cyber Risk Rating")
        st.bar_chart(filtered_df["Cyber Risk Rating"].value_counts())
    with s2:
        st.subheader("Vendors by Service Category (Concentration)")
        st.bar_chart(filtered_df["Service Category"].value_counts())