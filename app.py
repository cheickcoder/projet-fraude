import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ── Configuration de la page
st.set_page_config(
    page_title="Dashboard Fraude Financière",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"    
)

st.markdown("""
<style>
.metric-card { padding:1rem 1.5rem; border-radius:12px; color:white; text-align:center; }
.metric-card h2 { font-size:2rem; margin:0; }
.metric-card p  { margin:0; opacity:0.85; font-size:0.9rem; }
</style>
""", unsafe_allow_html=True)

# ── Chargement et préparation
@st.cache_data
def load_data():
    df = pd.read_csv("Dataset.csv")
    df['TransactionStartTime'] = pd.to_datetime(df['TransactionStartTime'])
    df['Heure']            = df['TransactionStartTime'].dt.hour
    df['Semaine']          = df['TransactionStartTime'].dt.isocalendar().week.astype(int)
    df['Montant_Abs']      = df['Amount'].abs()
    df['Sens_Transaction'] = df['Amount'].apply(lambda x: 'Débit' if x < 0 else 'Crédit')
    df['Fraude_Label']     = df['FraudResult'].map({0: 'Légitime', 1: 'Frauduleuse'})
    return df

df = load_data()

# ── Sidebar : filtres
st.sidebar.title("🔧 Filtres")
categories = st.sidebar.multiselect("Catégorie de produit",
    options=df['ProductCategory'].unique().tolist(),
    default=df['ProductCategory'].unique().tolist())
canaux = st.sidebar.multiselect("Canal",
    options=df['ChannelId'].unique().tolist(),
    default=df['ChannelId'].unique().tolist())
fraude_filter = st.sidebar.radio("Type de transaction",
    ["Toutes", "Légitime", "Frauduleuse"])
heure_range = st.sidebar.slider("Plage horaire", 0, 23, (0, 23))

dff = df[
    df['ProductCategory'].isin(categories) &
    df['ChannelId'].isin(canaux) &
    df['Heure'].between(heure_range[0], heure_range[1])
]
if fraude_filter != "Toutes":
    dff = dff[dff['Fraude_Label'] == fraude_filter]

# ── Titre
st.title("🔍 Dashboard — Détection de Fraude Financière")
st.caption(f"Données filtrées : **{len(dff):,}** transactions sur {len(df):,} au total")

# ── KPI
k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f'<div class="metric-card" style="background:linear-gradient(135deg,#667eea,#764ba2)"><p>Total Transactions</p><h2>{len(dff):,}</h2></div>', unsafe_allow_html=True)
with k2:
    taux = dff['FraudResult'].mean() * 100
    st.markdown(f'<div class="metric-card" style="background:linear-gradient(135deg,#f093fb,#f5576c)"><p>Taux de Fraude</p><h2>{taux:.2f}%</h2></div>', unsafe_allow_html=True)
with k3:
    moy = dff['Montant_Abs'].median()
    st.markdown(f'<div class="metric-card" style="background:linear-gradient(135deg,#4facfe,#00f2fe)"><p>Montant Médian</p><h2>{moy:,.0f}</h2></div>', unsafe_allow_html=True)
with k4:
    nb_f = int(dff['FraudResult'].sum())
    st.markdown(f'<div class="metric-card" style="background:linear-gradient(135deg,#43e97b,#38f9d7)"><p>Fraudes Détectées</p><h2>{nb_f}</h2></div>', unsafe_allow_html=True)

st.markdown("---")

# ── Onglets
tab1, tab2, tab3, tab4 = st.tabs(["📊 Vue Générale", "⏰ Temporel", "🚨 Fraude", "📋 Données"])

with tab1:
    c1, c2 = st.columns(2)
    with c1:
        cat_df = dff['ProductCategory'].value_counts().reset_index()
        cat_df.columns = ['Catégorie', 'Transactions']
        fig = px.bar(cat_df, x='Transactions', y='Catégorie', orientation='h',
                     title="Transactions par Catégorie", color='Transactions',
                     color_continuous_scale='Blues', template='plotly_white')
        fig.update_layout(showlegend=False, yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        ch_df = dff['ChannelId'].value_counts().reset_index()
        ch_df.columns = ['Canal', 'Transactions']
        fig = px.pie(ch_df, names='Canal', values='Transactions', hole=0.4,
                     title="Répartition par Canal",
                     color_discrete_sequence=px.colors.qualitative.Set2)
        st.plotly_chart(fig, use_container_width=True)
    c4, = st.columns(1)
    with c4:
        fig = px.box(dff, x='ProductCategory', y='Montant_Abs', color='ProductCategory',
                     log_y=True, title="Montants par Catégorie",
                     template='plotly_white', color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_layout(showlegend=False, xaxis_tickangle=-30)
        st.plotly_chart(fig, use_container_width=True)

with tab2:
    h_df = dff.groupby(['Heure','ProductCategory']).size().reset_index(name='Count')
    fig = px.bar(h_df, x='Heure', y='Count', color='ProductCategory', barmode='stack',
                 title="Volume par Heure et Catégorie", template='plotly_white',
                 color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig, use_container_width=True)
    c1, c2 = st.columns(2)
    with c1:
        s_df = dff.groupby(['Heure','Sens_Transaction']).size().reset_index(name='Count')
        fig = px.area(s_df, x='Heure', y='Count', color='Sens_Transaction',
                      title="Débit vs Crédit par Heure", template='plotly_white',
                      color_discrete_map={'Débit':'#f5576c','Crédit':'#43e97b'})
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        w_df = dff.groupby('Semaine').size().reset_index(name='Count')
        fig = px.line(w_df, x='Semaine', y='Count', markers=True,
                      title="Volume par Semaine", template='plotly_white',
                      color_discrete_sequence=['#764ba2'])
        fig.update_traces(fill='tozeroy', fillcolor='rgba(118,75,162,0.1)')
        st.plotly_chart(fig, use_container_width=True)

with tab3:
    if dff['FraudResult'].sum() == 0:
        st.warning("⚠️ Aucune transaction frauduleuse dans la sélection.")
    else:
        c1, = st.columns(1)
        with c1:
            fc = dff.groupby('ProductCategory').agg(
                Total=('FraudResult','count'), Fraudes=('FraudResult','sum')).reset_index()
            fc['Taux (%)'] = (fc['Fraudes']/fc['Total']*100).round(2)
            fig = px.bar(fc, x='ProductCategory', y='Taux (%)',
                         title="Taux de Fraude par Catégorie", color='Taux (%)',
                         color_continuous_scale='Reds', template='plotly_white')
            fig.update_layout(xaxis_tickangle=-30)
            st.plotly_chart(fig, use_container_width=True)        
        
        

with tab4:
    st.subheader(f"Aperçu — {len(dff):,} lignes")
    cols = ['ProductId','ProductCategory','ChannelId','Amount','Value',
            'TransactionStartTime','PricingStrategy','Fraude_Label','Heure']
    st.dataframe(dff[cols].reset_index(drop=True), use_container_width=True, height=400)
    st.download_button("⬇️ Télécharger CSV",
                       data=dff.to_csv(index=False).encode('utf-8'),
                       file_name="transactions_filtrees.csv", mime="text/csv")

st.markdown("---")
st.caption("📊 Projet Final · Analyse et Visualisation de Données · 2026")