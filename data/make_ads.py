"""The 50 fictional ads and their labels. Run to rebuild ads.jsonl.

Each row: title, body, required languages, optional languages, tools, seniority.
Language codes: e=english d=dutch f=french g=german p=portuguese.
"""
import json
from pathlib import Path

CODES = dict(e="english", d="dutch", f="french", g="german", p="portuguese")

ADS = [
 ("Senior AI Engineer", "You build agents in Python with LangGraph and RAG. Fluent English is required. Dutch is a plus.", "e", "d", "Python,LangChain,RAG", "senior"),
 ("Full-stack Developer", "Our stack is React, TypeScript and Node.js. We work in English; no Dutch needed.", "e", "d", "TypeScript,React,Node.js", "unspecified"),
 ("Junior QA Engineer", "Write Playwright tests in TypeScript. Good English and Dutch are required.", "ed", "", "TypeScript,Playwright", "junior"),
 ("Customer Success Specialist", "You support hotel partners. You speak French and English fluently.", "ef", "", "", "unspecified"),
 ("Backend Developer", "Java and Kubernetes on AWS. At least 6 years of experience. English required.", "e", "", "Java,Kubernetes,AWS", "senior"),
 ("Power Platform Consultant", "Build solutions with Power Automate and Dataverse. Fluent Dutch is a must.", "d", "", "Power Platform,Dynamics 365", "unspecified"),
 ("Data Engineer (medior)", "SQL, Python and Docker on Azure. English is our working language. Knowledge of Dutch is nice to have.", "e", "d", "Python,SQL,Docker,Azure", "medior"),
 ("Automation Specialist", "You maintain n8n flows for a Dutch company. English is enough.", "e", "", "n8n", "unspecified"),
 ("Lead Developer", "Own the .NET platform and mentor the team. English required, German preferred.", "e", "g", "C#/.NET", "lead"),
 ("Software Engineer Intern", "Learn JavaScript and React with us. English required.", "e", "", "JavaScript,React", "intern"),
 ("AI Solutions Engineer", "Connect tools to assistants through the Model Context Protocol. 3+ years of experience. Excellent English.", "e", "", "MCP", "medior"),
 ("Medewerker Klantenservice", "Je helpt onze klanten. Je spreekt vloeiend Nederlands en goed Engels.", "ed", "", "", "unspecified"),
 ("Support Consultant Dynamics", "Support Dynamics 365 users. Dutch and English are both required.", "ed", "", "Dynamics 365", "unspecified"),
 ("Key Account Manager", "You serve the French market. Fluent French and English.", "ef", "", "", "unspecified"),
 ("Frontend Developer", "React and TypeScript. We are a Dutch team that works in English.", "e", "", "TypeScript,React", "unspecified"),
 ("Senior Test Automation Engineer", "Playwright, Docker and CI. English required; Dutch is an advantage.", "e", "d", "Docker,Playwright", "senior"),
 ("Product Owner", "You own the backlog with stakeholders. Fluent in Dutch and English.", "ed", "", "", "unspecified"),
 ("Python Developer", "APIs with Python and PostgreSQL. 1 year of experience is enough. English required.", "e", "", "Python,SQL", "junior"),
 ("Cloud Engineer", "Azure and Kubernetes. Dutch is not required, English is.", "e", "d", "Azure,Kubernetes", "unspecified"),
 ("Content Moderator", "Review content in Portuguese and English.", "ep", "", "", "unspecified"),
 ("Forward Deployed Engineer", "Ship AI features at customer sites with Python and TypeScript. Strong English. French or German welcome but not required.", "e", "fg", "Python,TypeScript", "unspecified"),
 ("Implementation Consultant", "Onboard customers in the Benelux.\n- Fluent English\n- Dutch is een pre", "e", "d", "", "unspecified"),
 ("Staff Engineer", "Set direction for our AWS platform. Excellent English.", "e", "", "AWS", "lead"),
 ("Graduate Software Developer", "C# and SQL. Good command of English.", "e", "", "C#/.NET,SQL", "junior"),
 ("RevOps Analyst", "Work with sales data in SQL. English required, French is a bonus.", "e", "f", "SQL", "unspecified"),
 ("Machine Learning Engineer", "Retrieval-augmented generation and Docker. 5 years of experience. English.", "e", "", "RAG,Docker", "senior"),
 ("Developer Copilot Studio", "Create agents in Copilot Studio. We communicate in Dutch.", "d", "", "Power Platform", "unspecified"),
 ("Sales Development Representative", "Open doors in the DACH region. Native German and fluent English.", "eg", "", "", "unspecified"),
 ("Web Developer", "Node.js and JavaScript. English is required. Dutch language skills are preferred but not necessary.", "e", "d", "JavaScript,Node.js", "unspecified"),
 ("Integration Engineer", "Build integrations for Dutch customers. You write clear English.", "e", "", "", "unspecified"),
 ("QA Analyst", "Manual and automated testing. Dutch at B2 level or higher.", "d", "", "", "unspecified"),
 ("Medior Fullstack Engineer", "React, Node.js, AWS. English required.", "e", "", "React,Node.js,AWS", "medior"),
 ("IT Recruiter", "You hire developers. Fluency in English and Dutch.", "ed", "", "", "unspecified"),
 ("Technical Support Engineer", "Debug APIs for our partners. English required. Portuguese is a plus.", "e", "p", "", "unspecified"),
 ("AI Engineer", "Agents with LangChain and MCP, deployed on Azure. You speak English.", "e", "", "Azure,LangChain,MCP", "unspecified"),
 ("Sr. .NET Developer", "Maintain C# services. English and Dutch required.", "ed", "", "C#/.NET", "senior"),
 ("Office Coordinator", "Keep the Amsterdam office running. English required, Dutch preferred.", "e", "d", "", "unspecified"),
 ("Analytics Engineer", "SQL models and Python. 4 years of experience. Good English.", "e", "", "SQL,Python", "medior"),
 ("Stagiair Software Development", "Je leert programmeren in Java. Nederlands is vereist.", "d", "", "Java", "intern"),
 ("Customer Onboarding Manager", "Guide new hotels. French is required; Dutch is mooi meegenomen.", "f", "d", "", "unspecified"),
 ("Platform Engineer", "Kubernetes, Docker, AWS. No need to speak Dutch, our company language is English.", "e", "d", "Kubernetes,Docker,AWS", "unspecified"),
 ("Head of Engineering", "Lead 3 teams. Excellent English.", "e", "", "", "lead"),
 ("Low-code Developer", "Power Apps and n8n. 2 years of experience. English required.", "e", "", "Power Platform,n8n", "medior"),
 ("Entry-level Tester", "We teach you Playwright. English required.", "e", "", "Playwright", "junior"),
 ("Functional Consultant", "Dynamics 365 Customer Service. English is essential and Dutch is a strong advantage.", "e", "d", "Dynamics 365", "unspecified"),
 ("React Developer", "You know React.js well. Senior colleagues will coach you. English.", "e", "", "React", "unspecified"),
 ("Solutions Architect", "Design on Azure with 8+ years in software. English and German required.", "eg", "", "Azure", "senior"),
 ("Data Scientist", "Python and RAG prototypes. English required. Some Dutch is helpful.", "e", "d", "Python,RAG", "unspecified"),
 ("Support Agent", "Answer guests by chat in English, French and Portuguese.", "efp", "", "", "unspecified"),
 ("Software Engineer", "TypeScript services. You will test the rest of the API and write docs.", "", "", "TypeScript", "unspecified"),
]


def rows():
    for number, (title, body, required, optional, tools, level) in enumerate(ADS, 1):
        yield {"id": number, "text": f"{title}\n{body}",
               "required": sorted(CODES[c] for c in required),
               "optional": sorted(CODES[c] for c in optional),
               "tools": [t for t in tools.split(",") if t], "seniority": level}


if __name__ == "__main__":
    out = Path(__file__).with_name("ads.jsonl")
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows()), encoding="utf-8")
    print(len(ADS), "ads written")
