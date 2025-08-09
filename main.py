import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import base64
from datetime import datetime
import json
from scipy import stats
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# Set page configuration
st.set_page_config(
    page_title="Statistical Playground - Where Numbers Come Alive",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Replace the existing CSS section with this updated one
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* Theory box styling */
    .theory-box {
        background-color: #f8fafc !important;
        color: #1f2937 !important;
        padding: 1.5rem !important;
        border-radius: 0.5rem;
        border-left: 5px solid #1f77b4;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    
    .theory-box h3, .theory-box h4 {
        color: #1f77b4 !important;
        margin-bottom: 1rem !important;
        margin-top: 1rem !important;
    }
    
    .theory-box p, .theory-box ul, .theory-box li {
        color: #374151 !important;
        line-height: 1.6 !important;
    }
    
    /* Formula box styling */
    .formula-box {
        background-color: #ffffff !important;
        color: #1f2937 !important;
        padding: 1.5rem !important;
        border-radius: 0.5rem;
        border: 2px solid #e5e7eb;
        margin: 1rem 0;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }
    
    .formula-box h4 {
        color: #059669 !important;
        margin-bottom: 1rem !important;
    }
    
    .formula-box p {
        color: #374151 !important;
    }
    
    /* Insight box styling */
    .insight-box {
        background-color: #e8f4fd !important;
        color: #1f2937 !important;
        padding: 1.5rem !important;
        border-radius: 0.5rem;
        border-left: 5px solid #17a2b8;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .insight-box h3 {
        color: #1f2937 !important;
        margin-bottom: 1rem !important;
    }
    
    .insight-box ul, .insight-box li, .insight-box p {
        color: #374151 !important;
    }
    
    /* Streamlit expander content styling */
    .streamlit-expanderContent > div {
        padding-top: 1rem;
    }
    
    /* Force visibility for all custom boxes */
    div[class*="theory-box"] *,
    div[class*="formula-box"] *,
    div[class*="insight-box"] * {
        visibility: visible !important;
    }
    
    /* Override any white text */
    .theory-box *, .formula-box *, .insight-box * {
        text-shadow: none !important;
    }
</style>
""", unsafe_allow_html=True)



def main():
    st.markdown('<h1 class="main-header">🎮 Statistical Playground - Where Numbers Come Alive</h1>', unsafe_allow_html=True)
    
    # Enhanced sidebar header
    st.sidebar.markdown("""
    <div style="text-align: center; padding: 1rem 0; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; margin-bottom: 1rem;">
        <h2 style="color: white; margin: 0;">🎮 Statistical Playground</h2>
        <p style="color: #e2e8f0; margin: 0; font-size: 0.9rem;">Where Numbers Come Alive</p>
    </div>
    """, unsafe_allow_html=True)

    
    # Navigation Section
    st.sidebar.markdown("## 🧭 Navigation")
    topics = {
        "Home": "🏠 Home",
        "Descriptive Statistics": "📈 Descriptive Statistics", 
        "Probability": "🎲 Probability",
        "Sampling Distribution": "📊 Sampling Distribution",
        "Point Estimation": "🎯 Point Estimation",
        "Hypothesis Testing": "🔬 Hypothesis Testing"
    }
    
    selected_topic = st.sidebar.selectbox(
        "Select a Topic", 
        list(topics.keys()),
        help="Choose a statistical topic to explore with interactive examples"
    )
    
    # Quick Stats Calculator
    st.sidebar.markdown("---")
    st.sidebar.markdown("## 🧮 Quick Calculator")
    
    calc_type = st.sidebar.selectbox(
        "Choose Calculator", 
        ["Mean & Std Dev", "Probability", "Confidence Interval", "Sample Size"]
    )
    
    if calc_type == "Mean & Std Dev":
        data_input = st.sidebar.text_area(
            "Enter numbers (comma-separated):", 
            placeholder="1, 2, 3, 4, 5",
            height=60
        )
        if data_input:
            try:
                numbers = [float(x.strip()) for x in data_input.split(',')]
                mean_val = np.mean(numbers)
                std_val = np.std(numbers, ddof=1)
                st.sidebar.success(f"**Mean:** {mean_val:.4f}")
                st.sidebar.success(f"**Std Dev:** {std_val:.4f}")
            except:
                st.sidebar.error("Invalid input format")
    
    elif calc_type == "Probability":
        st.sidebar.markdown("**Normal Distribution**")
        mean = st.sidebar.number_input("Mean (μ):", value=0.0, step=0.1)
        std = st.sidebar.number_input("Std Dev (σ):", value=1.0, step=0.1, min_value=0.1)
        x_val = st.sidebar.number_input("Calculate P(X ≤ x):", value=0.0, step=0.1)
        
        if std > 0:
            prob = stats.norm.cdf(x_val, mean, std)
            st.sidebar.info(f"P(X ≤ {x_val}) = {prob:.4f}")
    
    elif calc_type == "Confidence Interval":
        sample_mean = st.sidebar.number_input("Sample Mean:", value=10.0, step=0.1)
        sample_std = st.sidebar.number_input("Sample Std:", value=2.0, step=0.1, min_value=0.1)
        n = st.sidebar.number_input("Sample Size:", value=30, step=1, min_value=1)
        confidence = st.sidebar.selectbox("Confidence Level:", [90, 95, 99])
        
        alpha = (100 - confidence) / 100
        t_critical = stats.t.ppf(1 - alpha/2, n-1)
        margin = t_critical * (sample_std / np.sqrt(n))
        
        st.sidebar.success(f"**{confidence}% CI:**")
        st.sidebar.success(f"[{sample_mean - margin:.4f}, {sample_mean + margin:.4f}]")
    
    elif calc_type == "Sample Size":
        st.sidebar.markdown("**For Mean Estimation**")
        margin_error = st.sidebar.number_input("Margin of Error:", value=1.0, step=0.1, min_value=0.1)
        std_estimate = st.sidebar.number_input("Estimated σ:", value=5.0, step=0.1, min_value=0.1)
        confidence = st.sidebar.selectbox("Confidence Level:", [90, 95, 99], index=1)
        
        alpha = (100 - confidence) / 100
        z_critical = stats.norm.ppf(1 - alpha/2)
        n_required = ((z_critical * std_estimate) / margin_error) ** 2
        
        st.sidebar.info(f"**Required n:** {int(np.ceil(n_required))}")
    
    # Learning Resources
    st.sidebar.markdown("---")
    st.sidebar.markdown("## 📚 Learning Resources")
    
    resource_type = st.sidebar.radio(
        "Quick Access:",
        ["📖 Key Formulas", "🎯 Tips", "📊 Cheat Sheet"]
    )
    
    if resource_type == "📖 Key Formulas":
        st.sidebar.markdown("""
        **Essential Formulas:**
        - Mean: x̄ = Σx/n
        - Variance: s² = Σ(x-x̄)²/(n-1)
        - Standard Error: SE = s/√n
        - t-statistic: t = (x̄-μ)/(s/√n)
        - z-score: z = (x-μ)/σ
        """)
    
    elif resource_type == "🎯 Tips":
        st.sidebar.markdown("""
        **Learning Tips:**
        - Start with Descriptive Statistics
        - Practice with different datasets
        - Understand assumptions first
        - Visualize before calculating
        - Check your work with plots
        """)
    
    elif resource_type == "📊 Cheat Sheet":
        st.sidebar.markdown("""
        **Quick Reference:**
        - n < 30: Use t-distribution
        - n ≥ 30: Normal approx. OK
        - p < 0.05: Statistically significant
        - r² > 0.7: Strong relationship
        - Cohen's d > 0.8: Large effect
        """)
    
    # Settings and Preferences
    st.sidebar.markdown("---")
    st.sidebar.markdown("## ⚙️ Settings")
    
    # Theme selection
    theme = st.sidebar.selectbox(
        "Chart Theme:",
        ["plotly", "plotly_white", "plotly_dark", "presentation"],
        help="Choose your preferred chart theme"
    )
    
    # Decimal precision
    precision = st.sidebar.slider("Decimal Precision:", 2, 6, 4)
    
    # Show/hide theory sections
    show_theory = st.sidebar.checkbox("Show Theory Sections", value=True)
    
    # Store settings in session state
    if 'settings' not in st.session_state:
        st.session_state.settings = {}
    
    st.session_state.settings.update({
        'theme': theme,
        'precision': precision,
        'show_theory': show_theory
    })
    
    # Quick Help
    st.sidebar.markdown("---")
    st.sidebar.markdown("## ❓ Need Help?")
    
    help_expander = st.sidebar.expander("📋 How to Use")
    with help_expander:
        st.markdown("""
        **Getting Started:**
        1. Select a topic from Navigation
        2. Read the theory section
        3. Adjust interactive parameters
        4. Observe real-time results
        5. Try different scenarios
        
        **Pro Tips:**
        - Use the Quick Calculator for fast computations
        - Check Key Formulas when needed
        - Experiment with different values
        """)
    
    # Feedback section
    feedback_expander = st.sidebar.expander("💬 Feedback")
    with feedback_expander:
        feedback = st.text_area("Share your thoughts:", height=80)
        if st.button("Submit Feedback"):
            if feedback:
                st.success("Thank you for your feedback!")
                # Here you could save feedback to a file or database
            else:
                st.warning("Please enter your feedback first.")
    
    # About section
    st.sidebar.markdown("---")
    # In your sidebar about section
    about_expander = st.sidebar.expander("ℹ️ About")
    with about_expander:
        st.markdown("""
        **Statistical Playground v2.0**
        
        An interactive learning platform where statistics comes alive through hands-on exploration.
        
        **Features:**
        - Real-time calculations
        - Interactive visualizations  
        - Mathematical rigor
        - Academic references
        
        **Built with:** Python, Streamlit, Plotly
        
        ---
        *Play, Learn, Master! 🎮*
        """)

    
    # Main content routing (unchanged)
    if selected_topic == "Home":
        show_home()
    elif selected_topic == "Descriptive Statistics":
        show_descriptive_statistics()
    elif selected_topic == "Probability":
        show_probability()
    elif selected_topic == "Sampling Distribution":
        show_sampling_distribution()
    elif selected_topic == "Point Estimation":
        show_point_estimation()
    elif selected_topic == "Hypothesis Testing":
        show_hypothesis_testing()


def show_home():
    # Hero Section with gradient background
    st.markdown("""
    <style>
        .hero-section {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 3rem 2rem;
            border-radius: 15px;
            margin-bottom: 2rem;
            text-align: center;
            color: white;
            box-shadow: 0 10px 25px rgba(0,0,0,0.2);
        }
        
        .hero-title {
            font-size: 3.5rem;
            font-weight: 800;
            margin-bottom: 1rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            background: linear-gradient(45deg, #fff, #e0e7ff);
            background-clip: text;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        .hero-subtitle {
            font-size: 1.3rem;
            margin-bottom: 2rem;
            opacity: 0.9;
            font-weight: 300;
        }
        
        .feature-card {
            background: white;
            padding: 2rem;
            border-radius: 15px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
            margin-bottom: 1.5rem;
            transition: all 0.3s ease;
            border-left: 5px solid #667eea;
            height: 100%;
        }
        
        .feature-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 35px rgba(0,0,0,0.15);
        }
        
        .feature-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
            display: block;
        }
        
        .feature-title {
            font-size: 1.5rem;
            font-weight: 700;
            color: #2d3748;
            margin-bottom: 1rem;
        }
        
        .feature-description {
            color: #4a5568;
            line-height: 1.6;
            font-size: 1rem;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 2rem;
            margin: 2rem 0;
        }
        
        .stat-card {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            padding: 2rem;
            border-radius: 15px;
            text-align: center;
            box-shadow: 0 8px 25px rgba(79, 172, 254, 0.3);
        }
        
        .stat-number {
            font-size: 2.5rem;
            font-weight: 800;
            display: block;
            margin-bottom: 0.5rem;
        }
        
        .stat-label {
            font-size: 1rem;
            opacity: 0.9;
            font-weight: 300;
        }
        
        .cta-section {
            background: linear-gradient(135deg, #ff6b6b 0%, #feca57 100%);
            padding: 3rem 2rem;
            border-radius: 15px;
            text-align: center;
            color: white;
            margin-top: 3rem;
        }
        
        .cta-title {
            font-size: 2rem;
            font-weight: 700;
            margin-bottom: 1rem;
        }
        
        .cta-text {
            font-size: 1.1rem;
            opacity: 0.9;
            margin-bottom: 2rem;
        }
        
        .topic-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
            margin: 2rem 0;
        }
        
        .pulse {
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0% { opacity: 1; }
            50% { opacity: 0.7; }
            100% { opacity: 1; }
        }
        
        .highlight-box {
            background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
            padding: 2rem;
            border-radius: 15px;
            color: white;
            text-align: center;
            margin: 2rem 0;
        }
        
        .progress-bar {
            background: #e2e8f0;
            border-radius: 10px;
            overflow: hidden;
            margin: 1rem 0;
        }
        
        .progress-fill {
            height: 8px;
            background: linear-gradient(90deg, #667eea, #764ba2);
            animation: progress 3s ease-in-out;
        }
        
        @keyframes progress {
            0% { width: 0%; }
            100% { width: 100%; }
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Statistics Dashboard
    st.markdown("""
    <div class="stats-grid">
        <div class="stat-card">
            <span class="stat-number pulse">5</span>
            <span class="stat-label">Statistical Topics</span>
        </div>
        <div class="stat-card">
            <span class="stat-number pulse">∞</span>
            <span class="stat-label">Interactive Examples</span>
        </div>
        <div class="stat-card">
            <span class="stat-number pulse">100+</span>
            <span class="stat-label">Formulas & Theorems</span>
        </div>
        <div class="stat-card">
            <span class="stat-number pulse">📚</span>
            <span class="stat-label">Academic References</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Main Features
    st.markdown("## 🌟 Discover Statistical Concepts")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">🎯</span>
            <div class="feature-title">Interactive Learning</div>
            <div class="feature-description">
                Adjust parameters in real-time and see instant results. No more static textbooks - 
                experience statistics come alive with dynamic visualizations and immediate feedback.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">📈</span>
            <div class="feature-title">Beautiful Visualizations</div>
            <div class="feature-description">
                Plotly-powered interactive charts that help you understand complex statistical 
                concepts through stunning visual representations and real-time data manipulation.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">🧮</span>
            <div class="feature-title">Mathematical Rigor</div>
            <div class="feature-description">
                LaTeX-rendered formulas, step-by-step derivations, and comprehensive mathematical 
                foundations with proper notation and academic references.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">📚</span>
            <div class="feature-title">Academic Excellence</div>
            <div class="feature-description">
                Curated references from leading textbooks and research papers. Bridge the gap 
                between theoretical knowledge and practical application.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Highlight Box
    st.markdown("""
    <div class="highlight-box">
        <h2 style="margin-bottom: 1rem;">🚀 Why Choose Our Toolkit?</h2>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 2rem; margin-top: 2rem;">
            <div>
                <h3>🎨 Modern Interface</h3>
                <p>Clean, intuitive design that makes learning statistics enjoyable</p>
            </div>
            <div>
                <h3>⚡ Real-time Results</h3>
                <p>Instant calculations and visualizations as you adjust parameters</p>
            </div>
            <div>
                <h3>📱 Responsive Design</h3>
                <p>Works perfectly on desktop, tablet, and mobile devices</p>
            </div>
            <div>
                <h3>🎓 Academic Quality</h3>
                <p>University-level content with proper mathematical rigor</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Getting Started Section
    st.markdown("""
    <div class="cta-section">
        <div class="cta-title">Ready to Master Statistics? 🎯</div>
        <div class="cta-text">
            Choose any topic from the sidebar to begin your interactive learning journey. 
            Each module includes theory, examples, and hands-on practice with real data.
        </div>
        <div style="font-size: 1.2rem; margin-top: 2rem;">
            <strong>👈 Start by selecting a topic from the sidebar!</strong>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Footer with additional info
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **🔧 Technical Features:**
        - Interactive Plotly charts
        - LaTeX mathematical notation
        - Real-time parameter adjustment
        - Comprehensive error handling
        """)
    
    with col2:
        st.markdown("""
        **📚 Learning Resources:**
        - Curated textbook references
        - Research paper citations
        - Step-by-step explanations
        - Theory-to-practice connections
        """)
    
    with col3:
        st.markdown("""
        **🎯 Perfect For:**
        - Statistics students
        - Data science beginners
        - Researchers and analysts
        - Anyone curious about data!
        """)

def create_simple_download(page_type, analysis_data):
    """Create simple downloadable reports without heavy dependencies"""
    
    st.markdown("---")
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1.5rem; border-radius: 10px; text-align: center; color: white; margin: 1rem 0;">
        <h3>📄 Export from Statistical Playground</h3>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # CSV Download
        if st.button("📊 Download CSV", use_container_width=True):
            df = pd.DataFrame(list(analysis_data.items()), columns=['Parameter', 'Value'])
            csv = df.to_csv(index=False)
            b64 = base64.b64encode(csv.encode()).decode()
            filename = f"{page_type.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M')}.csv"
            st.markdown(f'<a href="data:file/csv;base64,{b64}" download="{filename}">📥 Click to Download CSV</a>', unsafe_allow_html=True)
    
    with col2:
        # JSON Download
        if st.button("🔧 Download JSON", use_container_width=True):
            json_data = json.dumps(analysis_data, indent=2)
            b64 = base64.b64encode(json_data.encode()).decode()
            filename = f"{page_type.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M')}.json"
            st.markdown(f'<a href="data:file/json;base64,{b64}" download="{filename}">📥 Click to Download JSON</a>', unsafe_allow_html=True)
    
    with col3:
        # Text Summary Download
        if st.button("📝 Download Summary", use_container_width=True):
            summary = f"Statistical Analysis Report - {page_type}\n"
            summary += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            summary += "="*50 + "\n\n"
            for key, value in analysis_data.items():
                summary += f"{key}: {value}\n"
            
            b64 = base64.b64encode(summary.encode()).decode()
            filename = f"{page_type.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M')}.txt"
            st.markdown(f'<a href="data:file/txt;base64,{b64}" download="{filename}">📥 Click to Download Summary</a>', unsafe_allow_html=True)


def show_descriptive_statistics():
    st.header("📈 Descriptive Statistics")
    
    # Theory Section
    with st.expander("📚 Theory and Mathematical Foundations", expanded=False):
        st.markdown("""
        <div class="theory-box">
        <h3>Descriptive Statistics Theory</h3>
        
        Descriptive statistics summarize and describe the features of a dataset. They provide simple summaries about the sample and measures.
        
        <h4>Measures of Central Tendency:</h4>
        </div>
        """, unsafe_allow_html=True)
        
        # Mathematical formulas
        st.markdown("""
        <div class="formula-box">
        <h4>Key Formulas:</h4>
        
        **Arithmetic Mean:**
        $$\\bar{x} = \\frac{1}{n} \\sum_{i=1}^{n} x_i$$
        
        **Sample Variance:**
        $$s^2 = \\frac{1}{n-1} \\sum_{i=1}^{n} (x_i - \\bar{x})^2$$
        
        **Sample Standard Deviation:**
        $$s = \\sqrt{s^2} = \\sqrt{\\frac{1}{n-1} \\sum_{i=1}^{n} (x_i - \\bar{x})^2}$$
        
        **Skewness:**
        $$\\text{Skewness} = \\frac{n}{(n-1)(n-2)} \\sum_{i=1}^{n} \\left(\\frac{x_i - \\bar{x}}{s}\\right)^3$$
        
        **Kurtosis:**
        $$\\text{Kurtosis} = \\frac{n(n+1)}{(n-1)(n-2)(n-3)} \\sum_{i=1}^{n} \\left(\\frac{x_i - \\bar{x}}{s}\\right)^4 - \\frac{3(n-1)^2}{(n-2)(n-3)}$$
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        ### 📖 Recommended Reading:
        - **Books:**
          - "Introduction to Mathematical Statistics" by Hogg, McKean & Craig
          - "Mathematical Statistics with Applications" by Wackerly, Mendenhall & Scheaffer
          - "All of Statistics" by Larry Wasserman
        
        - **Research Papers:**
          - Pearson, K. (1895). "Contributions to the Mathematical Theory of Evolution"
          - Fisher, R.A. (1925). "Statistical Methods for Research Workers"
        """)
    
    # Interactive Data Generation
    st.subheader("📊 Interactive Analysis")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Data Parameters")
        sample_size = st.slider("Sample Size", 50, 1000, 200)
        distribution_type = st.selectbox("Distribution Type", 
                                       ["Normal", "Uniform", "Exponential", "Chi-square"])
        
        if distribution_type == "Normal":
            mean = st.slider("Mean (μ)", -10.0, 10.0, 0.0)
            std = st.slider("Standard Deviation (σ)", 0.5, 5.0, 1.0)
            data = np.random.normal(mean, std, sample_size)
        elif distribution_type == "Uniform":
            low = st.slider("Lower bound", -10.0, 5.0, 0.0)
            high = st.slider("Upper bound", 5.0, 20.0, 10.0)
            data = np.random.uniform(low, high, sample_size)
        elif distribution_type == "Exponential":
            scale = st.slider("Scale parameter", 0.5, 5.0, 1.0)
            data = np.random.exponential(scale, sample_size)
        else:  # Chi-square
            df = st.slider("Degrees of freedom", 1, 10, 2)
            data = np.random.chisquare(df, sample_size)
    
    with col2:
        # Calculate descriptive statistics
        desc_stats = {
            'Mean': np.mean(data),
            'Median': np.median(data),
            'Mode': stats.mode(data, keepdims=True)[0][0],
            'Standard Deviation': np.std(data, ddof=1),
            'Variance': np.var(data, ddof=1),
            'Skewness': stats.skew(data),
            'Kurtosis': stats.kurtosis(data),
            'Range': np.max(data) - np.min(data),
            'IQR': np.percentile(data, 75) - np.percentile(data, 25),
            'Q1': np.percentile(data, 25),
            'Q3': np.percentile(data, 75)
        }
        
        st.markdown("### Statistical Summary")
        stats_df = pd.DataFrame(list(desc_stats.items()), columns=['Statistic', 'Value'])
        stats_df['Value'] = stats_df['Value'].round(4)
        st.dataframe(stats_df, use_container_width=True)
    
    # Visualizations
    st.subheader("📈 Visualizations")
    
    # Create subplots
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Histogram with Normal Curve', 'Box Plot', 
                       'Q-Q Plot', 'Density Plot'),
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"secondary_y": False}]]
    )
    
    # Histogram
    fig.add_trace(
        go.Histogram(x=data, nbinsx=30, name='Data', opacity=0.7,
                    histnorm='probability density'),
        row=1, col=1
    )
    
    # Normal curve overlay
    x_range = np.linspace(data.min(), data.max(), 100)
    normal_curve = stats.norm.pdf(x_range, np.mean(data), np.std(data, ddof=1))
    fig.add_trace(
        go.Scatter(x=x_range, y=normal_curve, mode='lines', 
                  name='Normal Curve', line=dict(color='red', width=2)),
        row=1, col=1
    )
    
    # Box plot
    fig.add_trace(
        go.Box(y=data, name='Data', boxpoints='outliers'),
        row=1, col=2
    )
    
    # Q-Q plot
    qq_data = stats.probplot(data, dist="norm")
    fig.add_trace(
        go.Scatter(x=qq_data[0][0], y=qq_data[0][1], mode='markers',
                  name='Q-Q Plot', marker=dict(color='blue')),
        row=2, col=1
    )
    
    # Reference line for Q-Q plot
    line_x = np.array([qq_data[0][0].min(), qq_data[0][0].max()])
    line_y = qq_data[1][1] + qq_data[1][0] * line_x
    fig.add_trace(
        go.Scatter(x=line_x, y=line_y, mode='lines',
                  name='Reference Line', line=dict(color='red', dash='dash')),
        row=2, col=1
    )
    
    # Density plot
    density = stats.gaussian_kde(data)
    xs = np.linspace(data.min(), data.max(), 200)
    fig.add_trace(
        go.Scatter(x=xs, y=density(xs), mode='lines', fill='tonexty',
                  name='Density', line=dict(color='green')),
        row=2, col=2
    )
    
    fig.update_layout(height=600, showlegend=True, 
                     title_text="Comprehensive Statistical Analysis")
    st.plotly_chart(fig, use_container_width=True)
    
    # Insights
    st.markdown("""
    <div class="insight-box">
    <h3>🔍 Key Insights</h3>
    
    - **Distribution Shape**: {}
    - **Central Tendency**: Mean = {:.3f}, Median = {:.3f}
    - **Variability**: Standard Deviation = {:.3f}
    - **Asymmetry**: Skewness = {:.3f} ({})
    - **Tail Behavior**: Kurtosis = {:.3f} ({})
    </div>
    """.format(
        "Approximately Normal" if abs(stats.skew(data)) < 0.5 else "Skewed",
        np.mean(data), np.median(data), np.std(data, ddof=1),
        stats.skew(data), 
        "Right-skewed" if stats.skew(data) > 0 else "Left-skewed" if stats.skew(data) < 0 else "Symmetric",
        stats.kurtosis(data),
        "Heavy-tailed" if stats.kurtosis(data) > 0 else "Light-tailed"
    ), unsafe_allow_html=True)
    analysis_data = {
        'Sample Size': len(data),
        'Mean': f"{np.mean(data):.4f}",
        'Median': f"{np.median(data):.4f}",
        'Std Dev': f"{np.std(data, ddof=1):.4f}",
        'Skewness': f"{stats.skew(data):.4f}",
        'Kurtosis': f"{stats.kurtosis(data):.4f}"
    }
    
    create_simple_download("Descriptive Statistics", analysis_data)

def show_probability():
    st.header("🎲 Probability Distributions")
    
    # Theory Section
    with st.expander("📚 Theory and Mathematical Foundations", expanded=False):
        st.markdown("""
        <div class="theory-box">
        <h3>Probability Theory</h3>
        
        Probability theory is the mathematical framework for analyzing uncertain events. A probability distribution 
        describes how the values of a random variable are distributed.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="formula-box">
        <h4>Key Probability Distributions:</h4>
        
        **Normal Distribution:**
        $$f(x) = \\frac{1}{\\sigma\\sqrt{2\\pi}} e^{-\\frac{1}{2}\\left(\\frac{x-\\mu}{\\sigma}\\right)^2}$$
        
        **Binomial Distribution:**
        $$P(X = k) = \\binom{n}{k} p^k (1-p)^{n-k}$$
        
        **Poisson Distribution:**
        $$P(X = k) = \\frac{\\lambda^k e^{-\\lambda}}{k!}$$
        
        **Exponential Distribution:**
        $$f(x) = \\lambda e^{-\\lambda x}, \\quad x \\geq 0$$
        
        **Uniform Distribution:**
        $$f(x) = \\frac{1}{b-a}, \\quad a \\leq x \\leq b$$
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        ### 📖 Recommended Reading:
        - **Books:**
          - "A First Course in Probability" by Sheldon Ross
          - "Introduction to Probability" by Bertsekas & Tsitsiklis
          - "Probability Theory: The Logic of Science" by E.T. Jaynes
        
        - **Research Papers:**
          - Gauss, C.F. (1809). "Theory of Motion of Heavenly Bodies"
          - Poisson, S.D. (1837). "Recherches sur la probabilité des jugements"
        """)
    
    st.subheader("🎯 Interactive Distribution Explorer")
    
    # Distribution selection
    distribution = st.selectbox("Select Distribution", 
                               ["Normal", "Binomial", "Poisson", "Exponential", "Uniform"])
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Parameters")
        
        if distribution == "Normal":
            mu = st.slider("Mean (μ)", -5.0, 5.0, 0.0, 0.1)
            sigma = st.slider("Standard Deviation (σ)", 0.1, 3.0, 1.0, 0.1)
            x = np.linspace(mu - 4*sigma, mu + 4*sigma, 1000)
            y = stats.norm.pdf(x, mu, sigma)
            dist_obj = stats.norm(mu, sigma)
            
        elif distribution == "Binomial":
            n = st.slider("Number of trials (n)", 1, 50, 20)
            p = st.slider("Probability of success (p)", 0.01, 0.99, 0.5, 0.01)
            x = np.arange(0, n+1)
            y = stats.binom.pmf(x, n, p)
            dist_obj = stats.binom(n, p)
            
        elif distribution == "Poisson":
            lam = st.slider("Rate parameter (λ)", 0.1, 10.0, 3.0, 0.1)
            x = np.arange(0, int(lam * 3) + 10)
            y = stats.poisson.pmf(x, lam)
            dist_obj = stats.poisson(lam)
            
        elif distribution == "Exponential":
            lam = st.slider("Rate parameter (λ)", 0.1, 3.0, 1.0, 0.1)
            x = np.linspace(0, 5/lam, 1000)
            y = stats.expon.pdf(x, scale=1/lam)
            dist_obj = stats.expon(scale=1/lam)
            
        else:  # Uniform
            a = st.slider("Lower bound (a)", -5.0, 5.0, 0.0)
            b = st.slider("Upper bound (b)", a+0.1, 10.0, 5.0)
            x = np.linspace(a-1, b+1, 1000)
            y = stats.uniform.pdf(x, a, b-a)
            dist_obj = stats.uniform(a, b-a)
    
    with col2:
        # Distribution properties
        st.markdown("### Distribution Properties")
        
        mean = dist_obj.mean()
        var = dist_obj.var()
        std = np.sqrt(var)
        
        if distribution in ["Normal", "Exponential", "Uniform"]:
            median = dist_obj.median()
            props_df = pd.DataFrame({
                'Property': ['Mean (E[X])', 'Variance (Var[X])', 'Std Dev (σ)', 'Median'],
                'Value': [f"{mean:.4f}", f"{var:.4f}", f"{std:.4f}", f"{median:.4f}"]
            })
        else:
            props_df = pd.DataFrame({
                'Property': ['Mean (E[X])', 'Variance (Var[X])', 'Std Dev (σ)'],
                'Value': [f"{mean:.4f}", f"{var:.4f}", f"{std:.4f}"]
            })
        
        st.dataframe(props_df, use_container_width=True)
    
    # Probability calculations
    st.subheader("⚡ Probability Calculations")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if distribution in ["Binomial", "Poisson"]:
            k = st.number_input("Calculate P(X = k)", min_value=0, max_value=int(max(x)), value=int(mean))
            prob_exact = dist_obj.pmf(k)
            st.metric("P(X = {})".format(k), f"{prob_exact:.4f}")
        else:
            val = st.number_input("Calculate P(X ≤ value)", value=float(mean))
            prob_cdf = dist_obj.cdf(val)
            st.metric("P(X ≤ {:.2f})".format(val), f"{prob_cdf:.4f}")
    
    with col2:
        if distribution in ["Binomial", "Poisson"]:
            k_upper = st.number_input("Calculate P(X ≤ k)", min_value=0, max_value=int(max(x)), value=int(mean))
            prob_cdf = dist_obj.cdf(k_upper)
            st.metric("P(X ≤ {})".format(k_upper), f"{prob_cdf:.4f}")
        else:
            val_upper = st.number_input("Calculate P(X > value)", value=float(mean))
            prob_sf = dist_obj.sf(val_upper)
            st.metric("P(X > {:.2f})".format(val_upper), f"{prob_sf:.4f}")
    
    with col3:
        percentile = st.slider("Percentile", 1, 99, 50)
        quantile = dist_obj.ppf(percentile/100)
        st.metric(f"{percentile}th Percentile", f"{quantile:.4f}")
    
    # Visualization
    st.subheader("📊 Distribution Visualization")
    
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=(f'{distribution} Distribution - PDF/PMF', 
                       f'{distribution} Distribution - CDF')
    )
    
    # PDF/PMF
    if distribution in ["Binomial", "Poisson"]:
        fig.add_trace(
            go.Bar(x=x, y=y, name='PMF', opacity=0.7),
            row=1, col=1
        )
    else:
        fig.add_trace(
            go.Scatter(x=x, y=y, mode='lines', name='PDF', 
                      line=dict(width=3), fill='tonexty'),
            row=1, col=1
        )
    
    # CDF
    if distribution in ["Binomial", "Poisson"]:
        cdf_y = [dist_obj.cdf(xi) for xi in x]
        fig.add_trace(
            go.Scatter(x=x, y=cdf_y, mode='lines+markers', name='CDF',
                      line=dict(width=3)),
            row=1, col=2
        )
    else:
        cdf_y = dist_obj.cdf(x)
        fig.add_trace(
            go.Scatter(x=x, y=cdf_y, mode='lines', name='CDF',
                      line=dict(width=3)),
            row=1, col=2
        )
    
    fig.update_layout(height=500, showlegend=True)
    fig.update_xaxes(title_text="x", row=1, col=1)
    fig.update_xaxes(title_text="x", row=1, col=2)
    fig.update_yaxes(title_text="Probability" if distribution in ["Binomial", "Poisson"] else "Density", row=1, col=1)
    fig.update_yaxes(title_text="P(X ≤ x)", row=1, col=2)
    
    st.plotly_chart(fig, use_container_width=True)
    analysis_data = {
    'Distribution': distribution,
    'Mean': f"{mean:.4f}",
    'Variance': f"{var:.4f}"
    }
    create_simple_download("Probability", analysis_data)

def show_sampling_distribution():
    st.header("📊 Sampling Distribution & Central Limit Theorem")
    
    # Theory Section
    with st.expander("📚 Theory and Mathematical Foundations", expanded=False):
        st.markdown("""
        <div class="theory-box">
        <h3>Central Limit Theorem (CLT)</h3>
        
        The Central Limit Theorem states that the sampling distribution of the sample mean approaches 
        a normal distribution as the sample size increases, regardless of the shape of the population distribution.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="formula-box">
        <h4>Mathematical Formulation:</h4>
        
        **Central Limit Theorem:**
        If $X_1, X_2, ..., X_n$ are independent random variables with mean $\\mu$ and variance $\\sigma^2$, then:
        
        $$\\frac{\\bar{X} - \\mu}{\\sigma/\\sqrt{n}} \\xrightarrow{d} N(0,1) \\text{ as } n \\to \\infty$$
        
        **Sample Mean Distribution:**
        $$\\bar{X} \\sim N\\left(\\mu, \\frac{\\sigma^2}{n}\\right)$$
        
        **Standard Error:**
        $$SE(\\bar{X}) = \\frac{\\sigma}{\\sqrt{n}}$$
        
        **Confidence Interval for Mean:**
        $$\\bar{x} \\pm z_{\\alpha/2} \\cdot \\frac{s}{\\sqrt{n}}$$
        
        **Sample Size for Margin of Error:**
        $$n = \\left(\\frac{z_{\\alpha/2} \\cdot \\sigma}{E}\\right)^2$$
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        ### 📖 Recommended Reading:
        - **Books:**
          - "Probability and Statistics" by DeGroot & Schervish
          - "Mathematical Statistics and Data Analysis" by John Rice
          - "Theory of Statistics" by Schervish
        
        - **Research Papers:**
          - Lévy, P. (1925). "Calcul des probabilités"
          - Lindeberg, J.W. (1922). "Eine neue Herleitung des Exponentialgesetzes"
        """)
    
    st.subheader("🎯 Interactive CLT Demonstration")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Population Parameters")
        
        # Population distribution
        pop_dist = st.selectbox("Population Distribution", 
                               ["Normal", "Uniform", "Exponential", "Chi-square"])
        pop_size = st.slider("Population Size", 1000, 10000, 5000)
        
        # Generate population
        np.random.seed(42)
        if pop_dist == "Normal":
            pop_mean = st.slider("Population Mean", -5.0, 5.0, 0.0)
            pop_std = st.slider("Population Std Dev", 0.5, 3.0, 1.0)
            population = np.random.normal(pop_mean, pop_std, pop_size)
        elif pop_dist == "Uniform":
            a = st.slider("Lower bound", 0.0, 5.0, 0.0)
            b = st.slider("Upper bound", 5.0, 15.0, 10.0)
            population = np.random.uniform(a, b, pop_size)
            pop_mean = (a + b) / 2
            pop_std = np.sqrt((b - a)**2 / 12)
        elif pop_dist == "Exponential":
            scale = st.slider("Scale parameter", 0.5, 3.0, 1.0)
            population = np.random.exponential(scale, pop_size)
            pop_mean = scale
            pop_std = scale
        else:  # Chi-square
            df = st.slider("Degrees of freedom", 1, 10, 3)
            population = np.random.chisquare(df, pop_size)
            pop_mean = df
            pop_std = np.sqrt(2 * df)
        
        st.markdown("### Sampling Parameters")
        sample_sizes = st.multiselect("Sample Sizes", [5, 10, 30, 50, 100], default=[5, 30, 100])
        num_samples = st.slider("Number of Samples", 100, 2000, 1000)
    
    with col2:
        st.markdown("### Population Statistics")
        pop_stats = pd.DataFrame({
            'Statistic': ['Mean (μ)', 'Std Dev (σ)', 'Skewness', 'Kurtosis'],
            'Value': [f"{np.mean(population):.4f}", 
                     f"{np.std(population, ddof=0):.4f}",
                     f"{stats.skew(population):.4f}", 
                     f"{stats.kurtosis(population):.4f}"]
        })
        st.dataframe(pop_stats, use_container_width=True)
    
    if sample_sizes:
        # Generate sampling distributions
        sampling_results = {}
        
        for n in sample_sizes:
            sample_means = []
            for _ in range(num_samples):
                sample = np.random.choice(population, size=n, replace=False)
                sample_means.append(np.mean(sample))
            
            sampling_results[n] = {
                'means': sample_means,
                'theoretical_mean': pop_mean,
                'theoretical_se': pop_std / np.sqrt(n),
                'empirical_mean': np.mean(sample_means),
                'empirical_se': np.std(sample_means, ddof=1)
            }
        
        # CLT Comparison Table
        st.subheader("📈 Central Limit Theorem Verification")
        
        clt_data = []
        for n in sample_sizes:
            result = sampling_results[n]
            clt_data.append({
                'Sample Size (n)': n,
                'Theoretical Mean': f"{result['theoretical_mean']:.4f}",
                'Empirical Mean': f"{result['empirical_mean']:.4f}",
                'Theoretical SE': f"{result['theoretical_se']:.4f}",
                'Empirical SE': f"{result['empirical_se']:.4f}",
                'SE Ratio': f"{result['empirical_se']/result['theoretical_se']:.4f}"
            })
        
        clt_df = pd.DataFrame(clt_data)
        st.dataframe(clt_df, use_container_width=True)
        
        # Visualizations
        st.subheader("📊 Sampling Distribution Visualization")
        
        # Create subplot figure
        n_plots = len(sample_sizes)
        fig = make_subplots(
            rows=2, cols=max(2, n_plots//2 + n_plots%2),
            subplot_titles=[f'Sample Size n={n}' for n in sample_sizes] + ['Population Distribution'],
            specs=[[{"secondary_y": False} for _ in range(max(2, n_plots//2 + n_plots%2))] for _ in range(2)]
        )
        
        colors = ['blue', 'red', 'green', 'orange', 'purple']
        
        # Plot sampling distributions
        for i, n in enumerate(sample_sizes):
            row = i // max(2, n_plots//2 + n_plots%2) + 1
            col = i % max(2, n_plots//2 + n_plots%2) + 1
            
            result = sampling_results[n]
            
            # Histogram of sample means
            fig.add_trace(
                go.Histogram(x=result['means'], nbinsx=30, name=f'Sample Means (n={n})',
                           opacity=0.7, marker_color=colors[i % len(colors)],
                           histnorm='probability density'),
                row=row, col=col
            )
            
            # Theoretical normal distribution
            x_range = np.linspace(min(result['means']), max(result['means']), 100)
            theoretical_pdf = stats.norm.pdf(x_range, result['theoretical_mean'], result['theoretical_se'])
            
            fig.add_trace(
                go.Scatter(x=x_range, y=theoretical_pdf, mode='lines',
                          name=f'Theoretical Normal (n={n})',
                          line=dict(color='black', width=2, dash='dash')),
                row=row, col=col
            )
        
        # Population distribution
        fig.add_trace(
            go.Histogram(x=population, nbinsx=50, name='Population',
                        opacity=0.7, marker_color='gray',
                        histnorm='probability density'),
            row=2, col=max(2, n_plots//2 + n_plots%2)
        )
        
        fig.update_layout(height=600, showlegend=True, 
                         title_text="Central Limit Theorem Demonstration")
        st.plotly_chart(fig, use_container_width=True)
        
        # Confidence Intervals
        st.subheader("🎯 Confidence Interval Analysis")
        
        confidence_level = st.slider("Confidence Level (%)", 90, 99, 95)
        alpha = (100 - confidence_level) / 100
        
        # Use largest sample size for CI demonstration
        n_ci = max(sample_sizes)
        sample_for_ci = np.random.choice(population, size=n_ci, replace=False)
        sample_mean = np.mean(sample_for_ci)
        sample_std = np.std(sample_for_ci, ddof=1)
        
        # Calculate confidence intervals
        z_critical = stats.norm.ppf(1 - alpha/2)
        t_critical = stats.t.ppf(1 - alpha/2, n_ci - 1)
        
        # Z-interval (known σ)
        z_margin = z_critical * (pop_std / np.sqrt(n_ci))
        z_ci_lower = sample_mean - z_margin
        z_ci_upper = sample_mean + z_margin
        
        # T-interval (unknown σ)
        t_margin = t_critical * (sample_std / np.sqrt(n_ci))
        t_ci_lower = sample_mean - t_margin
        t_ci_upper = sample_mean + t_margin
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Z-Interval (σ known)")
            st.markdown(f"""
            - **Sample Mean**: {sample_mean:.4f}
            - **Population σ**: {pop_std:.4f}
            - **Standard Error**: {pop_std/np.sqrt(n_ci):.4f}
            - **Critical Value**: ±{z_critical:.4f}
            - **Margin of Error**: ±{z_margin:.4f}
            - **{confidence_level}% CI**: [{z_ci_lower:.4f}, {z_ci_upper:.4f}]
            """)
        
        with col2:
            st.markdown("### T-Interval (σ unknown)")
            st.markdown(f"""
            - **Sample Mean**: {sample_mean:.4f}
            - **Sample s**: {sample_std:.4f}
            - **Standard Error**: {sample_std/np.sqrt(n_ci):.4f}
            - **Critical Value**: ±{t_critical:.4f}
            - **Margin of Error**: ±{t_margin:.4f}
            - **{confidence_level}% CI**: [{t_ci_lower:.4f}, {t_ci_upper:.4f}]
            """)
        
        # Check if population mean is in CI
        z_contains_mu = z_ci_lower <= pop_mean <= z_ci_upper
        t_contains_mu = t_ci_lower <= pop_mean <= t_ci_upper
        
        st.markdown(f"""
        <div class="insight-box">
        <h3>🔍 Confidence Interval Interpretation</h3>
        
        - **Population Mean (μ)**: {pop_mean:.4f}
        - **Z-Interval contains μ**: {"✅ Yes" if z_contains_mu else "❌ No"}
        - **T-Interval contains μ**: {"✅ Yes" if t_contains_mu else "❌ No"}
        - **Width difference**: {abs((t_ci_upper - t_ci_lower) - (z_ci_upper - z_ci_lower)):.4f}
        
        The {confidence_level}% confidence interval means that if we repeated this sampling process many times, 
        approximately {confidence_level}% of the intervals would contain the true population mean.
        </div>
        """, unsafe_allow_html=True)
        # At the end of show_sampling_distribution()
    if sample_sizes:
        analysis_data = {
            'Population Mean': f"{pop_mean:.4f}",
            'Population Std Dev': f"{pop_std:.4f}",
            'Population Distribution': pop_dist,
            'Sample Sizes': ', '.join(map(str, sample_sizes)),
            'Number of Simulations': num_samples,
            'Confidence Level': f"{confidence_level}%",
            'Sample Mean (largest n)': f"{sample_mean:.4f}",
            'Sample Std (largest n)': f"{sample_std:.4f}",
            'Z-Interval Lower': f"{z_ci_lower:.4f}",
            'Z-Interval Upper': f"{z_ci_upper:.4f}",
            'T-Interval Lower': f"{t_ci_lower:.4f}",
            'T-Interval Upper': f"{t_ci_upper:.4f}",
            'CI Contains True Mean': "Yes" if z_contains_mu else "No"
        }
        
        create_simple_download("Sampling Distribution", analysis_data)


def show_point_estimation():
    st.header("🎯 Point Estimation")
    
    # Theory Section
    with st.expander("📚 Theory and Mathematical Foundations", expanded=False):
        st.markdown("""
        <div class="theory-box">
        <h3>Point Estimation Theory</h3>
        
        Point estimation involves using sample data to estimate unknown population parameters. 
        The goal is to find estimators that are unbiased, consistent, and efficient.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="formula-box">
        <h4>Key Concepts and Formulas:</h4>
        
        **Method of Moments Estimator:**
        $$\\hat{\\theta}_{MM} = g^{-1}(m_1, m_2, ..., m_k)$$
        where $m_j = \\frac{1}{n}\\sum_{i=1}^n X_i^j$ is the $j$-th sample moment
        
        **Maximum Likelihood Estimator:**
        $$\\hat{\\theta}_{MLE} = \\arg\\max_{\\theta} L(\\theta) = \\arg\\max_{\\theta} \\prod_{i=1}^n f(x_i; \\theta)$$
        
        **Log-Likelihood:**
        $$\\ell(\\theta) = \\ln L(\\theta) = \\sum_{i=1}^n \\ln f(x_i; \\theta)$$
        
        **Bias:**
        $$\\text{Bias}(\\hat{\\theta}) = E[\\hat{\\theta}] - \\theta$$
        
        **Mean Squared Error:**
        $$MSE(\\hat{\\theta}) = E[(\\hat{\\theta} - \\theta)^2] = \\text{Var}(\\hat{\\theta}) + [\\text{Bias}(\\hat{\\theta})]^2$$
        
        **Fisher Information:**
        $$I(\\theta) = E\\left[\\left(\\frac{\\partial \\ell}{\\partial \\theta}\\right)^2\\right] = -E\\left[\\frac{\\partial^2 \\ell}{\\partial \\theta^2}\\right]$$
        
        **Cramér-Rao Lower Bound:**
        $$\\text{Var}(\\hat{\\theta}) \\geq \\frac{1}{nI(\\theta)}$$
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        ### 📖 Recommended Reading:
        - **Books:**
          - "Theory of Point Estimation" by Lehmann & Casella
          - "Statistical Inference" by Casella & Berger
          - "Asymptotic Statistics" by A.W. van der Vaart
        
        - **Research Papers:**
          - Fisher, R.A. (1922). "On the Mathematical Foundations of Theoretical Statistics"
          - Cramér, H. (1946). "Mathematical Methods of Statistics"
        """)
    
    st.subheader("🔬 Interactive Estimation Analysis")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Simulation Parameters")
        
        # True population parameters
        true_mean = st.slider("True Population Mean (μ)", -5.0, 5.0, 2.0, 0.1)
        true_std = st.slider("True Population Std (σ)", 0.5, 3.0, 1.5, 0.1)
        
        # Sample sizes to compare
        sample_sizes = st.multiselect("Sample Sizes", [10, 25, 50, 100, 250, 500], 
                                     default=[25, 100, 250])
        
        # Number of simulations
        n_simulations = st.slider("Number of Simulations", 100, 2000, 1000)
        
        # Estimation methods
        methods = st.multiselect("Estimation Methods", 
                                ["Sample Mean", "Sample Median", "Trimmed Mean (10%)", "MLE Normal"], 
                                default=["Sample Mean", "Sample Median", "MLE Normal"])
    
    with col2:
        st.markdown("### True Parameters")
        true_params = pd.DataFrame({
            'Parameter': ['Mean (μ)', 'Standard Deviation (σ)', 'Variance (σ²)'],
            'True Value': [f"{true_mean:.4f}", f"{true_std:.4f}", f"{true_std**2:.4f}"]
        })
        st.dataframe(true_params, use_container_width=True)
    
    if sample_sizes and methods:
        # Run simulations
        results = {}
        
        for n in sample_sizes:
            estimates = {method: [] for method in methods}
            
            np.random.seed(42)  # For reproducibility
            for _ in range(n_simulations):
                # Generate sample from normal distribution
                sample = np.random.normal(true_mean, true_std, n)
                
                if "Sample Mean" in methods:
                    estimates["Sample Mean"].append(np.mean(sample))
                
                if "Sample Median" in methods:
                    estimates["Sample Median"].append(np.median(sample))
                
                if "Trimmed Mean (10%)" in methods:
                    estimates["Trimmed Mean (10%)"].append(stats.trim_mean(sample, 0.1))
                
                if "MLE Normal" in methods:
                    # MLE for normal distribution is just the sample mean
                    estimates["MLE Normal"].append(np.mean(sample))
            
            results[n] = estimates
        
        # Calculate performance metrics
        st.subheader("📊 Estimator Performance Analysis")
        
        performance_data = []
        for n in sample_sizes:
            for method in methods:
                estimates = np.array(results[n][method])
                
                bias = np.mean(estimates) - true_mean
                variance = np.var(estimates, ddof=1)
                mse = np.mean((estimates - true_mean)**2)
                rmse = np.sqrt(mse)
                
                performance_data.append({
                    'Sample Size': n,
                    'Method': method,
                    'Bias': f"{bias:.6f}",
                    'Variance': f"{variance:.6f}",
                    'MSE': f"{mse:.6f}",
                    'RMSE': f"{rmse:.6f}",
                    'Efficiency': f"{1/mse:.2f}" if mse > 0 else "∞"
                })
        
        performance_df = pd.DataFrame(performance_data)
        st.dataframe(performance_df, use_container_width=True)
        
        # Visualization of estimates
        st.subheader("📈 Distribution of Estimates")
        
        # Create comparison plots
        n_methods = len(methods)
        n_sizes = len(sample_sizes)
        
        fig = make_subplots(
            rows=n_sizes, cols=n_methods,
            subplot_titles=[f'{method} (n={n})' for n in sample_sizes for method in methods],
            specs=[[{"secondary_y": False} for _ in range(n_methods)] for _ in range(n_sizes)]
        )
        
        colors = ['blue', 'red', 'green', 'orange']
        
        for i, n in enumerate(sample_sizes):
            for j, method in enumerate(methods):
                estimates = results[n][method]
                
                # Histogram of estimates
                fig.add_trace(
                    go.Histogram(x=estimates, nbinsx=30, name=f'{method} (n={n})',
                               opacity=0.7, marker_color=colors[j % len(colors)],
                               histnorm='probability density'),
                    row=i+1, col=j+1
                )
                
                # True parameter line
                fig.add_vline(x=true_mean, line_dash="dash", line_color="black",
                             annotation_text="True μ", row=i+1, col=j+1)
                
                # Mean of estimates
                fig.add_vline(x=np.mean(estimates), line_dash="dot", line_color="red",
                             annotation_text="Est. Mean", row=i+1, col=j+1)
        
        fig.update_layout(height=200*n_sizes, showlegend=False,
                         title_text="Distribution of Estimators Across Sample Sizes")
        st.plotly_chart(fig, use_container_width=True)
        
        # Bias and MSE trends
        st.subheader("📉 Performance Trends")
        
        # Extract bias and MSE for plotting
        bias_data = {}
        mse_data = {}
        variance_data = {}
        
        for method in methods:
            bias_data[method] = []
            mse_data[method] = []
            variance_data[method] = []
            
            for n in sample_sizes:
                estimates = np.array(results[n][method])
                bias = np.mean(estimates) - true_mean
                mse = np.mean((estimates - true_mean)**2)
                variance = np.var(estimates, ddof=1)
                
                bias_data[method].append(abs(bias))
                mse_data[method].append(mse)
                variance_data[method].append(variance)
        
        # Create trend plots
        fig_trends = make_subplots(
            rows=1, cols=3,
            subplot_titles=['Absolute Bias vs Sample Size', 'MSE vs Sample Size', 'Variance vs Sample Size']
        )
        
        for i, method in enumerate(methods):
            color = colors[i % len(colors)]
            
            # Bias trend
            fig_trends.add_trace(
                go.Scatter(x=sample_sizes, y=bias_data[method], mode='lines+markers',
                          name=method, line=dict(color=color), marker=dict(color=color)),
                row=1, col=1
            )
            
            # MSE trend
            fig_trends.add_trace(
                go.Scatter(x=sample_sizes, y=mse_data[method], mode='lines+markers',
                          name=method, line=dict(color=color), marker=dict(color=color),
                          showlegend=False),
                row=1, col=2
            )
            
            # Variance trend
            fig_trends.add_trace(
                go.Scatter(x=sample_sizes, y=variance_data[method], mode='lines+markers',
                          name=method, line=dict(color=color), marker=dict(color=color),
                          showlegend=False),
                row=1, col=3
            )
        
        fig_trends.update_xaxes(title_text="Sample Size")
        fig_trends.update_yaxes(title_text="Absolute Bias", row=1, col=1)
        fig_trends.update_yaxes(title_text="MSE", row=1, col=2)
        fig_trends.update_yaxes(title_text="Variance", row=1, col=3)
        fig_trends.update_layout(height=400, title_text="Estimator Performance vs Sample Size")
        
        st.plotly_chart(fig_trends, use_container_width=True)
        
        # Theoretical analysis
        st.subheader("🧮 Theoretical Properties")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Cramér-Rao Lower Bound")
            st.markdown("""
            For the normal distribution N(μ, σ²), the Fisher Information for μ is:
            """)
            st.latex(r"I(\mu) = \frac{1}{\sigma^2}")
            
            st.markdown("The Cramér-Rao Lower Bound for estimating μ is:")
            st.latex(r"\text{CRLB} = \frac{1}{nI(\mu)} = \frac{\sigma^2}{n}")
            
            for n in sample_sizes:
                crlb = true_std**2 / n
                st.markdown(f"- **n = {n}**: CRLB = {crlb:.6f}")
        
        # Replace the entire efficiency analysis section with this:
    with col2:
        st.markdown("### Efficiency Analysis")
        st.markdown("""
        The efficiency of an estimator is defined as the ratio of the CRLB to the estimator's variance:
        """)
        st.latex(r"\text{Efficiency} = \frac{\text{CRLB}}{\text{Var}(\hat{\theta})}")
        
        # Calculate efficiency for sample mean - SAFER VERSION
        if "Sample Mean" in methods and sample_sizes and len(sample_sizes) > 0:
            st.markdown("**Sample Mean Efficiency:**")
            
            # Get the variance data for Sample Mean method
            sample_mean_variances = variance_data.get("Sample Mean", [])
            
            for i, n in enumerate(sample_sizes):
                crlb = true_std**2 / n
                
                # Safely access variance data
                if i < len(sample_mean_variances) and sample_mean_variances[i] > 0:
                    sample_mean_var = sample_mean_variances[i]
                    efficiency = crlb / sample_mean_var
                    st.markdown(f"- **n = {n}**: {efficiency:.4f} (≈ 1.0 for large n)")
                else:
                    # Fallback: calculate theoretical efficiency
                    efficiency = 1.0  # Sample mean is efficient for normal distribution
                    st.markdown(f"- **n = {n}**: {efficiency:.4f} (theoretical)")

        
        # Key insights
        st.markdown("""
        <div class="insight-box">
        <h3>🔍 Key Insights</h3>
        
        - **Sample Mean**: Unbiased and efficient estimator for normal distribution
        - **Sample Median**: Robust but less efficient than mean for normal data
        - **Trimmed Mean**: Compromise between robustness and efficiency
        - **Bias decreases** as sample size increases (consistency)
        - **Variance decreases** proportionally to 1/n
        - **MSE approaches CRLB** for efficient estimators
        </div>
        """, unsafe_allow_html=True)
        # At the end of show_point_estimation()
    if sample_sizes and methods:
        analysis_data = {
            'True Population Mean': f"{true_mean:.4f}",
            'True Population Std': f"{true_std:.4f}",
            'Sample Sizes': ', '.join(map(str, sample_sizes)),
            'Estimation Methods': ', '.join(methods),
            'Number of Simulations': n_simulations,
            'Largest Sample Size': max(sample_sizes),
            'CRLB (n=largest)': f"{(true_std**2)/max(sample_sizes):.6f}"
        }
        
        # Add method-specific results if available
        if results:
            for method in methods:
                if method in results[max(sample_sizes)]:
                    estimates = results[max(sample_sizes)][method]
                    analysis_data[f'{method} - Mean'] = f"{np.mean(estimates):.4f}"
                    analysis_data[f'{method} - Bias'] = f"{np.mean(estimates) - true_mean:.6f}"
                    analysis_data[f'{method} - MSE'] = f"{np.mean((np.array(estimates) - true_mean)**2):.6f}"
        
        create_simple_download("Point Estimation", analysis_data)


def show_hypothesis_testing():
    st.header("🔬 Hypothesis Testing")
    
    # Theory Section
    with st.expander("📚 Theory and Mathematical Foundations", expanded=False):
        st.markdown("""
        <div class="theory-box">
        <h3>Hypothesis Testing Theory</h3>
        
        Hypothesis testing is a statistical method for making inferences about population parameters 
        based on sample data. It involves testing a null hypothesis (H₀) against an alternative hypothesis (H₁).
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="formula-box">
        <h4>Key Concepts and Formulas:</h4>
        
        **One-Sample t-test:**
        $$t = \\frac{\\bar{x} - \\mu_0}{s/\\sqrt{n}} \\sim t_{n-1}$$
        
        **Two-Sample t-test (Equal Variances):**
        $$t = \\frac{\\bar{x}_1 - \\bar{x}_2}{s_p\\sqrt{\\frac{1}{n_1} + \\frac{1}{n_2}}} \\sim t_{n_1+n_2-2}$$
        
        **Pooled Standard Deviation:**
        $$s_p = \\sqrt{\\frac{(n_1-1)s_1^2 + (n_2-1)s_2^2}{n_1+n_2-2}}$$
        
        **Paired t-test:**
        $$t = \\frac{\\bar{d}}{s_d/\\sqrt{n}} \\sim t_{n-1}$$
        
        **Chi-Square Test:**
        $$\\chi^2 = \\sum_{i=1}^{k} \\frac{(O_i - E_i)^2}{E_i} \\sim \\chi^2_{k-1}$$
        
        **F-test (ANOVA):**
        $$F = \\frac{MSB}{MSW} = \\frac{SS_B/(k-1)}{SS_W/(N-k)} \\sim F_{k-1,N-k}$$
        
        **Power Function:**
        $$\\text{Power}(\\theta) = P(\\text{Reject } H_0 | \\theta) = 1 - \\beta(\\theta)$$
        
        **Effect Size (Cohen's d):**
        $$d = \\frac{\\mu_1 - \\mu_2}{\\sigma}$$
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        ### 📖 Recommended Reading:
        - **Books:**
          - "Testing Statistical Hypotheses" by Lehmann & Romano
          - "Mathematical Statistics" by Shao
          - "Statistical Power Analysis" by Jacob Cohen
        
        - **Research Papers:**
          - Neyman, J. & Pearson, E.S. (1933). "On the Problem of the Most Efficient Tests"
          - Student (1908). "The Probable Error of a Mean"
        """)
    
    st.subheader("🎯 Interactive Hypothesis Testing")
    
    # Test selection
    test_type = st.selectbox("Select Test Type", 
                            ["One-Sample t-test", "Two-Sample t-test", "Paired t-test", 
                             "Chi-Square Goodness of Fit", "One-Way ANOVA"])
    
    if test_type == "One-Sample t-test":
        show_one_sample_test()
    elif test_type == "Two-Sample t-test":
        show_two_sample_test()
    elif test_type == "Paired t-test":
        show_paired_test()
    elif test_type == "Chi-Square Goodness of Fit":
        show_chi_square_test()
    elif test_type == "One-Way ANOVA":
        show_anova_test()

def show_one_sample_test():
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Test Parameters")
        
        # Null hypothesis value
        mu_0 = st.number_input("Null Hypothesis Mean (μ₀)", value=0.0)
        
        # Sample parameters
        sample_size = st.slider("Sample Size", 10, 100, 30)
        sample_mean = st.number_input("Sample Mean (x̄)", value=2.0)
        sample_std = st.number_input("Sample Standard Deviation (s)", value=3.0, min_value=0.1)
        
        # Test parameters
        alpha = st.selectbox("Significance Level (α)", [0.01, 0.05, 0.10], index=1)
        alternative = st.selectbox("Alternative Hypothesis", 
                                 ["Two-sided (μ ≠ μ₀)", "Greater than (μ > μ₀)", "Less than (μ < μ₀)"])
        
        # Calculate test statistic
        t_stat = (sample_mean - mu_0) / (sample_std / np.sqrt(sample_size))
        df = sample_size - 1
        
        # Calculate p-value
        if "Two-sided" in alternative:
            p_value = 2 * (1 - stats.t.cdf(abs(t_stat), df))
            critical_values = [stats.t.ppf(alpha/2, df), stats.t.ppf(1-alpha/2, df)]
        elif "Greater" in alternative:
            p_value = 1 - stats.t.cdf(t_stat, df)
            critical_values = [stats.t.ppf(1-alpha, df)]
        else:  # Less than
            p_value = stats.t.cdf(t_stat, df)
            critical_values = [stats.t.ppf(alpha, df)]
        
        # Decision
        reject_null = p_value < alpha
        
        st.markdown("### Results")
        st.metric("t-statistic", f"{t_stat:.4f}")
        st.metric("p-value", f"{p_value:.4f}")
        st.metric("Decision", "Reject H₀" if reject_null else "Fail to Reject H₀")
    
    with col2:
        # Visualization
        x = np.linspace(-4, 4, 1000)
        y = stats.t.pdf(x, df)
        
        fig = go.Figure()
        
        # t-distribution
        fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='t-distribution',
                                line=dict(color='blue', width=2)))
        
        # Critical region(s)
        if "Two-sided" in alternative:
            # Left tail
            x_left = x[x <= critical_values[0]]
            y_left = stats.t.pdf(x_left, df)
            fig.add_trace(go.Scatter(x=x_left, y=y_left, fill='tonexty', fillcolor='rgba(255,0,0,0.3)',
                                   mode='none', name='Critical Region (Left)'))
            
            # Right tail
            x_right = x[x >= critical_values[1]]
            y_right = stats.t.pdf(x_right, df)
            fig.add_trace(go.Scatter(x=x_right, y=y_right, fill='tonexty', fillcolor='rgba(255,0,0,0.3)',
                                   mode='none', name='Critical Region (Right)'))
        elif "Greater" in alternative:
            x_right = x[x >= critical_values[0]]
            y_right = stats.t.pdf(x_right, df)
            fig.add_trace(go.Scatter(x=x_right, y=y_right, fill='tonexty', fillcolor='rgba(255,0,0,0.3)',
                                   mode='none', name='Critical Region'))
        else:
            x_left = x[x <= critical_values[0]]
            y_left = stats.t.pdf(x_left, df)
            fig.add_trace(go.Scatter(x=x_left, y=y_left, fill='tonexty', fillcolor='rgba(255,0,0,0.3)',
                                   mode='none', name='Critical Region'))
        
        # Test statistic
        fig.add_vline(x=t_stat, line_dash="dash", line_color="red", line_width=3,
                     annotation_text=f"t = {t_stat:.4f}")
        
        # Critical values
        for cv in critical_values:
            fig.add_vline(x=cv, line_dash="dot", line_color="orange",
                         annotation_text=f"Critical = {cv:.4f}")
        
        fig.update_layout(title="One-Sample t-test Visualization",
                         xaxis_title="t-value", yaxis_title="Density",
                         height=400)
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Power analysis
        st.markdown("### Power Analysis")
        
        # Effect sizes to test
        effect_sizes = np.linspace(-3, 3, 100)
        true_means = mu_0 + effect_sizes * sample_std
        
        powers = []
        for true_mean in true_means:
            # Calculate power for each true mean
            if "Two-sided" in alternative:
                power = (stats.t.cdf(critical_values[0], df, (true_mean - mu_0)/(sample_std/np.sqrt(sample_size))) + 
                        (1 - stats.t.cdf(critical_values[1], df, (true_mean - mu_0)/(sample_std/np.sqrt(sample_size)))))
            elif "Greater" in alternative:
                power = 1 - stats.t.cdf(critical_values[0], df, (true_mean - mu_0)/(sample_std/np.sqrt(sample_size)))
            else:
                power = stats.t.cdf(critical_values[0], df, (true_mean - mu_0)/(sample_std/np.sqrt(sample_size)))
            powers.append(power)
        
        fig_power = go.Figure()
        fig_power.add_trace(go.Scatter(x=effect_sizes, y=powers, mode='lines',
                                      name='Power Function', line=dict(color='green', width=3)))
        fig_power.add_hline(y=0.8, line_dash="dash", line_color="red",
                           annotation_text="Power = 0.8")
        fig_power.add_vline(x=(sample_mean - mu_0)/sample_std, line_dash="dot", line_color="blue",
                           annotation_text="Current Effect Size")
        
        fig_power.update_layout(title="Statistical Power vs Effect Size",
                               xaxis_title="Effect Size (Cohen's d)", yaxis_title="Power",
                               height=300)
        
        st.plotly_chart(fig_power, use_container_width=True)
        analysis_data = {
    'Test Type': 'One-Sample t-test',
    'Null Hypothesis Mean': f"{mu_0:.4f}",
    'Sample Size': sample_size,
    'Sample Mean': f"{sample_mean:.4f}",
    'Sample Std Dev': f"{sample_std:.4f}",
    't-statistic': f"{t_stat:.4f}",
    'Degrees of Freedom': df,
    'p-value': f"{p_value:.6f}",
    'Significance Level': alpha,
    'Alternative Hypothesis': alternative,
    'Critical Value(s)': ', '.join([f"{cv:.4f}" for cv in critical_values]),
    'Decision': "Reject H₀" if reject_null else "Fail to Reject H₀",
    'Test Result': "Statistically Significant" if reject_null else "Not Statistically Significant"
    }

    create_simple_download("Hypothesis Testing - One Sample t-test", analysis_data)

def show_two_sample_test():
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Sample Parameters")
        
        # Group 1
        st.markdown("**Group 1:**")
        n1 = st.slider("Sample Size 1", 10, 100, 25)
        mean1 = st.number_input("Sample Mean 1", value=10.0)
        std1 = st.number_input("Sample Std 1", value=2.0, min_value=0.1)
        
        # Group 2
        st.markdown("**Group 2:**")
        n2 = st.slider("Sample Size 2", 10, 100, 30)
        mean2 = st.number_input("Sample Mean 2", value=12.0)
        std2 = st.number_input("Sample Std 2", value=2.5, min_value=0.1)
        
        # Test parameters
        alpha = st.selectbox("Significance Level (α)", [0.01, 0.05, 0.10], index=1)
        equal_var = st.checkbox("Assume Equal Variances", value=True)
        
        # Calculate test statistic
        if equal_var:
            # Pooled standard deviation
            sp = np.sqrt(((n1-1)*std1**2 + (n2-1)*std2**2) / (n1+n2-2))
            se = sp * np.sqrt(1/n1 + 1/n2)
            df = n1 + n2 - 2
        else:
            # Welch's t-test
            se = np.sqrt(std1**2/n1 + std2**2/n2)
            df = (std1**2/n1 + std2**2/n2)**2 / ((std1**2/n1)**2/(n1-1) + (std2**2/n2)**2/(n2-1))
        
        t_stat = (mean1 - mean2) / se
        p_value = 2 * (1 - stats.t.cdf(abs(t_stat), df))
        critical_value = stats.t.ppf(1-alpha/2, df)
        
        reject_null = abs(t_stat) > critical_value
        
        st.markdown("### Results")
        st.metric("t-statistic", f"{t_stat:.4f}")
        st.metric("Degrees of Freedom", f"{df:.2f}")
        st.metric("p-value", f"{p_value:.4f}")
        st.metric("Decision", "Reject H₀" if reject_null else "Fail to Reject H₀")
    
    with col2:
        # Generate sample data for visualization
        np.random.seed(42)
        sample1 = np.random.normal(mean1, std1, n1)
        sample2 = np.random.normal(mean2, std2, n2)
        
        # Box plots comparison
        fig = make_subplots(rows=2, cols=2,
                           subplot_titles=['Box Plot Comparison', 't-test Visualization',
                                         'Sample Distributions', 'Effect Size'],
                           specs=[[{"colspan": 1}, {"colspan": 1}],
                                  [{"colspan": 1}, {"colspan": 1}]])
        
        # Box plots
        fig.add_trace(go.Box(y=sample1, name='Group 1', boxpoints='outliers'), row=1, col=1)
        fig.add_trace(go.Box(y=sample2, name='Group 2', boxpoints='outliers'), row=1, col=2)
        
        # t-distribution with critical regions
        x = np.linspace(-4, 4, 1000)
        y = stats.t.pdf(x, df)
        
        fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='t-distribution',
                                line=dict(color='blue', width=2)), row=1, col=2)
        
        # Critical regions
        x_left = x[x <= -critical_value]
        y_left = stats.t.pdf(x_left, df)
        x_right = x[x >= critical_value]
        y_right = stats.t.pdf(x_right, df)
        
        fig.add_trace(go.Scatter(x=x_left, y=y_left, fill='tonexty', fillcolor='rgba(255,0,0,0.3)',
                               mode='none', name='Critical Region'), row=1, col=2)
        fig.add_trace(go.Scatter(x=x_right, y=y_right, fill='tonexty', fillcolor='rgba(255,0,0,0.3)',
                               mode='none', name='Critical Region'), row=1, col=2)
        
        # Test statistic line
        fig.add_vline(x=t_stat, line_dash="dash", line_color="red", line_width=3,
                     annotation_text=f"t = {t_stat:.4f}", row=1, col=2)
        
        # Sample distributions
        fig.add_trace(go.Histogram(x=sample1, name='Group 1', opacity=0.7, nbinsx=20), row=2, col=1)
        fig.add_trace(go.Histogram(x=sample2, name='Group 2', opacity=0.7, nbinsx=20), row=2, col=1)
        
        # Effect size (Cohen's d)
        pooled_std = np.sqrt(((n1-1)*std1**2 + (n2-1)*std2**2) / (n1+n2-2))
        cohens_d = (mean1 - mean2) / pooled_std
        
        # Effect size interpretation
        if abs(cohens_d) < 0.2:
            effect_size_text = "Small"
        elif abs(cohens_d) < 0.5:
            effect_size_text = "Medium"
        elif abs(cohens_d) < 0.8:
            effect_size_text = "Large"
        else:
            effect_size_text = "Very Large"
        
        fig.add_trace(go.Bar(x=['Cohen\'s d'], y=[cohens_d], name='Effect Size',
                            text=[f'd = {cohens_d:.3f}<br>({effect_size_text})'],
                            textposition='auto'), row=2, col=2)
        
        fig.update_layout(height=600, showlegend=True, title_text="Two-Sample t-test Analysis")
        st.plotly_chart(fig, use_container_width=True)
        
        # Confidence interval for difference
        st.markdown("### Confidence Interval for Difference")
        margin_error = critical_value * se
        ci_lower = (mean1 - mean2) - margin_error
        ci_upper = (mean1 - mean2) + margin_error
        
        st.markdown(f"""
        **95% Confidence Interval for μ₁ - μ₂:**
        [{ci_lower:.4f}, {ci_upper:.4f}]
        
        **Interpretation:** We are 95% confident that the true difference between population means lies in this interval.
        {"The interval does not contain 0, supporting the alternative hypothesis." if 0 < ci_lower or 0 > ci_upper else "The interval contains 0, consistent with the null hypothesis."}
        """)
        analysis_data = {
        'Test Type': 'Two-Sample t-test',
        'Group 1 Size': n1,
        'Group 1 Mean': f"{mean1:.4f}",
        'Group 1 Std': f"{std1:.4f}",
        'Group 2 Size': n2,
        'Group 2 Mean': f"{mean2:.4f}",
        'Group 2 Std': f"{std2:.4f}",
        'Equal Variances Assumed': "Yes" if equal_var else "No",
        't-statistic': f"{t_stat:.4f}",
        'Degrees of Freedom': f"{df:.2f}",
        'p-value': f"{p_value:.6f}",
        'Significance Level': alpha,
        'Mean Difference': f"{mean1 - mean2:.4f}",
        'Cohens d (Effect Size)': f"{cohens_d:.4f}",
        'Effect Size Interpretation': effect_size_text,
        'Decision': "Reject H₀" if reject_null else "Fail to Reject H₀",
        '95% CI Lower': f"{ci_lower:.4f}",
        '95% CI Upper': f"{ci_upper:.4f}"
        }

    create_simple_download("Hypothesis Testing - Two Sample t-test", analysis_data)



def show_paired_test():
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Data Generation")
        
        # Parameters for generating paired data
        n_pairs = st.slider("Number of Pairs", 10, 100, 25)
        baseline_mean = st.number_input("Baseline Mean", value=50.0)
        baseline_std = st.number_input("Baseline Std", value=10.0, min_value=0.1)
        true_effect = st.number_input("True Effect (After - Before)", value=3.0)
        noise_std = st.number_input("Measurement Noise Std", value=5.0, min_value=0.1)
        
        # Test parameters
        alpha = st.selectbox("Significance Level (α)", [0.01, 0.05, 0.10], index=1)
        
        # Generate paired data
        np.random.seed(42)
        before = np.random.normal(baseline_mean, baseline_std, n_pairs)
        after = before + true_effect + np.random.normal(0, noise_std, n_pairs)
        differences = after - before
        
        # Calculate test statistics
        mean_diff = np.mean(differences)
        std_diff = np.std(differences, ddof=1)
        t_stat = mean_diff / (std_diff / np.sqrt(n_pairs))
        df = n_pairs - 1
        p_value = 2 * (1 - stats.t.cdf(abs(t_stat), df))
        critical_value = stats.t.ppf(1-alpha/2, df)
        
        reject_null = abs(t_stat) > critical_value
        
        st.markdown("### Test Results")
        st.metric("Mean Difference", f"{mean_diff:.4f}")
        st.metric("t-statistic", f"{t_stat:.4f}")
        st.metric("p-value", f"{p_value:.4f}")
        st.metric("Decision", "Reject H₀" if reject_null else "Fail to Reject H₀")
    
    with col2:
        # Create visualizations
        fig = make_subplots(rows=2, cols=2,
                           subplot_titles=['Before vs After', 'Differences Distribution',
                                         'Paired Differences Plot', 't-test Visualization'])
        
        # Scatter plot: Before vs After
        fig.add_trace(go.Scatter(x=before, y=after, mode='markers',
                               name='Data Points', marker=dict(size=8, opacity=0.7)), row=1, col=1)
        
        # Add diagonal line (no change)
        min_val = min(before.min(), after.min())
        max_val = max(before.max(), after.max())
        fig.add_trace(go.Scatter(x=[min_val, max_val], y=[min_val, max_val],
                               mode='lines', name='No Change Line',
                               line=dict(dash='dash', color='red')), row=1, col=1)
        
        # Histogram of differences
        fig.add_trace(go.Histogram(x=differences, nbinsx=20, name='Differences',
                                 opacity=0.7, histnorm='probability density'), row=1, col=2)
        
        # Add normal overlay
        x_norm = np.linspace(differences.min(), differences.max(), 100)
        y_norm = stats.norm.pdf(x_norm, mean_diff, std_diff)
        fig.add_trace(go.Scatter(x=x_norm, y=y_norm, mode='lines',
                               name='Normal Fit', line=dict(color='red', width=2)), row=1, col=2)
        
        # Paired differences plot
        pair_indices = np.arange(1, n_pairs + 1)
        fig.add_trace(go.Scatter(x=pair_indices, y=before, mode='markers+lines',
                               name='Before', line=dict(color='blue')), row=2, col=1)
        fig.add_trace(go.Scatter(x=pair_indices, y=after, mode='markers+lines',
                               name='After', line=dict(color='red')), row=2, col=1)
        
        # t-distribution with test statistic
        x_t = np.linspace(-4, 4, 1000)
        y_t = stats.t.pdf(x_t, df)
        fig.add_trace(go.Scatter(x=x_t, y=y_t, mode='lines',
                               name='t-distribution', line=dict(color='blue')), row=2, col=2)
        
        # Critical regions
        x_left = x_t[x_t <= -critical_value]
        y_left = stats.t.pdf(x_left, df)
        x_right = x_t[x_t >= critical_value]
        y_right = stats.t.pdf(x_right, df)
        
        fig.add_trace(go.Scatter(x=x_left, y=y_left, fill='tonexty',
                               fillcolor='rgba(255,0,0,0.3)', mode='none',
                               name='Critical Region'), row=2, col=2)
        fig.add_trace(go.Scatter(x=x_right, y=y_right, fill='tonexty',
                               fillcolor='rgba(255,0,0,0.3)', mode='none',
                               name='Critical Region'), row=2, col=2)
        
        # Test statistic line
        fig.add_vline(x=t_stat, line_dash="dash", line_color="red", line_width=3,
                     annotation_text=f"t = {t_stat:.4f}", row=2, col=2)
        
        fig.update_layout(height=600, showlegend=True, title_text="Paired t-test Analysis")
        fig.update_xaxes(title_text="Before", row=1, col=1)
        fig.update_yaxes(title_text="After", row=1, col=1)
        fig.update_xaxes(title_text="Difference", row=1, col=2)
        fig.update_xaxes(title_text="Pair Number", row=2, col=1)
        fig.update_yaxes(title_text="Value", row=2, col=1)
        fig.update_xaxes(title_text="t-value", row=2, col=2)
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Summary statistics
        st.markdown("### Summary Statistics")
        
        summary_data = pd.DataFrame({
            'Statistic': ['Before Mean', 'After Mean', 'Mean Difference', 'Std of Differences',
                         'Effect Size (d)', '95% CI Lower', '95% CI Upper'],
            'Value': [f"{np.mean(before):.4f}", f"{np.mean(after):.4f}", f"{mean_diff:.4f}",
                     f"{std_diff:.4f}", f"{mean_diff/std_diff:.4f}",
                     f"{mean_diff - critical_value * std_diff/np.sqrt(n_pairs):.4f}",
                     f"{mean_diff + critical_value * std_diff/np.sqrt(n_pairs):.4f}"]
        })
        
        st.dataframe(summary_data, use_container_width=True)
        analysis_data = {
    'Test Type': 'Paired t-test',
    'Number of Pairs': n_pairs,
    'Before Mean': f"{np.mean(before):.4f}",
    'After Mean': f"{np.mean(after):.4f}",
    'Mean Difference': f"{mean_diff:.4f}",
    'Std of Differences': f"{std_diff:.4f}",
    'True Effect': f"{true_effect:.4f}",
    't-statistic': f"{t_stat:.4f}",
    'Degrees of Freedom': df,
    'p-value': f"{p_value:.6f}",
    'Significance Level': alpha,
    'Effect Size (d)': f"{mean_diff/std_diff:.4f}",
    'Decision': "Reject H₀" if reject_null else "Fail to Reject H₀",
    '95% CI Lower': f"{mean_diff - critical_value * std_diff/np.sqrt(n_pairs):.4f}",
    '95% CI Upper': f"{mean_diff + critical_value * std_diff/np.sqrt(n_pairs):.4f}"
    }

    create_simple_download("Hypothesis Testing - Paired t-test", analysis_data)

def show_chi_square_test():
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Test Parameters")
        
        # Choose test type
        test_subtype = st.selectbox("Chi-Square Test Type", 
                                   ["Goodness of Fit", "Test of Independence"])
        
        if test_subtype == "Goodness of Fit":
            # Expected probabilities
            st.markdown("**Expected Probabilities:**")
            n_categories = st.slider("Number of Categories", 3, 8, 4)
            
            expected_probs = []
            for i in range(n_categories):
                prob = st.number_input(f"Category {i+1} Probability", 
                                     min_value=0.0, max_value=1.0, 
                                     value=1/n_categories, key=f"prob_{i}")
                expected_probs.append(prob)
            
            # Normalize probabilities
            total_prob = sum(expected_probs)
            if total_prob > 0:
                expected_probs = [p/total_prob for p in expected_probs]
            
            # Sample size
            sample_size = st.slider("Sample Size", 50, 500, 200)
            
            # Generate observed frequencies
            np.random.seed(42)
            observed = np.random.multinomial(sample_size, expected_probs)
            expected = [sample_size * p for p in expected_probs]
            
            # Calculate chi-square statistic
            chi2_stat = sum((obs - exp)**2 / exp for obs, exp in zip(observed, expected))
            df = n_categories - 1
            p_value = 1 - stats.chi2.cdf(chi2_stat, df)
            
        else:  # Test of Independence
            st.markdown("**Contingency Table:**")
            rows = st.slider("Number of Rows", 2, 4, 2)
            cols = st.slider("Number of Columns", 2, 4, 3)
            
            # Create contingency table
            observed_matrix = []
            for i in range(rows):
                row = []
                for j in range(cols):
                    val = st.number_input(f"Cell ({i+1},{j+1})", 
                                        min_value=0, value=20, key=f"cell_{i}_{j}")
                    row.append(val)
                observed_matrix.append(row)
            
            observed = np.array(observed_matrix)
            
            # Calculate expected frequencies
            row_totals = observed.sum(axis=1)
            col_totals = observed.sum(axis=0)
            grand_total = observed.sum()
            
            expected = np.outer(row_totals, col_totals) / grand_total
            
            # Calculate chi-square statistic
            chi2_stat = np.sum((observed - expected)**2 / expected)
            df = (rows - 1) * (cols - 1)
            p_value = 1 - stats.chi2.cdf(chi2_stat, df)
        
        alpha = st.selectbox("Significance Level (α)", [0.01, 0.05, 0.10], index=1)
        critical_value = stats.chi2.ppf(1-alpha, df)
        reject_null = chi2_stat > critical_value
        
        st.markdown("### Test Results")
        st.metric("χ² statistic", f"{chi2_stat:.4f}")
        st.metric("Degrees of Freedom", f"{df}")
        st.metric("p-value", f"{p_value:.4f}")
        st.metric("Critical Value", f"{critical_value:.4f}")
        st.metric("Decision", "Reject H₀" if reject_null else "Fail to Reject H₀")
    
    with col2:
        if test_subtype == "Goodness of Fit":
            # Visualization for goodness of fit
            fig = make_subplots(rows=2, cols=2,
                               subplot_titles=['Observed vs Expected', 'Chi-Square Distribution',
                                             'Standardized Residuals', 'Category Comparison'])
            
            categories = [f"Cat {i+1}" for i in range(n_categories)]
            
            # Bar chart: Observed vs Expected
            fig.add_trace(go.Bar(x=categories, y=observed, name='Observed',
                               opacity=0.7, marker_color='blue'), row=1, col=1)
            fig.add_trace(go.Bar(x=categories, y=expected, name='Expected',
                               opacity=0.7, marker_color='red'), row=1, col=1)
            
            # Chi-square distribution
            x_chi = np.linspace(0, max(chi2_stat * 1.5, critical_value * 1.5), 1000)
            y_chi = stats.chi2.pdf(x_chi, df)
            
            fig.add_trace(go.Scatter(x=x_chi, y=y_chi, mode='lines',
                                   name='Chi-Square Distribution',
                                   line=dict(color='blue', width=2)), row=1, col=2)
            
            # Critical region
            x_crit = x_chi[x_chi >= critical_value]
            y_crit = stats.chi2.pdf(x_crit, df)
            fig.add_trace(go.Scatter(x=x_crit, y=y_crit, fill='tonexty',
                                   fillcolor='rgba(255,0,0,0.3)', mode='none',
                                   name='Critical Region'), row=1, col=2)
            
            # Test statistic line
            fig.add_vline(x=chi2_stat, line_dash="dash", line_color="red", line_width=3,
                         annotation_text=f"χ² = {chi2_stat:.4f}", row=1, col=2)
            
            # Standardized residuals
            std_residuals = [(obs - exp) / np.sqrt(exp) for obs, exp in zip(observed, expected)]
            colors = ['red' if abs(r) > 2 else 'blue' for r in std_residuals]
            
            fig.add_trace(go.Bar(x=categories, y=std_residuals, name='Std Residuals',
                               marker_color=colors), row=2, col=1)
            fig.add_hline(y=2, line_dash="dash", line_color="red", row=2, col=1)
            fig.add_hline(y=-2, line_dash="dash", line_color="red", row=2, col=1)
            
            # Contribution to chi-square
            contributions = [(obs - exp)**2 / exp for obs, exp in zip(observed, expected)]
            fig.add_trace(go.Bar(x=categories, y=contributions, name='Chi-Square Contribution',
                               marker_color='green'), row=2, col=2)
            
        else:  # Test of Independence
            # Heatmap and analysis for contingency table
            fig = make_subplots(rows=2, cols=2,
                               subplot_titles=['Observed Frequencies', 'Expected Frequencies',
                                             'Standardized Residuals', 'Chi-Square Distribution'])
            
            # Observed frequencies heatmap
            fig.add_trace(go.Heatmap(z=observed, colorscale='Blues',
                                   name='Observed', showscale=False,
                                   text=observed, texttemplate="%{text}",
                                   textfont={"size": 12}), row=1, col=1)
            
            # Expected frequencies heatmap
            fig.add_trace(go.Heatmap(z=expected, colorscale='Reds',
                                   name='Expected', showscale=False,
                                   text=np.round(expected, 1), texttemplate="%{text}",
                                   textfont={"size": 12}), row=1, col=2)
            
            # Standardized residuals
            std_residuals = (observed - expected) / np.sqrt(expected)
            fig.add_trace(go.Heatmap(z=std_residuals, colorscale='RdBu',
                                   name='Std Residuals', 
                                   text=np.round(std_residuals, 2), texttemplate="%{text}",
                                   textfont={"size": 12}), row=2, col=1)
            
            # Chi-square distribution
            x_chi = np.linspace(0, max(chi2_stat * 1.5, critical_value * 1.5), 1000)
            y_chi = stats.chi2.pdf(x_chi, df)
            
            fig.add_trace(go.Scatter(x=x_chi, y=y_chi, mode='lines',
                                   name='Chi-Square Distribution',
                                   line=dict(color='blue', width=2)), row=2, col=2)
            
            # Critical region
            x_crit = x_chi[x_chi >= critical_value]
            y_crit = stats.chi2.pdf(x_crit, df)
            fig.add_trace(go.Scatter(x=x_crit, y=y_crit, fill='tonexty',
                                   fillcolor='rgba(255,0,0,0.3)', mode='none',
                                   name='Critical Region'), row=2, col=2)
            
            # Test statistic line
            fig.add_vline(x=chi2_stat, line_dash="dash", line_color="red", line_width=3,
                         annotation_text=f"χ² = {chi2_stat:.4f}", row=2, col=2)
        
        fig.update_layout(height=600, showlegend=True, title_text="Chi-Square Test Analysis")
        st.plotly_chart(fig, use_container_width=True)
        analysis_data = {
    'Test Type': f'Chi-Square {test_subtype}',
    'Chi-Square Statistic': f"{chi2_stat:.4f}",
    'Degrees of Freedom': df,
    'p-value': f"{p_value:.6f}",
    'Significance Level': alpha,
    'Critical Value': f"{critical_value:.4f}",
    'Decision': "Reject H₀" if reject_null else "Fail to Reject H₀"
}

    if test_subtype == "Goodness of Fit":
        analysis_data.update({
            'Number of Categories': n_categories,
            'Sample Size': sample_size,
            'Expected Probabilities': ', '.join([f"{p:.3f}" for p in expected_probs])
        })
    else:
        analysis_data.update({
            'Table Dimensions': f"{rows} x {cols}",
            'Total Observations': int(observed.sum())
        })

    create_simple_download("Hypothesis Testing - Chi-Square", analysis_data)
def show_anova_test():
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### ANOVA Parameters")
        
        # Number of groups
        n_groups = st.slider("Number of Groups", 3, 6, 3)
        
        # Sample sizes and parameters for each group
        group_data = []
        group_means = []
        group_stds = []
        
        for i in range(n_groups):
            st.markdown(f"**Group {i+1}:**")
            n = st.slider(f"Sample Size {i+1}", 10, 50, 20, key=f"n_{i}")
            mean = st.number_input(f"Mean {i+1}", value=10.0 + i*2, key=f"mean_{i}")
            std = st.number_input(f"Std Dev {i+1}", value=2.0, min_value=0.1, key=f"std_{i}")
            
            group_means.append(mean)
            group_stds.append(std)
            
            # Generate sample data
            np.random.seed(42 + i)
            data = np.random.normal(mean, std, n)
            group_data.append(data)
        
        # Calculate ANOVA
        f_stat, p_value = stats.f_oneway(*group_data)
        
        # Manual ANOVA calculations for educational purposes
        all_data = np.concatenate(group_data)
        grand_mean = np.mean(all_data)
        
        # Sum of squares
        ss_between = sum(len(group) * (np.mean(group) - grand_mean)**2 for group in group_data)
        ss_within = sum(np.sum((group - np.mean(group))**2) for group in group_data)
        ss_total = ss_between + ss_within
        
        # Degrees of freedom
        df_between = n_groups - 1
        df_within = len(all_data) - n_groups
        df_total = len(all_data) - 1
        
        # Mean squares
        ms_between = ss_between / df_between
        ms_within = ss_within / df_within
        
        # F-statistic
        f_stat_manual = ms_between / ms_within
        
        alpha = st.selectbox("Significance Level (α)", [0.01, 0.05, 0.10], index=1)
        critical_value = stats.f.ppf(1-alpha, df_between, df_within)
        reject_null = f_stat > critical_value
        
        st.markdown("### ANOVA Results")
        st.metric("F-statistic", f"{f_stat:.4f}")
        st.metric("p-value", f"{p_value:.4f}")
        st.metric("Critical Value", f"{critical_value:.4f}")
        st.metric("Decision", "Reject H₀" if reject_null else "Fail to Reject H₀")
    
    with col2:
        # ANOVA Table
        st.markdown("### ANOVA Table")
        anova_table = pd.DataFrame({
            'Source': ['Between Groups', 'Within Groups', 'Total'],
            'SS': [f"{ss_between:.4f}", f"{ss_within:.4f}", f"{ss_total:.4f}"],
            'df': [df_between, df_within, df_total],
            'MS': [f"{ms_between:.4f}", f"{ms_within:.4f}", ""],
            'F': [f"{f_stat_manual:.4f}", "", ""],
            'p-value': [f"{p_value:.4f}", "", ""]
        })
        st.dataframe(anova_table, use_container_width=True)
        
        # Visualizations
        fig = make_subplots(rows=2, cols=2,
                           subplot_titles=['Box Plots by Group', 'F-Distribution',
                                         'Group Means with Error Bars', 'Residual Analysis'])
        
        # Box plots
        for i, data in enumerate(group_data):
            fig.add_trace(go.Box(y=data, name=f'Group {i+1}', boxpoints='outliers'), row=1, col=1)
        
        # F-distribution
        x_f = np.linspace(0, max(f_stat * 1.5, critical_value * 1.5), 1000)
        y_f = stats.f.pdf(x_f, df_between, df_within)
        
        fig.add_trace(go.Scatter(x=x_f, y=y_f, mode='lines',
                               name='F-Distribution', line=dict(color='blue', width=2)), row=1, col=2)
        
        # Critical region
        x_crit = x_f[x_f >= critical_value]
        y_crit = stats.f.pdf(x_crit, df_between, df_within)
        fig.add_trace(go.Scatter(x=x_crit, y=y_crit, fill='tonexty',
                               fillcolor='rgba(255,0,0,0.3)', mode='none',
                               name='Critical Region'), row=1, col=2)
        
        # F-statistic line
        fig.add_vline(x=f_stat, line_dash="dash", line_color="red", line_width=3,
                     annotation_text=f"F = {f_stat:.4f}", row=1, col=2)
        
        # Group means with error bars
        group_names = [f'Group {i+1}' for i in range(n_groups)]
        sample_means = [np.mean(data) for data in group_data]
        sample_stds = [np.std(data, ddof=1) for data in group_data]
        sample_ses = [std/np.sqrt(len(data)) for std, data in zip(sample_stds, group_data)]
        
        fig.add_trace(go.Scatter(x=group_names, y=sample_means,
                               error_y=dict(type='data', array=sample_ses),
                               mode='markers', marker=dict(size=10),
                               name='Group Means'), row=2, col=1)
        
        # Grand mean line
        fig.add_hline(y=grand_mean, line_dash="dash", line_color="red",
                     annotation_text=f"Grand Mean = {grand_mean:.2f}", row=2, col=1)
        
        # Residual analysis
        residuals = []
        group_labels = []
        for i, data in enumerate(group_data):
            group_mean = np.mean(data)
            group_residuals = data - group_mean
            residuals.extend(group_residuals)
            group_labels.extend([f'Group {i+1}'] * len(data))
        
        fig.add_trace(go.Histogram(x=residuals, nbinsx=20, name='Residuals',
                                 opacity=0.7, histnorm='probability density'), row=2, col=2)
        
        # Normal overlay for residuals
        residuals = np.array(residuals)
        x_norm = np.linspace(residuals.min(), residuals.max(), 100)
        y_norm = stats.norm.pdf(x_norm, np.mean(residuals), np.std(residuals))
        fig.add_trace(go.Scatter(x=x_norm, y=y_norm, mode='lines',
                               name='Normal Fit', line=dict(color='red', width=2)), row=2, col=2)
        
        fig.update_layout(height=600, showlegend=True, title_text="One-Way ANOVA Analysis")
        fig.update_xaxes(title_text="Group", row=1, col=1)
        fig.update_yaxes(title_text="Value", row=1, col=1)
        fig.update_xaxes(title_text="F-value", row=1, col=2)
        fig.update_yaxes(title_text="Density", row=1, col=2)
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Effect size (Eta-squared)
        eta_squared = ss_between / ss_total
        
        # Post-hoc analysis suggestion
        st.markdown("### Effect Size and Post-hoc Analysis")
        
        col1_effect, col2_effect = st.columns(2)
        
        with col1_effect:
            st.markdown(f"""
            **Effect Size (η²):** {eta_squared:.4f}
            
            **Interpretation:**
            - η² < 0.01: Small effect
            - η² = 0.06: Medium effect  
            - η² ≥ 0.14: Large effect
            
            **Current Effect:** {"Small" if eta_squared < 0.01 else "Medium" if eta_squared < 0.14 else "Large"}
            """)
        
        with col2_effect:
            if reject_null:
                st.markdown("""
                **Post-hoc Analysis Needed:**
                
                Since the F-test is significant, consider:
                - Tukey's HSD test
                - Bonferroni correction
                - Scheffé's method
                
                These tests will identify which specific groups differ from each other.
                """)
            else:
                st.markdown("""
                **No Post-hoc Analysis Needed:**
                
                The F-test is not significant, indicating no evidence of differences between group means.
                """)
        analysis_data = {
    'Test Type': 'One-Way ANOVA',
    'Number of Groups': n_groups,
    'F-statistic': f"{f_stat:.4f}",
    'p-value': f"{p_value:.6f}",
    'Significance Level': alpha,
    'Critical Value': f"{critical_value:.4f}",
    'Sum of Squares Between': f"{ss_between:.4f}",
    'Sum of Squares Within': f"{ss_within:.4f}",
    'Sum of Squares Total': f"{ss_total:.4f}",
    'Degrees of Freedom Between': df_between,
    'Degrees of Freedom Within': df_within,
    'Mean Square Between': f"{ms_between:.4f}",
    'Mean Square Within': f"{ms_within:.4f}",
    'Effect Size (Eta-squared)': f"{eta_squared:.4f}",
    'Effect Size Interpretation': "Small" if eta_squared < 0.01 else "Medium" if eta_squared < 0.14 else "Large",
    'Grand Mean': f"{grand_mean:.4f}",
    'Decision': "Reject H₀" if reject_null else "Fail to Reject H₀"
}

    # Add group-specific data
    for i, data in enumerate(group_data):
        analysis_data[f'Group {i+1} Mean'] = f"{np.mean(data):.4f}"
        analysis_data[f'Group {i+1} Size'] = len(data)

    create_simple_download("Hypothesis Testing - ANOVA", analysis_data)


if __name__ == "__main__":
    main()