"""
Cognito AI - SME Operations Dashboard
A demo dashboard showcasing business intelligence capabilities
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np

# Page config
st.set_page_config(
    page_title="SME Dashboard | Cognito AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #0a0a0f;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #00d4aa 0%, #0099ff 100%);
        padding: 1.5rem;
        border-radius: 12px;
        color: white;
    }
    .stMetric > div {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #00d4aa;
    }
    .alert-box {
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 1rem;
        border-radius: 0 8px 8px 0;
        margin: 0.5rem 0;
    }
    .alert-box-danger {
        background-color: #f8d7da;
        border-left: 4px solid #dc3545;
        padding: 1rem;
        border-radius: 0 8px 8px 0;
        margin: 0.5rem 0;
    }
    .success-box {
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        padding: 1rem;
        border-radius: 0 8px 8px 0;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Generate sample data
@st.cache_data
def generate_sample_data():
    np.random.seed(42)
    
    # Date range - last 12 months
    dates = pd.date_range(end=datetime.now(), periods=365, freq='D')
    
    # Daily sales data
    base_sales = 15000
    seasonal = np.sin(np.arange(365) * 2 * np.pi / 365) * 3000
    trend = np.linspace(0, 5000, 365)
    noise = np.random.normal(0, 1500, 365)
    daily_sales = base_sales + seasonal + trend + noise
    daily_sales = np.maximum(daily_sales, 5000)  # Min sales
    
    sales_df = pd.DataFrame({
        'date': dates,
        'revenue': daily_sales,
        'transactions': (daily_sales / 250 + np.random.normal(0, 5, 365)).astype(int),
        'avg_order_value': daily_sales / (daily_sales / 250 + np.random.normal(0, 5, 365))
    })
    
    # Product data
    products = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E', 
                'Product F', 'Product G', 'Product H']
    product_df = pd.DataFrame({
        'product': products,
        'sales': [45000, 38000, 32000, 28000, 22000, 18000, 15000, 12000],
        'units': [450, 320, 280, 350, 180, 150, 200, 160],
        'margin': [0.35, 0.28, 0.42, 0.25, 0.38, 0.30, 0.22, 0.45],
        'stock': [45, 12, 85, 8, 120, 35, 5, 90]
    })
    
    # Expense categories
    expenses_df = pd.DataFrame({
        'category': ['Salaries', 'Rent', 'Inventory', 'Marketing', 'Utilities', 'Other'],
        'amount': [85000, 25000, 45000, 15000, 8000, 12000],
        'budget': [85000, 25000, 40000, 20000, 10000, 15000]
    })
    
    # Customer data
    customers_df = pd.DataFrame({
        'month': ['Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
        'new_customers': [45, 52, 48, 61, 58, 72],
        'returning_customers': [120, 125, 132, 128, 145, 158],
        'churn': [8, 12, 6, 9, 7, 5]
    })
    
    # Cash flow projection
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    cashflow_df = pd.DataFrame({
        'month': months,
        'inflow': [180000, 195000, 210000, 205000, 225000, 240000],
        'outflow': [165000, 175000, 185000, 190000, 195000, 200000],
        'balance': [15000, 35000, 60000, 75000, 105000, 145000]
    })
    
    return sales_df, product_df, expenses_df, customers_df, cashflow_df

# Load data
sales_df, product_df, expenses_df, customers_df, cashflow_df = generate_sample_data()

# Sidebar
with st.sidebar:
    st.image("https://via.placeholder.com/200x60/00d4aa/white?text=Cognito+AI", width=200)
    st.markdown("---")
    
    st.markdown("### 🏢 Demo Company")
    st.markdown("**Acme Retail Store**")
    st.markdown("Johannesburg, South Africa")
    
    st.markdown("---")
    
    # Date filter
    st.markdown("### 📅 Date Range")
    date_range = st.selectbox(
        "Select period",
        ["Last 7 days", "Last 30 days", "Last 90 days", "Last 12 months", "Year to date"]
    )
    
    st.markdown("---")
    
    # Alerts
    st.markdown("### 🚨 Active Alerts")
    st.markdown("""
    <div class="alert-box-danger">
        ⚠️ <strong>Low Stock:</strong> Product D (8 units)
    </div>
    <div class="alert-box-danger">
        ⚠️ <strong>Low Stock:</strong> Product G (5 units)
    </div>
    <div class="alert-box">
        📊 <strong>Budget Alert:</strong> Inventory spend 12% over budget
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### ℹ️ About This Demo")
    st.markdown("""
    This dashboard demonstrates Cognito AI's 
    business intelligence capabilities.
    
    **Built with:**
    - Python & Streamlit
    - Plotly for visualizations
    - Real-time data processing
    
    [🌐 cognitoai.co.za](https://cognitoai.co.za)
    """)

# Main content
st.markdown('<p class="main-header">📊 Operations Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Real-time business intelligence for Acme Retail Store</p>', unsafe_allow_html=True)

# Top metrics row
col1, col2, col3, col4 = st.columns(4)

with col1:
    current_revenue = sales_df['revenue'].tail(30).sum()
    prev_revenue = sales_df['revenue'].tail(60).head(30).sum()
    delta = ((current_revenue - prev_revenue) / prev_revenue) * 100
    st.metric(
        label="💰 Revenue (30 days)",
        value=f"R {current_revenue:,.0f}",
        delta=f"{delta:.1f}% vs prev period"
    )

with col2:
    current_trans = sales_df['transactions'].tail(30).sum()
    prev_trans = sales_df['transactions'].tail(60).head(30).sum()
    delta = ((current_trans - prev_trans) / prev_trans) * 100
    st.metric(
        label="🛒 Transactions",
        value=f"{current_trans:,}",
        delta=f"{delta:.1f}%"
    )

with col3:
    avg_order = sales_df['avg_order_value'].tail(30).mean()
    prev_avg = sales_df['avg_order_value'].tail(60).head(30).mean()
    delta = ((avg_order - prev_avg) / prev_avg) * 100
    st.metric(
        label="📦 Avg Order Value",
        value=f"R {avg_order:,.0f}",
        delta=f"{delta:.1f}%"
    )

with col4:
    total_customers = customers_df['new_customers'].sum() + customers_df['returning_customers'].iloc[-1]
    st.metric(
        label="👥 Active Customers",
        value=f"{total_customers:,}",
        delta="+14% this month"
    )

st.markdown("---")

# Charts row 1
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 📈 Revenue Trend")
    
    # Monthly aggregation
    sales_df['month'] = sales_df['date'].dt.to_period('M')
    monthly_sales = sales_df.groupby('month').agg({
        'revenue': 'sum',
        'transactions': 'sum'
    }).reset_index()
    monthly_sales['month'] = monthly_sales['month'].astype(str)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=monthly_sales['month'],
        y=monthly_sales['revenue'],
        mode='lines+markers',
        name='Revenue',
        line=dict(color='#00d4aa', width=3),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Revenue (ZAR)",
        hovermode='x unified',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Arial"),
        margin=dict(l=0, r=0, t=20, b=0),
        yaxis=dict(gridcolor='#f0f0f0'),
        xaxis=dict(gridcolor='#f0f0f0')
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 💸 Expense Breakdown")
    
    fig = px.pie(
        expenses_df, 
        values='amount', 
        names='category',
        color_discrete_sequence=['#00d4aa', '#0099ff', '#ff6b6b', '#ffd93d', '#6bcb77', '#4d96ff']
    )
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(
        showlegend=False,
        margin=dict(l=0, r=0, t=20, b=0)
    )
    st.plotly_chart(fig, use_container_width=True)

# Charts row 2
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🏆 Top Products by Revenue")
    
    fig = px.bar(
        product_df.sort_values('sales', ascending=True).tail(6),
        x='sales',
        y='product',
        orientation='h',
        color='sales',
        color_continuous_scale=['#0099ff', '#00d4aa']
    )
    fig.update_layout(
        xaxis_title="Revenue (ZAR)",
        yaxis_title="",
        showlegend=False,
        coloraxis_showscale=False,
        margin=dict(l=0, r=0, t=20, b=0),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 👥 Customer Growth")
    
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=customers_df['month'],
        y=customers_df['new_customers'],
        name='New Customers',
        marker_color='#00d4aa'
    ))
    fig.add_trace(go.Bar(
        x=customers_df['month'],
        y=customers_df['returning_customers'],
        name='Returning',
        marker_color='#0099ff'
    ))
    
    fig.update_layout(
        barmode='group',
        xaxis_title="Month",
        yaxis_title="Customers",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=0, r=0, t=40, b=0),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Cash Flow Section
st.markdown("### 💵 Cash Flow Forecast")
col1, col2 = st.columns([2, 1])

with col1:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=cashflow_df['month'],
        y=cashflow_df['inflow'],
        mode='lines+markers',
        name='Cash Inflow',
        line=dict(color='#00d4aa', width=2),
        fill='tozeroy',
        fillcolor='rgba(0, 212, 170, 0.1)'
    ))
    fig.add_trace(go.Scatter(
        x=cashflow_df['month'],
        y=cashflow_df['outflow'],
        mode='lines+markers',
        name='Cash Outflow',
        line=dict(color='#ff6b6b', width=2),
        fill='tozeroy',
        fillcolor='rgba(255, 107, 107, 0.1)'
    ))
    fig.add_trace(go.Scatter(
        x=cashflow_df['month'],
        y=cashflow_df['balance'],
        mode='lines+markers',
        name='Net Balance',
        line=dict(color='#0099ff', width=3, dash='dash')
    ))
    
    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Amount (ZAR)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=0, r=0, t=40, b=0),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        hovermode='x unified'
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("""
    <div class="success-box">
        ✅ <strong>Healthy Cash Position</strong><br>
        Projected balance: R145,000 by June
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("#### 📊 Key Insights")
    st.markdown("""
    - **+33%** increase in net cash flow
    - **R40k** average monthly surplus
    - **3.2 months** runway at current burn
    """)
    
    st.markdown("#### 🎯 Recommendations")
    st.markdown("""
    1. Consider inventory investment
    2. Marketing budget has room to grow
    3. Review supplier payment terms
    """)

st.markdown("---")

# Inventory Alerts Table
st.markdown("### 📦 Inventory Status")

# Add status column
product_df['status'] = product_df['stock'].apply(
    lambda x: '🔴 Critical' if x < 10 else ('🟡 Low' if x < 20 else '🟢 OK')
)
product_df['reorder'] = product_df['stock'].apply(
    lambda x: 'REORDER NOW' if x < 10 else ('Order Soon' if x < 20 else '-')
)

# Display as table
st.dataframe(
    product_df[['product', 'stock', 'status', 'units', 'sales', 'reorder']].rename(columns={
        'product': 'Product',
        'stock': 'Stock Level',
        'status': 'Status',
        'units': 'Units Sold',
        'sales': 'Revenue (ZAR)',
        'reorder': 'Action'
    }),
    use_container_width=True,
    hide_index=True
)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; padding: 2rem;">
    <p>🚀 <strong>This dashboard was built by Cognito AI Innovations</strong></p>
    <p>We help African SMEs save time and make better decisions with AI-powered solutions.</p>
    <p><a href="https://cognitoai.co.za" style="color: #00d4aa;">cognitoai.co.za</a> | 
    <a href="mailto:tendai@cognitoai.co.za" style="color: #00d4aa;">tendai@cognitoai.co.za</a></p>
</div>
""", unsafe_allow_html=True)
