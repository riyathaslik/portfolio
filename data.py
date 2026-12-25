"""Structured editorial portfolio data for Riya Thasli K.
All resume statements are rephrased into crisp, outcome-driven copy.
"""

PROFILE = {
    "name": "Riya Thasli K",
    "brand_top": "RIYA",
    "brand_bottom": "Dev & Data",
    "role_short": "Full-Stack Developer & Data Analyst",
    "title": "Data Analyst | AI-Assisted Analytics | Web Developer",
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
        "linkedin": "https://www.linkedin.com/in/riya-thasli-k",
        "email": "mailto:riyathasli6954@gmail.com",
    },
    "resume_pdf": "resume/Riya_Thasli_K_Resume.pdf",
    "cutout_image": "images/profile_cutout_hd.png",
    "portrait_editorial": "images/profile_balcony.jpg",
    "photo_path": "assets/profile.jpeg",
    "metrics": [
        {"value": "10K+", "label": "Records engineered"},
        {"value": "80%", "label": "Accuracy uplift"},
        {"value": "10.22M+", "label": "Revenue tracked"},
        {"value": "90%+", "label": "CNN precision"},
        {"value": "500+", "label": "Active portal users"},
        {"value": "23", "label": "Markets covered"},
    ],
}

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
        "tools": [
            "Python", "Flask", "Node.js", "Express", "JavaScript",
            "HTML & CSS", "PostgreSQL", "Supabase", "Vercel", "Render",
        ],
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
        "tools": [
            "Python", "SQL", "Pandas", "NumPy", "Power BI", "Excel BI",
            "TensorFlow", "Keras", "OpenCV", "Ultralytics", "GA4", "GTM",
        ],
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
        ],
    },
]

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