import io
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="EDA Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern styling
st.markdown("""
    <style>
    /* Main theme colors */
    :root {
        --primary-color: #667eea;
        --secondary-color: #764ba2;
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .main-header h1 {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
        text-align: center;
    }
    
    .main-header p {
        color: rgba(255, 255, 255, 0.9);
        text-align: center;
        margin-top: 0.5rem;
        font-size: 1.1rem;
    }
    
    /* Card styling */
    .stDataFrame {
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #f8f9fa;
    }
    
    /* Info boxes */
    .info-box {
        background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    
    /* Metric cards */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        text-align: center;
        border-top: 3px solid #667eea;
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #667eea;
        margin: 0.5rem 0;
    }
    
    .metric-label {
        color: #6c757d;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: transform 0.2s;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    
    /* Upload section */
    .upload-section {
        background: white;
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        margin-bottom: 1.5rem;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# Main header
st.markdown("""
    <div class="main-header">
        <h1>📊 Exploratory Data Analysis Dashboard</h1>
        <p>Upload your CSV file and explore your data with powerful visualizations</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar styling
st.sidebar.markdown("### 📁 Data Upload")
st.sidebar.markdown("---")

uploaded_file = st.sidebar.file_uploader(
    "Choose a CSV file",
    type="csv",
    help="Upload a CSV file to begin analysis"
)

if uploaded_file is not None:
    # Load dataset
    df = pd.read_csv(uploaded_file, delimiter=';')
    
    # Success message
    st.sidebar.success(f"✅ File uploaded successfully!")
    st.sidebar.info(f"📋 **{df.shape[0]}** rows × **{df.shape[1]}** columns")
    
    # Sidebar menu
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🔍 Analysis Options")
    
    menu_option = st.sidebar.radio(
        "",
        [
            "📋 Dataset Information",
            "📊 Summary Statistics",
            "🔥 Correlation Heatmap",
            "📦 Boxplot Visualization",
            "🎯 Interactive Scatter Plot"
        ],
        label_visibility="collapsed"
    )

    # Menu functionalities
    if menu_option == "📋 Dataset Information":
        st.markdown("## 📋 Dataset Information")
        
        # Dataset preview
        st.markdown("### 👀 Dataset Preview")
        st.dataframe(df.head(), use_container_width=True)
        
        # Metrics row
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Total Rows</div>
                    <div class="metric-value">{df.shape[0]:,}</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Total Columns</div>
                    <div class="metric-value">{df.shape[1]}</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Missing Values</div>
                    <div class="metric-value">{df.isnull().sum().sum():,}</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col4:
            buffer = io.StringIO()
            df.info(buf=buffer, memory_usage="deep")
            memory_line = buffer.getvalue().split("\n")[-2]
            memory_usage = memory_line.split(":")[-1].strip()
            st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Memory Usage</div>
                    <div class="metric-value" style="font-size: 1.5rem;">{memory_usage}</div>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Column information
        st.markdown("### 📊 Column Information")
        col_info = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.values,
            "Non-Null Count": df.notnull().sum().values,
            "Missing Count": df.isnull().sum().values
        })
        st.dataframe(col_info, use_container_width=True, hide_index=True)
        
        # Missing values summary
        st.markdown("### ⚠️ Missing Values Summary")
        missing_values = df.isnull().sum()
        if missing_values.sum() > 0:
            missing_df = pd.DataFrame({
                'Column': missing_values.index,
                'Missing Count': missing_values.values,
                'Percentage': (missing_values.values / len(df) * 100).round(2)
            })
            missing_df = missing_df[missing_df['Missing Count'] > 0].sort_values('Missing Count', ascending=False)
            st.dataframe(missing_df, use_container_width=True, hide_index=True)
        else:
            st.success("🎉 No missing values found in the dataset!")

    elif menu_option == "📊 Summary Statistics":
        st.markdown("## 📊 Summary Statistics")
        st.markdown("### 📈 Descriptive Statistics for All Features")
        summary_stats = df.describe(include='all').T
        st.dataframe(summary_stats, use_container_width=True)
        
        # Additional insights
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### 🔢 Numeric Columns")
            num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
            if num_cols:
                for col in num_cols:
                    st.markdown(f"- **{col}**")
            else:
                st.info("No numeric columns found")
        
        with col2:
            st.markdown("### 📝 Categorical Columns")
            cat_cols = df.select_dtypes(exclude=[np.number]).columns.tolist()
            if cat_cols:
                for col in cat_cols:
                    st.markdown(f"- **{col}**")
            else:
                st.info("No categorical columns found")

    elif menu_option == "🔥 Correlation Heatmap":
        st.markdown("## 🔥 Correlation Heatmap")
        num_cols = df.select_dtypes(include=[np.number]).columns
        
        if not num_cols.empty:
            st.markdown("### 📊 Feature Correlations")
            corr = df[num_cols].corr()
            
            fig, ax = plt.subplots(figsize=(12, 10))
            sns.heatmap(
                corr,
                annot=True,
                cmap="RdYlBu_r",
                ax=ax,
                fmt=".2f",
                linewidths=0.5,
                cbar_kws={"shrink": 0.8},
                center=0
            )
            ax.set_title("Correlation Matrix", fontsize=16, fontweight='bold', pad=20)
            plt.tight_layout()
            st.pyplot(fig)
            
            # Show highest correlations
            st.markdown("### 🔝 Top Correlations")
            corr_pairs = corr.unstack()
            corr_pairs = corr_pairs[corr_pairs < 1]
            top_corr = corr_pairs.abs().sort_values(ascending=False).head(10)
            
            for idx, (pair, value) in enumerate(top_corr.items(), 1):
                st.markdown(f"{idx}. **{pair[0]}** ↔ **{pair[1]}**: {corr.loc[pair[0], pair[1]]:.3f}")
        else:
            st.warning("⚠️ No numeric columns available for correlation heatmap.")

    elif menu_option == "📦 Boxplot Visualization":
        st.markdown("## 📦 Boxplot Visualization")
        num_cols = df.select_dtypes(include=[np.number]).columns
        
        if not num_cols.empty:
            st.markdown("### 🎯 Select a Feature to Visualize")
            selected_col = st.selectbox(
                "Choose a numeric column for boxplot:",
                num_cols,
                help="Boxplots help identify outliers and distribution"
            )
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.boxplot(x=df[selected_col], ax=ax, color='#667eea')
                ax.set_title(f"Distribution of {selected_col}", fontsize=14, fontweight='bold')
                ax.set_xlabel(selected_col, fontsize=12)
                plt.tight_layout()
                st.pyplot(fig)
            
            with col2:
                st.markdown("### 📊 Statistics")
                st.metric("Mean", f"{df[selected_col].mean():.2f}")
                st.metric("Median", f"{df[selected_col].median():.2f}")
                st.metric("Std Dev", f"{df[selected_col].std():.2f}")
                st.metric("Min", f"{df[selected_col].min():.2f}")
                st.metric("Max", f"{df[selected_col].max():.2f}")
        else:
            st.warning("⚠️ No numeric columns available for boxplots.")

    elif menu_option == "🎯 Interactive Scatter Plot":
        st.markdown("## 🎯 Interactive Scatter Plot")
        num_cols = df.select_dtypes(include=[np.number]).columns
        
        if len(num_cols) >= 2:
            st.markdown("### 📍 Select Features for Comparison")
            
            col1, col2 = st.columns(2)
            with col1:
                x_axis = st.selectbox("Select X-axis", num_cols, key='x_axis')
            with col2:
                y_axis = st.selectbox("Select Y-axis", num_cols, index=1 if len(num_cols) > 1 else 0, key='y_axis')
            
            fig = px.scatter(
                df,
                x=x_axis,
                y=y_axis,
                color=df[num_cols[0]],
                title=f"Scatter Plot: {x_axis} vs {y_axis}",
                template="plotly_white",
                height=600
            )
            
            fig.update_layout(
                title_font_size=18,
                title_font_family="Arial Black",
                hoverlabel=dict(bgcolor="white", font_size=12)
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Show correlation between selected features
            correlation = df[[x_axis, y_axis]].corr().iloc[0, 1]
            st.markdown(f"### 📈 Correlation Coefficient: **{correlation:.3f}**")
            
            if abs(correlation) > 0.7:
                st.success("✅ Strong correlation detected!")
            elif abs(correlation) > 0.4:
                st.info("ℹ️ Moderate correlation detected")
            else:
                st.warning("⚠️ Weak or no correlation detected")
        else:
            st.warning("⚠️ Need at least 2 numeric columns for scatter plot.")

else:
    # Welcome screen
    st.markdown("""
        <div class="info-box">
            <h3>👋 Welcome to the EDA Dashboard!</h3>
            <p>Get started by uploading a CSV file using the sidebar.</p>
            <p><strong>Features:</strong></p>
            <ul>
                <li>📋 View comprehensive dataset information</li>
                <li>📊 Generate detailed summary statistics</li>
                <li>🔥 Create correlation heatmaps</li>
                <li>📦 Visualize distributions with boxplots</li>
                <li>🎯 Explore relationships with interactive scatter plots</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)
    
    # Placeholder cards
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
            <div class="metric-card">
                <h3>📁</h3>
                <p>Upload your data to start exploring</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="metric-card">
                <h3>📊</h3>
                <p>Analyze with powerful visualizations</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="metric-card">
                <h3>💡</h3>
                <p>Discover insights in your data</p>
            </div>
        """, unsafe_allow_html=True)