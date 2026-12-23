<<<<<<< HEAD
"""Structured editorial portfolio data for Riya Thasli K.
All resume statements are rephrased into crisp, outcome-driven copy.
"""

PROFILE = {
    "name": "Riya Thasli K",
    "brand_top": "RIYA",
    "brand_bottom": "Dev & Data",
    "role_short": "Full-Stack Developer & Data Analyst",
    "tagline": "Engineering dependable web platforms and distilling complex data into executive clarity.",
    "location": "Kerala, India",
    "availability": "Available for Full-Time Roles & Freelance Builds",
    "email": "riyathasli6954@gmail.com",
    "phone": "+91 8330070481",
    "phone_href": "+918330070481",
    "summary": (
        "Computer Science graduate uniting full-stack web engineering with applied data analytics "
        "and computer vision. From architecting role-secured PostgreSQL portals to building automated "
        "Python pipelines and boardroom dashboards, I turn ambiguous requirements into clean, "
        "production-ready products."
    ),
    "socials": {
        "github": "https://github.com/riyathaslik",
        "linkedin": "https://www.linkedin.com",
        "email": "mailto:riyathasli6954@gmail.com",
    },
    "resume_pdf": "resume/Riya_Thasli_K_Resume.pdf",
    "cutout_image": "images/profile_cutout_hd.png",
    "portrait_editorial": "images/profile_balcony.jpg",
    "metrics": [
        {"value": "10K+", "label": "Records engineered"},
        {"value": "80%", "label": "Accuracy uplift"},
        {"value": "10.22M+", "label": "Revenue tracked"},
        {"value": "90%+", "label": "CNN precision"},
        {"value": "500+", "label": "Active portal users"},
        {"value": "23", "label": "Markets covered"},
    ],
}

# Heavily blurred atmospheric meeting backdrops for animated hero intro (zero readable data)
HERO_BACKDROPS = [
    {"image": "images/bg_meeting_room_team.jpg", "label": "Strategy & Boardroom Review"},
    {"image": "images/bg_meeting_excel_review.jpg", "label": "Analytics Review Session"},
    {"image": "images/bg_meeting_presentation.jpg", "label": "Enterprise Briefing"},
    {"image": "images/bg_meeting_hybrid_call.jpg", "label": "Cross-Functional Sync"},
    {"image": "images/bg_meeting_desk_sync.jpg", "label": "Quality & Metrics Review"},
]

PRACTICES = [
    {
        "num": "01",
        "title": "Full-Stack Web Engineering",
        "lead": "Architecture, security, and polished delivery — built to run in production.",
        "description": (
            "I design relational schemas, enforce role-based access control, wire reliable APIs, "
            "and craft responsive interfaces that feel calm and effortless across desktop and mobile."
        ),
        "tools": ["Python", "Flask", "Node.js", "Express", "JavaScript", "HTML & CSS", "PostgreSQL", "Supabase", "Vercel", "Render"],
    },
    {
        "num": "02",
        "title": "Data Analytics & Applied AI",
        "lead": "Clean pipelines, statistical rigor, and visual stories leaders act on.",
        "description": (
            "Whether auditing industrial tolerances, tracking behavioral funnels in GA4, modeling "
            "macroeconomic sales drivers, or curating PPE computer-vision datasets, I bring discipline "
            "to every stage from raw ingestion to final decision."
        ),
        "tools": ["Python", "SQL", "Pandas", "NumPy", "Power BI", "Excel BI", "TensorFlow", "Keras", "OpenCV", "Ultralytics", "GA4", "GTM"],
    },
]

EXPERIENCE = [
    {
        "period": "Oct 2025 — Apr 2026",
        "location": "Bangalore",
        "role": "Data Analyst Intern",
        "company": "Tata Insights & Quants · Tata Industries Pvt. Ltd.",
        "tag": "Enterprise Analytics & AI",
        "photo": "images/meeting_room_team.jpg",
        "points": [
            (
                "Computer Vision Datasets",
                "Curated and refined high-fidelity image corpora in LabelImg and GIMP to train and benchmark automated PPE-detection models, strengthening workplace safety compliance.",
            ),
            (
                "Behavioral Web Telemetry",
                "Structured event-tracking pipelines through Google Analytics 4 and Google Tag Manager, transforming raw clicks into clean, decision-ready reporting.",
            ),
            (
                "Precision Quality Audits",
                "Reviewed industrial dimensional workflows on the Titan Dimension Marking initiative, applying statistical accuracy checks to uphold strict manufacturing tolerances.",
            ),
            (
                "Biomedical System Validation",
                "Partnered on end-to-end hardware–software integration and field testing for biomedical monitoring platforms, reading live telemetry to verify operational reliability.",
            ),
        ],
    },
    {
        "period": "May 2025 — Present",
        "location": "Remote",
        "role": "Freelance Full-Stack Developer",
        "company": "Independent Client Engagements",
        "tag": "Web Engineering",
        "photo": None,
        "points": [
            (
                "End-to-End Platform Delivery",
                "Architected and shipped full-stack applications using Node.js, Express, PostgreSQL, Supabase, and vanilla JavaScript — covering data modeling, auth flows, and role-based permissions.",
            ),
            (
                "Client Ownership & Launch",
                "Translated business briefs directly into responsive interfaces, managed Vercel cloud deployments, and delivered documented, maintainable handovers.",
            ),
        ],
    },
    {
        "period": "Jun 2025 — Jul 2025",
        "location": "Remote",
        "role": "Data Analyst Intern",
        "company": "InLighnX Global Pvt. Ltd.",
        "tag": "BI & Data Pipelines",
        "photo": None,
        "points": [
            (
                "Automated Ingestion Pipelines",
                "Engineered repeatable Python (Pandas) and Excel workflows across 10,000+ transactional records, deriving time-series features that lifted processing accuracy by 80%.",
            ),
            (
                "Macroeconomic Impact Modeling",
                "Measured how external indicators — CPI, unemployment, and fuel prices — shaped commercial demand through automated correlation matrices and statistical modeling.",
            ),
            (
                "Executive BI Reporting",
                "Consolidated fragmented spreadsheets into interactive dashboards with pivot models, slicers, and dynamic formatting tracking 10.22M+ in revenue across 23 cities.",
            ),
=======
"""
data.py
-------
All portfolio content lives here, separated from presentation (app.py).
Edit this file to update your profile — no need to touch the UI code.
"""

# ----------------------------------------------------------------------
# PROFILE
# ----------------------------------------------------------------------
PROFILE = {
    "name": "Riya Thasli K",
    "title": "Data Analyst | AI-Assisted Analytics | Web Developer",
    "location": "Kerala, India",
    "email": "riyathasli6954@gmail.com",
    "phone": "+91 8330070481",
    "linkedin": "https://www.linkedin.com/in/riya-thasli-k",      # <-- paste your LinkedIn URL
    "github": "https://github.com/riyathaslik",        # <-- paste your GitHub URL
    "portfolio_site": "#",  # <-- paste your live portfolio URL if hosted
    # Put your photo file inside the assets/ folder and reference it here.
    # Example: "assets/profile_photo.jpg"
    "photo_path": "assets/profile.jpeg",
    "tagline": (
        "Computer Science Engineering student and data analyst who turns "
        "messy, real-world data into decisions leadership can act on."
    ),
}

# ----------------------------------------------------------------------
# EXECUTIVE SUMMARY (used on both the app hero section and README)
# ----------------------------------------------------------------------
EXECUTIVE_SUMMARY = (
    "Data Analyst with hands-on experience across enterprise analytics, computer "
    "vision, business intelligence, and full-stack data engineering, gained through "
    "internships at Tata Industries and InLighnX Global, plus freelance web "
    "development for a national youth organization in Saudi Arabia. Comfortable "
    "operating end-to-end: cleaning and modeling raw data, building governed data "
    "pipelines, designing dashboards in Power BI and Excel, and translating findings "
    "into recommendations for non-technical stakeholders. Currently completing a "
    "B.Tech in Computer Science Engineering."
)

# ----------------------------------------------------------------------
# BUSINESS PROBLEM (framing used in README / case-study style)
# ----------------------------------------------------------------------
BUSINESS_PROBLEM = (
    "Organizations sit on large volumes of operational, transactional, and behavioral "
    "data that stay under-used because it is scattered, inconsistent, or too raw for "
    "decision-makers to act on directly — from industrial quality metrics and PPE "
    "compliance footage to e-commerce transactions and web analytics events. The "
    "recurring business question across every engagement in this portfolio was the "
    "same: how do we convert raw, fragmented data into governed, trustworthy, "
    "decision-ready insight — quickly, accurately, and in a way stakeholders can act on."
)

# ----------------------------------------------------------------------
# METHODOLOGY
# ----------------------------------------------------------------------
METHODOLOGY = [
    ("Define & scope", "Clarify the business question and success metric with stakeholders before touching data."),
    ("Collect & engineer", "Build ingestion and transformation pipelines (Python/Pandas, SQL, Excel) to clean and structure raw data."),
    ("Model & analyze", "Apply statistical models, correlation analysis, and ML/CV models where relevant to surface patterns."),
    ("Visualize & report", "Turn analysis into Power BI / Excel dashboards and reports designed for a non-technical audience."),
    ("Govern & validate", "Check data quality, access control, and reliability before results reach decision-makers."),
    ("Recommend & iterate", "Close the loop with clear business recommendations and a plan for the next iteration."),
]

# ----------------------------------------------------------------------
# SKILLS — grouped with MNC / enterprise-recognizable keywords
# ----------------------------------------------------------------------
SKILLS = {
    "Data Analysis & Modeling": [
        "Data Analysis & Statistical Modeling", "Correlation & Trend Analysis",
        "Time-Series Feature Engineering", "Python (Pandas, NumPy)", "SQL",
        "Predictive Modeling (TensorFlow, Keras)",
    ],
    "Data Visualization & Reporting": [
        "Power BI (DAX, Power Query)", "Excel (Pivot Tables, Slicers, Conditional Formatting)",
        "Matplotlib & Seaborn", "Executive Dashboarding", "Storytelling with Data",
    ],
    "Data Engineering & Transformation": [
        "ETL / Data Pipeline Design", "Data Cleaning & Ingestion (10,000+ record datasets)",
        "Relational Database Design (Supabase, MySQL, PostgreSQL/pgAdmin4)",
        "Flask & API Integration", "Version Control (GitHub)",
    ],
    "Data Quality & Governance": [
        "Role-Based Access Control (RBAC)", "Data Security & Privacy",
        "Data Validation & Accuracy Auditing", "Compliance & Standards Alignment",
    ],
    "AI Prompting & Applied ML": [
        "AI Prompting & LLM-assisted Workflows", "Computer Vision (OpenCV, Ultralytics, LabelImg)",
        "CNN Architectures (ResNet, MobileNet)", "Voice/NLP Automation (SpeechRecognition, PyTTSx3)",
    ],
    "Web Development": [
        "JavaScript, HTML, CSS", "Vercel Deployment", "Google Analytics 4 & Tag Manager",
    ],
    "Stakeholder & Change Management": [
        "Stakeholder Management", "Cross-functional Collaboration", "Process Improvement",
        "Change Management", "Requirements Gathering", "Documentation & Knowledge Transfer",
    ],
    "Tools": [
        "Jupyter Notebook", "VS Code", "GIMP", "MySQL Workbench", "Render", "Git/GitHub",
    ],
}

# ----------------------------------------------------------------------
# EXPERIENCE
# ----------------------------------------------------------------------
EXPERIENCE = [
    {
        "role": "Freelance Web Developer",
        "org": "Self-employed — UAE",
        "period": "Present",
        "points": [
            "Architected and deployed a centralized web portal for a Saudi Arabian national youth organization, securely managing high-volume member data using JavaScript, HTML, and CSS.",
            "Engineered a Role-Based Access Control system with Supabase Auth to segment data visibility across admins, managers, and standard users.",
            "Designed and optimized the relational database architecture on Supabase for efficient retrieval, real-time sync, and structured reporting.",
        ],
    },
    {
        "role": "Data Analyst Intern",
        "org": "Tata Insights and Quants, Tata Industries Pvt. Ltd. — Bangalore",
        "period": "Oct 2025 – Apr 2026",
        "points": [
            "Engineered high-fidelity image datasets (LabelImg, GIMP) to train and validate deep learning models for automated PPE detection, strengthening safety-compliance frameworks.",
            "Built data collection and behavioral tracking pipelines with Google Analytics 4 and Tag Manager, performing end-to-end cleaning and visualization for strategic decisions.",
            "Audited industrial measurement and compliance metrics for the Titan Dimension Marking project to ensure manufacturing quality and dimensional accuracy.",
            "Ran hardware-software integration and on-site operational testing for biomedical health-monitoring systems, validating reliability and compliance.",
        ],
    },
    {
        "role": "Data Analyst Intern",
        "org": "InLighnX Global Pvt. Ltd. — Remote",
        "period": "Jun 2025 – Jul 2025",
        "points": [
            "Built Python (Pandas) and Excel pipelines to clean and process 10,000+ transactional records, improving data processing accuracy by 80%.",
            "Quantified business impact of macroeconomic indicators (CPI, unemployment, fuel prices) via statistical correlation models.",
            "Developed interactive dashboards (Pivot Tables, Slicers, Conditional Formatting) monitoring ₹10.22M+ in revenue across 23 cities.",
            "Engineered a hands-free Python voice assistant (SpeechRecognition, PyTTSx3) reaching 90%+ recognition accuracy.",
>>>>>>> 8e55fde095dcaf36379f5b36918bec7d06bfc76b
        ],
    },
]

<<<<<<< HEAD
PROJECTS = [
    {
        "slug": "wisdom-saudi-national-portal",
        "index": "01",
        "title": "Wisdom Saudi National Portal",
        "subtitle": "Multi-User Youth Data Collection Platform",
        "category": "Full-Stack Web",
        "filter_key": "web",
        "year": "2025",
        "metric": "500+ Active Records",
        "cover": "images/project_wisdom.png",
        "cover_alt": "Screenshot of the live Wisdom Saudi National Data Collection Portal",
        "cover_fit": "live",
        "live_url": "https://wisdomsaudinational.com",
        "live_label": "wisdomsaudinational.com",
        "summary": (
            "A production data-collection portal pairing dedicated Admin Login and Public Registration "
            "flows with role-based access control on Supabase and Vercel — engineered to keep 500+ user "
            "records fast, structured, and strictly permissioned."
        ),
        "highlights": [
            "Designed relational PostgreSQL tables on Supabase tuned for reliable multi-user reads and writes across 500+ records.",
            "Implemented strict role-based access control separating admin review operations from public user registration.",
            "Shipped a crisp, uncluttered dual-entry landing experience deployed continuously on Vercel.",
        ],
        "stack": ["Supabase", "PostgreSQL", "Vercel", "JavaScript", "HTML5", "CSS3"],
        "architecture": [
            "Dual-Entry Web UI",
            "Auth & RBAC Gate",
            "Supabase PostgreSQL",
            "Vercel Production Edge",
        ],
    },
    {
        "slug": "staycape-travel-platform",
        "index": "02",
        "title": "StayCape Travel Website",
        "subtitle": "Curated Packages, Enquiries & Admin CMS",
        "category": "Full-Stack Web",
        "filter_key": "web",
        "year": "2025",
        "metric": "Live CMS + Site",
        "cover": "images/project_staycape.png",
        "cover_alt": "Screenshot of the live StayCape Travel website",
        "cover_fit": "live",
        "live_url": "https://riyathaslik.github.io/staycape/",
        "live_label": "riyathaslik.github.io/staycape",
        "summary": (
            "A mobile-first travel discovery platform built for fast package browsing, instant WhatsApp "
            "enquiries, and verified customer reviews — backed by a private admin dashboard for updating "
            "itineraries, moderating testimonials, and managing live site metrics."
        ),
        "highlights": [
            "Crafted responsive package filtering and high-conversion WhatsApp enquiry flows tailored for domestic and international tours.",
            "Built a lightweight Supabase-powered admin dashboard to publish tour packages and approve customer reviews in real time.",
            "Balanced editorial photography with rapid static delivery on GitHub Pages.",
        ],
        "stack": ["HTML5", "CSS3", "JavaScript", "Supabase", "GitHub Pages"],
        "architecture": [
            "Editorial Travel Frontend",
            "Filter & WhatsApp Flow",
            "Supabase Review Store",
            "Protected Admin Console",
        ],
    },
    {
        "slug": "walmart-sales-analysis",
        "index": "03",
        "title": "Walmart Sales Analysis",
        "subtitle": "Macroeconomic & Seasonal Retail Modeling",
        "category": "Data Analytics",
        "filter_key": "data",
        "year": "2025",
        "metric": "45 Retail Stores",
        "cover": "images/cover_walmart.jpg",
        "cover_alt": "Editorial artwork representing retail sales analytics across 45 stores",
        "cover_fit": "art",
        "live_url": None,
        "live_label": None,
        "summary": (
            "An exploratory and time-series study spanning weekly revenue from 45 retail stores, "
            "isolating holiday surges and measuring how CPI and unemployment shift consumer spending."
        ),
        "highlights": [
            "Cleaned and aligned multi-store weekly sales histories in Python (Pandas) to eliminate seasonal distortion.",
            "Engineered rolling and calendar-driven time-series features surfacing peak promotional periods.",
            "Quantified statistical correlation between store revenue and external economic pressure indicators.",
        ],
        "stack": ["Python", "Pandas", "NumPy", "Matplotlib", "Seaborn"],
        "architecture": [
            "45-Store Ingestion",
            "Feature Engineering",
            "Correlation Modeling",
            "Executive Summary",
        ],
    },
    {
        "slug": "amazon-sales-dashboard",
        "index": "04",
        "title": "Amazon Sales Dashboard",
        "subtitle": "E-Commerce Business Intelligence Workbook",
        "category": "Business Intelligence",
        "filter_key": "data",
        "year": "2025",
        "metric": "10.22M+ Tracked",
        "cover": "images/cover_amazon.jpg",
        "cover_alt": "Editorial artwork representing structured e-commerce BI data tables",
        "cover_fit": "art",
        "live_url": None,
        "live_label": None,
        "summary": (
            "An executive Excel BI suite that turns raw e-commerce transaction logs into an intuitive "
            "revenue lens — spotlighting monthly momentum, city reach, and top-performing SKUs."
        ),
        "highlights": [
            "Rebuilt messy raw orders into clean structured tables ready for self-serve slicing and review.",
            "Paired dynamic Pivot Tables, slicers, and conditional formatting to surface revenue leaders in seconds.",
            "Designed for immediate executive comprehension with minimal cognitive clutter.",
        ],
        "stack": ["Microsoft Excel", "Pivot Tables", "Slicers", "Conditional Formatting"],
        "architecture": [
            "Transaction Logs",
            "Data Normalization",
            "Pivot Engine",
            "Interactive Slicers",
        ],
    },
    {
        "slug": "pizza-sales-power-bi",
        "index": "05",
        "title": "Pizza Sales BI Report",
        "subtitle": "Power BI Menu & Revenue Optimization",
        "category": "Business Intelligence",
        "filter_key": "data",
        "year": "2025",
        "metric": "DAX + Power Query",
        "cover": "images/cover_pizza.jpg",
        "cover_alt": "Editorial geometric pie artwork representing Power BI revenue segmentation",
        "cover_fit": "art",
        "live_url": None,
        "live_label": None,
        "summary": (
            "An interactive Power BI report grounded in clean Power Query ETL and custom DAX measures "
            "to isolate order volume patterns, category winners, and pricing opportunities."
        ),
        "highlights": [
            "Authored reusable Power Query transformations and clean relational modeling prior to visual design.",
            "Wrote bespoke DAX KPI measures capturing revenue, average order value, and best-selling menu items.",
            "Structured drill-ready pages enabling rapid operational decisions around peak hours and product mix.",
        ],
        "stack": ["Power BI", "DAX", "Power Query", "Data Modeling"],
        "architecture": [
            "Power Query ETL",
            "Star Schema Model",
            "Custom DAX KPIs",
            "Interactive Report",
        ],
    },
    {
        "slug": "ai-iot-smart-farming",
        "index": "06",
        "title": "AI-Driven Smart Farming",
        "subtitle": "CNN Leaf Diagnostics & IoT Telemetry",
        "category": "AI & Computer Vision",
        "filter_key": "ai",
        "year": "2026",
        "metric": "90%+ Accuracy",
        "cover": "images/cover_farming.jpg",
        "cover_alt": "Editorial botanical leaf aperture representing CNN computer vision disease detection",
        "cover_fit": "art",
        "live_url": None,
        "live_label": None,
        "summary": (
            "A crop-health assistant combining ResNet/MobileNet disease classification (>90% accuracy) "
            "with live soil, humidity, temperature, and weather API feeds for timely treatment guidance."
        ),
        "highlights": [
            "Trained and evaluated CNN architectures (ResNet / MobileNet) in TensorFlow and Keras, surpassing 90% diagnostic accuracy on plant leaf imagery.",
            "Fused field sensor telemetry (soil moisture, temperature, humidity) with real-time weather forecasts for context-aware advice.",
            "Reduced manual diagnosis friction by enabling near real-time monitoring and actionable care steps.",
        ],
        "stack": ["TensorFlow", "Keras", "OpenCV", "Python", "IoT Sensors", "Weather APIs"],
        "architecture": [
            "Leaf Image + Sensors",
            "CNN Inference",
            "Weather API Fusion",
            "Treatment Guidance",
        ],
    },
]

MEETING_GALLERY = [
    {
        "src": "images/meeting_room_team.jpg",
        "title": "Boardroom Strategy Session",
        "meta": "Tata Insights & Quants · Screens Blurred",
        "caption": "Collaborative analytics review in Bangalore. All open laptop screens are blurred to protect internal data.",
        "span": "wide",
    },
    {
        "src": "images/meeting_excel_review.jpg",
        "title": "Metrics & Spreadsheet Review",
        "meta": "Data Analytics · Screens Blurred",
        "caption": "Walking through operational metrics during a hybrid meeting. All spreadsheets and displays are blurred.",
        "span": "normal",
    },
    {
        "src": "images/meeting_presentation.jpg",
        "title": "Enterprise Briefing",
        "meta": "Compliance & Quality · Screens Blurred",
        "caption": "Aligning quality benchmarks across teams with all projector slides and laptops blurred for confidentiality.",
        "span": "normal",
    },
    {
        "src": "images/meeting_hybrid_call.jpg",
        "title": "Hybrid Stakeholder Sync",
        "meta": "Collaboration · Screens Blurred",
        "caption": "Connecting in-room colleagues with remote stakeholders. Screen feeds and participant tiles are blurred.",
        "span": "normal",
    },
    {
        "src": "images/meeting_desk_sync.jpg",
        "title": "QA & Slide Walkthrough",
        "meta": "Review Call · Screens Blurred",
        "caption": "Discussing action items and project progress with all displayed documents redacted via blur.",
        "span": "normal",
    },
    {
        "src": "images/team_gathering_smile.jpg",
        "title": "Milestone Celebration",
        "meta": "Team Culture · Bangalore",
        "caption": "Sharing an evening team celebration after key project deliveries.",
        "span": "wide",
    },
    {
        "src": "images/team_gathering_wide.jpg",
        "title": "Evening Catch-Up",
        "meta": "Workplace Moments",
        "caption": "Informal team conversation overlooking the city skyline.",
        "span": "normal",
    },
]

SKILL_COLUMNS = [
    {
        "title": "Languages",
        "items": ["Python", "SQL", "JavaScript", "HTML5", "CSS3"],
    },
    {
        "title": "Frameworks & ML",
        "items": ["Flask", "TensorFlow", "Keras", "Pandas", "NumPy", "OpenCV", "Ultralytics", "Matplotlib", "Seaborn"],
    },
    {
        "title": "Platforms & Tools",
        "items": ["Power BI", "Supabase", "MySQL Workbench", "pgAdmin4", "Vercel", "Render", "GitHub", "GA4", "GTM", "LabelImg", "GIMP", "Jupyter", "VS Code"],
    },
    {
        "title": "Spoken Languages",
        "items": ["English", "Malayalam", "Tamil"],
    },
]

EDUCATION = [
    {
        "period": "Oct 2022 — May 2026",
        "degree": "B.Tech in Computer Science & Engineering",
        "institution": "KMCT Institute of Emerging Technology & Management",
        "location": "Calicut, Kerala",
    },
    {
        "period": "2022",
        "degree": "Class XII — Higher Secondary Examination",
        "institution": "PPMHSS Kottukkara · Aggregate 91.58%",
        "location": "Malappuram, Kerala",
    },
]

CERTIFICATIONS = [
    {
        "title": "Programming in Python",
        "issuer": "SWAYAM · May 2025",
        "note": "Elite Score — 87%",
    },
    {
        "title": "Data Visualisation: Empowering Business with Effective Insights",
        "issuer": "Forage · TATA · Jun 2026",
        "note": "Virtual Experience Program",
    },
]
=======
# ----------------------------------------------------------------------
# PROJECTS — each one is a mini case study
# ----------------------------------------------------------------------
PROJECTS = [
    {
        "title": "Retail Data Analytics & Modeling",
        "subtitle": "Walmart Sales Data Analysis",
        "problem": "Store-level weekly sales fluctuate with macroeconomic conditions, making planning difficult.",
        "approach": "Analyzed weekly sales across 45 stores; engineered time-series features in Python; correlated sales with CPI and unemployment.",
        "result": "Quantified the relationship between economic indicators and store performance, supporting sales planning.",
        "stack": ["Python", "Pandas", "Statistics"],
    },
    {
        "title": "National Youth Data Management Web Portal",
        "subtitle": "Full-stack platform for a national organization",
        "problem": "A national youth organization needed a secure, centralized system to manage member records.",
        "approach": "Built and deployed a portal on Supabase and Vercel with a centralized schema and role-based access control.",
        "result": "Supports 500+ user records with optimized backend performance and reduced unauthorized access.",
        "stack": ["Supabase", "Vercel", "JavaScript", "RBAC"],
    },
    {
        "title": "E-Commerce Business Intelligence Platform",
        "subtitle": "Amazon Sales Dashboard",
        "problem": "Raw transactional exports gave no visibility into monthly revenue or product performance.",
        "approach": "Transformed raw data into an interactive Excel dashboard using pivot tables.",
        "result": "Clear visibility into monthly revenue trends and top-selling products for decision-makers.",
        "stack": ["Excel", "Pivot Tables"],
    },
    {
        "title": "Business Intelligence & Sales Optimization Dashboard",
        "subtitle": "Pizza Sales Report",
        "problem": "Sales performance metrics were not consolidated for quick, data-driven decisions.",
        "approach": "Built an interactive Power BI dashboard using DAX measures and Power Query.",
        "result": "Consolidated view of revenue and top-selling products to support sales strategy.",
        "stack": ["Power BI", "DAX", "Power Query"],
    },
    {
        "title": "AI-Driven IoT Smart Farming System",
        "subtitle": "Disease Diagnosis & Treatment Recommendations",
        "problem": "Farmers lack fast, accurate ways to detect crop disease and get treatment guidance.",
        "approach": "Built a CNN-based (ResNet/MobileNet) diagnosis system with TensorFlow/Keras; integrated IoT soil/temperature/humidity sensors and weather APIs.",
        "result": "Achieved 90%+ prediction accuracy on plant leaf datasets with near real-time monitoring and personalized treatment recommendations.",
        "stack": ["TensorFlow", "Keras", "CNN", "IoT"],
    },
]

# ----------------------------------------------------------------------
# RESULTS / IMPACT METRICS (shown as KPI cards)
# ----------------------------------------------------------------------
RESULTS = [
    {"label": "Data processing accuracy improvement", "value": "80%"},
    {"label": "Revenue monitored across dashboards", "value": "₹10.22M+"},
    {"label": "CV model prediction accuracy", "value": "90%+"},
    {"label": "User records secured via RBAC portal", "value": "500+"},
    {"label": "Records cleaned in a single pipeline", "value": "10,000+"},
    {"label": "Cities covered in BI reporting", "value": "23"},
]

# ----------------------------------------------------------------------
# BUSINESS RECOMMENDATION & NEXT STEPS
# ----------------------------------------------------------------------
RECOMMENDATION = (
    "Teams evaluating this profile for an analyst, BI, or data-engineering-adjacent "
    "role should expect someone who can own a problem end-to-end: scope it with "
    "stakeholders, build the pipeline, model the data, ship the dashboard, and defend "
    "the recommendation in the room. The strongest fit is in roles that blend analytics "
    "with data quality/governance and cross-functional stakeholder work rather than "
    "pure back-end engineering."
)

NEXT_STEPS = [
    "Deepen cloud data-warehousing exposure (BigQuery / Snowflake / Redshift).",
    "Formalize A/B testing and experimentation design skills.",
    "Expand MLOps exposure to take CV/ML models from notebook to production.",
    "Pursue an industry certification in data governance (e.g., DAMA / CDMP track).",
]

# ----------------------------------------------------------------------
# EDUCATION & CERTIFICATIONS
# ----------------------------------------------------------------------
EDUCATION = [
    {"degree": "B.Tech, Computer Science and Engineering", "org": "KMCT IETM, Calicut, Kerala", "period": "Oct 2022 – Present"},
    {"degree": "Class XII, Kerala Board of Higher Secondary Examination", "org": "P P M H S S Kottukkara, Malappuram, Kerala", "period": "2022 · 91.58%"},
]

CERTIFICATIONS = [
    {"name": "Certificate in Programming in Python", "org": "SWAYAM", "period": "May 2025 · Elite Score 87%"},
    {"name": "Data Visualisation: Empowering Business with Effective Insights", "org": "Forage | TATA", "period": "Jun 2026"},
]

LANGUAGES = ["English", "Malayalam", "Tamil"]
>>>>>>> 8e55fde095dcaf36379f5b36918bec7d06bfc76b
