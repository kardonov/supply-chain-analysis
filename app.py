import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
from mpl_toolkits.mplot3d import Axes3D
import time
import warnings
warnings.filterwarnings('ignore')

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Supply Chain Analytics",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #0f1117; }
    .stApp { background-color: #0f1117; }
    section[data-testid="stSidebar"] { background-color: #1a1d2e; }
    .metric-card {
        background: linear-gradient(135deg, #1e2235, #252a3d);
        border: 1px solid #3a4060;
        border-radius: 12px;
        padding: 16px 20px;
        text-align: center;
    }
    .metric-value { font-size: 2rem; font-weight: 700; color: #7c84f8; }
    .metric-label { font-size: 0.8rem; color: #8b92a8; margin-top: 4px; text-transform: uppercase; letter-spacing: 1px; }
    .section-header {
        background: linear-gradient(90deg, #7c84f8, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 1.4rem;
        font-weight: 700;
        margin-bottom: 8px;
    }
    .stSelectbox > div > div { background-color: #1e2235 !important; }
    h1, h2, h3 { color: #e2e8f0 !important; }
    p, label { color: #8b92a8 !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# MATPLOTLIB DARK THEME
# ─────────────────────────────────────────────
plt.rcParams.update({
    'figure.facecolor': '#13162a',
    'axes.facecolor': '#13162a',
    'axes.edgecolor': '#3a4060',
    'axes.labelcolor': '#c0c8d8',
    'xtick.color': '#8b92a8',
    'ytick.color': '#8b92a8',
    'text.color': '#c0c8d8',
    'grid.color': '#2a3050',
    'grid.alpha': 0.5,
    'legend.facecolor': '#1a1d2e',
    'legend.edgecolor': '#3a4060',
    'legend.labelcolor': '#c0c8d8',
    'figure.dpi': 120,
})

PALETTE = ['#7c84f8', '#f87171', '#34d399', '#fbbf24', '#a78bfa', '#38bdf8', '#fb923c', '#f472b6']
ACCENT  = '#7c84f8'

# ─────────────────────────────────────────────
# LOAD DATA
# ─────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("supply_chain_dataset_1000.csv")
    return df

df = load_data()
numeric_cols = df.select_dtypes(include='number').columns.tolist()
cat_cols     = df.select_dtypes(include='object').columns.tolist()

# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 📦 Supply Chain Analytics")
    st.markdown("---")
    viz_type = st.selectbox("🎯 Pilih Visualisasi", [
        "📊 Overview Dashboard",
        "📈 Bar Chart",
        "📉 Histogram",
        "🔵 Scatter Plot",
        "🥧 Pie Chart",
        "📦 Box Plot",
        "🌡️ Heatmap Korelasi",
        "🌐 3D Plot",
        "⚡ Live Plot",
    ])
    st.markdown("---")
    st.markdown("**Filter Data**")
    product_filter = st.multiselect("Product Type", df['Product type'].unique(), default=df['Product type'].unique())
    location_filter = st.multiselect("Location", df['Location'].unique(), default=df['Location'].unique())
    st.markdown("---")
    st.caption(f"🗂 Dataset: **{len(df):,}** baris · **{len(df.columns)}** kolom")

filtered_df = df[df['Product type'].isin(product_filter) & df['Location'].isin(location_filter)]

# ─────────────────────────────────────────────
# TITLE BAR
# ─────────────────────────────────────────────
st.markdown(f"<h1 style='color:#e2e8f0;'>📦 Supply Chain Data Visualization</h1>", unsafe_allow_html=True)
st.markdown(f"<p style='color:#8b92a8; margin-top:-12px;'>Analisis statistik deskriptif · {len(filtered_df):,} records dipilih dari {len(df):,} total</p>", unsafe_allow_html=True)
st.markdown("---")

# ─────────────────────────────────────────────
# METRIC CARDS
# ─────────────────────────────────────────────
m1, m2, m3, m4 = st.columns(4)
with m1:
    st.markdown(f'<div class="metric-card"><div class="metric-value">{filtered_df["Revenue generated"].mean():,.0f}</div><div class="metric-label">Avg Revenue</div></div>', unsafe_allow_html=True)
with m2:
    st.markdown(f'<div class="metric-card"><div class="metric-value">{filtered_df["Number of products sold"].sum():,}</div><div class="metric-label">Total Products Sold</div></div>', unsafe_allow_html=True)
with m3:
    st.markdown(f'<div class="metric-card"><div class="metric-value">{filtered_df["Defect rates"].mean():.1f}%</div><div class="metric-label">Avg Defect Rate</div></div>', unsafe_allow_html=True)
with m4:
    st.markdown(f'<div class="metric-card"><div class="metric-value">{filtered_df["Costs"].mean():,.0f}</div><div class="metric-label">Avg Cost</div></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════
# 1. OVERVIEW DASHBOARD
# ═══════════════════════════════════════════════
if viz_type == "📊 Overview Dashboard":
    st.markdown('<p class="section-header">📊 Overview Dashboard — Statistik Deskriptif</p>', unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["📋 Ringkasan Statistik", "📊 Multi-Chart Overview"])

    with tab1:
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("**Statistik Deskriptif Numerik**")
            st.dataframe(filtered_df[numeric_cols].describe().T.style.background_gradient(cmap='Blues', axis=1), use_container_width=True)
        with col_b:
            st.markdown("**Distribusi Kolom Kategorikal**")
            for c in cat_cols[:4]:
                st.markdown(f"*{c}*")
                vc = filtered_df[c].value_counts()
                st.bar_chart(vc)

    with tab2:
        fig, axes = plt.subplots(2, 3, figsize=(16, 9))
        fig.suptitle("Supply Chain — Ringkasan Visual", color='#e2e8f0', fontsize=15, fontweight='bold', y=1.01)
        axes = axes.flatten()

        # Revenue by product type
        rev = filtered_df.groupby('Product type')['Revenue generated'].sum().sort_values(ascending=False)
        axes[0].bar(rev.index, rev.values, color=PALETTE[:len(rev)], edgecolor='none')
        axes[0].set_title("Total Revenue by Product", fontsize=10)
        axes[0].set_ylabel("Revenue")
        axes[0].tick_params(axis='x', rotation=20)

        # Histogram costs
        axes[1].hist(filtered_df['Costs'], bins=25, color=PALETTE[1], edgecolor='none', alpha=0.85)
        axes[1].set_title("Distribusi Biaya (Costs)", fontsize=10)
        axes[1].set_xlabel("Costs")

        # Pie transportation mode
        tm = filtered_df['Transportation modes'].value_counts()
        axes[2].pie(tm.values, labels=tm.index, colors=PALETTE[:len(tm)], autopct='%1.1f%%', startangle=140)
        axes[2].set_title("Transportation Modes", fontsize=10)

        # Box plot defect rates
        groups = [filtered_df[filtered_df['Product type']==p]['Defect rates'].values for p in filtered_df['Product type'].unique()]
        bp = axes[3].boxplot(groups, patch_artist=True, medianprops=dict(color='white', linewidth=2))
        for patch, color in zip(bp['boxes'], PALETTE):
            patch.set_facecolor(color)
            patch.set_alpha(0.8)
        axes[3].set_xticklabels(filtered_df['Product type'].unique(), rotation=20, fontsize=8)
        axes[3].set_title("Defect Rates per Product", fontsize=10)

        # Scatter Price vs Revenue
        axes[4].scatter(filtered_df['Price'], filtered_df['Revenue generated'],
                        c=filtered_df['Defect rates'], cmap='plasma', alpha=0.5, s=15)
        axes[4].set_xlabel("Price")
        axes[4].set_ylabel("Revenue")
        axes[4].set_title("Price vs Revenue", fontsize=10)

        # Heatmap mini
        corr = filtered_df[['Price','Revenue generated','Stock levels','Shipping costs','Defect rates','Costs']].corr()
        im = axes[5].imshow(corr.values, cmap='coolwarm', aspect='auto', vmin=-1, vmax=1)
        axes[5].set_xticks(range(len(corr.columns)))
        axes[5].set_yticks(range(len(corr.columns)))
        axes[5].set_xticklabels(corr.columns, rotation=45, ha='right', fontsize=7)
        axes[5].set_yticklabels(corr.columns, fontsize=7)
        axes[5].set_title("Korelasi Heatmap", fontsize=10)
        plt.colorbar(im, ax=axes[5], shrink=0.8)

        plt.tight_layout()
        st.pyplot(fig)

# ═══════════════════════════════════════════════
# 2. BAR CHART
# ═══════════════════════════════════════════════
elif viz_type == "📈 Bar Chart":
    st.markdown('<p class="section-header">📈 Bar Chart</p>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 3])
    with col1:
        cat_col  = st.selectbox("Kategori (X)", cat_cols, index=0)
        num_col  = st.selectbox("Nilai (Y)", numeric_cols, index=5)
        agg_func = st.radio("Agregasi", ["mean", "sum", "median", "count"])
        orient   = st.radio("Orientasi", ["Vertikal", "Horizontal"])
        show_err = st.checkbox("Tampilkan Error Bar", True)

    with col2:
        if agg_func == "count":
            grouped = filtered_df.groupby(cat_col)[num_col].count()
        elif agg_func == "sum":
            grouped = filtered_df.groupby(cat_col)[num_col].sum()
        elif agg_func == "median":
            grouped = filtered_df.groupby(cat_col)[num_col].median()
        else:
            grouped = filtered_df.groupby(cat_col)[num_col].mean()

        std_vals = filtered_df.groupby(cat_col)[num_col].std() if show_err else None

        fig, ax = plt.subplots(figsize=(10, 5))
        x_pos = np.arange(len(grouped))
        colors = PALETTE[:len(grouped)]

        if orient == "Vertikal":
            bars = ax.bar(x_pos, grouped.values, color=colors, edgecolor='none', alpha=0.85,
                          yerr=std_vals.values if show_err else None,
                          error_kw=dict(ecolor='#ffffff60', capsize=5, linewidth=1.5))
            ax.set_xticks(x_pos)
            ax.set_xticklabels(grouped.index, rotation=20)
            ax.set_ylabel(f"{agg_func.capitalize()} of {num_col}")
            for bar in bars:
                h = bar.get_height()
                ax.text(bar.get_x()+bar.get_width()/2, h*1.01, f'{h:,.0f}', ha='center', va='bottom', fontsize=8, color='#c0c8d8')
        else:
            bars = ax.barh(x_pos, grouped.values, color=colors, edgecolor='none', alpha=0.85,
                           xerr=std_vals.values if show_err else None,
                           error_kw=dict(ecolor='#ffffff60', capsize=5, linewidth=1.5))
            ax.set_yticks(x_pos)
            ax.set_yticklabels(grouped.index)
            ax.set_xlabel(f"{agg_func.capitalize()} of {num_col}")

        ax.set_title(f"{agg_func.capitalize()} of {num_col} by {cat_col}", fontsize=13, fontweight='bold')
        ax.grid(axis='y' if orient == "Vertikal" else 'x', alpha=0.3)
        st.pyplot(fig)

    # Grouped bar
    st.markdown("#### 📊 Grouped Bar Chart — Revenue by Product & Customer Demographics")
    fig2, ax2 = plt.subplots(figsize=(12, 5))
    pivot = filtered_df.groupby(['Product type', 'Customer demographics'])['Revenue generated'].mean().unstack()
    x = np.arange(len(pivot.index))
    w = 0.25
    for i, (col, color) in enumerate(zip(pivot.columns, PALETTE)):
        ax2.bar(x + i*w - w, pivot[col].values, w, label=col, color=color, alpha=0.85)
    ax2.set_xticks(x)
    ax2.set_xticklabels(pivot.index, rotation=20)
    ax2.set_ylabel("Avg Revenue")
    ax2.legend()
    ax2.set_title("Rata-rata Revenue per Product Type & Customer Demographics")
    ax2.grid(axis='y', alpha=0.3)
    st.pyplot(fig2)

# ═══════════════════════════════════════════════
# 3. HISTOGRAM
# ═══════════════════════════════════════════════
elif viz_type == "📉 Histogram":
    st.markdown('<p class="section-header">📉 Histogram — Distribusi Frekuensi</p>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 3])
    with col1:
        hist_col = st.selectbox("Kolom", numeric_cols, index=0)
        bins     = st.slider("Jumlah Bins", 10, 80, 30)
        show_kde = st.checkbox("Tampilkan KDE", True)
        show_norm = st.checkbox("Tampilkan Normal Fit", False)
        by_group  = st.checkbox("Kelompokkan by Product Type", False)

    with col2:
        fig, ax = plt.subplots(figsize=(10, 5))
        if by_group:
            for i, (ptype, grp) in enumerate(filtered_df.groupby('Product type')):
                vals = grp[hist_col].dropna()
                ax.hist(vals, bins=bins, alpha=0.55, color=PALETTE[i], label=ptype, edgecolor='none')
            ax.legend()
        else:
            vals = filtered_df[hist_col].dropna()
            ax.hist(vals, bins=bins, color=PALETTE[0], alpha=0.75, edgecolor='none', label='Frekuensi')
            if show_kde:
                ax2_twin = ax.twinx()
                sns.kdeplot(data=vals, ax=ax2_twin, color=PALETTE[2], linewidth=2.5, label='KDE')
                ax2_twin.set_ylabel("Density", color=PALETTE[2])
                ax2_twin.tick_params(axis='y', labelcolor=PALETTE[2])
                ax2_twin.grid(False)
            if show_norm:
                from scipy import stats
                mu, sigma = vals.mean(), vals.std()
                x_range = np.linspace(vals.min(), vals.max(), 200)
                if show_kde:
                    ax2_twin.plot(x_range, stats.norm.pdf(x_range, mu, sigma), '--', color=PALETTE[3], linewidth=2, label='Normal Fit')
                    ax2_twin.legend(loc='upper right')
            # Vertical lines
            ax.axvline(vals.mean(),   color=PALETTE[1], linewidth=2, linestyle='--', label=f'Mean: {vals.mean():.1f}')
            ax.axvline(vals.median(), color=PALETTE[2], linewidth=2, linestyle='-.', label=f'Median: {vals.median():.1f}')
            ax.legend(loc='upper left')

        ax.set_xlabel(hist_col, fontsize=11)
        ax.set_ylabel("Frekuensi", fontsize=11)
        ax.set_title(f"Distribusi {hist_col}", fontsize=13, fontweight='bold')
        ax.grid(alpha=0.3)
        st.pyplot(fig)

    # Stats summary
    st.markdown("#### 📋 Statistik Ringkas")
    col_s1, col_s2, col_s3, col_s4, col_s5 = st.columns(5)
    v = filtered_df[hist_col]
    for col, label, val in zip([col_s1,col_s2,col_s3,col_s4,col_s5],
                                 ["Mean","Median","Std Dev","Skewness","Kurtosis"],
                                 [v.mean(), v.median(), v.std(), v.skew(), v.kurt()]):
        col.metric(label, f"{val:.2f}")

# ═══════════════════════════════════════════════
# 4. SCATTER PLOT
# ═══════════════════════════════════════════════
elif viz_type == "🔵 Scatter Plot":
    st.markdown('<p class="section-header">🔵 Scatter Plot — Hubungan Antar Variabel</p>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 3])
    with col1:
        x_col   = st.selectbox("Sumbu X", numeric_cols, index=0)
        y_col   = st.selectbox("Sumbu Y", numeric_cols, index=5)
        color_by = st.selectbox("Warna by", ['None'] + cat_cols, index=1)
        size_col = st.selectbox("Ukuran by", ['None'] + numeric_cols, index=0)
        show_reg = st.checkbox("Regression Line", True)
        alpha_val = st.slider("Transparansi", 0.1, 1.0, 0.6)

    with col2:
        fig, ax = plt.subplots(figsize=(10, 6))
        if color_by != 'None':
            groups = filtered_df[color_by].unique()
            for i, g in enumerate(groups):
                subset = filtered_df[filtered_df[color_by] == g]
                sz = (subset[size_col] / subset[size_col].max() * 100 + 10) if size_col != 'None' else 30
                ax.scatter(subset[x_col], subset[y_col], c=PALETTE[i % len(PALETTE)],
                           s=sz, alpha=alpha_val, label=g, edgecolors='none')
            ax.legend(title=color_by)
        else:
            sz = (filtered_df[size_col] / filtered_df[size_col].max() * 100 + 10) if size_col != 'None' else 30
            scatter = ax.scatter(filtered_df[x_col], filtered_df[y_col],
                                 c=filtered_df[x_col], cmap='viridis',
                                 s=sz, alpha=alpha_val, edgecolors='none')
            plt.colorbar(scatter, ax=ax, label=x_col)

        if show_reg:
            from numpy.polynomial.polynomial import polyfit
            x_vals = filtered_df[x_col].dropna()
            y_vals = filtered_df[y_col].dropna()
            idx = x_vals.index.intersection(y_vals.index)
            coef = np.polyfit(x_vals[idx], y_vals[idx], 1)
            x_line = np.linspace(x_vals.min(), x_vals.max(), 200)
            ax.plot(x_line, np.polyval(coef, x_line), color=PALETTE[1], linewidth=2.5,
                    linestyle='--', label=f'Reg Line (slope={coef[0]:.3f})')
            ax.legend()

        corr_val = filtered_df[x_col].corr(filtered_df[y_col])
        ax.set_xlabel(x_col, fontsize=11)
        ax.set_ylabel(y_col, fontsize=11)
        ax.set_title(f"{x_col} vs {y_col}  |  Pearson r = {corr_val:.3f}", fontsize=13, fontweight='bold')
        ax.grid(alpha=0.3)
        st.pyplot(fig)

    st.markdown("#### 🔁 Scatter Matrix (Pair Plot)")
    cols_to_plot = st.multiselect("Pilih kolom untuk pair plot", numeric_cols,
                                   default=['Price','Revenue generated','Costs','Defect rates'])
    if len(cols_to_plot) >= 2:
        fig2 = plt.figure(figsize=(10, 8))
        g = sns.pairplot(filtered_df[cols_to_plot + ['Product type']].dropna(),
                         hue='Product type', palette=PALETTE[:5], plot_kws=dict(alpha=0.4, s=10),
                         diag_kind='kde')
        for ax_ in g.axes.flatten():
            ax_.set_facecolor('#13162a')
            ax_.figure.set_facecolor('#13162a')
        st.pyplot(g.fig)

# ═══════════════════════════════════════════════
# 5. PIE CHART
# ═══════════════════════════════════════════════
elif viz_type == "🥧 Pie Chart":
    st.markdown('<p class="section-header">🥧 Pie Chart — Proporsi & Komposisi</p>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 3])
    with col1:
        pie_col  = st.selectbox("Kolom Kategori", cat_cols, index=0)
        val_col  = st.selectbox("Nilai Agregasi", ['count'] + numeric_cols, index=0)
        agg_pie  = st.radio("Fungsi Agregasi", ["count","sum","mean"]) if val_col != 'count' else 'count'
        style    = st.radio("Gaya", ["Pie", "Donut"])
        explode  = st.checkbox("Explode Slice Terbesar", True)

    with col2:
        if val_col == 'count' or agg_pie == 'count':
            data = filtered_df[pie_col].value_counts()
        elif agg_pie == 'sum':
            data = filtered_df.groupby(pie_col)[val_col].sum()
        else:
            data = filtered_df.groupby(pie_col)[val_col].mean()

        fig, axes = plt.subplots(1, 2, figsize=(12, 6))

        # Main Pie/Donut
        exp_vals = [0.06 if i == data.values.argmax() and explode else 0 for i in range(len(data))]
        wedge_props = dict(linewidth=1.5, edgecolor='#13162a')
        patches, texts, autos = axes[0].pie(
            data.values,
            labels=data.index,
            colors=PALETTE[:len(data)],
            autopct='%1.1f%%',
            startangle=140,
            explode=exp_vals,
            wedgeprops=wedge_props,
            pctdistance=0.75,
        )
        for t in texts: t.set_fontsize(9)
        for a in autos: a.set_fontsize(8); a.set_color('white')
        if style == "Donut":
            centre = plt.Circle((0, 0), 0.5, fc='#13162a')
            axes[0].add_patch(centre)
            total = data.sum()
            axes[0].text(0, 0, f'Total\n{total:,.0f}', ha='center', va='center',
                         fontsize=10, color='#e2e8f0', fontweight='bold')
        axes[0].set_title(f"Distribusi {pie_col}", fontsize=12, fontweight='bold')

        # Bar untuk perbandingan
        colors = PALETTE[:len(data)]
        bars = axes[1].barh(data.index, data.values, color=colors, alpha=0.85, edgecolor='none')
        for bar, val in zip(bars, data.values):
            axes[1].text(val * 1.01, bar.get_y() + bar.get_height()/2,
                         f'{val:,.0f} ({val/data.sum()*100:.1f}%)',
                         va='center', fontsize=8, color='#c0c8d8')
        axes[1].set_xlabel("Nilai")
        axes[1].set_title(f"Perbandingan {pie_col}", fontsize=12, fontweight='bold')
        axes[1].grid(axis='x', alpha=0.3)
        axes[1].invert_yaxis()

        plt.tight_layout()
        st.pyplot(fig)

# ═══════════════════════════════════════════════
# 6. BOX PLOT
# ═══════════════════════════════════════════════
elif viz_type == "📦 Box Plot":
    st.markdown('<p class="section-header">📦 Box Plot — Distribusi & Outlier</p>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 3])
    with col1:
        y_box    = st.selectbox("Variabel Numerik", numeric_cols, index=5)
        x_box    = st.selectbox("Kelompokkan by", cat_cols, index=0)
        hue_box  = st.selectbox("Hue (opsional)", ['None'] + cat_cols, index=0)
        show_vio = st.checkbox("Overlay Violin Plot", False)
        show_swarm = st.checkbox("Overlay Swarm Plot", False)

    with col2:
        fig, ax = plt.subplots(figsize=(11, 6))
        hue_val = None if hue_box == 'None' else hue_box
        palette = {k: v for k, v in zip(filtered_df[x_box].unique(), PALETTE)}

        if show_vio:
            sns.violinplot(data=filtered_df, x=x_box, y=y_box, hue=hue_val,
                           palette=palette if hue_val is None else None,
                           ax=ax, alpha=0.4, inner=None, linewidth=0)
        if show_swarm:
            sns.swarmplot(data=filtered_df.sample(min(200, len(filtered_df))),
                          x=x_box, y=y_box, hue=hue_val,
                          palette='Set2', ax=ax, size=3, alpha=0.6)

        bp = sns.boxplot(data=filtered_df, x=x_box, y=y_box, hue=hue_val,
                         palette=palette if hue_val is None else 'Set2',
                         ax=ax, linewidth=1.5, fliersize=3,
                         boxprops=dict(alpha=0.75))
        ax.set_title(f"Distribusi {y_box} by {x_box}", fontsize=13, fontweight='bold')
        ax.set_xlabel(x_box)
        ax.set_ylabel(y_box)
        ax.grid(axis='y', alpha=0.3)
        plt.xticks(rotation=15)
        st.pyplot(fig)

    # Stats table
    st.markdown("#### 📋 Statistik per Kelompok")
    stats_df = filtered_df.groupby(x_box)[y_box].agg(['mean','median','std','min','max',
        lambda x: x.quantile(0.25), lambda x: x.quantile(0.75)])
    stats_df.columns = ['Mean','Median','Std','Min','Max','Q1','Q3']
    st.dataframe(stats_df.style.background_gradient(cmap='Blues', axis=0), use_container_width=True)

# ═══════════════════════════════════════════════
# 7. HEATMAP
# ═══════════════════════════════════════════════
elif viz_type == "🌡️ Heatmap Korelasi":
    st.markdown('<p class="section-header">🌡️ Heatmap Korelasi</p>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 3])
    with col1:
        sel_cols  = st.multiselect("Pilih Kolom", numeric_cols,
                                    default=['Price','Revenue generated','Stock levels',
                                             'Shipping costs','Defect rates','Costs',
                                             'Production volumes','Manufacturing costs'])
        corr_meth = st.radio("Metode Korelasi", ["pearson","spearman","kendall"])
        annot     = st.checkbox("Tampilkan Nilai Korelasi", True)
        cmap_opt  = st.selectbox("Color Map", ['coolwarm','RdYlGn','viridis','plasma','YlOrRd'])
        show_cluster = st.checkbox("Clustermap", False)

    with col2:
        corr = filtered_df[sel_cols].corr(method=corr_meth)

        if show_cluster:
            g = sns.clustermap(corr, cmap=cmap_opt, annot=annot, fmt='.2f',
                               figsize=(10, 9), linewidths=0.5,
                               linecolor='#13162a',
                               annot_kws={"size": 8},
                               cbar_kws={'shrink': 0.5})
            g.fig.set_facecolor('#13162a')
            st.pyplot(g.fig)
        else:
            mask = np.triu(np.ones_like(corr, dtype=bool))
            fig, ax = plt.subplots(figsize=(11, 8))
            sns.heatmap(corr, mask=mask, cmap=cmap_opt, annot=annot, fmt='.2f',
                        center=0, vmin=-1, vmax=1, square=True, linewidths=0.5,
                        linecolor='#0f1117', ax=ax,
                        annot_kws={"size": 9, "color": "#e2e8f0"},
                        cbar_kws={'shrink': 0.7})
            ax.set_title(f"Heatmap Korelasi ({corr_meth.capitalize()})", fontsize=13, fontweight='bold')
            plt.xticks(rotation=35, ha='right')
            plt.yticks(rotation=0)
            st.pyplot(fig)

    # Top correlations
    st.markdown("#### 🔝 Pasangan Korelasi Tertinggi")
    corr_pairs = corr.where(~np.tril(np.ones(corr.shape)).astype(bool)).stack().reset_index()
    corr_pairs.columns = ['Variable 1', 'Variable 2', 'Correlation']
    corr_pairs['|Correlation|'] = corr_pairs['Correlation'].abs()
    corr_pairs = corr_pairs.sort_values('|Correlation|', ascending=False).head(10)
    st.dataframe(corr_pairs.drop('|Correlation|',axis=1).style.background_gradient(
        subset=['Correlation'], cmap='RdYlGn', vmin=-1, vmax=1), use_container_width=True)

# ═══════════════════════════════════════════════
# 8. 3D PLOT
# ═══════════════════════════════════════════════
elif viz_type == "🌐 3D Plot":
    st.markdown('<p class="section-header">🌐 3D Plot — Visualisasi Tiga Dimensi</p>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 3])
    with col1:
        x3  = st.selectbox("Sumbu X", numeric_cols, index=0)
        y3  = st.selectbox("Sumbu Y", numeric_cols, index=5)
        z3  = st.selectbox("Sumbu Z", numeric_cols, index=11)
        c3  = st.selectbox("Warna", numeric_cols + ['Product type'], index=len(numeric_cols))
        plot_type = st.radio("Tipe 3D", ["Scatter","Surface","Wireframe","Bar3D"])
        elev = st.slider("Elevasi", 5, 60, 25)
        azim = st.slider("Azimut", 0, 360, 225)

    with col2:
        fig = plt.figure(figsize=(11, 8))
        ax = fig.add_subplot(111, projection='3d')
        ax.set_facecolor('#13162a')
        fig.patch.set_facecolor('#13162a')

        sample = filtered_df.sample(min(400, len(filtered_df)), random_state=42)

        if plot_type == "Scatter":
            if c3 in cat_cols:
                for i, (grp, sub) in enumerate(sample.groupby(c3)):
                    ax.scatter(sub[x3], sub[y3], sub[z3], c=PALETTE[i % len(PALETTE)],
                               s=18, alpha=0.7, label=grp, edgecolors='none')
                ax.legend(title=c3, loc='upper left', fontsize=8)
            else:
                sc = ax.scatter(sample[x3], sample[y3], sample[z3],
                                c=sample[c3], cmap='plasma', s=18, alpha=0.7, edgecolors='none')
                fig.colorbar(sc, ax=ax, label=c3, shrink=0.5, pad=0.1)

        elif plot_type == "Surface":
            from scipy.interpolate import griddata
            xi = np.linspace(sample[x3].min(), sample[x3].max(), 30)
            yi = np.linspace(sample[y3].min(), sample[y3].max(), 30)
            Xi, Yi = np.meshgrid(xi, yi)
            Zi = griddata((sample[x3], sample[y3]), sample[z3], (Xi, Yi), method='linear')
            surf = ax.plot_surface(Xi, Yi, Zi, cmap='plasma', alpha=0.85, linewidth=0, antialiased=True)
            fig.colorbar(surf, ax=ax, shrink=0.5, pad=0.1)

        elif plot_type == "Wireframe":
            from scipy.interpolate import griddata
            xi = np.linspace(sample[x3].min(), sample[x3].max(), 20)
            yi = np.linspace(sample[y3].min(), sample[y3].max(), 20)
            Xi, Yi = np.meshgrid(xi, yi)
            Zi = griddata((sample[x3], sample[y3]), sample[z3], (Xi, Yi), method='linear')
            ax.plot_wireframe(Xi, Yi, Zi, color=PALETTE[0], linewidth=0.5, alpha=0.7)

        elif plot_type == "Bar3D":
            groups = sample.groupby('Product type').agg({x3: 'mean', y3: 'mean', z3: 'mean'}).reset_index()
            for i, row in groups.iterrows():
                ax.bar3d(i*80, 0, 0, 60, 60, row[z3], color=PALETTE[i % len(PALETTE)], alpha=0.8, label=row['Product type'])
            ax.set_xticks([i*80+30 for i in range(len(groups))])
            ax.set_xticklabels(groups['Product type'], fontsize=7)

        ax.set_xlabel(x3, fontsize=9, labelpad=8)
        ax.set_ylabel(y3, fontsize=9, labelpad=8)
        ax.set_zlabel(z3, fontsize=9, labelpad=8)
        ax.set_title(f"3D {plot_type}: {x3} × {y3} × {z3}", fontsize=12, fontweight='bold')
        ax.view_init(elev=elev, azim=azim)
        ax.tick_params(axis='both', labelsize=7)
        ax.xaxis.pane.fill = False; ax.yaxis.pane.fill = False; ax.zaxis.pane.fill = False
        ax.xaxis.pane.set_edgecolor('#3a4060')
        ax.yaxis.pane.set_edgecolor('#3a4060')
        ax.zaxis.pane.set_edgecolor('#3a4060')
        ax.grid(True, alpha=0.2)

        st.pyplot(fig)
        st.info("💡 Gunakan slider Elevasi & Azimut di sidebar untuk merotasi plot 3D")

# ═══════════════════════════════════════════════
# 9. LIVE PLOT
# ═══════════════════════════════════════════════
elif viz_type == "⚡ Live Plot":
    st.markdown('<p class="section-header">⚡ Live Plot — Animasi Real-time</p>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 3])
    with col1:
        metric   = st.selectbox("Metrik", numeric_cols, index=5)
        group_by = st.selectbox("Kelompokkan by", cat_cols, index=0)
        speed    = st.slider("Kecepatan (ms)", 100, 1000, 300)
        window   = st.slider("Window Size (titik)", 20, 100, 50)
        plot_type_live = st.radio("Tipe", ["Line", "Area", "Step"])
        run      = st.button("▶ Mulai Animasi", type="primary")
        stop_btn = st.button("⏹ Stop")

    with col2:
        placeholder = st.empty()
        if run:
            groups = filtered_df[group_by].unique()
            data_streams = {g: [] for g in groups}
            group_data   = {g: filtered_df[filtered_df[group_by]==g][metric].values for g in groups}
            total_pts    = max(len(v) for v in group_data.values())

            for step in range(0, total_pts, max(1, total_pts//100)):
                if stop_btn:
                    break
                for g in groups:
                    src = group_data[g]
                    idx = min(step, len(src)-1)
                    window_data = src[max(0, idx-window):idx+1]
                    data_streams[g] = window_data

                fig, axes = plt.subplots(2, 1, figsize=(10, 7), gridspec_kw={'height_ratios':[3,1]})

                # Main live plot
                for i, g in enumerate(groups):
                    y_vals = data_streams[g]
                    x_vals = range(len(y_vals))
                    c = PALETTE[i % len(PALETTE)]
                    if plot_type_live == "Line":
                        axes[0].plot(x_vals, y_vals, color=c, linewidth=2, label=g, alpha=0.9)
                        axes[0].scatter([len(y_vals)-1], [y_vals[-1]], color=c, s=50, zorder=5)
                    elif plot_type_live == "Area":
                        axes[0].fill_between(x_vals, y_vals, alpha=0.3, color=c)
                        axes[0].plot(x_vals, y_vals, color=c, linewidth=1.5, label=g)
                    else:
                        axes[0].step(x_vals, y_vals, color=c, linewidth=2, label=g, where='post')

                    # Annotation: last value
                    if len(y_vals) > 0:
                        axes[0].annotate(f"{y_vals[-1]:,.0f}",
                            xy=(len(y_vals)-1, y_vals[-1]),
                            xytext=(5, 5), textcoords='offset points',
                            fontsize=7, color=c)

                axes[0].set_title(f"Live Stream: {metric} by {group_by}  |  Step {step}/{total_pts}", fontsize=11, fontweight='bold')
                axes[0].set_ylabel(metric, fontsize=9)
                axes[0].legend(fontsize=8, loc='upper left')
                axes[0].grid(alpha=0.3)

                # Progress bar below
                progress = step / total_pts
                axes[1].barh(0, progress, height=0.5, color=PALETTE[0], alpha=0.8)
                axes[1].barh(0, 1, height=0.5, color='#2a3050', alpha=0.5)
                axes[1].set_xlim(0, 1)
                axes[1].set_ylim(-0.5, 0.5)
                axes[1].set_yticks([])
                axes[1].set_xlabel(f"Progress: {progress*100:.0f}%  |  Window terakhir: {window} titik")
                axes[1].set_title("Progress", fontsize=9)
                axes[1].grid(False)

                plt.tight_layout()
                placeholder.pyplot(fig)
                plt.close(fig)
                time.sleep(speed / 3000)

            st.success("✅ Animasi selesai!")

        else:
            # Preview static
            fig, ax = plt.subplots(figsize=(10, 5))
            for i, (grp, data) in enumerate(filtered_df.groupby(group_by)[metric]):
                vals = data.values[:window]
                ax.plot(range(len(vals)), vals, color=PALETTE[i%len(PALETTE)], label=grp, linewidth=2, alpha=0.85)
            ax.set_title(f"Preview: {metric} by {group_by} (klik ▶ untuk animasi)", fontsize=12)
            ax.set_ylabel(metric)
            ax.legend()
            ax.grid(alpha=0.3)
            st.pyplot(fig)
            st.info("👆 Klik tombol **▶ Mulai Animasi** untuk melihat live plot bergerak")

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:#4a5070; font-size:0.8rem;'>"
    "📦 Supply Chain Analytics Dashboard · Built with Streamlit, Matplotlib & Seaborn"
    "</p>", unsafe_allow_html=True
)
