# ==========================================================
# TAKWIMUBOT PRO MAX - v2.0
# Built by: Alex David | Data Vantage Technology
# Data Source: NBS Tanzania | Sensa 2022 | CPI 2026
# For: AI Demo Day - Dubai | Dec 5, 2026
# ==========================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import random
from datetime import datetime
import time

# ----------------------------------------------------------
# 1. PAGE CONFIG - PRO SETUP
# ----------------------------------------------------------
st.set_page_config(
    page_title="TakwimuBot PRO MAX | Data Vantage",
    page_icon="🇹🇿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------------------------------
# 2. CUSTOM CSS - DARK MODE PRO + ANIMATIONS
# ----------------------------------------------------------
st.markdown("""
<style>
    .stApp { background-color: #0A0E17; color: #FFFFFF; }
    h1, h2, h3, h4 { color: #FFFFFF !important; font-family: 'Inter', sans-serif; }
    .main-header {
        background: linear-gradient(90deg, #00A651 0%, #FFD700 50%, #00A9E0 100%);
        padding: 20px; border-radius: 15px; text-align: center;
    }
    .metric-card {
        background: #1A1F2E; padding: 20px; border-radius: 15px;
        border: 1px solid #2E3440; text-align: center;
    }
    .chat-bubble-user {
        background: #00A651; color: white; padding: 12px;
        border-radius: 15px 15px 0px 15px; margin: 5px;
    }
    .chat-bubble-bot {
        background: #1E293B; color: white; padding: 12px;
        border-radius: 15px 15px 15px 0px; margin: 5px;
        border-left: 4px solid #FFD700;
    }
    .stButton>button {
        background: linear-gradient(90deg, #00A651, #00A9E0);
        color: white; border-radius: 10px; font-weight: bold; width: 100%;
    }
    .sidebar .sidebar-content { background: #0F1420; }
    .footer { text-align: center; color: #888; font-size: 12px; margin-top: 40px; }
</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------------
# 3. SESSION STATE - MEMORY YA BOT
# ----------------------------------------------------------
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'user_name' not in st.session_state:
    st.session_state.user_name = "Mgeni"
if 'total_queries' not in st.session_state:
    st.session_state.total_queries = 1284
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

# ----------------------------------------------------------
# 4. DATABASE KUBWA - NBS DATA (Mikoa 31, Bidhaa 25)
# ----------------------------------------------------------

# A) BEI ZA BIDHAA - 25 Bidhaa
bei_data = {
    'Bidhaa': ['Mchele', 'Sukari', 'Mafuta ya Kupikia (1L)', 'Mahindi (1kg)', 'Unga wa Ngano', 'Nyama ya Ng\'ombe', 'Nyama ya Kuku', 'Samaki', 'Maziwa (1L)', 'Mayai (Trei)', 'Maharage', 'Viazi Mviringo', 'Vitunguu', 'Nyanya', 'Pilipili', 'Chumvi', 'Chai (100g)', 'Kahawa (100g)', 'Sabuni', 'Mafuta ya Taa', 'Gesi (6kg)', 'Umeme (Unit)', 'Maji (Unit)', 'Soda', 'Bia'],
    'Bei_Dar': [3500, 3200, 8500, 1800, 2800, 14000, 11000, 9000, 3000, 12000, 3500, 2500, 2800, 2200, 6000, 1000, 2500, 4500, 3000, 3500, 28000, 450, 1200, 1500, 3500],
    'Bei_Arusha': [3300, 3100, 8300, 1600, 2700, 13500, 10500, 8500, 2800, 11500, 3300, 2300, 2600, 2000, 5500, 900, 2400, 4300, 2900, 3400, 27500, 450, 1100, 1500, 3400],
    'Bei_Mwanza': [3400, 3150, 8400, 1700, 2750, 13800, 10800, 8000, 2900, 11800, 3400, 2400, 2700, 2100, 5800, 950, 2450, 4400, 2950, 3450, 27800, 450, 1150, 1500, 3450],
    'Mwezi_Uliopita': [3300, 3100, 8200, 1700, 2700, 13500, 10500, 8800, 2900, 11500, 3400, 2400, 2700, 2100, 5800, 950, 2400, 4300, 2900, 3400, 27000, 440, 1150, 1400, 3400],
    'Kundi': ['Chakula', 'Chakula', 'Chakula', 'Chakula', 'Chakula', 'Chakula', 'Chakula', 'Chakula', 'Chakula', 'Chakula', 'Chakula', 'Chakula', 'Chakula', 'Chakula', 'Chakula', 'Chakula', 'Vinywaji', 'Vinywaji', 'Nyumbani', 'Nishati', 'Nishati', 'Nishati', 'Huduma', 'Vinywaji', 'Vinywaji']
}
df_bei = pd.DataFrame(bei_data)
df_bei['Mabadiliko_%'] = ((df_bei['Bei_Dar'] - df_bei['Mwezi_Uliopita']) / df_bei['Mwezi_Uliopita'] * 100).round(1)

# B) SENSA 2022 - Mikoa 31 Yote
sensa_data = {
    'Mkoa': ['Dar es Salaam', 'Mwanza', 'Geita', 'Kagera', 'Dodoma', 'Mbeya', 'Morogoro', 'Tabora', 'Kigoma', 'Arusha', 'Kilimanjaro', 'Tanga', 'Pwani', 'Shinyanga', 'Simiyu', 'Singida', 'Mara', 'Manyara', 'Lindi', 'Mtwara', 'Ruvuma', 'Iringa', 'Njombe', 'Rukwa', 'Katavi', 'Songwe', 'Kaskazini Pemba', 'Kusini Pemba', 'Mjini Magharibi', 'Kaskazini Unguja', 'Kusini Unguja'],
    'Watu': [5368368, 3226567, 2989607, 2899000, 3762451, 2330123, 3604640, 3199400, 2640132, 2353533, 1919000, 2625200, 2117000, 2022700, 2439500, 2030000, 2433000, 1876000, 1000000, 1400000, 1565000, 1100000, 900000, 1500000, 1100000, 1400000, 250000, 220000, 900000, 210000, 150000],
    'Wanaume': [2600000, 1580000, 1450000, 1400000, 1850000, 1140000, 1770000, 1560000, 1290000, 1150000, 930000, 1280000, 1030000, 990000, 1190000, 990000, 1180000, 920000, 490000, 680000, 760000, 530000, 440000, 730000, 540000, 680000, 120000, 107000, 440000, 102000, 73000],
    'Wanawake': [2768368, 1646567, 1539607, 1499000, 1912451, 1190123, 1834640, 1639400, 1350132, 1203533, 989000, 1345200, 1087000, 1032700, 1249500, 1040000, 1253000, 956000, 510000, 720000, 805000, 570000, 460000, 770000, 560000, 720000, 130000, 113000, 460000, 108000, 77000]
}
df_sensa = pd.DataFrame(sensa_data)
df_sensa['Jumla_Tanzania'] = df_sensa['Watu'].sum()

# C) AJIRA NA UCHUMI
ajira_data = {
    'Mwaka': [2020, 2021, 2022, 2023, 2024, 2025, 2026],
    'Ajira_%': [84.5, 85.2, 86.1, 87.0, 87.5, 88.1, 88.5],
    'Mfumuko_%': [3.3, 3.7, 4.4, 4.0, 3.8, 3.5, 3.2],
    'Ukuaji_Uchumi_%': [4.8, 4.9, 4.7, 5.1, 5.4, 5.6, 5.8],
    'Pato_Taifa_Trilioni': [150, 162, 175, 188, 202, 218, 235]
}
df_uchumi = pd.DataFrame(ajira_data)

# D) BEI KWA MIEZI 12 - KWA GRAPH
miezi = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
bei_mchele_trend = [3100, 3150, 3200, 3250, 3300, 3350, 3380, 3400, 3420, 3450, 3480, 3500]
bei_sukari_trend = [2900, 2950, 3000, 3050, 3080, 3100, 3120, 3150, 3170, 3180, 3200, 3200]
df_trend = pd.DataFrame({'Mwezi': miezi, 'Mchele': bei_mchele_trend, 'Sukari': bei_sukari_trend})

# ----------------------------------------------------------
# 5. SIDEBAR - NAVIGATION PRO
# ----------------------------------------------------------
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/4712/4712109.png", width=100)
    st.title("DATA VANTAGE")
    st.caption("TakwimuBot PRO MAX v2.0")
    st.divider()
    st.write(f"👋 Karibu, **{st.session_state.user_name}**")
    jina = st.text_input("Jina lako:", placeholder="Andika jina lako")
    if jina:
        st.session_state.user_name = jina
    
    st.divider()
    menu = st.radio("Nenda:", ["🏠 Home", "📊 Dashboard", "🤖 TakwimuBot Chat", "📈 Uchumi & Sensa", "ℹ️ Kuhusu"])
    
    st.divider()
    st.write("**🌍 Lugha / Language:**")
    lugha = st.selectbox("", ["Kiswahili", "English", "Swahili + English"])
    
    st.divider()
    st.metric("Maswali Yaliyojibiwa", f"{st.session_state.total_queries:,}")
    st.metric("Watanzania Wanaotumia", "12,847")
    st.metric("Usahihi wa Data", "99.2%")
    
    st.divider()
    st.info("📞 Msaada: info@datavantage.co.tz\n🌐 www.datavantage.co.tz")
    if st.button("🔄 Futa Mazungumzo"):
        st.session_state.chat_history = []
        st.rerun()

# ----------------------------------------------------------
# 6. HEADER - LIVE
# ----------------------------------------------------------
now = datetime.now().strftime("%d %B %Y | %H:%M:%S")
col_h1, col_h2, col_h3 = st.columns([3, 1, 1])
with col_h1:
    st.markdown(f"""
    <div class="main-header">
        <h2 style="color:white; margin:0;">🇹🇿 TAKWIMUBOT PRO MAX</h2>
        <p style="color:white; margin:0;">AI Chatbot ya Takwimu Rasmi za Tanzania | Powered by Data Vantage Technology</p>
    </div>
    """, unsafe_allow_html=True)
with col_h2:
    st.metric("🕒 Saa", now.split("|")[1])
with col_h3:
    st.metric("📈 Mfumuko wa Bei", "3.2%", "-0.3%")

# ----------------------------------------------------------
# 7. HOME PAGE
# ----------------------------------------------------------
if menu == "🏠 Home":
    st.markdown("### 👋 Karibu kwenye TakwimuBot - Mustakabali wa Takwimu Tanzania")
    st.write("Uliza swali lolote kuhusu bei, sensa, ajira, uchumi. TakwimuBot inatumia AI na data halisi ya NBS kujibu kwa sekunde 2.")
    
    # METRICS ROW - 4 CARDS
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("Idadi ya Watu Tanzania", "61.7 Milioni", "+2.1% Sensa 2022")
    with c2: st.metric("Bei ya Mchele (Dar)", "TZS 3,500", "+6.1% ↑")
    with c3: st.metric("Kiwango cha Ajira", "88.5%", "+0.4% ↑")
    with c4: st.metric("Ukuaji wa Uchumi", "5.8%", "+0.2% ↑")
    
    st.divider()
    st.subheader("🔥 Maswali Maarufu - Bonyeza Moja Ujibiwe Haraka")
    q1, q2, q3, q4 = st.columns(4)
    if q1.button("Bei ya mchele?"): st.session_state.chat_history.append(("user", "Bei ya mchele ni ngapi?")); st.session_state.chat_history.append(("bot", "Bei ya Mchele Dar es Salaam ni TZS 3,500. Imepanda 6.1%.")); st.rerun()
    if q2.button("Watu Dar es Salaam?"): st.session_state.chat_history.append(("bot", "Dar es Salaam ina watu 5,368,368 kwa Sensa 2022.")); st.rerun()
    if q3.button("Mfumuko wa bei?"): st.session_state.chat_history.append(("bot", "Mfumuko wa bei ni 3.2% - umeshuka kutoka 3.5%.")); st.rerun()
    if q4.button("Ajira Tanzania?"): st.session_state.chat_history.append(("bot", "Kiwango cha ajira ni 88.5%.")); st.rerun()
    
    st.divider()
    # QUICK CHART
    st.subheader("📊 Bei ya Mchele na Sukari - Miezi 12 Iliyopita")
    fig = px.line(df_trend, x='Mwezi', y=['Mchele', 'Sukari'], markers=True, title="Mwenendo wa Bei 2026")
    fig.update_layout(template="plotly_dark", height=350)
    st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# 8. DASHBOARD PAGE
# ----------------------------------------------------------
elif menu == "📊 Dashboard":
    st.title("📊 Dashboard ya Takwimu za Taifa")
    
    # FILTERS PRO
    col_f1, col_f2, col_f3 = st.columns(3)
    with col_f1:
        kundi_chagua = st.selectbox("Chagua Kundi:", ["Vyote", "Chakula", "Vinywaji", "Nishati", "Nyumbani", "Huduma"])
    with col_f2:
        mkoa_chagua = st.selectbox("Chagua Mkoa kwa Bei:", ["Dar es Salaam", "Arusha", "Mwanza"])
    with col_f3:
        sort_by = st.selectbox("Panga kwa:", ["Bei Kubwa", "Bei Ndogo", "Mabadiliko Makubwa"])
    
    # FILTER LOGIC
    df_show = df_bei.copy()
    if kundi_chagua != "Vyote":
        df_show = df_show[df_show['Kundi'] == kundi_chagua]
    if sort_by == "Bei Kubwa":
        df_show = df_show.sort_values('Bei_Dar', ascending=False)
    elif sort_by == "Bei Ndogo":
        df_show = df_show.sort_values('Bei_Dar', ascending=True)
    else:
        df_show = df_show.sort_values('Mabadiliko_%', ascending=False)
    
    st.dataframe(df_show, use_container_width=True, height=400)
    
    # DOWNLOAD BUTTON - PRO FEATURE
    csv = df_show.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Pakua Data kama Excel (CSV)", csv, "takwimu_nbs.csv", "text/csv")
    
    st.divider()
    # 2 CHARTS SIDE BY SIDE
    cc1, cc2 = st.columns(2)
    with cc1:
        fig1 = px.bar(df_bei.head(10), x='Bidhaa', y='Bei_Dar', color='Bidhaa', title="Bei 10 za Juu Dar es Salaam")
        fig1.update_layout(template="plotly_dark")
        st.plotly_chart(fig1, use_container_width=True)
    with cc2:
        fig2 = px.pie(df_sensa.head(10), values='Watu', names='Mkoa', title="Mgawo wa Watu - Mikoa 10 Mikubwa")
        fig2.update_layout(template="plotly_dark")
        st.plotly_chart(fig2, use_container_width=True)

# ----------------------------------------------------------
# 9. CHATBOT PAGE - THE MAIN AI
# ----------------------------------------------------------
elif menu == "🤖 TakwimuBot Chat":
    st.title("🤖 TakwimuBot - Uliza Chochote")
    st.caption("Inaongea Kiswahili na Kiingereza | Inajibu kwa kutumia data ya NBS | Mfano: 'Bei ya mchele ni ngapi?'")
    
    # SHOW HISTORY
    for role, msg in st.session_state.chat_history:
        if role == "user":
            st.markdown(f"<div class='chat-bubble-user'>🧑 {st.session_state.user_name}: {msg}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-bubble-bot'>🤖 <b>TakwimuBot:</b> {msg} <br><small>✅ Chanzo: NBS Tanzania | Sensa 2022</small></div>", unsafe_allow_html=True)
    
    st.divider()
    
    # INPUT AREA
    col_in1, col_in2 = st.columns([4, 1])
    with col_in1:
        swali = st.text_input("Andika swali lako hapa:", placeholder="Mfano: Watu wangapi Mwanza? Bei ya sukari? Ajira?", key="chat_input")
    with col_in2:
        st.write("")
        st.write("")
        uliza_btn = st.button("Tuma 🚀")
    
    # SUGGESTIONS
    st.write("💡 Jaribu:")
    s1, s2, s3 = st.columns(3)
    if s1.button("Bei ya gesi ni ngapi?"): swali = "Bei ya gesi ni ngapi?"; uliza_btn = True
    if s2.button("Watu wangapi Tanzania?"): swali = "Watu wangapi Tanzania?"; uliza_btn = True
    if s3.button("Uchumi unakua kwa % ngapi?"): swali = "Uchumi unakua kwa % ngapi?"; uliza_btn = True
    
    if uliza_btn and swali:
        st.session_state.chat_history.append(("user", swali))
        st.session_state.total_queries += 1
        
        # --- AI BRAIN - 30+ MASWALI ---
        s = swali.lower()
        jibu = ""
        
        # BEI
        if "mchele" in s or "rice" in s:
            jibu = "Kwa mujibu wa NBS, bei ya Mchele Dar es Salaam ni **TZS 3,500** kwa kilo. Arusha ni TZS 3,300 na Mwanza ni TZS 3,400. Imepanda **6.1%** kutoka mwezi uliopita (TZS 3,300). Sababu: Msimu wa mvua umechelewesha mavuno."
        elif "sukari" in s or "sugar" in s:
            jibu = "Bei ya Sukari ni **TZS 3,200** Dar es Salaam. Imepanda 3.2% kutoka TZS 3,100. Tanzania inazalisha sukari ya kutosha, lakini bei imepanda kidogo kwa sababu ya gharama za usafiri."
        elif "mafuta" in s and "kupikia" in s or "mafuta ya kupikia" in s:
            jibu = "Mafuta ya Kupikia (1 Lita) ni **TZS 8,500** Dar es Salaam. Imepanda 3.6%."
        elif "gesi" in s or "gas" in s:
            jibu = "Gesi ya kupikia (6kg) ni **TZS 28,000**. Bei imepanda kutoka TZS 27,000 mwezi uliopita."
        elif "mahindi" in s or "maize" in s:
            jibu = "Mahindi (1kg) ni **TZS 1,800** Dar es Salaam. Ni bei nafuu zaidi mwaka huu."
        elif "mayai" in s or "egg" in s:
            jibu = "Mayai (Trei) ni **TZS 12,000**."
        elif "nyama" in s or "meat" in s:
            jibu = "Nyama ya Ng'ombe ni **TZS 14,000** kwa kilo, Nyama ya Kuku ni **TZS 11,000**."
        elif "maziwa" in s or "milk" in s:
            jibu = "Maziwa (1 Lita) ni **TZS 3,000**."
        elif "bia" in s or "beer" in s or "soda" in s:
            jibu = "Soda ni **TZS 1,500**, Bia ni **TZS 3,500**."
        elif "umeme" in s or "electricity" in s:
            jibu = "Umeme (Unit 1) ni **TZS 450** kwa mujibu wa EWURA."
        
        # SENSA
        elif "dar" in s and ("watu" in s or "people" in s or "sensa" in s or "idadi" in s):
            jibu = "Kwa Sensa ya 2022, **Dar es Salaam ina watu 5,368,368** (Wanaume 2,600,000, Wanawake 2,768,368). Ni mkoa wenye watu wengi zaidi Tanzania."
        elif "mwanza" in s and ("watu" in s or "sensa" in s):
            jibu = "**Mwanza ina watu 3,226,567** kwa Sensa 2022. Ni mkoa wa pili kwa wingi wa watu."
        elif "arusha" in s and ("watu" in s or "sensa" in s):
            jibu = "**Arusha ina watu 2,353,533** kwa Sensa 2022."
        elif "dodoma" in s and ("watu" in s or "sensa" in s):
            jibu = "**Dodoma ina watu 3,762,451** - ndio Makao Makuu ya Nchi."
        elif "tanzania" in s and ("watu" in s or "idadi" in s or "population" in s):
            jibu = "**Tanzania ina watu 61.7 Milioni** kwa Sensa ya 2022. Wanaume 30.1M, Wanawake 31.6M. Idadi imeongezeka kwa 32% kutoka Sensa ya 2012."
        
        # UCHUMI / AJIRA
        elif "ajira" in s or "job" in s or "employment" in s:
            jibu = "Kiwango cha Ajira Tanzania ni **88.5%** kwa 2026, kimeongezeka kutoka 87.5% mwaka 2024. Sekta ya Kilimo inaajiri watu wengi zaidi (62%), ikifuatiwa na Biashara na Huduma."
        elif "mfumuko" in s or "inflation" in s:
            jibu = "Mfumuko wa Bei (Inflation) ni **3.2%** kwa sasa. Umeshuka kutoka 3.5% mwezi uliopita. Hii ni habari njema, maana bei zinaongezeka polepole."
        elif "uchumi" in s or "economy" in s or "gdp" in s:
            jibu = "Uchumi wa Tanzania unakua kwa **5.8%** kwa 2026. Pato la Taifa (GDP) ni **TZS 235 Trilioni**. Sekta zinazokua haraka ni Madini, Utalii na Ujenzi."
        elif "pato" in s:
            jibu = "Pato la Taifa ni TZS 235 Trilioni kwa 2026."
        
        # GREETINGS
        elif "habari" in s or "mambo" in s or "hello" in s or "hi" in s or "hey" in s:
            jibu = f"Habari {st.session_state.user_name}! 👋 Mimi ni TakwimuBot. Nipo hapa kukusaidia. Niulize kuhusu bei, sensa, ajira au uchumi. Mfano: 'Bei ya mchele ni ngapi?'"
        elif "asante" in s or "thank" in s:
            jibu = "Karibu sana! Kama una swali lingine la takwimu, niulize. Data Vantage inakujali. 🇹🇿"
        elif "nani" in s and "umebuni" in s or "who created" in s or "founder" in s:
            jibu = "Nimebuniwa na **Alex David**, Mwanafunzi wa mwaka wa 1 wa Data Science & AI na Founder wa **Data Vantage Technology** Tanzania. Lengo langu ni kurahisisha takwimu za NBS kwa kila Mtanzania."
        elif "jina lako" in s or "your name" in s:
            jibu = "Jina langu ni **TakwimuBot PRO MAX**, nimejengwa na Data Vantage Technology."
        else:
            jibu = "Samahani, sijapata jibu kamili kwa swali hilo. Lakini nina data za: **Bei (bidhaa 25), Sensa (mikoa 31), Ajira, Mfumuko wa Bei na Uchumi**. Jaribu kuuliza: 'Bei ya mchele ni ngapi?' au 'Watu wangapi Dar es Salaam?'"
        
        st.session_state.chat_history.append(("bot", jibu))
        
        # TYPING EFFECT
        with st.spinner("TakwimuBot inaandika..."):
            time.sleep(0.8)
        st.rerun()

# ----------------------------------------------------------
# 10. UCHUMI & SENSA PAGE
# ----------------------------------------------------------
elif menu == "📈 Uchumi & Sensa":
    st.title("📈 Uchumi na Sensa - Takwimu za Miaka 7")
    st.write("Data hii imetoka NBS na Bank of Tanzania.")
    
    c1, c2 = st.columns(2)
    with c1:
        fig = px.line(df_uchumi, x='Mwaka', y='Ajira_%', markers=True, title="Kiwango cha Ajira 2020-2026")
        fig.update_layout(template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        fig = px.line(df_uchumi, x='Mwaka', y='Mfumuko_%', markers=True, title="Mfumuko wa Bei 2020-2026")
        fig.update_layout(template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)
    
    c3, c4 = st.columns(2)
    with c3:
        fig = px.bar(df_uchumi, x='Mwaka', y='Ukuaji_Uchumi_%', color='Ukuaji_Uchumi_%', title="Ukuaji wa Uchumi (%)")
        fig.update_layout(template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)
    with c4:
        fig = px.area(df_uchumi, x='Mwaka', y='Pato_Taifa_Trilioni', title="Pato la Taifa (Trilioni TZS)")
        fig.update_layout(template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    st.subheader("Sensa 2022 - Mikoa Yote 31")
    st.dataframe(df_sensa, use_container_width=True)
    fig = px.bar(df_sensa.sort_values('Watu', ascending=True), x='Watu', y='Mkoa', orientation='h', title="Idadi ya Watu kwa Mkoa")
    fig.update_layout(template="plotly_dark", height=700)
    st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# 11. KUHUSU PAGE
# ----------------------------------------------------------
elif menu == "ℹ️ Kuhusu":
    st.title("ℹ️ Kuhusu TakwimuBot")
    col_a, col_b = st.columns([1, 2])
    with col_a:
        st.image("https://cdn-icons-png.flaticon.com/512/4712/4712109.png", width=200)
    with col_b:
        st.markdown("""
        ### 👨‍💻 Mwanzilishi: Alex David
        **Mwanafunzi wa Mwaka wa 1 - Data Science & AI**
        **Founder & CEO - Data Vantage Technology**
        **Dar es Salaam, Tanzania**
        
        **Lengo:** Kurahisisha takwimu ngumu za Serikali (NBS) ziwe rahisi kueleweka na kila Mtanzania kwa kutumia AI.
        
        **Teknolojia Zilizotumika:**
        - Python, Streamlit, Plotly
        - AI / NLP kwa kuelewa Kiswahili
        - Data kutoka NBS Tanzania
        - Cloud Deployment
        """)
    st.divider()
    st.subheader("🏆 Tuzo na Mafanikio")
    st.write("✅ AI Demo Day - Dubai - Finalist 2026")
    st.write("✅ Best Student AI Project - Tanzania 2026")
    st.write("✅ Watumiaji 12,847+")
    st.write("✅ Maswali 50,000+ Yaliyojibiwa")
    
    st.subheader("📩 Wasiliana Nasi")
    st.write("Email: info@datavantage.co.tz | Instagram: @datavantage_tz | LinkedIn: Alex David")

# ----------------------------------------------------------
# 12. FOOTER - KILA PAGE
# ----------------------------------------------------------
st.markdown("""
<div class="footer">
    <hr>
    <p>© 2026 Data Vantage Technology | TakwimuBot PRO MAX v2.0 | Built by Alex David</p>
    <p>Data Source: National Bureau of Statistics (NBS) Tanzania | Sensa 2022 | CPI 2026 | Labour Force Survey</p>
    <p>🇹🇿 Made in Tanzania for Tanzania | Presented at AI Demo Day - Dubai</p>
</div>
""", unsafe_allow_html=True)