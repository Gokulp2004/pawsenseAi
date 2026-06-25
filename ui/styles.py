"""
Custom CSS Styles for PawSense AI — Premium dark theme.
"""


def get_custom_css() -> str:
    """Return the complete custom CSS for the application."""
    return """
<style>
    /* ---------- Import Google Fonts ---------- */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700;800&display=swap');

    /* ---------- Root Variables ---------- */
    :root {
        --bg-primary: #07111f;
        --bg-secondary: #0d1726;
        --bg-card: rgba(16, 24, 40, 0.92);
        --bg-card-hover: rgba(22, 32, 52, 0.98);
        --accent-primary: #38bdf8;
        --accent-secondary: #8b5cf6;
        --accent-gradient: linear-gradient(135deg, #38bdf8 0%, #8b5cf6 50%, #f472b6 100%);
        --accent-glow: rgba(56, 189, 248, 0.28);
        --text-primary: #f8fbff;
        --text-secondary: #bfd0e4;
        --text-muted: #7c8ea6;
        --border-color: rgba(148, 163, 184, 0.18);
        --success: #10b981;
        --warning: #f59e0b;
        --danger: #ef4444;
        --pet-color: #f97316;
        --cattle-color: #22c55e;
        --radius-sm: 8px;
        --radius-md: 12px;
        --radius-lg: 16px;
        --radius-xl: 24px;
        --shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.3);
        --shadow-md: 0 4px 16px rgba(0, 0, 0, 0.4);
        --shadow-lg: 0 8px 32px rgba(0, 0, 0, 0.5);
        --shadow-glow: 0 0 20px var(--accent-glow);
    }

    /* ---------- Global Styles ---------- */
    html, body {
        background:
            radial-gradient(circle at top left, rgba(56, 189, 248, 0.18), transparent 34%),
            radial-gradient(circle at 90% 10%, rgba(236, 72, 153, 0.12), transparent 26%),
            linear-gradient(180deg, #06101c 0%, #081221 55%, #07111f 100%) !important;
        color: var(--text-primary);
    }

    .stApp {
        font-family: 'DM Sans', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--text-primary);
    }

    .block-container {
        padding-top: 1.6rem;
        padding-bottom: 2rem;
        max-width: 1320px;
    }

    .stApp [data-testid="stToolbar"] {
        visibility: hidden;
        height: 0;
    }

    /* ---------- Sidebar ---------- */
    [data-testid="stSidebar"] {
        background:
            radial-gradient(circle at top, rgba(56, 189, 248, 0.16), transparent 40%),
            linear-gradient(180deg, #07111f 0%, #0b1627 100%) !important;
        border-right: 1px solid rgba(148, 163, 184, 0.14) !important;
        box-shadow: 12px 0 40px rgba(0, 0, 0, 0.22);
    }

    [data-testid="stSidebar"] .stMarkdown {
        color: var(--text-primary);
    }

    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stTextInput label {
        color: var(--text-secondary) !important;
        font-weight: 600 !important;
        letter-spacing: 0.01em;
    }

    [data-testid="stSidebar"] .stButton > button {
        width: 100%;
    }

    /* ---------- Hero Section ---------- */
    .hero-container {
        background:
            linear-gradient(135deg, rgba(56, 189, 248, 0.14) 0%, rgba(139, 92, 246, 0.12) 52%, rgba(244, 114, 182, 0.10) 100%),
            rgba(13, 23, 38, 0.96);
        border: 1px solid rgba(56, 189, 248, 0.18);
        border-radius: var(--radius-xl);
        padding: 3rem 2rem 2.2rem;
        margin-bottom: 2rem;
        text-align: center;
        position: relative;
        overflow: hidden;
        box-shadow: var(--shadow-lg), 0 0 0 1px rgba(255, 255, 255, 0.02) inset;
    }

    .hero-container::before {
        content: '';
        position: absolute;
        top: -40%;
        left: -30%;
        width: 140%;
        height: 180%;
        background: radial-gradient(circle, rgba(56, 189, 248, 0.12) 0%, transparent 68%);
        animation: pulse-glow 6s ease-in-out infinite;
    }

    @keyframes pulse-glow {
        0%, 100% { opacity: 0.5; transform: scale(1); }
        50% { opacity: 1; transform: scale(1.05); }
    }

    .hero-title {
        font-size: clamp(2.5rem, 4vw, 4rem);
        font-weight: 900;
        background: var(--accent-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
        position: relative;
        z-index: 1;
    }

    .hero-subtitle {
        font-size: 1.08rem;
        color: var(--text-secondary);
        font-weight: 500;
        line-height: 1.65;
        position: relative;
        z-index: 1;
    }

    .hero-subtitle strong {
        color: var(--text-primary);
        font-weight: 700;
    }

    .page-header {
        font-size: 2rem;
        font-weight: 800;
        color: var(--text-primary);
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
        letter-spacing: -0.02em;
    }

    .page-description {
        color: var(--text-secondary);
        font-size: 1rem;
        line-height: 1.7;
        margin-bottom: 1.5rem;
        max-width: 920px;
    }

    /* ---------- Service Cards ---------- */
    .service-card {
        background: linear-gradient(180deg, rgba(16, 24, 40, 0.96) 0%, rgba(12, 19, 32, 0.98) 100%);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: var(--radius-lg);
        padding: 2rem;
        text-align: center;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        cursor: pointer;
        position: relative;
        overflow: hidden;
        min-height: 220px;
        box-shadow: var(--shadow-md);
    }

    .service-card:hover {
        transform: translateY(-8px);
        box-shadow: var(--shadow-lg), 0 0 26px rgba(56, 189, 248, 0.18);
        border-color: var(--accent-primary);
        background: var(--bg-card-hover);
    }

    .service-card::after {
        content: '';
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: var(--accent-gradient);
        transform: scaleX(0);
        transition: transform 0.3s ease;
    }

    .service-card:hover::after {
        transform: scaleX(1);
    }

    .card-icon {
        font-size: 3.2rem;
        margin-bottom: 1rem;
        display: block;
        filter: drop-shadow(0 10px 18px rgba(0, 0, 0, 0.28));
    }

    .card-title {
        font-size: 1.55rem;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 0.5rem;
        letter-spacing: -0.01em;
    }

    .card-desc {
        font-size: 0.95rem;
        color: var(--text-secondary);
        line-height: 1.7;
    }

    /* ---------- Pet Card Accent ---------- */
    .pet-card { border-left: 3px solid var(--pet-color); }
    .pet-card:hover { border-color: var(--pet-color); }
    .pet-card::after { background: linear-gradient(90deg, var(--pet-color), #fb923c); }

    /* ---------- Cattle Card Accent ---------- */
    .cattle-card { border-left: 3px solid var(--cattle-color); }
    .cattle-card:hover { border-color: var(--cattle-color); }
    .cattle-card::after { background: linear-gradient(90deg, var(--cattle-color), #4ade80); }

    /* ---------- Chat Messages ---------- */
    .chat-message {
        background: linear-gradient(180deg, rgba(16, 24, 40, 0.98) 0%, rgba(13, 23, 38, 0.98) 100%);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: var(--radius-md);
        padding: 1.2rem 1.5rem;
        margin-bottom: 1rem;
        animation: fadeInUp 0.3s ease-out;
        box-shadow: var(--shadow-sm);
    }

    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .chat-user {
        border-left: 3px solid var(--accent-primary);
    }

    .chat-bot {
        border-left: 3px solid var(--success);
        background: linear-gradient(180deg, rgba(16, 185, 129, 0.12) 0%, rgba(16, 24, 40, 0.98) 100%);
    }

    .chat-role {
        font-weight: 600;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 0.5rem;
    }

    .chat-role-user { color: var(--accent-primary); }
    .chat-role-bot { color: var(--success); }

    .chat-content {
        color: var(--text-primary);
        line-height: 1.8;
        font-size: 1rem;
    }

    .chat-content::selection,
    .chat-content *::selection,
    .stMarkdown ::selection,
    .stTextInput input::selection,
    .stSelectbox ::selection,
    .stFileUploader ::selection {
        background: #fbbf24 !important;
        color: #08111d !important;
    }

    ::selection {
        background: rgba(251, 191, 36, 0.95);
        color: #08111d;
    }

    ::-moz-selection {
        background: rgba(251, 191, 36, 0.95);
        color: #08111d;
    }

    /* ---------- Stats Cards ---------- */
    .stats-row {
        display: flex;
        gap: 1rem;
        margin: 1.5rem 0;
    }

    .stat-card {
        background: linear-gradient(180deg, rgba(13, 23, 38, 0.98) 0%, rgba(16, 24, 40, 0.98) 100%);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: var(--radius-md);
        padding: 1.2rem;
        flex: 1;
        text-align: center;
        box-shadow: var(--shadow-sm);
    }

    .stat-value {
        font-size: 2rem;
        font-weight: 800;
        background: var(--accent-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .stat-label {
        font-size: 0.8rem;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 0.3rem;
    }

    /* ---------- Page Header ---------- */
    .page-header {
        /* intentionally repeated above for readability */
    }

    /* ---------- Context Panel ---------- */
    .context-panel {
        background: linear-gradient(180deg, rgba(56, 189, 248, 0.08), rgba(139, 92, 246, 0.08));
        border: 1px solid rgba(56, 189, 248, 0.18);
        border-radius: var(--radius-md);
        padding: 1rem;
        margin-top: 0.5rem;
        font-size: 0.9rem;
        color: var(--text-secondary);
    }

    .context-title {
        font-weight: 600;
        color: var(--accent-primary);
        margin-bottom: 0.5rem;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    /* ---------- Model Badge ---------- */
    .model-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.3rem;
        background: linear-gradient(135deg, rgba(56, 189, 248, 0.14), rgba(139, 92, 246, 0.14));
        border: 1px solid rgba(56, 189, 248, 0.28);
        border-radius: 999px;
        padding: 0.45rem 0.9rem;
        font-size: 0.78rem;
        font-weight: 500;
        color: #d8f5ff;
        box-shadow: 0 10px 24px rgba(0, 0, 0, 0.18);
    }

    /* ---------- Sidebar Logo ---------- */
    .sidebar-brand {
        font-size: 1.55rem;
        font-weight: 900;
        background: var(--accent-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.3rem;
        letter-spacing: -0.02em;
    }

    .sidebar-tagline {
        font-size: 0.78rem;
        color: var(--text-muted);
        letter-spacing: 0.04em;
        line-height: 1.5;
    }

    /* ---------- Divider ---------- */
    .styled-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent 0%, rgba(56, 189, 248, 0.18) 20%, rgba(139, 92, 246, 0.28) 50%, rgba(244, 114, 182, 0.18) 80%, transparent 100%);
        margin: 1.1rem 0;
    }

    /* ---------- Feature Grid ---------- */
    .feature-item {
        background: linear-gradient(180deg, rgba(16, 24, 40, 0.96) 0%, rgba(13, 23, 38, 0.98) 100%);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: var(--radius-md);
        padding: 1.2rem;
        margin-bottom: 0.8rem;
        box-shadow: var(--shadow-sm);
    }

    .feature-icon {
        font-size: 1.6rem;
        margin-bottom: 0.5rem;
    }

    .feature-title {
        font-weight: 600;
        color: var(--text-primary);
        font-size: 1rem;
        margin-bottom: 0.3rem;
    }

    .feature-desc {
        color: var(--text-secondary);
        font-size: 0.88rem;
        line-height: 1.6;
    }

    /* ---------- History Item ---------- */
    .history-item {
        background: linear-gradient(180deg, rgba(16, 24, 40, 0.98) 0%, rgba(13, 23, 38, 0.98) 100%);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: var(--radius-md);
        padding: 1rem 1.5rem;
        margin-bottom: 0.8rem;
        transition: border-color 0.2s ease;
        box-shadow: var(--shadow-sm);
    }

    .history-item:hover {
        border-color: rgba(56, 189, 248, 0.55);
    }

    .history-category {
        font-size: 0.72rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        padding: 0.25rem 0.65rem;
        border-radius: 999px;
        display: inline-block;
        margin-bottom: 0.5rem;
    }

    .history-category-pet {
        background: rgba(249, 115, 22, 0.18);
        color: var(--pet-color);
    }

    .history-category-cattle {
        background: rgba(34, 197, 94, 0.18);
        color: var(--cattle-color);
    }

    /* ---------- Button Overrides ---------- */
    .stButton > button {
        background: var(--accent-gradient) !important;
        color: white !important;
        border: none !important;
        border-radius: 999px !important;
        font-weight: 600 !important;
        font-family: 'DM Sans', 'Inter', sans-serif !important;
        padding: 0.6rem 1.5rem !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 12px 24px rgba(56, 189, 248, 0.18) !important;
    }

    .stButton > button:hover {
        box-shadow: 0 16px 30px rgba(56, 189, 248, 0.28) !important;
        transform: translateY(-2px) !important;
    }

    /* ---------- Input Overrides ---------- */
    .stTextInput > div > div > input,
    .stSelectbox > div > div > div {
        background: rgba(16, 24, 40, 0.96) !important;
        border: 1px solid rgba(148, 163, 184, 0.18) !important;
        border-radius: var(--radius-sm) !important;
        color: var(--text-primary) !important;
        font-family: 'DM Sans', 'Inter', sans-serif !important;
        box-shadow: none !important;
    }

    .stTextInput > div > div > input:focus {
        border-color: var(--accent-primary) !important;
        box-shadow: 0 0 0 2px var(--accent-glow) !important;
    }

    .stFileUploader {
        background: rgba(16, 24, 40, 0.88) !important;
        border: 1px dashed rgba(56, 189, 248, 0.35) !important;
        border-radius: var(--radius-md) !important;
        padding: 0.75rem !important;
    }

    .stFileUploader * {
        color: var(--text-primary) !important;
    }

    .stAlert {
        border-radius: var(--radius-md) !important;
        border: 1px solid rgba(148, 163, 184, 0.16) !important;
    }

    /* ---------- Expander Overrides ---------- */
    .streamlit-expanderHeader {
        background: rgba(16, 24, 40, 0.98) !important;
        border-radius: var(--radius-sm) !important;
        border: 1px solid rgba(148, 163, 184, 0.16) !important;
        color: var(--text-primary) !important;
    }

    .streamlit-expanderHeader:hover {
        border-color: rgba(56, 189, 248, 0.45) !important;
    }

    /* ---------- Labels & Small Text ---------- */
    label, .stMarkdown p, .stMarkdown li {
        color: var(--text-primary);
    }

    .stCaption, .stMarkdown small {
        color: var(--text-muted) !important;
    }

    /* ---------- Scrollbars ---------- */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }

    ::-webkit-scrollbar-track {
        background: rgba(8, 18, 33, 0.85);
    }

    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, rgba(56, 189, 248, 0.5), rgba(139, 92, 246, 0.55));
        border-radius: 999px;
        border: 2px solid rgba(8, 18, 33, 0.85);
    }

    /* ---------- Responsive ---------- */
    @media (max-width: 900px) {
        .hero-container {
            padding: 2rem 1.2rem 1.6rem;
        }

        .hero-title {
            font-size: 2.1rem;
        }

        .page-header {
            font-size: 1.5rem;
        }

        .service-card {
            min-height: auto;
        }
    }

    /* ---------- Footer ---------- */
    .app-footer {
        text-align: center;
        color: var(--text-muted);
        font-size: 0.75rem;
        padding: 2rem 0 1rem;
        border-top: 1px solid var(--border-color);
        margin-top: 3rem;
    }
</style>
"""
