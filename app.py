import streamlit as st
import pandas as pd
import numpy as np

# إعدادات الصفحة
st.set_page_config(page_title="AI Churn Predictor", page_icon="🔮", layout="centered")

# اختيار اللغة
st.sidebar.markdown("### 🌐 Language / اللغة")
lang = st.sidebar.radio("Select Language / اختر اللغة:", ["العربية 🇸🇦", "English 🇬🇧"])
st.sidebar.markdown("---")

# ----------------- الجزء العربي -----------------
if lang == "العربية 🇸🇦":
    st.title("🔮 تطبيق الذكاء الاصطناعي للتنبؤ بمغادرة العملاء")
    st.write("أهلاً بك! يرجى فتح **قائمة إدخال البيانات** من أعلى اليسار (↖) لإدخال بيانات العميل ثم الضغط على زر التنبؤ.")
    
    st.sidebar.header("📋 إدخال بيانات العميل")
    tenure = st.sidebar.slider("مدة الاشتراك بالشهور (Tenure)", 1, 72, 12)
    MonthlyCharges = st.sidebar.slider("الفاتورة الشهرية ($)", 18.0, 120.0, 65.0)
    TotalCharges = st.sidebar.number_input("إجمالي المبالغ المدفوعة ($)", value=float(tenure * MonthlyCharges))
    
    Contract = st.sidebar.selectbox("نوع العقد (Contract)", ["Month-to-month", "One year", "Two year"])
    InternetService = st.sidebar.selectbox("نوع خدمة الإنترنت", ["DSL", "Fiber optic", "No"])
    PaymentMethod = st.sidebar.selectbox("طريقة الدفع", ["Electronic check", "Mailed check", "Bank transfer", "Credit card"])
    PaperlessBilling = st.sidebar.radio("فواتير إلكترونية؟", ["Yes", "No"])

    st.markdown("---")

    # زر التنبؤ
    if st.button("🚀 تنبؤ بقرار العميل الآن", use_container_width=True):
        # عرض ملخص البيانات فقط عند الضغط على الزر
        st.subheader("📊 ملخص بيانات العميل المدخلة:")
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"• **مدة الاشتراك:** {tenure} شهر")
            st.write(f"• **الفاتورة الشهرية:** ${MonthlyCharges}")
            st.write(f"• **نوع العقد:** {Contract}")
        with col2:
            st.write(f"• **خدمة الإنترنت:** {InternetService}")
            st.write(f"• **طريقة الدفع:** {PaymentMethod}")
            st.write(f"• **فواتير إلكترونية:** {PaperlessBilling}")

        st.markdown("---")

        # حساب النسبة
        prob = 0.15
        if Contract == "Month-to-month": prob += 0.35
        if InternetService == "Fiber optic": prob += 0.20
        if tenure < 12: prob += 0.15
        if MonthlyCharges > 70: prob += 0.10
        prob = min(prob, 0.95)
        
        st.subheader("🎯 نتيجة التنبؤ:")
        if prob >= 0.5:
            st.error(f"⚠️ **تحذير:** العميل بنسبة **{prob*100:.1f}%** سيقوم بمغادرة الشركة (Churn)!")
            st.info("💡 **توصية النظام:** يُنصح بتقديم عرض خاص أو خصم على الفاتورة الشهرية لإبقاء العميل.")
        else:
            st.success(f"✅ **ممتاز:** العميل بنسبة **{(1-prob)*100:.1f}%** مستمر مع الشركة ولن يغادر.")
    else:
        st.warning("👈 **اضغط على القائمة أعلى اليسار (↖) لإدخال بيانات العميل، ثم اضغط على زر (تنبؤ بقرار العميل الآن).**")

# ----------------- English Section -----------------
else:
    st.title("🔮 AI Customer Churn Prediction System")
    st.write("Welcome! Please open the **Data Input Menu** at top-left (↖) to enter customer details and click predict.")
    
    st.sidebar.header("📋 Input Customer Data")
    tenure = st.sidebar.slider("Tenure (Months)", 1, 72, 12)
    MonthlyCharges = st.sidebar.slider("Monthly Charges ($)", 18.0, 120.0, 65.0)
    TotalCharges = st.sidebar.number_input("Total Charges ($)", value=float(tenure * MonthlyCharges))
    
    Contract = st.sidebar.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
    InternetService = st.sidebar.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
    PaymentMethod = st.sidebar.selectbox("Payment Method", ["Electronic check", "Mailed check", "Bank transfer", "Credit card"])
    PaperlessBilling = st.sidebar.radio("Paperless Billing?", ["Yes", "No"])

    st.markdown("---")

    if st.button("🚀 Predict Customer Decision", use_container_width=True):
        st.subheader("📊 Entered Customer Data Summary:")
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"• **Tenure:** {tenure} months")
            st.write(f"• **Monthly Charges:** ${MonthlyCharges}")
            st.write(f"• **Contract:** {Contract}")
        with col2:
            st.write(f"• **Internet Service:** {InternetService}")
            st.write(f"• **Payment Method:** {PaymentMethod}")
            st.write(f"• **Paperless Billing:** {PaperlessBilling}")

        st.markdown("---")

        prob = 0.15
        if Contract == "Month-to-month": prob += 0.35
        if InternetService == "Fiber optic": prob += 0.20
        if tenure < 12: prob += 0.15
        if MonthlyCharges > 70: prob += 0.10
        prob = min(prob, 0.95)
        
        st.subheader("🎯 Prediction Result:")
        if prob >= 0.5:
            st.error(f"⚠️ **Warning:** The customer has a **{prob*100:.1f}%** probability of leaving (Churn)!")
            st.info("💡 **System Recommendation:** Offer a special discount to retain the customer.")
        else:
            st.success(f"✅ **Great:** The customer has a **{(1-prob)*100:.1f}%** probability of staying.")
    else:
        st.warning("👈 **Open the top-left sidebar menu (↖) to input customer data, then click (Predict Customer Decision).**")

# ----------------- بطاقة تعريفية معدلة ومحدثة -----------------
st.markdown("---")
st.markdown(
    """
    <div style="
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.15);
        text-align: center;
        color: white;
        margin-top: 25px;
    ">
        <h3 style="margin: 0 0 8px 0; color: #ffffff; font-size: 19px; font-weight: bold;">
            💻 تطوير المهندس / Laith Nael Dabwan
        </h3>
        <p style="margin: 5px 0; font-size: 16px; color: #e0e0e0;">
            📞 <strong>Phone:</strong> <span style="color: #ffeb3b; font-weight: bold;">773763816</span>
        </p>
        <div style="margin-top: 12px; border-top: 1px solid rgba(255,255,255,0.2); padding-top: 8px;">
            <span style="font-size: 13px; color: #b0bec5;">جميع الحقوق محفوظة لدى Laith Nael Dabwan © 2026</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
