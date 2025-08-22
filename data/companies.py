"""
Company database for resume recommendations
"""

# Top Tech Companies
TOP_TECH_COMPANIES = [
    "Google", "Apple", "Microsoft", "Amazon", "Meta (Facebook)", "Netflix", "Adobe", 
    "Salesforce", "Oracle", "IBM", "Intel", "Nvidia", "AMD", "Cisco", "Dell", "HP", 
    "VMware", "Zoom", "Twitter", "LinkedIn", "Uber", "Lyft", "Airbnb", "Spotify",
    "Tesla", "SpaceX", "Palantir", "Snowflake", "MongoDB", "Atlassian", "Square", 
    "Stripe", "Twilio", "Shopify", "Slack", "Dropbox", "Pinterest", "Snap Inc.", 
    "DocuSign", "ServiceNow", "Workday", "Intuit", "PayPal", "Adobe", "Autodesk"
]

# Large Corporations (Non-Tech)
LARGE_CORPORATIONS = [
    "Johnson & Johnson", "JPMorgan Chase", "Bank of America", "Wells Fargo", "Citigroup",
    "Goldman Sachs", "Morgan Stanley", "Procter & Gamble", "Coca-Cola", "PepsiCo",
    "Walmart", "Target", "Home Depot", "Lowe's", "Costco", "ExxonMobil", "Chevron",
    "Shell", "BP", "General Motors", "Ford", "BMW", "Toyota", "Honda", "Mercedes-Benz",
    "Volkswagen", "Boeing", "Lockheed Martin", "General Electric", "3M", "Honeywell",
    "Siemens", "Pfizer", "Merck", "Novartis", "Roche", "Bristol Myers Squibb",
    "AstraZeneca", "Amgen", "Abbott Laboratories", "UnitedHealth Group", "Anthem",
    "Cigna", "CVS Health", "Walgreens", "Disney", "Comcast", "AT&T", "Verizon"
]

# Mid-sized Tech Companies
MID_TECH_COMPANIES = [
    "Databricks", "Instacart", "Robinhood", "Coinbase", "Plaid", "Affirm", "Chime",
    "SoFi", "Brex", "UiPath", "Gusto", "Grammarly", "GitLab", "GitHub", "Figma",
    "Canva", "Airtable", "Notion", "Asana", "Monday.com", "Miro", "Unity", "Epic Games",
    "Roblox", "Discord", "Duolingo", "Coursera", "Udemy", "edX", "Khan Academy",
    "Quora", "Medium", "HubSpot", "Zendesk", "Freshworks", "Datadog", "New Relic",
    "Splunk", "Elastic", "Confluent", "HashiCorp", "Nutanix", "Box", "Okta", "Zscaler",
    "CrowdStrike", "Palo Alto Networks", "Cloudflare", "Fastly", "Twilio"
]

# Growing Startups
GROWING_STARTUPS = [
    "Rippling", "Deel", "Vercel", "Supabase", "Retool", "Replit", "Coda", "Webflow",
    "Netlify", "Vercel", "Railway", "Render", "DigitalOcean", "Cloudflare", "Hugging Face",
    "OpenAI", "Anthropic", "Scale AI", "Weights & Biases", "Anyscale", "Cohere", "Runway",
    "Stability AI", "Jasper", "Writer", "Copy.ai", "Deel", "Remote", "Hopin", "Miro",
    "Pitch", "Personio", "Loom", "Descript", "Calendly", "Gong", "Klarna", "Stripe",
    "Plaid", "Mercury", "Ramp", "Brex", "Carta", "AngelList", "Gusto", "Rippling", 
    "Deel", "Docusign", "Fivetran", "Airtable", "Notion", "Miro", "Figma", "Canva"
]

# Software/IT Services
SOFTWARE_SERVICES = [
    "Accenture", "Deloitte", "PwC", "EY", "KPMG", "Capgemini", "Cognizant", "Infosys",
    "TCS", "Wipro", "HCL Technologies", "Tech Mahindra", "DXC Technology", "NTT Data",
    "Atos", "CGI", "Fujitsu", "Hitachi", "Leidos", "SAIC", "Booz Allen Hamilton",
    "ManTech", "CACI", "General Dynamics IT", "Northrop Grumman IT", "Raytheon",
    "L3Harris Technologies", "CDW", "Insight Enterprises", "SHI International",
    "World Wide Technology", "Presidio", "SoftwareONE", "Softchoice", "Bechtle",
    "Computacenter", "Digital Realty", "Equinix", "CyrusOne", "Switch", "CoreSite"
]

# Financial Services
FINANCIAL_COMPANIES = [
    "BlackRock", "Vanguard", "Fidelity", "State Street", "Charles Schwab", "TD Ameritrade",
    "E*TRADE", "Robinhood", "SoFi", "Chime", "Affirm", "Klarna", "Stripe", "Square",
    "PayPal", "Adyen", "Visa", "Mastercard", "American Express", "Capital One",
    "Synchrony Financial", "Discover", "AIG", "MetLife", "Prudential", "New York Life",
    "Northwestern Mutual", "MassMutual", "Guardian Life", "Nationwide", "Allstate",
    "Progressive", "GEICO", "State Farm", "Liberty Mutual", "Travelers", "Chubb",
    "Aon", "Marsh & McLennan", "Willis Towers Watson", "Arthur J. Gallagher"
]

# Healthcare and Biotech
HEALTHCARE_BIOTECH = [
    "UnitedHealth Group", "Anthem", "Cigna", "Humana", "Centene", "CVS Health", "Aetna", 
    "Walgreens Boots Alliance", "McKesson", "AmerisourceBergen", "Cardinal Health",
    "Gilead Sciences", "Regeneron", "Moderna", "BioNTech", "Illumina", "Genentech",
    "Biogen", "Vertex Pharmaceuticals", "Alexion", "Alnylam Pharmaceuticals", 
    "Exact Sciences", "Guardant Health", "10x Genomics", "23andMe", "Color Health",
    "Tempus", "Foundation Medicine", "Flatiron Health", "One Medical", "Oscar Health",
    "Clover Health", "Bright Health", "Devoted Health", "Hinge Health", "Ro", "Zocdoc",
    "GoodRx", "Teladoc Health", "Amwell", "MDLive", "Doctor on Demand", "Livongo"
]

# Retail and Consumer
RETAIL_CONSUMER = [
    "Amazon", "Walmart", "Target", "Costco", "Kroger", "Albertsons", "Publix", 
    "H-E-B", "Whole Foods Market", "Trader Joe's", "Aldi", "Lidl", "Dollar General",
    "Dollar Tree", "Five Below", "TJX Companies", "Ross Stores", "Burlington", 
    "Macy's", "Kohl's", "Nordstrom", "JCPenney", "Dillard's", "Gap", "H&M", "Zara",
    "Uniqlo", "Lululemon", "Nike", "Adidas", "Under Armour", "Puma", "VF Corporation",
    "Levi Strauss", "Columbia Sportswear", "Canada Goose", "Best Buy", "GameStop",
    "Apple Stores", "Microsoft Stores", "Wayfair", "Etsy", "eBay", "Chewy", "Petco",
    "PetSmart", "Ulta Beauty", "Sephora", "Bath & Body Works", "L Brands"
]

# Manufacturing and Industrial
INDUSTRIAL_COMPANIES = [
    "General Electric", "Siemens", "Honeywell", "3M", "Emerson Electric", "Eaton",
    "ABB", "Schneider Electric", "Johnson Controls", "Rockwell Automation", 
    "Caterpillar", "Deere & Company", "Cummins", "Paccar", "Oshkosh", "Navistar",
    "General Motors", "Ford Motor Company", "Stellantis", "Toyota", "Honda", "Nissan",
    "BMW", "Daimler", "Volkswagen", "Volvo", "Tesla", "Rivian", "Lucid Motors",
    "Boeing", "Airbus", "Lockheed Martin", "Northrop Grumman", "Raytheon Technologies",
    "General Dynamics", "BAE Systems", "L3Harris Technologies", "Textron", "Spirit AeroSystems",
    "Dow", "DuPont", "BASF", "Linde", "Air Products", "ExxonMobil", "Chevron", "Shell", "BP"
]

# Media and Entertainment
MEDIA_ENTERTAINMENT = [
    "Walt Disney Company", "Comcast NBCUniversal", "ViacomCBS", "WarnerMedia", "Sony",
    "Fox Corporation", "Discovery", "Netflix", "Amazon Studios", "Apple TV+", "Hulu",
    "HBO Max", "Peacock", "Paramount+", "Disney+", "Spotify", "Apple Music", "Amazon Music",
    "Tidal", "YouTube Music", "Pandora", "iHeartMedia", "Sirius XM", "Live Nation",
    "Activision Blizzard", "Electronic Arts", "Take-Two Interactive", "Epic Games",
    "Ubisoft", "Roblox", "Unity", "Zynga", "Nintendo", "Sony Interactive Entertainment",
    "Microsoft Xbox", "The New York Times", "The Washington Post", "News Corp",
    "Gannett", "Tribune Publishing", "Condé Nast", "Hearst Communications", "Meredith Corporation"
]

# Telecommunications
TELECOM_COMPANIES = [
    "AT&T", "Verizon", "T-Mobile", "Comcast", "Charter Communications", "Altice USA",
    "Cox Communications", "Dish Network", "Frontier Communications", "CenturyLink/Lumen",
    "Vodafone", "Deutsche Telekom", "Orange", "Telefonica", "NTT", "SoftBank",
    "China Mobile", "China Telecom", "Bharti Airtel", "Reliance Jio", "América Móvil",
    "Rogers Communications", "Bell Canada", "Telus", "Shaw Communications", "Telstra",
    "Optus", "Telenor", "Telia Company", "Etisalat", "STC", "MTN Group", "Ooredoo",
    "Axiata Group", "PLDT", "Globe Telecom", "Telkom Indonesia", "Singtel", "StarHub"
]

# Emerging Technologies
EMERGING_TECH = [
    "OpenAI", "Anthropic", "Cohere", "Stability AI", "Midjourney", "Hugging Face", 
    "Scale AI", "Weights & Biases", "Anyscale", "Databricks", "Snowflake", "Confluent",
    "Stripe", "Plaid", "Block (Square)", "Ripple", "Coinbase", "Kraken", "Binance", 
    "Gemini", "Nuro", "Waymo", "Cruise", "Aurora", "Argo AI", "Rivian", "Lucid Motors",
    "Joby Aviation", "Lilium", "Archer Aviation", "Zipline", "Planet Labs", "Relativity Space",
    "Rocket Lab", "SpaceX", "Blue Origin", "Axiom Space", "Sierra Space", "Magic Leap",
    "Niantic", "Unity", "Epic Games", "Roblox", "Improbable", "Quantum Computing Inc."
]

# Top Consulting Firms
CONSULTING_FIRMS = [
    "McKinsey & Company", "Boston Consulting Group (BCG)", "Bain & Company", "Deloitte Consulting",
    "PwC Advisory", "EY Consulting", "KPMG Advisory", "Accenture", "IBM Global Services",
    "Capgemini Consulting", "Oliver Wyman", "A.T. Kearney", "Strategy&", "Roland Berger",
    "L.E.K. Consulting", "Kearney", "Booz Allen Hamilton", "Grant Thornton", "BDO Consulting",
    "FTI Consulting", "Alvarez & Marsal", "AlixPartners", "Navigant Consulting", "Huron Consulting",
    "CRA International", "Gartner", "Forrester Research", "IDC", "The Advisory Board Company"
]

# Education Technology
EDTECH_COMPANIES = [
    "Coursera", "Udemy", "edX", "Khan Academy", "Chegg", "Quizlet", "Duolingo", "Kahoot",
    "Udacity", "Pluralsight", "Skillshare", "LinkedIn Learning", "2U", "Byju's", "Unacademy",
    "Vedantu", "Yuanfudao", "Zuoyebang", "VIPKid", "iTutorGroup", "Age of Learning", "DreamBox Learning",
    "Renaissance Learning", "IXL Learning", "Newsela", "BrainPOP", "Nearpod", "ClassDojo", "Remind",
    "Clever", "PowerSchool", "Instructure", "Blackboard", "D2L", "Edmodo", "Schoology"
]

# Company Categories Dictionary
COMPANY_CATEGORIES = {
    "top_tech": {"name": "Top Tech Companies", "companies": TOP_TECH_COMPANIES},
    "mid_tech": {"name": "Mid-sized Tech Companies", "companies": MID_TECH_COMPANIES},
    "startups": {"name": "Innovative Startups", "companies": GROWING_STARTUPS},
    "software_services": {"name": "IT Services & Consulting", "companies": SOFTWARE_SERVICES},
    "finance": {"name": "Financial Services", "companies": FINANCIAL_COMPANIES},
    "healthcare": {"name": "Healthcare & Biotech", "companies": HEALTHCARE_BIOTECH},
    "retail": {"name": "Retail & Consumer", "companies": RETAIL_CONSUMER},
    "industrial": {"name": "Manufacturing & Industrial", "companies": INDUSTRIAL_COMPANIES},
    "media": {"name": "Media & Entertainment", "companies": MEDIA_ENTERTAINMENT},
    "telecom": {"name": "Telecommunications", "companies": TELECOM_COMPANIES},
    "emerging_tech": {"name": "Emerging Technologies", "companies": EMERGING_TECH},
    "consulting": {"name": "Top Consulting Firms", "companies": CONSULTING_FIRMS},
    "education": {"name": "Education Technology", "companies": EDTECH_COMPANIES},
    "corporate": {"name": "Fortune 500 Corporations", "companies": LARGE_CORPORATIONS},
}

# Company Keywords Mapping (for targeted recommendations based on resume content)
COMPANY_KEYWORDS = {
    "artificial intelligence": ["OpenAI", "Anthropic", "Google", "Microsoft", "Meta", "Hugging Face", "Scale AI"],
    "machine learning": ["Google", "Amazon", "Microsoft", "Apple", "Meta", "Netflix", "Spotify", "IBM"],
    "data science": ["Databricks", "Snowflake", "Google", "Amazon", "Microsoft", "Meta", "IBM"],
    "cloud": ["Amazon (AWS)", "Microsoft (Azure)", "Google (GCP)", "IBM Cloud", "Oracle Cloud", "Salesforce"],
    "cybersecurity": ["CrowdStrike", "Palo Alto Networks", "Zscaler", "Fortinet", "SentinelOne", "Okta"],
    "blockchain": ["Coinbase", "Binance", "Kraken", "Gemini", "Ripple", "Block (Square)"],
    "frontend": ["Vercel", "Netlify", "Meta", "Google", "Microsoft", "Airbnb", "Uber"],
    "backend": ["Amazon", "Google", "Microsoft", "IBM", "Oracle", "Salesforce", "MongoDB"],
    "mobile": ["Apple", "Google", "Meta", "Uber", "Lyft", "Airbnb", "Spotify", "Snap"],
    "devops": ["GitHub", "GitLab", "Atlassian", "HashiCorp", "Red Hat", "Puppet", "Chef"],
    "finance": ["JPMorgan Chase", "Goldman Sachs", "Morgan Stanley", "BlackRock", "Visa", "Mastercard"],
    "healthcare": ["UnitedHealth Group", "CVS Health", "Johnson & Johnson", "Pfizer", "Roche", "Novartis"],
    "retail": ["Amazon", "Walmart", "Target", "Costco", "Home Depot", "Lowe's", "Kroger"],
    "manufacturing": ["General Electric", "3M", "Honeywell", "Siemens", "Caterpillar", "Boeing"],
    "automotive": ["Tesla", "General Motors", "Ford", "Toyota", "Honda", "BMW", "Volkswagen"],
    "energy": ["ExxonMobil", "Chevron", "Shell", "BP", "ConocoPhillips", "Duke Energy"],
    "media": ["Disney", "Netflix", "Comcast NBCUniversal", "ViacomCBS", "WarnerMedia", "Sony"],
    "gaming": ["Electronic Arts", "Activision Blizzard", "Take-Two", "Epic Games", "Roblox", "Unity"]
}

def get_companies_for_score(score, skills=None, found_keywords=None):
    """
    Returns recommended companies based on resume score and content
    
    Args:
        score: The ATS score (0-100)
        skills: List of skills extracted from the resume
        found_keywords: Dictionary of keywords found in the resume
        
    Returns:
        Dictionary of company categories with recommended companies
    """
    recommendations = {}
    
    # For elite resumes (90+), suggest top companies across various industries
    if score >= 90:
        recommendations = {
            "elite_tier": {
                "name": "Elite Opportunities (Perfect for Your Profile)",
                "description": "Your resume is exceptionally strong. These top-tier companies would be excellent matches for your profile.",
                "companies": TOP_TECH_COMPANIES[:15] + LARGE_CORPORATIONS[:10] + CONSULTING_FIRMS[:5]
            },
            "excellent_matches": {
                "name": "Excellent Matches",
                "description": "These companies are known for hiring candidates with strong profiles like yours.",
                "companies": MID_TECH_COMPANIES[:20] + FINANCIAL_COMPANIES[:15] + SOFTWARE_SERVICES[:15]
            },
            "growth_opportunities": {
                "name": "High-Growth Opportunities",
                "description": "These fast-growing companies offer excellent career advancement potential.",
                "companies": GROWING_STARTUPS[:25] + EMERGING_TECH[:15]
            },
            "industry_leaders": {
                "name": "Industry Leaders",
                "description": "Leading companies across various industries where your strong resume would stand out.",
                "companies": (HEALTHCARE_BIOTECH[:10] + RETAIL_CONSUMER[:10] + 
                             INDUSTRIAL_COMPANIES[:10] + MEDIA_ENTERTAINMENT[:10])
            }
        }
    
    # For very strong resumes (80-89)
    elif score >= 80:
        recommendations = {
            "strong_matches": {
                "name": "Strong Matches",
                "description": "These companies would be good targets with your impressive resume.",
                "companies": TOP_TECH_COMPANIES[5:20] + MID_TECH_COMPANIES[:15] + CONSULTING_FIRMS[:10]
            },
            "promising_options": {
                "name": "Promising Options",
                "description": "Companies where your strong resume has a good chance of getting noticed.",
                "companies": FINANCIAL_COMPANIES[:15] + SOFTWARE_SERVICES[:15] + GROWING_STARTUPS[:15]
            },
            "consider_applying": {
                "name": "Consider Applying",
                "description": "These companies have good opportunities that match your profile.",
                "companies": HEALTHCARE_BIOTECH[:15] + INDUSTRIAL_COMPANIES[:15] + RETAIL_CONSUMER[:10]
            }
        }
    
    # For good resumes (70-79)
    elif score >= 70:
        recommendations = {
            "good_targets": {
                "name": "Good Target Companies",
                "description": "These companies are appropriate targets for your profile.",
                "companies": MID_TECH_COMPANIES[:20] + SOFTWARE_SERVICES[:20] + GROWING_STARTUPS[10:25]
            },
            "potential_fits": {
                "name": "Potential Fits",
                "description": "Consider these companies as they might be looking for your skills.",
                "companies": HEALTHCARE_BIOTECH[5:20] + RETAIL_CONSUMER[5:20] + INDUSTRIAL_COMPANIES[5:20]
            }
        }
    
    # For decent resumes (60-69)
    elif score >= 60:
        recommendations = {
            "stepping_stones": {
                "name": "Good Stepping Stones",
                "description": "These companies could provide good experience to strengthen your profile.",
                "companies": MID_TECH_COMPANIES[15:30] + SOFTWARE_SERVICES[15:35] + TELECOM_COMPANIES[:15]
            },
            "consider_improving": {
                "name": "Consider While Improving",
                "description": "Apply to these while working on improving your resume.",
                "companies": RETAIL_CONSUMER[15:30] + INDUSTRIAL_COMPANIES[15:30] + EDTECH_COMPANIES[:15]
            }
        }
    
    # For resumes needing improvement (<60)
    else:
        recommendations = {
            "entry_level": {
                "name": "Entry-Level Opportunities",
                "description": "Consider these companies while strengthening your resume.",
                "companies": SOFTWARE_SERVICES[25:45] + EDTECH_COMPANIES[:20] + RETAIL_CONSUMER[25:45]
            },
            "improvement_needed": {
                "name": "Future Targets",
                "description": "Focus on improving your resume before applying to these companies.",
                "companies": MID_TECH_COMPANIES[25:40] + INDUSTRIAL_COMPANIES[20:35]
            }
        }
    
    # If we have keyword data, add targeted recommendations
    if found_keywords:
        targeted_companies = []
        all_keywords = found_keywords.keys()
        
        # Find matching companies based on keywords in the resume
        for keyword in all_keywords:
            keyword_lower = keyword.lower()
            
            # Check if any keywords in our mapping partially match
            for key in COMPANY_KEYWORDS:
                if key in keyword_lower or keyword_lower in key:
                    # Add some companies from this category (avoiding duplicates)
                    for company in COMPANY_KEYWORDS[key][:5]:
                        if company not in targeted_companies:
                            targeted_companies.append(company)
        
        # Add targeted companies if we found any
        if targeted_companies:
            recommendations["targeted_matches"] = {
                "name": "Targeted Matches Based on Your Skills",
                "description": "These companies are specifically looking for the skills mentioned in your resume.",
                "companies": targeted_companies[:30]  # Limit to 30 targeted companies
            }
    
    return recommendations
