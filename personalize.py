import json
from pathlib import Path

root = Path(__file__).parent
n = json.loads((root / 'reference-data.json').read_text(encoding='utf-8'))
n['site']['url'] = 'http://localhost:5173/'
n['profile'].update({
    'name': 'Harikrishnan K',
    'intro': 'AI/ML Engineer and Full-Stack Developer building intelligent, scalable applications.',
    'bio': 'I studied Information Technology at Ramco Institute of Technology, graduating in 2026. My work spans generative AI, computer vision, full-stack development, testing, DevOps and cybersecurity. I build complete systems, from model training and evaluation to REST APIs, deployment and accessible interfaces.',
    'photo': {'src':'/profile.webp','alt':'Harikrishnan K portrait graphic'},
    'cutout': {'src':'/profile-cutout.webp','alt':'Harikrishnan K portrait graphic'},
    'interests':['Applied AI','Full-stack development','Cybersecurity']
})

jobs = [
    ('Jupiter Brothers Data Science', 'Software Testing & DevOps Intern', '2025-04', '2025-06', 'Sivakasi, Tamil Nadu', 'Automated ERP testing with Jasmine/Karma, reaching 85%+ coverage and reducing manual QA effort by 40%. Built Jenkins CI/CD pipelines that cut deployment time by 30% and SonarQube quality gates across three microservices.', ['Built automated ERP tests and achieved 85%+ coverage.', 'Implemented Jenkins CI/CD and cut deployment time by 30%.', 'Integrated SonarQube quality gates across three microservices.'], ['40% less manual QA effort.', '60% fewer code vulnerabilities.'], ['Jasmine','Karma','Jenkins','SonarQube']),
    ('Jupiter Brothers Data Science', 'Artificial Intelligence Intern', '2024-10', '2024-11', 'Sivakasi, Tamil Nadu', 'Developed four classification, regression and CNN models with 91% average accuracy. Integrated AI models into two web applications through REST APIs, reducing manual processing by over 50%.', ['Trained classification, regression and CNN models.', 'Integrated trained models into web applications using REST APIs.'], ['91% average model accuracy.', '50% reduction in manual processing.'], ['Python','Machine Learning','REST APIs']),
    ('Coincent & IIT Madras', 'Cyber Security & Ethical Hacking Intern', '2024-04', '2024-05', 'Chennai, Tamil Nadu', 'Assessed ten or more web systems for SQL injection, XSS and IDOR vulnerabilities. Produced detailed risk-rated reports for remediation.', ['Performed vulnerability assessments across 10+ systems.', 'Documented SQLi, XSS and IDOR findings with severity ratings.'], ['Clear remediation reports across three severity levels.'], ['Cybersecurity','Web Security']),
    ('Vibhathi Labs', 'Oracle APEX Intern', '2024-02', '2024-03', 'Chennai, Tamil Nadu', 'Built two database-driven Oracle APEX applications with interactive forms and reports, reducing manual data entry by 35%.', ['Completed three certified Oracle APEX modules.', 'Built two functional database-driven web applications.'], ['35% less manual data entry.'], ['Oracle APEX','SQL'])
]
for job, record in zip(n['jobs'],jobs):
    company,role,start,end,location,summary,work,results,stack=record
    job.update(company=company,role=role,start=start,end=end,location=location,summary=summary)
    job.pop('tag',None);job.pop('formerly',None);job.pop('team',None)
    job['caseStudy']={'context':role+' at '+company+'.','whatIDid':work,'results':results,'stack':stack,'linksNote':'Details available on request.'}

p=n['projects'][0]
p.update(name='TraceVision AI',summary='A person identification system for video forensics, processing surveillance footage at 15 FPS with 92% identification accuracy across 500+ individuals. ArcFace embeddings and optimized frame sampling make it practical on a CPU.',role='AI/ML engineering project')
p['relatedIds']=['moonshot']
p['caseStudy']={'context':'Investigating people across surveillance footage can be slow and error-prone.','users':'Video forensics and security teams.','whatIDid':['Used MTCNN and SSD for face detection with ArcFace embeddings for recognition.','Built cosine similarity matching and optimized frame sampling with parallel computation.','Designed a processing pipeline that runs on standard CPU hardware.'],'results':['92% identification accuracy across 500+ individuals.','Under 5% false positives.','3x faster video analysis.'],'stack':['Python','Computer Vision','MTCNN','SSD','ArcFace'],'linksNote':'Project details available on request.'}
p=n['projects'][1]
p.update(name='Malicious URL Detection System',shortName='URL detection',summary='A Random Forest classifier that distinguishes malicious and benign URLs. Trained on more than 10,000 URLs and 20+ structural and domain features, it reaches 96.4% classification accuracy.',role='Machine learning and cybersecurity project')
p['relatedIds']=['coforge']
p['caseStudy']={'context':'Malicious links remain a common entry point for web threats.','users':'Security teams and everyday web users.','whatIDid':['Extracted URL and domain features including length, special characters and WHOIS attributes.','Compared Random Forest and Logistic Regression classifiers.','Evaluated precision and recall on a 10,000+ URL dataset.'],'results':['96.4% classification accuracy.','95% precision and 97% recall.'],'stack':['Python','Machine Learning','Random Forest','Cybersecurity'],'linksNote':'Project details available on request.'}

n['education']=[{'id':'snu','school':'Ramco Institute of Technology','location':'Rajapalayam','qualification':'B.Tech','field':'Information Technology','minor':'','start':'2022','end':'2026','scores':[{'label':'CGPA','value':'8.01'}]},{'id':'gyan-bharati','school':'AVK International Residential Sr. Sec. School','location':'Sankarankovil','end':'2022','scores':[{'label':'Class 12','value':'73.80%'},{'label':'Class 10','value':'66%'}]}]
n['skills']=[{'id':'ai-product','name':'AI and product tools','skills':[{'id':'rag','name':'RAG pipelines','usedIn':['oiliq']},{'id':'llms','name':'LLMs and AI Agents','usedIn':['oiliq']},{'id':'prompting','name':'Prompt engineering','usedIn':['oiliq']},{'id':'chatgpt','name':'LangChain and LangGraph','usedIn':['oiliq']},{'id':'codex','name':'Hugging Face','usedIn':['oiliq']}]},{'id':'analytics','name':'Machine learning','skills':[{'id':'excel','name':'Computer Vision','usedIn':['oiliq']},{'id':'market-research','name':'Deep Learning','usedIn':['oiliq']}]},{'id':'languages','name':'Languages and tools','skills':[{'id':'python','name':'Python','usedIn':['oiliq','kafka-pipeline']},{'id':'java','name':'Java','usedIn':['kafka-pipeline']},{'id':'cpp','name':'React.js','usedIn':['oiliq']},{'id':'sql','name':'SQL','usedIn':['kafka-pipeline']},{'id':'spring-boot','name':'MongoDB','usedIn':['oiliq']},{'id':'kafka','name':'Git and GitHub','usedIn':['oiliq','kafka-pipeline']}]}]
n['achievements']=[{'id':'volleyball','title':'TECHFINIX’23 · First Prize','kind':'hackathon','results':['Won Wonder Query and W3 War at a national-level technical symposium.','Awarded a cash prize of ₹3,000.'],'year':'2023'},{'id':'class-rep','title':'Mobile App Development Contest','kind':'hackathon','results':['First prize at a college-level technical event.'],'year':'2025'},{'id':'acm-w','title':'NPTEL and Wipro Certifications','kind':'leadership','results':['NPTEL Elite: Programming in Java.','NPTEL: Data Science using Python and Database Management.','Wipro: Java Full Stack Development.']},{'id':'sih-2025','title':'Make-A-Thon and IBM','kind':'hackathon','results':['Participated in MAKE-A-THON 2023.','Attended an IBM India industrial exposure program in 2024.']}]
n['contact']={'email':'harikrishnank061@gmail.com','links':[{'id':'linkedin','label':'LinkedIn','url':'https://www.linkedin.com/in/HarikrishnanK'},{'id':'github','label':'GitHub','url':'https://github.com/harikrishnank061'},{'id':'leetcode','label':'Phone','url':'tel:+919025345569'}],'resume':{'label':'Résumé','href':'/resume.pdf'}}
n['ui']['meta']['shortName']='Harikrishnan'
n['ui']['meta']['shareImageAlt']='Harikrishnan K on a glass panel beside a low-poly planet with a train on its track'
n['ui']['postcard']['intro']='Write a note and keep it on this planet in your browser.'
n['ui']['postcard']['sent']='Your note is saved in this browser.'
n['ui']['postcard']['privacy']='Your email and note stay in this browser.'
n['ui']['lanterns']['intro']='Leave a short note as a lantern on the hill beside the post office. It is saved in this browser.'
n['ui']['lanterns']['sent']='Your lantern is saved on this hill in your browser.'
n['ui']['lanterns']['privacy']='Your note and optional first name stay in this browser.'
for g,title in zip(n['gallery'],['TraceVision AI','Malicious URL Detection','Plant Disease Detection','Automated Cyber Risk Assessment','Inventory Management','Building intelligent systems']):g['alt']=title

data=json.dumps(n,ensure_ascii=False,separators=(',',':'))
p=root/'public/assets/wake-DVyGLwbA.js';s=p.read_text(encoding='utf-8');a=s.index('var n=');b=s.index(',r=',a);p.write_text(s[:a]+'var n='+data+s[b:],encoding='utf-8')
h=(root/'reference-template.html').read_text(encoding='utf-8').replace('Anshika Pandey','Harikrishnan K').replace('Anshika','Harikrishnan').replace("CS student who&#39;s worked across growth, financial markets and engineering.",'AI/ML Engineer and Full-Stack Developer.').replace("CS student who's worked across growth, financial markets and engineering.",'AI/ML Engineer and Full-Stack Developer.').replace('https://pandey-anshika.vercel.app/','http://localhost:5173/').replace('pandey.anshika.2706@gmail.com','harikrishnank061@gmail.com').replace('anshika21pandey','HarikrishnanK').replace('anshika-pandey-2106','harikrishnank061').replace('https://leetcode.com/u/anshikapandey2121/','tel:+919025345569')
start=h.find('<noscript>');end=h.find('</noscript>',start)
if start>=0 and end>=0:h=h[:start]+'<noscript><p>Harikrishnan K — AI/ML Engineer and Full-Stack Developer. Email: harikrishnank061@gmail.com</p></noscript>'+h[end+11:]
(root/'index.html').write_text(h,encoding='utf-8')
