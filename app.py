import streamlit as st
import pandas as pd
import numpy as np

# Page config
st.set_page_config(
    page_title="AI Universal Churn Prediction Platform",
    page_icon="🔮",
    layout="wide"
)

# Sidebar - Language Selection & Info
st.sidebar.title("🌐 Settings / الإعدادات")
lang = st.sidebar.radio("Choose Language / اختر اللغة", ["العربية", "English"])

# Translation Dictionary
if lang == "العربية":
    title = "🔮 منصة التنبؤ بتسرب العملاء بالذكاء الاصطناعي"
    subtitle = "نظام شامل وحل برمجي لمساعدة كافة القطاعات والمؤسسات على تقليل خسارة العملاء والتنبؤ بسلوكهم."
    header_input = "📊 إدخال بيانات العميل"
    
    # Inputs
    tenure_label = "مدة التعامل بالشهور (Tenure - Months)"
    monthly_label = "التكلفة / الاشتراك الدوري ($)"
    total_label = "إجمالي المبالغ المدفوعة ($)"
    contract_label = "طبيعة العقد والالتزام (Contract Type)"
    contract_opts = ["دفع أولاً بأول (شهري)", "عقد سنوي (سنة واحدة)", "عقد سنتين"]
    
    tier_label = "نوع الباقة / الفئة (Service Tier & Plan)"
    tier_opts = ["الباقة الأساسية (Basic Plan)", "الباقة المتقدمة (Premium Pro Plan)", "خدمة قياسية (Standard Service)"]
    
    payment_label = "طريقة السداد (Payment Method)"
    payment_opts = ["دفع آلي / تحويل بنكي تلقائي", "دفع إلكتروني يدوي", "شيك / دفع تقليدي"]
    
    paperless_label = "التعامل بالفواتير الرقمية (Digital Billing)"
    predict_btn = "🔍 إجراء التنبؤ بالذكاء الاصطناعي"
    
    # Result texts
    high_risk_title = "🚨 تحذير: خطر تسرب العميل مرتفع جداً (High Churn Risk)"
    high_risk_desc = "العميل معرض لإلغاء التعامل أو انتقال لمنافس! يُنصح بتدخل فريق العناية بالعملاء فوراً وتقديم عروض تحفيزية."
    low_risk_title = "✅ العميل مستقر وسعيد (Low Churn Risk)"
    low_risk_desc = "نسبة خطر المغادرة منخفضة جداً. العميل مستمر ومستقر مع المؤسسة."
    
    footer_text = "© 2026 جميع الحقوق محفوظة | Eng. Laith Nael Dabwan"
else:
    title = "🔮 AI Universal Customer Churn Prediction Platform"
    subtitle = "An all-in-one AI decision-support platform designed for all business sectors to minimize customer attrition."
    header_input = "📊 Enter Customer Data"
    
    tenure_label = "Customer Tenure (Months Active)"
    monthly_label = "Recurring Charges ($)"
    total_label = "Total Amount Paid ($)"
    contract_label = "Contract & Commitment Type"
    contract_opts = ["Month-to-month", "One year contract", "Two year contract"]
    
    tier_label = "Service Tier / Plan Type"
    tier_opts = ["Basic Plan", "Premium / Pro Plan", "Standard Service"]
    
    payment_label = "Payment Method"
    payment_opts = ["Automatic Bank Transfer", "Manual Electronic Payment", "Mailed Check"]
    
    paperless_label = "Digital Billing Preference"
    predict_btn = "🔍 Run AI Prediction"
    
    high_risk_title = "🚨 Warning: High Churn Risk Detected"
    high_risk_desc = "This customer is highly likely to churn. Immediate retention action and special offers are recommended."
    low_risk_title = "✅ Low Churn Risk - Customer Retained"
    low_risk_desc = "The customer shows high loyalty indicators and is expected to stay."
    
    footer_text = "© 2026 All Rights Reserved | Eng. Laith Nael Dabwan"

# Main Layout
st.title(title)
st.caption(subtitle)
st.markdown("---")

st.subheader(header_input)

col1, col2 = st.columns(2)

with col1:
    tenure = st.slider(tenure_label, min_value=1, max_value=72, value=12)
    monthly_charges = st.number_input(monthly_label, min_value=10.0, max_value=500.0, value=65.0)
    total_charges = tenure * monthly_charges
    st.info(f"{total_label}: **${total_charges:,.2f}**")
    
with col2:
    contract = st.selectbox(contract_label, contract_opts)
    service_tier = st.selectbox(tier_label, tier_opts)
    payment_method = st.selectbox(payment_label, payment_opts)
    paperless = st.radio(paperless_label, ["Yes / نعم", "No / لا"])

st.markdown("---")

# Prediction Calculation Logic
if st.button(predict_btn, use_container_width=True, type="primary"):
    score = 0
    if tenure < 6: score += 35
    elif tenure < 12: score += 20
    
    if "شهري" in contract or "Month" in contract: score += 30
    if "Premium" in service_tier or "المتقدمة" in service_tier: score += 15
    if monthly_charges > 80: score += 10
    if "يدوي" in payment_method or "Manual" in payment_method: score += 10
    
    churn_prob = min(max(score, 5), 98)
    
    st.markdown("### 🎯 نتيجة التحليل والتنبؤ (Analysis Result)")
    st.progress(churn_prob / 100)
    st.write(f"**نسبة احتمال تسرب العميل (Churn Probability): `{churn_prob}%`**")
    
    if churn_prob >= 50:
        st.error(f"### {high_risk_title}\n{high_risk_desc}")
    else:
        st.success(f"### {low_risk_title}\n{low_risk_desc}")

st.markdown("---")
st.markdown(f"<div style='text-align: center; color: gray;'>{footer_text}</div>", unsafe_allow_html=True)
    
