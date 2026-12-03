from db import get_conn, init_db

JOBS = [
    ("Backend Engineer", "Acme Pay", "Python, FastAPI, PostgreSQL", "Build and maintain payment APIs serving millions of requests."),
    ("Machine Learning Engineer", "VisionAI", "Python, PyTorch, MLOps", "Train and deploy computer vision models to production."),
    ("Data Analyst", "RetailCo", "SQL, Excel, Tableau", "Analyze sales data and build dashboards for business teams."),
    ("Frontend Developer", "PixelWorks", "React, TypeScript, CSS", "Build responsive user interfaces for a design tool."),
    ("DevOps Engineer", "CloudNine", "Docker, Kubernetes, AWS", "Manage CI/CD pipelines and cloud infrastructure."),
    ("NLP Engineer", "ChatLabs", "Python, Transformers, LLMs", "Build LLM-powered features such as search and chat assistants."),
    ("Data Engineer", "StreamFlow", "Python, Spark, Airflow, SQL", "Design data pipelines that move and clean data for analytics teams."),
    ("Android Developer", "AppNest", "Kotlin, Android SDK, Firebase", "Build and ship a consumer mobile app used by millions."),
    ("iOS Developer", "FitTrack", "Swift, SwiftUI, Core Data", "Develop a fitness tracking app for iPhone and Apple Watch."),
    ("UI/UX Designer", "PixelWorks", "Figma, User Research, Prototyping", "Design intuitive product flows and run usability tests."),
    ("Product Manager", "LearnLoop", "Roadmapping, Analytics, Communication", "Own the roadmap for an online learning platform."),
    ("Digital Marketing Executive", "GrowthHive", "SEO, Google Ads, Content", "Plan and run online campaigns to grow website traffic."),
    ("Content Writer", "BlogBay", "Writing, SEO, Research", "Write clear articles and newsletters for a tech audience."),
    ("Cybersecurity Analyst", "SecureNet", "Network Security, SIEM, Incident Response", "Monitor systems for threats and respond to security incidents."),
    ("Full Stack Developer", "ShopEase", "Node.js, React, MongoDB", "Build features across frontend and backend for an e-commerce site."),
    ("Data Scientist", "HealthIQ", "Python, Statistics, scikit-learn", "Build predictive models using patient data to improve care."),
    ("Cloud Architect", "SkyScale", "AWS, Terraform, Networking", "Design scalable and cost-efficient cloud systems."),
    ("QA Engineer", "TestRight", "Selenium, Pytest, Test Automation", "Write automated tests to catch bugs before release."),
    ("Business Analyst", "FinCore", "SQL, Excel, Requirements Gathering", "Turn business needs into clear requirements for tech teams."),
    ("Computer Vision Engineer", "AutoDrive", "Python, OpenCV, PyTorch", "Build object detection systems for self-driving vehicles."),
    ("Prompt Engineer", "AgentWorks", "LLMs, Prompt Design, Evaluation", "Design and test prompts for customer-facing AI agents."),
    ("Site Reliability Engineer", "UpTime", "Linux, Monitoring, Python", "Keep production systems fast and reliable, and fix outages."),
    ("Game Developer", "PlayForge", "Unity, C#, 3D Math", "Create gameplay features for a mobile puzzle game."),
    ("Blockchain Developer", "ChainLink Labs", "Solidity, Ethereum, Web3", "Write and audit smart contracts for a payments app."),
    ("Customer Success Manager", "SaaSify", "Communication, CRM, Problem Solving", "Help business customers get value from our software."),
    ("HR Recruiter", "TalentBridge", "Sourcing, Interviewing, Communication", "Find and hire engineers for fast-growing startups."),
    ("Embedded Systems Engineer", "IoTech", "C, C++, Microcontrollers", "Write firmware for smart home sensors."),
    ("Database Administrator", "DataVault", "SQL, PostgreSQL, Performance Tuning", "Manage and optimize large production databases."),
    ("Technical Support Engineer", "HelpDesk Pro", "Troubleshooting, APIs, Communication", "Help developers solve integration problems with our API."),
    ("Research Intern, AI", "DeepMind Lab", "Python, Deep Learning, Research Papers", "Reproduce research papers and run experiments on language models."),
]

def seed():
    init_db()
    conn = get_conn()
    conn.execute("DELETE FROM jobs")   # so running twice doesn't duplicate jobs
    conn.executemany(
        "INSERT INTO jobs (title, company, skills, description) VALUES (?, ?, ?, ?)",
        JOBS,
    )
    conn.commit()
    conn.close()
    print(f"Inserted {len(JOBS)} jobs")

if __name__ == "__main__":
    seed()