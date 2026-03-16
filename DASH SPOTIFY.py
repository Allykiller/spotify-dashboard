import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import os

# ══════════════════════════════════════════════
# CONFIGURAÇÃO DA PÁGINA
# ══════════════════════════════════════════════
st.set_page_config(
    page_title="Spotify Analytics",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ══════════════════════════════════════════════
# PALETA SPOTIFY
# ══════════════════════════════════════════════
GREEN       = "#1DB954"
GREEN_LIGHT = "#1ED760"
GREEN_DARK  = "#0D6E30"
BLACK       = "#121212"
CARD_BG     = "#1A1A1A"
BORDER      = "#282828"
GRAY        = "#535353"
LGRAY       = "#B3B3B3"
WHITE       = "#FFFFFF"
PALETTE     = [GREEN, GREEN_LIGHT, "#169C46", GREEN_DARK,
               "#25D366", "#2ECC71", "#27AE60", "#1ABC9C"]

LAYOUT_BASE = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color=WHITE,
    margin=dict(t=30, b=20, l=10, r=10),
    font=dict(size=13),
)
GRID    = dict(showgrid=True,  gridcolor=BORDER, gridwidth=1)
NO_GRID = dict(showgrid=False)

# ══════════════════════════════════════════════
# CSS
# ══════════════════════════════════════════════
st.markdown(f"""
<style>
  .stApp {{ background-color:{BLACK}; color:{WHITE}; }}

  section[data-testid="stSidebar"] {{
    background-color:#000;
    border-right:1px solid {BORDER};
  }}

  div[data-testid="stMetric"] {{
    background:linear-gradient(135deg,{CARD_BG},{BORDER});
    border:1px solid {GREEN};
    border-radius:14px;
    padding:18px 22px;
  }}
  div[data-testid="stMetric"] label  {{ color:{LGRAY} !important; font-size:12px !important; }}
  div[data-testid="stMetric"] div[data-testid="stMetricValue"] {{
    color:{GREEN} !important; font-size:26px !important; font-weight:700 !important;
  }}

  h1,h2,h3 {{ color:{WHITE} !important; }}
  h1 {{ letter-spacing:-1px; }}

  hr {{ border-color:{BORDER} !important; }}

  div[data-testid="stTabs"] button {{
    color:{LGRAY} !important; font-weight:600 !important; font-size:13px !important;
  }}
  div[data-testid="stTabs"] button[aria-selected="true"] {{
    color:{GREEN} !important;
    border-bottom:2px solid {GREEN} !important;
  }}

  ::-webkit-scrollbar {{ width:5px; }}
  ::-webkit-scrollbar-track {{ background:{BLACK}; }}
  ::-webkit-scrollbar-thumb {{ background:{GRAY}; border-radius:3px; }}
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════
# HELPER — barra horizontal padronizada
# ══════════════════════════════════════════════
def bar_h(df, x_col, y_col, text_fmt=",d", height=380, pad_pct=0.12):
    vmin = df[x_col].min()
    vmax = df[x_col].max()
    pad  = (vmax - vmin) * pad_pct if vmax != vmin else vmax * pad_pct

    fig = px.bar(
        df, x=x_col, y=y_col, orientation="h",
        color=x_col,
        color_continuous_scale=[GREEN_DARK, GREEN, GREEN_LIGHT],
        text=df[x_col],
    )
    fig.update_traces(
        texttemplate=f"%{{text:{text_fmt}}}",
        textposition="outside",
        textfont=dict(color=WHITE, size=12),
        marker_line_width=0,
        cliponaxis=False,
    )
    fig.update_layout(
        **LAYOUT_BASE,
        coloraxis_showscale=False,
        height=height,
        xaxis=dict(**GRID, range=[vmin * 0.98, vmax + pad]),
        yaxis=dict(**NO_GRID, tickfont=dict(size=12)),
    )
    return fig


def bar_v(df, x_col, y_col, text_fmt=",d", height=320, pad_pct=0.18):
    vmax = df[y_col].max()
    fig = px.bar(
        df, x=x_col, y=y_col,
        color=y_col,
        color_continuous_scale=[GREEN_DARK, GREEN, GREEN_LIGHT],
        text=df[y_col],
    )
    fig.update_traces(
        texttemplate=f"%{{text:{text_fmt}}}",
        textposition="outside",
        textfont=dict(color=WHITE, size=12),
        marker_line_width=0,
        cliponaxis=False,
    )
    fig.update_layout(
        **LAYOUT_BASE,
        coloraxis_showscale=False,
        height=height,
        xaxis=dict(**NO_GRID, tickfont=dict(size=12)),
        yaxis=dict(**GRID, range=[0, vmax * (1 + pad_pct)]),
    )
    return fig


# ══════════════════════════════════════════════
# DADOS
# ══════════════════════════════════════════════
@st.cache_data
def load_data():
    df = pd.read_csv(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "spotify_user_behavior_realistic_50000_rows.csv")
    )
    df["signup_date"]  = pd.to_datetime(df["signup_date"])
    df["signup_year"]  = df["signup_date"].dt.year
    df["signup_month"] = df["signup_date"].dt.to_period("M").astype(str)
    df["age_group"] = pd.cut(
        df["age"],
        bins=[15, 24, 34, 44, 54, 61],
        labels=["16–24", "25–34", "35–44", "45–54", "55–60"],
    )
    return df

df = load_data()

# ══════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════
with st.sidebar:
    st.markdown(
        f"""<div style='text-align:center;padding:10px 0 20px'>
          <span style='font-size:38px'>🎧</span>
          <h2 style='color:{GREEN};margin:6px 0 2px;letter-spacing:-0.5px'>Spotify Analytics</h2>
          <p style='color:{GRAY};font-size:12px;margin:0'>50 000 usuários · Dataset 2024</p>
        </div>""",
        unsafe_allow_html=True,
    )
    st.divider()

    paises      = sorted(df["country"].unique())
    paises_sel  = st.multiselect("🌍 Países",       paises,       default=paises[:5])
    planos      = sorted(df["subscription_type"].unique())
    planos_sel  = st.multiselect("💳 Plano",         planos,       default=planos)
    status_opts = sorted(df["subscription_status"].unique())
    status_sel  = st.multiselect("📶 Status",         status_opts,  default=status_opts)
    faixas      = ["16–24", "25–34", "35–44", "45–54", "55–60"]
    faixas_sel  = st.multiselect("👤 Faixa Etária",  faixas,       default=faixas)

    st.divider()
    st.caption("Filtre para explorar o dataset interativamente.")

# ══════════════════════════════════════════════
# FILTROS
# ══════════════════════════════════════════════
mask = (
    df["country"].isin(paises_sel)
    & df["subscription_type"].isin(planos_sel)
    & df["subscription_status"].isin(status_sel)
    & df["age_group"].astype(str).isin(faixas_sel)
)
dff = df[mask].copy()

# ══════════════════════════════════════════════
# CABEÇALHO
# ══════════════════════════════════════════════
st.markdown(
    f"""<div style='padding:24px 0 8px'>
      <h1 style='font-size:38px;margin-bottom:4px'>
        🎵 <span style='color:{GREEN}'>Spotify</span> User Analytics
      </h1>
      <p style='color:{LGRAY};font-size:14px;margin:0'>
        Comportamento, preferências e engajamento — tudo em um lugar só.
      </p>
    </div>""",
    unsafe_allow_html=True,
)
st.divider()

# ══════════════════════════════════════════════
# KPIs
# ══════════════════════════════════════════════
ativos     = dff[dff["subscription_status"] == "Active"]
premium    = dff[dff["subscription_type"] != "Free"]
nota_media = dff["music_suggestion_rating_1_to_5"].mean()
horas_med  = dff["avg_listening_hours_per_week"].mean()

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("👤 Usuários",      f"{len(dff):,}".replace(",", "."))
k2.metric("✅ Ativos",        f"{len(ativos):,}".replace(",", "."),
          delta=f"{len(ativos)/max(len(dff),1)*100:.1f}%")
k3.metric("💎 Premium",       f"{len(premium):,}".replace(",", "."))
k4.metric("⭐ Nota Média IA", f"{nota_media:.2f} / 5")
k5.metric("🎧 Horas/Semana",  f"{horas_med:.1f} h")

st.divider()

# ══════════════════════════════════════════════
# ABAS
# ══════════════════════════════════════════════
tab1, tab2, tab3, tab4 = st.tabs([
    "📊  Visão Geral",
    "🎵  Preferências Musicais",
    "📱  Dispositivos & Features",
    "📈  Engajamento & Retenção",
])

# ─────────────────────────────────────────────
# ABA 1 – VISÃO GERAL
# ─────────────────────────────────────────────
with tab1:

    # Linha 1: Pizza planos + Top países
    c1, c2 = st.columns([1, 1.5])

    with c1:
        st.subheader("📋 Distribuição de Planos")
        plan_c = dff["subscription_type"].value_counts().reset_index()
        plan_c.columns = ["Plano", "Usuários"]
        fig = px.pie(plan_c, names="Plano", values="Usuários",
                     color_discrete_sequence=PALETTE, hole=0.55)
        fig.update_traces(textinfo="percent+label", textfont=dict(color=WHITE, size=12))
        fig.update_layout(**LAYOUT_BASE, height=320,
                          legend=dict(font=dict(color=LGRAY, size=11)))
        st.plotly_chart(fig, width="stretch")

    with c2:
        st.subheader("🌍 Top 10 Países por Usuários")
        top_p = (dff["country"].value_counts().head(10)
                 .reset_index()
                 .rename(columns={"country":"País","count":"Usuários"})
                 .sort_values("Usuários"))
        st.plotly_chart(bar_h(top_p, "Usuários", "País", height=320), width="stretch")

    st.divider()

    # Linha 2: Crescimento mensal
    st.subheader("📅 Crescimento de Cadastros por Mês")
    monthly = (dff.groupby("signup_month").size()
               .reset_index(name="Cadastros").sort_values("signup_month"))
    fig3 = px.area(monthly, x="signup_month", y="Cadastros",
                   color_discrete_sequence=[GREEN])
    fig3.update_traces(fill="tozeroy", fillcolor="rgba(29,185,84,0.12)",
                       line=dict(color=GREEN, width=2))
    fig3.update_layout(**LAYOUT_BASE, height=260,
                       xaxis=dict(**NO_GRID, title="Mês", tickangle=-30,
                                  tickfont=dict(size=11)),
                       yaxis=dict(**GRID, title="Novos Usuários"))
    st.plotly_chart(fig3, width="stretch")

    st.divider()

    # Linha 3: Histograma de idades + Status donut
    c3, c4 = st.columns(2)

    with c3:
        st.subheader("🎂 Distribuição de Idades")
        fig4 = px.histogram(dff, x="age", nbins=30,
                            color_discrete_sequence=[GREEN])
        fig4.update_traces(marker_line_width=0)
        fig4.update_layout(**LAYOUT_BASE, height=280, bargap=0.04,
                           xaxis=dict(**NO_GRID, title="Idade"),
                           yaxis=dict(**GRID, title="Usuários"))
        st.plotly_chart(fig4, width="stretch")

    with c4:
        st.subheader("📶 Status de Assinatura")
        status_c = dff["subscription_status"].value_counts().reset_index()
        status_c.columns = ["Status", "Usuários"]
        fig_s = px.pie(status_c, names="Status", values="Usuários",
                       color_discrete_sequence=PALETTE, hole=0.6)
        fig_s.update_traces(textinfo="percent+label", textfont=dict(color=WHITE, size=12))
        fig_s.update_layout(**LAYOUT_BASE, height=280,
                            legend=dict(font=dict(color=LGRAY)))
        st.plotly_chart(fig_s, width="stretch")


# ─────────────────────────────────────────────
# ABA 2 – PREFERÊNCIAS MUSICAIS
# ─────────────────────────────────────────────
with tab2:

    # Ranking de gêneros (full width, horizontal)
    st.subheader("🎶 Ranking de Gêneros Favoritos")
    st.caption("Quantidade de usuários que elegeram cada gênero como favorito — ordenado do menor ao maior")
    genre_c = (dff["favorite_genre"].value_counts()
               .reset_index()
               .rename(columns={"favorite_genre":"Gênero","count":"Usuários"})
               .sort_values("Usuários"))
    st.plotly_chart(bar_h(genre_c, "Usuários", "Gênero", height=400), width="stretch")

    st.divider()

    # Nota média + Horas por gênero (lado a lado)
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("⭐ Nota Média das Sugestões")
        st.caption("Avaliação de 1–5 por gênero favorito — escala real para evidenciar diferenças")
        nota_g = (dff.groupby("favorite_genre")["music_suggestion_rating_1_to_5"]
                  .mean().reset_index()
                  .rename(columns={"favorite_genre":"Gênero",
                                   "music_suggestion_rating_1_to_5":"Nota"})
                  .sort_values("Nota"))
        vmin = nota_g["Nota"].min() - 0.08
        vmax = nota_g["Nota"].max() + 0.15
        fig6 = bar_h(nota_g, "Nota", "Gênero", text_fmt=".2f", pad_pct=0.15)
        fig6.update_layout(xaxis=dict(**GRID, range=[vmin, vmax]))
        st.plotly_chart(fig6, width="stretch")

    with c2:
        st.subheader("🎧 Horas de Escuta Semanal")
        st.caption("Média de horas ouvidas por semana conforme gênero favorito")
        horas_g = (dff.groupby("favorite_genre")["avg_listening_hours_per_week"]
                   .mean().reset_index()
                   .rename(columns={"favorite_genre":"Gênero",
                                    "avg_listening_hours_per_week":"Horas/Semana"})
                   .sort_values("Horas/Semana"))
        h_min = horas_g["Horas/Semana"].min() - 0.1
        h_max = horas_g["Horas/Semana"].max() + 0.4
        fig7 = bar_h(horas_g, "Horas/Semana", "Gênero", text_fmt=".1f", pad_pct=0.15)
        fig7.update_layout(xaxis=dict(**GRID, range=[h_min, h_max]))
        st.plotly_chart(fig7, width="stretch")

    st.divider()

    # Skips por gênero (full width)
    st.subheader("⏭️ Skips por Dia por Gênero")
    st.caption("Gêneros com mais skips indicam menor satisfação com as sugestões da IA")
    skips_g = (dff.groupby("favorite_genre")["avg_skips_per_day"]
               .mean().reset_index()
               .rename(columns={"favorite_genre":"Gênero","avg_skips_per_day":"Skips/Dia"})
               .sort_values("Skips/Dia"))
    st.plotly_chart(bar_h(skips_g, "Skips/Dia", "Gênero", text_fmt=".1f", height=400), width="stretch")


# ─────────────────────────────────────────────
# ABA 3 – DISPOSITIVOS & FEATURES
# ─────────────────────────────────────────────
with tab3:

    # Dispositivos + Features curtidas
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("📱 Dispositivo Principal")
        st.caption("Por qual dispositivo os usuários mais acessam o Spotify")
        dev_c = (dff["primary_device"].value_counts()
                 .reset_index()
                 .rename(columns={"primary_device":"Dispositivo","count":"Usuários"})
                 .sort_values("Usuários"))
        st.plotly_chart(bar_h(dev_c, "Usuários", "Dispositivo"), width="stretch")

    with c2:
        st.subheader("❤️ Features Mais Apreciadas")
        st.caption("O que os usuários mais valorizam dentro do app")
        feat_c = (dff["most_liked_feature"].value_counts()
                  .reset_index()
                  .rename(columns={"most_liked_feature":"Feature","count":"Usuários"})
                  .sort_values("Usuários"))
        st.plotly_chart(bar_h(feat_c, "Usuários", "Feature"), width="stretch")

    st.divider()

    # Treemap features futuras
    st.subheader("🚀 Features Desejadas para o Futuro")
    st.caption("O que os usuários mais querem ver implementado — tamanho proporcional aos votos")
    fut_c = (dff["desired_future_feature"].value_counts()
             .reset_index()
             .rename(columns={"desired_future_feature":"Feature","count":"Votos"}))
    fig10 = px.treemap(fut_c, path=["Feature"], values="Votos",
                       color="Votos",
                       color_continuous_scale=[GREEN_DARK, GREEN, GREEN_LIGHT])
    fig10.update_traces(textfont=dict(size=14, color=WHITE))
    fig10.update_layout(**LAYOUT_BASE, height=360, coloraxis_showscale=False)
    st.plotly_chart(fig10, width="stretch")

    st.divider()

    # Heatmap Dispositivo × Plano
    st.subheader("🔀 Dispositivo × Tipo de Plano")
    st.caption("Cruzamento: quantos usuários de cada dispositivo têm cada tipo de plano")
    heat_df = (dff.groupby(["primary_device","subscription_type"])
               .size().reset_index(name="Usuários"))
    heat_pivot = (heat_df.pivot(index="primary_device",
                                columns="subscription_type",
                                values="Usuários").fillna(0))
    fig_h = go.Figure(go.Heatmap(
        z=heat_pivot.values,
        x=heat_pivot.columns.tolist(),
        y=heat_pivot.index.tolist(),
        colorscale=[[0,"#1A1A1A"],[0.5, GREEN_DARK],[1, GREEN]],
        text=heat_pivot.values.astype(int),
        texttemplate="%{text:,}",
        textfont=dict(color=WHITE, size=12),
        hoverongaps=False,
    ))
    fig_h.update_layout(**LAYOUT_BASE, height=280,
                        xaxis=dict(**NO_GRID),
                        yaxis=dict(**NO_GRID))
    st.plotly_chart(fig_h, width="stretch")


# ─────────────────────────────────────────────
# ABA 4 – ENGAJAMENTO & RETENÇÃO
# ─────────────────────────────────────────────
with tab4:

    # Horas por faixa etária + Conversão de anúncios
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("🎧 Horas de Escuta por Faixa Etária")
        st.caption("Qual geração ouve mais música por semana")
        horas_age = (dff.groupby("age_group", observed=True)["avg_listening_hours_per_week"]
                     .mean().reset_index()
                     .rename(columns={"age_group":"Faixa Etária",
                                      "avg_listening_hours_per_week":"Horas/Semana"}))
        fig11 = bar_v(horas_age, "Faixa Etária", "Horas/Semana", text_fmt=".1f")
        fig11.update_layout(xaxis=dict(**NO_GRID, title="Faixa Etária"),
                            yaxis=dict(**GRID, title="Horas/Semana"))
        st.plotly_chart(fig11, width="stretch")

    with c2:
        st.subheader("🔄 Conversão de Anúncios por Plano")
        st.caption("% de usuários convertidos para assinatura via anúncio")
        conv = (dff.groupby("subscription_type")["ad_conversion_to_subscription"]
                .apply(lambda x: (x == "Yes").mean() * 100)
                .reset_index()
                .rename(columns={"subscription_type":"Plano",
                                 "ad_conversion_to_subscription":"Conversão (%)"}))
        fig12 = bar_v(conv, "Plano", "Conversão (%)", text_fmt=".1f")
        fig12.update_layout(xaxis=dict(**NO_GRID, title="Tipo de Plano"),
                            yaxis=dict(**GRID, title="Taxa (%)"))
        st.plotly_chart(fig12, width="stretch")

    st.divider()

    # Skips por faixa etária + Box meses inativos
    c3, c4 = st.columns(2)

    with c3:
        st.subheader("⏭️ Skips por Dia × Faixa Etária")
        st.caption("Jovens pulam mais músicas? Veja a comparação por geração")
        skips_age = (dff.groupby("age_group", observed=True)["avg_skips_per_day"]
                     .mean().reset_index()
                     .rename(columns={"age_group":"Faixa Etária",
                                      "avg_skips_per_day":"Skips/Dia"}))
        fig13 = bar_v(skips_age, "Faixa Etária", "Skips/Dia", text_fmt=".1f")
        fig13.update_layout(xaxis=dict(**NO_GRID, title="Faixa Etária"),
                            yaxis=dict(**GRID, title="Skips/Dia"))
        st.plotly_chart(fig13, width="stretch")

    with c4:
        st.subheader("😴 Meses Inativos por Status")
        st.caption("Distribuição do tempo sem usar o app — por situação da conta")
        fig14 = px.box(dff, x="subscription_status", y="months_inactive",
                       color="subscription_status",
                       color_discrete_sequence=PALETTE, points=False)
        fig14.update_layout(**LAYOUT_BASE, height=300, showlegend=False,
                            xaxis=dict(**NO_GRID, title="Status"),
                            yaxis=dict(**GRID, title="Meses Inativo"))
        st.plotly_chart(fig14, width="stretch")

    st.divider()

    # Scatter horas × playlists
    st.subheader("🔗 Horas de Escuta × Playlists Criadas")
    st.caption("Usuários que ouvem mais música também criam mais playlists?")
    sample = dff.sample(min(3000, len(dff)), random_state=42)
    fig15 = px.scatter(
        sample,
        x="avg_listening_hours_per_week",
        y="playlists_created",
        color="subscription_type",
        color_discrete_sequence=PALETTE,
        opacity=0.45,
        labels={
            "avg_listening_hours_per_week": "Horas/Semana",
            "playlists_created": "Playlists Criadas",
            "subscription_type": "Plano",
        },
    )
    fig15.update_traces(marker=dict(size=5))
    fig15.update_layout(**LAYOUT_BASE, height=320,
                        xaxis=dict(**GRID, title="Horas/Semana"),
                        yaxis=dict(**GRID, title="Playlists Criadas"),
                        legend=dict(font=dict(color=LGRAY),
                                    bgcolor="rgba(0,0,0,0)"))
    st.plotly_chart(fig15, width="stretch")


# ══════════════════════════════════════════════
# RODAPÉ
# ══════════════════════════════════════════════
st.divider()
st.markdown(
    f"""<div style='text-align:center;color:{GRAY};font-size:13px;padding:10px 0'>
      Feito com ❤️ e <span style='color:{GREEN}'>Streamlit</span> ·
      Dataset com 50 000 usuários simulados
    </div>""",
    unsafe_allow_html=True,
)