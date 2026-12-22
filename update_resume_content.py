"""Refresh the bundled portfolio data from the December 2026 resume."""
import json
from pathlib import Path

ROOT = Path(__file__).parent
ASSET = ROOT / 'public/assets/wake-DVyGLwbA.js'
source = ASSET.read_text(encoding='utf-8')
start = source.index('var n=') + len('var n=')
data, consumed = json.JSONDecoder().raw_decode(source[start:])

data['site']['url'] = 'https://harikrishnank-train-portfolio.vercel.app/'
data['profile']['intro'] = 'AI Engineer building real-time video analytics, face recognition and scalable backend systems.'
data['profile']['bio'] = ('I am an AI Engineer at Kosal IT Solutions in Chennai, building Go backend services and real-time video analytics with NVIDIA DeepStream. '
                          'Previously at Aram Analytics, I delivered web applications, GPS tracking, bilingual features and workflow automation. '
                          'Earlier internships covered DevOps, machine learning, cybersecurity and Oracle APEX. My projects also include plant disease detection and automated cyber risk assessment. '
                          'I earned a B.Tech in Information Technology from Ramco Institute of Technology in 2026.')
data['profile']['interests'] = ['Computer vision', 'Generative AI', 'Backend engineering']

def job(id, company, role, start, end, location, summary, work, results, stack, building=None, related=None):
    item = {'id': id, 'company': company, 'role': role, 'start': start, 'end': end,
            'location': location, 'summary': summary,
            'caseStudy': {'context': f'{role} at {company}.', 'whatIDid': work,
                          'results': results, 'stack': stack, 'linksNote': 'Details available on request.'}}
    if building: item['building'] = building
    if related: item['relatedIds'] = related
    return item

data['jobs'] = [
    job('futures-first', 'Kosal IT Solutions', 'AI Engineer', '2026-09', 'Present', 'Chennai, Tamil Nadu',
        'Building scalable Go services and REST APIs for real-time video analytics, face recognition, multi-camera tracking and activity monitoring. Optimizing video pipelines with NVIDIA DeepStream.',
        ['Develop Go backend services and REST APIs.', 'Implement face recognition, person identification, tracking and activity monitoring.', 'Optimize video processing with NVIDIA DeepStream and tune service reliability.'],
        ['Production AI video analytics and backend services.'], ['Go', 'REST APIs', 'NVIDIA DeepStream', 'Computer Vision'], 'futuresFirst'),
    job('moonshot', 'Aram Analytics', 'AI Engineer', '2025-12', '2026-09', 'Puliyangudi, Tamil Nadu',
        'Delivered web applications and digital platforms with GPS tracking, image capture, voice-based submission, Tamil and English features and workflow automation.',
        ['Built company websites and business applications.', 'Implemented GPS tracking, image capture, voice submission and bilingual features.', 'Integrated frontend interfaces with backend services and APIs.'],
        ['Delivered features through development, testing and deployment.'], ['Web applications', 'REST APIs', 'GPS tracking', 'Workflow automation'], 'vaultCircle'),
    job('coforge', 'Jupiter Brothers Data Science Pvt. Ltd', 'Software Testing & DevOps Intern', '2025-04', '2025-06', 'Sivakasi, Tamil Nadu',
        'Automated ERP testing with Jasmine/Karma, reaching 85%+ coverage and reducing manual QA effort by 40%. Built Jenkins CI/CD pipelines and SonarQube quality gates.',
        ['Automated testing on a real-time ERP application.', 'Implemented Jenkins CI/CD pipelines.', 'Integrated SonarQube across three microservices.'],
        ['85%+ test coverage and 40% less manual QA effort.', '30% shorter deployment time and 60% fewer code vulnerabilities.'], ['Jasmine', 'Karma', 'Jenkins', 'SonarQube'], 'coforge'),
    job('vaultcircle', 'Jupiter Brothers Data Science Pvt. Ltd', 'Artificial Intelligence Intern', '2024-10', '2024-11', 'Sivakasi, Tamil Nadu',
        'Trained four or more AI/ML models with 91% average accuracy and integrated models into two web applications through REST APIs.',
        ['Developed classification, regression and CNN models.', 'Integrated AI models with two web applications.'],
        ['91% average model accuracy.', 'More than 50% less manual processing for users.'], ['Python', 'Machine Learning', 'CNN', 'REST APIs'], 'vaultCircle'),
    job('coincent', 'Coincent & IIT Madras', 'Cyber Security & Ethical Hacking Intern', '2024-04', '2024-05', 'Chennai, Tamil Nadu',
        'Assessed 10+ web systems for SQLi, XSS and IDOR, then wrote risk-rated remediation reports.',
        ['Performed vulnerability assessments across 10+ systems.', 'Documented SQLi, XSS and IDOR findings.'],
        ['Reports with three severity levels.'], ['Cybersecurity', 'Web Security']),
    job('vibhathi', 'Vibhathi Labs', 'Oracle APEX Intern', '2024-02', '2024-03', 'Chennai, Tamil Nadu',
        'Completed three Oracle APEX modules and built two database-driven web applications with interactive forms and reports.',
        ['Built two Oracle APEX applications with 5+ forms and reports.'],
        ['35% less manual data entry.'], ['Oracle APEX', 'SQL'])
]

for entry in data['jobs'] + data['projects']:
    entry.pop('relatedIds', None)
data['projects'] = data['projects'][:2] + [
    {'id': 'plant-disease', 'name': 'Plant Disease Detection System', 'shortName': 'Plant disease',
     'role': 'Deep learning and React project',
     'summary': 'MobileNetV2 classifies 38 plant disease categories from leaf images with 93.5% validation accuracy. A React interface supports image upload and identification.',
     'caseStudy': {'context': 'Leaf disease identification can help users spot crop problems earlier.', 'users': 'Growers and plant care users.',
                   'whatIDid': ['Trained MobileNetV2 on 54,000+ PlantVillage images with transfer learning and augmentation.', 'Built a React.js interface for image upload and real-time classification.'],
                   'results': ['93.5% validation accuracy across 38 categories.', '40% less training time than training from scratch.'],
                   'stack': ['Python', 'MobileNetV2', 'Deep Learning', 'React.js'], 'linksNote': 'Project details available on request.'}},
    {'id': 'cyber-risk', 'name': 'Automated Cyber Risk Assessment Framework', 'shortName': 'Cyber risk',
     'role': 'Python security project',
     'summary': 'Automated web vulnerability scanning for eight attack vectors, with severity scoring, live scan tracking and PDF reports. It reduced manual assessment time by 70%.',
     'caseStudy': {'context': 'Manual vulnerability reviews take time and can be inconsistent.', 'users': 'Web application security teams.',
                   'whatIDid': ['Built Python scanning for SQLi, XSS, CSRF and other attack vectors.', 'Ranked flaws across 15+ categories with CVSS-style severity scores.', 'Developed web and CLI interfaces with PDF reporting.'],
                   'results': ['70% less manual assessment time.', 'Tested across 5+ target applications.'],
                   'stack': ['Python', 'Cybersecurity', 'Web scanning'], 'linksNote': 'Project details available on request.'}}
]
data['stops'][3]['childIds'] = ['futures-first', 'moonshot', 'coforge', 'vaultcircle']
data['stops'][4]['childIds'] = ['oiliq', 'kafka-pipeline']

data['education'] = [data['education'][0]]
data['skills'] = [
    {'id':'ai-product','name':'Generative AI','skills':[{'id':i,'name':n,'usedIn':[]} for i,n in [('rag','RAG pipelines'),('llms','LLMs and AI Agents'),('prompting','Prompt engineering'),('chatgpt','LangChain and LangGraph'),('codex','Hugging Face'),('openai','OpenAI API')]]},
    {'id':'analytics','name':'Machine learning and vision','skills':[{'id':i,'name':n,'usedIn':used} for i,n,used in [('excel','Computer Vision',['oiliq']),('market-research','Deep Learning',['plant-disease']),('opencv','OpenCV',['oiliq']),('pytorch','PyTorch',[])]]},
    {'id':'languages','name':'Languages and tools','skills':[{'id':i,'name':n,'usedIn':used} for i,n,used in [('python','Python',['oiliq','kafka-pipeline','plant-disease','cyber-risk']),('java','Java',[]),('go','Go (Golang)',[]),('cpp','React.js',['plant-disease']),('sql','SQL',[]),('spring-boot','MongoDB',[]),('kafka','Git and GitHub',[]),('docker','Docker',[]),('deepstream','NVIDIA DeepStream',[])]]}
]
data['achievements'] = data['achievements'][:3]
data['achievements'][2]['title'] = 'NPTEL and Wipro Certifications'
data['achievements'][2]['kind'] = 'certification'
data['stops'][6]['title'] = 'Achievements and Certifications'
data['contact']['links'][0]['url'] = 'https://www.linkedin.com/in/hari-krishnan-k-25a3b7255'
data['gallery'][4]['alt'] = 'AI and backend engineering'
data['gallery'][5]['alt'] = 'Building intelligent systems'
data['ui']['meta']['shareImageAlt'] = 'Harikrishnan K and an interactive low-poly train planet'

ASSET.write_text(source[:start] + json.dumps(data, ensure_ascii=False, separators=(',',':')) + source[start+consumed:], encoding='utf-8')

# Keep the planet's fixed building anchors while showing every resume entry in the cards.
UI_ASSET = ROOT / 'public/assets/index-BoLg80tO.js'
ui_source = UI_ASSET.read_text(encoding='utf-8')
ui_source = ui_source.replace(
    'function pe(e){return a.stops.find(t=>t.childIds?.includes(e))?.id??null}',
    'function pe(e){return a.jobs.some(t=>t.id===e)?`experience`:a.projects.some(t=>t.id===e)?`projects`:a.stops.find(t=>t.childIds?.includes(e))?.id??null}'
)
ui_source = ui_source.replace(
    'function Ue(e,t){return Ce(e)?we(t):a.stops.find(t=>t.id===e)?.childIds?.includes(t)??!1}',
    'function Ue(e,t){return Ce(e)?we(t):e===`experience`?a.jobs.some(e=>e.id===t):e===`projects`?a.projects.some(e=>e.id===t):a.stops.find(t=>t.id===e)?.childIds?.includes(t)??!1}'
)
ui_source = ui_source.replace('profile:On,education:kn,skills:An,achievements:jn,gallery:Mn,ui:Nn',
                              'profile:On,education:kn,skills:An,achievements:jn,gallery:Mn,jobs:resumeJobsData,projects:resumeProjectsData,ui:Nn')
ui_source = ui_source.replace(
    '(e.childIds??[]).map(e=>(0,x.jsx)(Dn,',
    '(e.id===`experience`?resumeJobsData.map(e=>e.id):e.id===`projects`?resumeProjectsData.map(e=>e.id):e.childIds??[]).map(e=>(0,x.jsx)(Dn,'
)
ui_source = ui_source.replace('e.id===`experience`?a.jobs.map(e=>e.id):e.id===`projects`?a.projects.map(e=>e.id)',
                              'e.id===`experience`?resumeJobsData.map(e=>e.id):e.id===`projects`?resumeProjectsData.map(e=>e.id)')
ui_source = ui_source.replace('jobs:Bn,projects:Cn,ui:Nn', 'jobs:resumeJobsData,projects:resumeProjectsData,ui:Nn')
ui_source = ui_source.replace('Bn.map(e=>e.id)', 'resumeJobsData.map(e=>e.id)').replace('Cn.map(e=>e.id)', 'resumeProjectsData.map(e=>e.id)')
UI_ASSET.write_text(ui_source, encoding='utf-8')
