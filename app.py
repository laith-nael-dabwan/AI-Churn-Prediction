import streamlit as st
import pandas as pd
import numpy as np

# 1. ضبط إعدادات الصفحة
st.set_page_config(
    page_title="Universal Churn Prediction Platform",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. التنسيقات الاحترافية (CSS): إخفاء أيقونات المشاركة وGitHub وإبقاء النقاط الثلاث فقط
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&family=Poppins:wght@400;600;700&display=swap');
    
    * {
        font-family: 'Cairo', 'Poppins', sans-serif !important;
    }

    /* إخفاء الأيقونات غير الضرورية في الشريط العلوي (GitHub, Share, Edit, Star) */
    .stAppHeader a, 
    button[title="View source"], 
    button[title="Star this app"],
    .stDeployButton,
    [data-testid="stHeaderActionElements"] > div:not(:last-child) {
        display: none !important;
    }

    /* تحسين إظهار وتصميم زر النقاط الثلاث ⋮ في أعلى الصفحة */
    [data-testid="stHeader"] {
        background-color: transparent !important;
        z-index: 99999;
    }

    .stApp {
        background-color: #f8fafc;
    }

    /* Hero / Landing Header */
    .hero-container {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        padding: 40px 20px;
        border-radius: 16px;
        color: white;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
        margin-bottom: 25px;
    }
    .hero-container h1 {
        color: #ffffff !important;
        font-weight: 800;
        font-size: 2.2rem;
        margin-bottom: 12px;
    }
    .hero-container p {
        font-size: 1.05rem;
        color: #cbd5e1;
        max-width: 800px;
        margin: 0 auto;
        line-height: 1.6;
    }

    /* Start Button Styling */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
        color: white;
        font-weight: 700;
        font-size: 1.15rem;
        padding: 12px;
        border-radius: 10px;
        border: none;
        box-shadow: 0 4px 15px rgba(37, 99, 235, 0.3);
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #1d4ed8 0%, #1e40af 100%);
        transform: translateY(-2px);
    }

    /* Cards */
    .status-card-danger {
        background-color: #fef2f2;
        border: 2px solid #ef4444;
        border-radius: 12px;
        padding: 20px;
        color: #991b1b;
        text-align: center;
    }
    .status-card-success {
        background-color: #f0fdf4;
        border: 2px solid #22c55e;
        border-radius: 12px;
        padding: 20px;
        color: #166534;
        text-align: center;
    }

    /* Custom Footer Styling */
    .custom-footer {
        text-align: center;
        padding: 20px 10px;
        margin-top: 40px;
        color: #334155;
        font-size: 0.95rem;
        direction: rtl;
    }
    .custom-footer hr {
        border: none;
        border-top: 1px solid #cbd5e1;
        margin: 15px auto;
        width: 80%;
    }
    .dev-title {
        font-weight: 700;
        font-size: 1.05rem;
        color: #1e293b;
    }
    .phone-num {
        font-size: 0.95rem;
        color: #475569;
        margin-top: 4px;
        direction: ltr;
        display: inline-block;
    }
    .rights-text {
        font-weight: 600;
        color: #64748b;
        font-size: 0.9rem;
    }
    </style>
""", unsafe_allow_html=True)

# 3. قائمة التحكم باللغة والمظهر داخل القائمة الجانبية
st.sidebar.title("إعدادات المنصة / Options")

# اختيار المظهر
theme_mode = st.sidebar.selectbox(
    "المظهر / Appearance",
    ["النظام (System)", "فاتح (Light)", "داكن (Dark)"]
)

# خط قاطع فاصل 
st.sidebar.markdown("---")

# اختيار اللغة
lang = st.sidebar.radio(
    "اللغة / Language",
    ["العربية", "English"]
)

# 4. إدارة حالة الصفحة والتنقل (Session State)
if 'page' not in st.session_state:
    st.session_state.page = 'home'

# 5. نصوص الترجمة
if lang == "العربية":
    welcome_title = "منصة التنبؤ بتسرب العملاء بالذكاء الاصطناعي"
    welcome_desc = "حل تحليلي متكامل يعتمد على خوارزميات التعلم الآلي لمساعدة المنشآت والمؤسسات في مختلف القطاعات على قياس مستوى ولاء العملاء والتنبؤ المبكر بخطر التخلي عن الخدمة لاتخاذ الإجراءات الاستباقية المناسبة."
    start_btn_text = "ابدأ"
    
    form_title = "بيانات وحساب العميل"
    tenure_label = "مدة التعامل بالشهور (Tenure)"
    monthly_label = "التكلفة / الاشتراك الدوري ($)"
    total_label = "إجمالي المبالغ المدفوعة المتوقعة ($)"
    contract_label = "طبيعة العقد والالتزام"
    contract_opts = ["دفع أولاً بأول (شهري)", "عقد سنوي (سنة واحدة)", "عقد سنتين"]
    tier_label = "نوع الباقة / الفئة"
    tier_opts = ["الباقة الأساسية (Basic)", "الباقة المتقدمة (Premium Pro)", "خدمة قياسية (Standard)"]
    payment_label = "طريقة السداد"
    payment_opts = ["دفع آلي / تحويل بنكي تلقائي", "دفع إلكتروني يدوي", "دفع تقليدي / شيك"]
    paperless_label = "التعامل بالفواتير الرقمية"
    paperless_opts = ["نعم", "لا"]
    predict_btn_text = "إجراء التحليل والتنبؤ الآن"
    
    result_title = "نتيجة التحليل"
    high_risk_head = "تحذير: خطر تسرب العميل مرتفع جداً"
    high_risk_body = "العميل معرض لإلغاء التعامل أو الانتقال لمنافس. يُوصى بتدخل فريق العناية بالعملاء فوراً وتقديم عروض تحفيزية."
    low_risk_head = "العميل مستقر وسعيد"
    low_risk_body = "نسبة خطر المغادرة منخفضة جداً. العميل مستمر ومستقر مع المؤسسة."
    
    back_btn_text = "العودة للصفحة الرئيسية"
else:
    welcome_title = "AI Universal Customer Churn Prediction Platform"
    welcome_desc = "An advanced decision-support platform powered by Machine Learning to help business sectors accurately predict customer attrition, measure retention metrics, and prevent customer churn."
    start_btn_text = "Start"
    
    form_title = "Customer Profile & Contract Data"
    tenure_label = "Tenure (Active Months)"
    monthly_label = "Recurring Charge ($)"
    total_label = "Total Expected Expenditure ($)"
    contract_label = "Contract Type"
    contract_opts = ["Month-to-month", "One year contract", "Two year contract"]
    tier_label = "Service Tier / Plan"
    tier_opts = ["Basic Plan", "Premium Pro Plan", "Standard Service"]
    payment_label = "Payment Method"
    payment_opts = ["Automatic Bank Transfer", "Manual Electronic Payment", "Mailed Check"]
    paperless_label = "Digital Billing"
    paperless_opts = ["Yes", "No"]
    predict_btn_text = "Run Prediction Analysis"
    
    result_title = "Analysis Result"
    high_risk_head = "Warning: High Churn Risk Detected"
    high_risk_body = "This customer shows strong indicators of churning. Immediate retention efforts and targeted incentives are recommended."
    low_risk_head = "Low Churn Risk - Customer Retained"
    low_risk_body = "The customer exhibits high brand loyalty and is highly likely to continue the relationship."
    
    back_btn_text = "Back to Home"

# ----------------------------------------------------
# الشاشة الأولى: الصفحة التعريفية (Home / Landing Page)
# ----------------------------------------------------
if st.session_state.page == 'home':
    st.markdown(f"""
        <div class="hero-container">
            <h1>{welcome_title}</h1>
            <p>{welcome_desc}</p>
        </div>
    """, unsafe_allow_html=True)
    
    col_b1, col_b2, col_b3 = st.columns([1, 2, 1])
    with col_b2:
        if st.button(start_btn_text, key="start_button"):
            st.session_state.page = 'app'
            st.rerun()

# ----------------------------------------------------
# الشاشة الثانية: شاشة البيانات والتنبؤ (Input & Prediction)
# ----------------------------------------------------
elif st.session_state.page == 'app':
    if st.sidebar.button(back_btn_text):
        st.session_state.page = 'home'
        st.rerun()
        
    st.subheader(form_title)
    
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        tenure = st.slider(tenure_label, min_value=1, max_value=72, value=12)
        monthly_charges = st.number_input(monthly_label, min_value=10.0, max_value=500.0, value=65.0, step=5.0)
        total_charges = tenure * monthly_charges
        st.metric(label=total_label, value=f"${total_charges:,.2f}")
        
    with col2:
        contract = st.selectbox(contract_label, contract_opts)
        service_tier = st.selectbox(tier_label, tier_opts)
        payment_method = st.selectbox(payment_label, payment_opts)
        paperless = st.radio(paperless_label, paperless_opts, horizontal=True)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button(predict_btn_text, key="predict_button"):
        score = 0
        if tenure < 6: score += 35
        elif tenure < 12: score += 20
        
        if "شهري" in contract or "Month" in contract: score += 30
        if "المتقدمة" in service_tier or "Premium" in service_tier: score += 15
        if monthly_charges > 80: score += 10
        if "يدوي" in payment_method or "Manual" in payment_method: score += 10
        
        churn_prob = min(max(score, 5), 98)
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"### {result_title}")
        st.progress(churn_prob / 100)
        st.write(f"**Churn Probability:** `{churn_prob}%`")
        
        if churn_prob >= 50:
            st.markdown(f"""
                <div class="status-card-danger">
                    <h3>{high_risk_head}</h3>
                    <p>{high_risk_body}</p>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
                <div class="status-card-success">
                    <h3>{low_risk_head}</h3>
                    <p>{low_risk_body}</p>
                </div>
            """, unsafe_allow_html=True)

# ----------------------------------------------------
# التذييل الموحد أسفل جميع الصفحات
# ----------------------------------------------------
st.markdown("""
    <div class="custom-footer">
        <div class="dev-title">تطوير المهندس Laith Nael Dabwan</div>
        <div class="phone-num">Phone: +967 773763816</div>
        <hr>
        <div class="rights-text">جميع الحقوق محفوظة لدى : Laith Nael Dabwan</div>
    </div>
""", unsafe_allow_html=True)
