#!/usr/bin/env python
# coding: utf-8

# Project 1 Afya Reach
# 
# . AfyaReach – Community NCD Screening and Follow-Up Tracker
# 1.Problem statement
# People at risk of hypertension and diabetes may go undetected or fail to receive follow-up after community screening. Community health promoters need a simple way to organise screening records, identify individuals requiring further assessment and monitor referrals.
# 
# 2.Proposed solution
# Build a Python-based application that records fictional or consented screening data, flags results requiring further assessment and generates simple reports.
# 
# 3.Data sources
# Data source	Data collected
# *Kenya Ministry of Health NCD protocols	Screening and referral guidance
# *WHO datasets and resources	NCD statistics and reference information
# *Self-created CSV files	Sample screening records
# *Public county health reports	Background information on NCD burden 
# 
# 
# Data tools and technologies
# 
# *Python	Main programming language and application logic
# *CSV / File handling	Import and export screening records **Databases
# *BeautifulSoup	Extract relevant information from a public health resource webpage, if needed
# *Requests	Retrieve public web data
# *OOP	Organise screening records and patient-related operations into classes
# *Matplotlib (optional)	Create a simple chart of screening outcomes
# *Git & GitHub	Track development and publish your project
# 
# Functionalities 
# 
# 
# 
# Expected impact
# - Improves organisation of community screening records.
# - Helps identify people requiring further assessment.
# - Makes pending follow-ups easier to monitor.
# - Generates basic reports that can support community outreach planning.
# 
# Possible challenges
# - Accessing reliable community-level screening datasets.
# - Maintaining data accuracy.
# - Avoiding duplication of Kenya's eCHIS.
# - Protecting confidential health information.
# - Distinguishing screening flags from actual diagnoses. 

# 2. AfyaCase Kenya – NCD Clinical Learning and Patient Education Application
# 
# Problem statement
# 
# NCDs /Lifestyle diseases contributing to approximately  75% of deaths worldwide.
# Clinical guidelines and medical information on hypertension and Type 2 diabetes can be lengthy and difficult for students, health workers and patients to navigate. There is a need for a simple application that organises reliable clinical information, provides interactive learning and explains these conditions in understandable language.
# 
# Proposed solution
# Develop a Python-based application that provides simplified NCD information, fictional clinical cases, quizzes, patient education and access to relevant research.
# 
# Functionalities - 
# 
# Data sources
# 
# *Kenya Ministry of Health NCD protocols	Clinical guidance
# *WHO	Hypertension and diabetes information
# *PubMed	Relevant published research
# *Self-created JSON/CSV files	Clinical cases and quiz questions
# *Public health resource webpages	Additional educational information
# 
# 
# Data tools and technologies
# - Python: Main application logic.
# - SQLite: Store clinical cases, questions and quiz results.
# - JSON/CSV: Store and manage case scenarios and questions.
# - Requests & PubMed API: Retrieve relevant research.
# - BeautifulSoup: Extract information from public health webpages.
# - OOP: Organise cases, questions and research articles.
# - Git & GitHub: Version control and project publishing.
# 
# Expected impact
# - Makes selected clinical information easier to access.
# - Supports revision among clinical medicine students.
# - Provides patients with simplified health education.
# - Encourages better understanding of NCD prevention and follow-up.
# 
# Possible challenges
# - Ensuring clinical accuracy.
# - Simplifying medical concepts without losing meaning.
# - Connecting to PubMed and handling API responses.
# - Avoiding the presentation of educational content as a diagnostic tool.
# - Measuring whether users actually understand the information better.

# In[ ]:


#import streamlit as st

#st.title("Welcome to Afyacase")
#st.subheader("Undestanding Hypertension")
#st.write("Learn about hypertension in adults and pregnancy.")


# In[1]:


import streamlit as st

st.set_page_config(
    page_title="Afyacase",
    page_icon="🩺",
    layout="wide"
)

#Heading of the application
st.title("Afyacase 🩺")

st.subheader("Connecting clinical knowledge with Better Healthcare")

st.write("""
Welcome to Afyacase!

A healthcare learning and patient education platform
focused on hypertension in adults and pregnancy.
""")

st.info("Explore clinical knowledge,practise clinical cases and improve your understanding of hypertension ")


#How to navigate thwwe menu
st.sidebar.title("Afyacase Navigation")

menu=st.sidebar.radio(
    "Select a selection:",
    [
        "Home",
        "Clinical Learning",
        "Clinical Cases",
        "Knowledge Quiz",
        "Patient Education",
        "Medical Research"
    ]
)

#Displaying the selected section
if menu == "Home":
   st.header("Welcome to Afyacase")
   st.write("Your starting point for exploring hypertension.") 
elif menu == "Clinical Learning":
    st.header("Clinical Learning")
    st.write("Explore hypertension in adults and pregnancy.")
elif menu == "Clinical Cases":
    st.header("Clinical Cases")
    st.write("Let's practise fictional scenarios")
elif menu == "Knowledge Quiz":
    st.header("Knowledge Quiz")
    st.write("Test your understanding.")
elif menu =="Medical Research":
    st.header("Medical Research")
    st.write("Explore published hypertension research.")

st.caption("This is an educational platform ,not a substitute for professional medical advice.")


# In[ ]:
clinical_topics={
    "Hypertension":{
    "definition":"""
    Hypertension is a chronic medical condition characterised by persistently elevated arterial blood pressure.

    According to WHO , hypertension in adults is generally diagnosed when systolic blood pressure is >=140mmHg or diastolic blood pressure >=90mmHg on measurements taken on two different days.
    (>=140/90).

    Diagnosis should follow appropriate blood pressure measurement and confirmation procedures.
    """,

        "risk_factors":[
            "Family history of hypertension",
            "Increasing age",
            "Obesity",
            "Excessive salt consumption",
            "Tobacco use",
            "Unhealthy dietary patterns",
            "Diabetes mellitus",
            "Chronic kidney disease"
        ],
        "pathophysiology":"""
        It develops when blood pressure remains elevated due to increased peripheral vascular resistance,increased cardiac output, or a combination of both.

        Important mechanisms include:
        1.Increased sympathetic nervous system activity.
        2.Activation of the renin-angiotensin-aldosterone system.
        3.Increased sodium and water retention by the kidneys.
        4.Increased vascular resistance.
        5.Reduced elasticity and structural changes in blood vessels.

        These mechanisms contribute to sustained elevation of arterial blood pressure.
        """,

        "clinical_presentation":[
            "Many patients are asymptomatic it's a silent killer",
            "Occassional headaches",
            "Diziness",
            "Blurred vision",
            "Chest discomfort",
            "Shortness of breath",
            "Palpitations in some patients"
        ],

        "investigations":[
            "Blood pressure measurement and confirmation",
            "Urinalysis",
            "Fasting blood glucose or HbA1C",
            "Serum creatinine",
            "Serum electrolytes",
            "Lipid profile",
            "ECG-Electrocardiogram"
        ],

        "complications":[
            "Stroke",
            "Heart Failure",
            "Ischaemic heart disease",
            "Chronic kidney disease",
            "Hypertensive retinopathy",
            "Peripheral arterial disease"
        ],

        "management":[
            "Lifestyle modification",
            "Reduction of dietary salt",
            "Regular physical activity",
            "Weight management",
            "Smoking cessation",
            "Reduction of excessive alchohol consumption",
            "Apprpriate antihypertensive medication",
            "Regular blood pressure monitoring,"
            "Assessment and management of cardiovascular risk"
        ],

        "patient_education":[
            "Attend regular blood pressure checks",
            "Take prescribed medication consistently",
            "Reduce salt intake",
            "Maintain a healthy body weight",
            "Engage in regular physical activity",
            "Eat a balanced diet rich in fruits and vegetables",
            "Avoid tobacco use",
            "Attend scheduled clinical follow-up appointments"
        ],

        "warning_signs":[
            "Severe chest pain",
            "Sudden weakness or numbness",
            "Difficulty speaking",
            "Severe headache with neurological symptoms",
            "Sudden visual disturbances",
            "Severe difficulty breathing",
            "Confusion or reduced consciousness"
        ]
    }
}


# In[5]:


print(clinical_topics["Hypertension"]["definition"])

print(clinical_topics["Hypertension"]["risk_factors"])

print(clinical_topics["Hypertension"]["complications"])


# In[ ]:


pregnancy_related_blood_pressure_disorders={
    "definition": """
    These are conditions characterised by elevated maternal blood
    pressure during pregnancy. They may develop before or after
    20 weeks of gestation.
    """,

    "types": {
    "Chronic": """
    High blood pressure that existed before conception or was
    diagnosed before 20 weeks of pregnancy.
    """,

    "Gestational": """
    New-onset elevated blood pressure after 20 weeks of pregnancy
    without features of pre-eclampsia.
    """,

    "Pre-eclampsia": """
    A pregnancy complication involving new-onset elevated blood
    pressure after 20 weeks, accompanied by proteinuria and/or
    maternal organ or uteroplacental dysfunction.
    """,

    "Eclampsia": """
    The occurrence of seizures in a woman with pre-eclampsia
    that cannot be explained by another neurological cause.
    It can occur during pregnancy, labour or postpartum.
    """
    },

    "risk_factors": [
        "Previous pre-eclampsia",
        "Chronic high blood pressure",
        "Kidney disease",
        "Pre-existing diabetes",
        "Multiple pregnancy",
        "First pregnancy",
        "Family history of pre-eclampsia",
        "Obesity",
        "Autoimmune disorders"
    ],

    "pathophysiology": """
    Abnormal placental development results in inadequate remodelling
    of the maternal spiral arteries. This reduces placental blood
    flow and causes the release of substances that damage the
    maternal vascular endothelium.

    These changes lead to vasoconstriction, increased vascular
    resistance and reduced blood supply to important organs.
    """,

    "clinical_presentation": [
        "Elevated blood pressure",
        "Persistent or severe headache",
        "Blurred vision",
        "Epigastric or right upper abdominal pain",
        "Nausea and vomiting in severe disease",
        "Sudden swelling of the face or hands",
        "Reduced urine output",
        "Difficulty breathing",
        "Convulsions in eclampsia"
    ],

    "investigations": [
        "Repeated blood pressure measurements",
        "Urine protein assessment",
        "Full blood count and platelet count",
        "Serum creatinine",
        "Liver function tests",
        "Urine output monitoring",
        "Obstetric ultrasound for fetal growth",
        "Fetal monitoring when indicated"
    ],

    "complications": {
        "Maternal": [
            "Eclampsia",
            "HELLP syndrome",
            "Acute kidney injury",
            "Stroke",
            "Pulmonary oedema",
            "Disseminated intravascular coagulation",
            "Placental abruption",
            "Maternal death"
        ],

        "Fetal": [
            "Intrauterine growth restriction",
            "Prematurity",
            "Fetal distress",
            "Stillbirth",
            "Low birth weight"
        ]
    },

    "management": [
        "Early antenatal booking and risk assessment",
        "Regular maternal blood pressure monitoring",
        "Assessment of maternal organ function",
        "Monitoring fetal wellbeing",
        "Antihypertensive medication when indicated",
        "Magnesium sulfate when indicated",
        "Hospital admission for severe cases",
        "Appropriate timing of delivery",
        "Postpartum follow-up"
    ],

    "patient_education": [
        "Attend all antenatal appointments",
        "Have regular blood pressure checks",
        "Recognise warning signs",
        "Seek medical attention promptly",
        "Follow the prescribed treatment plan",
        "Attend postpartum follow-up",
        "Avoid self-medication"
    ],

    "warning_signs": [
        "Severe persistent headache",
        "Blurred vision or flashing lights",
        "Severe upper abdominal pain",
        "Convulsions",
        "Difficulty breathing",
        "Reduced consciousness",
        "Blood pressure of 160/110 mmHg or higher",
        "Reduced fetal movements"
    ]
}


# In[21]:


print(pregnancy_related_blood_pressure_disorders["definition"])


# In[22]:


print(pregnancy_related_blood_pressure_disorders["types"].keys())


# In[28]:


print(pregnancy_related_blood_pressure_disorders["patient_education"])


# In[31]:


for factor in pregnancy_related_blood_pressure_disorders["risk_factors"]:
    print(factor)


# In[30]:


print("Maternal complications:")
for complication in pregnancy_related_blood_pressure_disorders["complications"]["Maternal"]:
    print("-",complication)


# In[34]:


for section,information in pregnancy_related_blood_pressure_disorders.items():
    print("\n",section.upper())

    if isinstance(information,dict):
        for category,details in information.items():
            print(category,":",details)

    elif isinstance(information,list):
        for item in information:
            print("-",item)
    else:
        print(information)


# In[43]:


class ClinicalResource:
    def __init__(self,title,content):
        self.title=title
        self.content=content

    def display_resource(self):
        print("clinical_topic:",self.title)
        print("content:",self.content)


pregnancy_resource=ClinicalResource(
    "Pregnacy related Blood Pressure Disorders",
    pregnancy_related_blood_pressure_disorders
    )

adult_resource=ClinicalResource(
    "Hypertension",
    clinical_topics["Hypertension"]
)

pregnancy_resource.display_resource() 
#calling the argument from the method(function)
adult_resource.display_resource()


# In[ ]:


#Database for storing clinical information that was stored in Python Dictionaries .

import sqlite3

connection=sqlite3.connect("afyacase.db")

cursor=connection.cursor()

print("Afyacase database connected successfully!")


# In[48]:


cursor.execute("""
    CREATE TABLE IF NOT EXISTS clinical_resources(
        clinical_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        category TEXT,
        content TEXT,
        source TEXT 
)
""")
connection.commit()


# In[49]:


cursor.execute("PRAGMA table_info(clinical_resources)")
print(cursor.fetchall())


# In[53]:


import json

print(clinical_topics.values())
print(pregnancy_related_blood_pressure_disorders.values())


# In[56]:


#Converting the Python dictionary into a JSON-formatted dtring.

hypertension_data=json.dumps(clinical_topics["Hypertension"])

pregnancy_bp_data=json.dumps(
    pregnancy_related_blood_pressure_disorders
)


# In[60]:


print(hypertension_data)
print(pregnancy_bp_data)


# In[ ]:


resources_data=[
    (
        "Hypertension",
        "General",
        "hypertension_data",
        "References to be verified"
    ),
    (
        "Pregnancy-Related Blood Pressure Disorders",
        "Maternal Health",
        "pregnancy_bp_data",
        "References to be verified"  
    )
]

cursor.executemany(
    "INSERT INTO clinical_resources(title,category,content,source)VALUES(?,?,?,?)",
resources_data

)
connection.commit()


# In[70]:


cursor.execute(
    "UPDATE clinical_resources SET content=? WHERE clinical_id=?",
    ("hypertension_data",1)
)
connection.commit()


# In[77]:


cursor.execute("""
    DELETE FROM clinical_resources 
    WHERE clinical_id IN(3,4)
""")
connection.commit()


# In[78]:


cursor.execute("SELECT* FROM clinical_resources")

clinical_resources=cursor.fetchall()
for content in clinical_resources:
    print(content)


# In[79]:


cursor.execute("""
    SELECT clinical_id, title, category
    FROM clinical_resources
""")

saved_resources = cursor.fetchall()

for resource in saved_resources:
    print(resource)


# In[80]:


cursor.execute("""
CREATE TABLE IF NOT EXISTS clinical_cases(
    cases_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    clinical_topic TEXT,
    scenario TEXT,
    questions TEXT,
    learning_points TEXT
)
""")

connection.commit()


# In[94]:


hypertension_case = {
    "title": "Adult Patient with Hypertension",

    "clinical_topic": "Hypertension",

    "scenario": """
    A 48-year-old male presents to the outpatient department
    with recurrent headaches. His blood pressure is 160/100 mmHg.
    He has a family history of hypertension and reports limited
    physical activity.
    """,

    "questions": [
        "What is the likely clinical condition?",
        "What additional assessments would you perform?",
        "What cardiovascular risk factors are present?"
    ],

    "learning_points": [
        "Understanding hypertension",
        "Identifying cardiovascular risk factors",
        "Importance of accurate blood pressure measurement",
        "Assessment of target organ damage"
    ]
}

hypertension_case_data=json.dumps(hypertension_case)


# In[ ]:


#import json
#row = 
    #hypertension_case["title"],
    #hypertension_case["clinical_topic"],
    #hypertension_case["scenario"],
    #json.dumps(hypertension_case["questions"]),
    #json.dumps(hypertension_case["learning_points"]),


#cases_data = [row]

#cursor.executemany(

    #INSERT INTO clinical_cases(title, clinical_topic, scenario, questions, learning_points)
    #VALUES(?, ?, ?, ?, ?)

    #cases_data,

#connection.commit()


# In[105]:


cursor.execute("""
DELETE FROM clinical_cases
WHERE cases_id IN (1, 2)
""")

connection.commit()


# In[106]:


cursor.execute("""
SELECT cases_id, title, clinical_topic
FROM clinical_cases
""")

print(cursor.fetchall())


# In[110]:


clinical_cases = cursor.fetchall()

for case in clinical_cases:
    print("cases_id:", case[0])
    print("title:", case[1])
    print("clinical_topic:", case[2])


# In[111]:


cursor.execute("""
SELECT cases_id, title, clinical_topic
FROM clinical_cases
""")

cases = cursor.fetchall()

print("Number of cases:", len(cases))

for case in cases:
    print("Case ID:", case[0])
    print("Title:", case[1])
    print("Clinical Topic:", case[2])
    print("-" * 40)


# In[ ]:


cursor.execute("""
UPDATE clinical_cases
SET cases_id = 1
WHERE cases_id = 3
""")

connection.commit()


# In[114]:


cursor.execute("""
SELECT cases_id, title, clinical_topic,scenario,questions,learning_points
FROM clinical_cases
""")
cursor.fetchall()


# In[ ]:


preeclampsia_case = {
    "title": "Pregnant Woman with Elevated Blood Pressure",

    "clinical_topic": "Pre-eclampsia",

    "scenario": """
    A 28-year-old woman at 32 weeks of gestation presents
    to the antenatal clinic with a persistent headache and
    blurred vision. Her blood pressure is 150/100 mmHg.
    Urine dipstick reveals proteinuria.
    """,

    "questions": [
        "What is the likely clinical condition?",
        "What clinical features suggest this condition?",
        "What further assessments are required?",
        "What maternal and fetal complications should be considered?"
    ],

    "learning_points": [
        "Understanding pre-eclampsia",
        "Recognising warning signs during pregnancy",
        "Importance of blood pressure monitoring",
        "Assessment of maternal and fetal wellbeing"
    ]
}


# In[116]:


preeclampsia_case_data = (
    preeclampsia_case["title"],
    preeclampsia_case["clinical_topic"],
    preeclampsia_case["scenario"],
    json.dumps(preeclampsia_case["questions"]),
    json.dumps(preeclampsia_case["learning_points"])
)


# In[117]:


cases_data = [preeclampsia_case_data]

cursor.executemany(
    """
    INSERT INTO clinical_cases
    (title, clinical_topic, scenario, questions, learning_points)
    VALUES (?, ?, ?, ?, ?)
    """,
    cases_data
)

connection.commit()


# In[119]:


cursor.execute("""
SELECT cases_id, title, clinical_topic
FROM clinical_cases
WHERE cases_id
""")

cases = cursor.fetchall()

for case in cases:
    print(case)


# In[122]:


cursor.execute(
    "UPDATE clinical_cases SET cases_id=2 WHERE cases_id=4",
)
connection.commit()


# In[121]:


cursor.execute("SELECT * FROM clinical_cases")

clinical_cases=cursor.fetchall()
for case in clinical_cases:
    print(case)


# In[3]:


uncontrolled_htn_case={
    "title":"adult patient with uncontrolled hypertension",

    "clinical_topic":"Hypertension",

    "scenario":"""
    A 58 year old woman presents to the outpatient department for a routine review.
    She was diagnosed three years ago but admits that she frequently forgets to tahe her medication .
    Her blood pressure is 170/105mmHg.She reports occassional headaches but denies chest pain, breathlessness or visual disturbances.
    She has a history of obesity and a sedentary lifestyle.
    """,

    "questions": [
        "What complications of uncontrolled hypertension should be considered?",
        "What additional clinical assessments would you perform?",
        "What factors may explain the poor adherence to medication?"
    ],

    "learning_points":[
        "Identifying cardiovascular risk factors",
        "Importance of medication adherence",
        "Management of complications of hypertension"
    ]
}


# In[ ]:


import json
uncontrolled_hypertension_data = (
    uncontrolled_htn_case["title"],
    uncontrolled_htn_case["clinical_topic"],
    uncontrolled_htn_case["scenario"],
    json.dumps(uncontrolled_htn_case["questions"]),
    json.dumps(uncontrolled_htn_case["learning_points"])
)

#Reason for converting into json files is that SQLite does not understand LISTS therefore it has to be converted into texts format so that it can be stored.
#Converting back from texts to list is json.loads 


# In[11]:


import sqlite3
connection=sqlite3.connect("afyacase.db")
cursor=connection.cursor()


# In[12]:


cases_data=[uncontrolled_hypertension_data]

cursor.executemany(
    "INSERT INTO clinical_cases (title,clinical_topic,scenario,questions,learning_points)VALUES(?,?,?,?,?)",
    cases_data
)
connection.commit()


# In[13]:


cursor.execute("""
CREATE TABLE IF NOT EXISTS quiz_questions (
    question_id INTEGER PRIMARY KEY AUTOINCREMENT,
    clinical_topic TEXT NOT NULL,
    question TEXT NOT NULL,
    option_a TEXT NOT NULL,
    option_b TEXT NOT NULL,
    option_c TEXT NOT NULL,
    option_d TEXT NOT NULL,
    correct_answer TEXT NOT NULL,
    explanation TEXT NOT NULL
)
""")

connection.commit()


# In[14]:


cursor.execute("PRAGMA table_info(quiz_questions)")
print(cursor.fetchall())


# In[ ]:


def prepare_questions(topic, questions):
    return [
        (topic, *question)
        for question in questions
    ]                           


# In[19]:


hypertension_quiz = prepare_questions("Hypertension", [

    (
        "Which of the following is a modifiable risk factor for hypertension?",
        "Increasing age",
        "Family history",
        "Physical inactivity",
        "Genetic predisposition",
        "C",
        "Physical inactivity is modifiable through regular physical exercise."
    ),

    (
        "Which of the following is a common complication of uncontrolled hypertension?",
        "Heart failure",
        "Appendicitis",
        "Peptic ulcer disease",
        "Malaria",
        "A",
        "Uncontrolled hypertension increases the workload of the heart and can eventually lead to heart failure."
    ),

    (
        "Which organ is particularly vulnerable to damage from long-standing hypertension?",
        "Skin",
        "Kidneys",
        "Stomach",
        "Thyroid gland",
        "B",
        "Persistent high blood pressure can damage renal blood vessels and impair kidney function."
    ),

    (
        "Which investigation is useful in assessing possible kidney involvement in a patient with hypertension?",
        "Urine protein assessment",
        "Stool microscopy",
        "Skin biopsy",
        "Sputum culture",
        "A",
        "Urine protein assessment helps identify possible kidney damage."
    ),

    (
        "Which lifestyle modification can help reduce blood pressure?",
        "Increasing salt intake",
        "Avoiding physical activity",
        "Regular physical exercise",
        "Increasing alcohol consumption",
        "C",
        "Regular physical activity supports cardiovascular health and helps control blood pressure."
    ),

    (
        "Which blood pressure reading meets the conventional threshold for hypertension in an adult?",
        "110/70 mmHg",
        "120/80 mmHg",
        "140/90 mmHg",
        "100/60 mmHg",
        "C",
        "A clinic blood pressure of 140/90 mmHg or higher is a conventional threshold for hypertension, although diagnosis requires appropriate repeat measurements and clinical assessment."
    ),

    (
        "Which of the following is a possible symptom of severe hypertension?",
        "Persistent severe headache",
        "Increased appetite",
        "Hair loss",
        "Ear discharge",
        "A",
        "Severe hypertension may be associated with headache, visual disturbances and other symptoms, although many people with hypertension have no symptoms."
    ),

    (
        "What is the main purpose of measuring blood pressure during routine clinical assessment?",
        "To assess cardiovascular status",
        "To determine blood group",
        "To measure blood glucose",
        "To assess liver function",
        "A",
        "Blood pressure measurement helps identify elevated blood pressure and assess cardiovascular risk."
    ),

    (
        "Which of the following is a non-modifiable risk factor for hypertension?",
        "High salt intake",
        "Obesity",
        "Physical inactivity",
        "Increasing age",
        "D",
        "Age is non-modifiable, unlike lifestyle-related factors such as physical inactivity and high salt intake."
    ),

    (
        "Why is regular follow-up important for patients with hypertension?",
        "To monitor blood pressure control and complications",
        "To eliminate the need for medication",
        "To prevent all infections",
        "To avoid future clinical assessments",
        "A",
        "Regular follow-up helps assess blood pressure control, treatment response, adherence and possible complications."
    )

])


# In[21]:


pregnancy_quiz = prepare_questions("Pregnancy-Related Hypertension", [

    (
        "After which gestational age does pre-eclampsia typically develop?",
        "Before 12 weeks",
        "Before 16 weeks",
        "After 20 weeks",
        "Only during labour",
        "C",
        "Pre-eclampsia typically develops after 20 weeks of pregnancy."
    ),

    (
        "Which of the following is a characteristic feature of pre-eclampsia?",
        "Hypertension with proteinuria or other maternal organ dysfunction",
        "Low blood pressure with fever",
        "Persistent hypoglycaemia",
        "Severe anaemia alone",
        "A",
        "Pre-eclampsia is characterised by new-onset hypertension after 20 weeks with proteinuria or evidence of maternal organ dysfunction."
    ),

    (
        "Which symptom in a pregnant woman with hypertension is particularly concerning for severe pre-eclampsia?",
        "Mild nausea after meals",
        "Persistent severe headache",
        "Increased appetite",
        "Occasional sneezing",
        "B",
        "A persistent severe headache may indicate neurological involvement and requires urgent assessment."
    ),

    (
        "Which medication is commonly used to prevent or treat seizures in severe pre-eclampsia and eclampsia?",
        "Amoxicillin",
        "Magnesium sulfate",
        "Metformin",
        "Paracetamol",
        "B",
        "Magnesium sulfate is the medication of choice for seizure prevention and treatment in eclampsia."
    ),

    (
        "What is eclampsia?",
        "Hypertension occurring before pregnancy",
        "Convulsions associated with pre-eclampsia, not explained by another cause",
        "Low blood pressure during labour",
        "Proteinuria without hypertension",
        "B",
        "Eclampsia involves new-onset seizures in a woman with pre-eclampsia when another cause does not explain the seizures."
    ),

    (
        "Which finding helps distinguish gestational hypertension from pre-eclampsia?",
        "Hypertension developing after 20 weeks without proteinuria or other features of pre-eclampsia",
        "Hypertension before pregnancy",
        "Severe anaemia",
        "Presence of fever",
        "A",
        "Gestational hypertension is new-onset hypertension after 20 weeks without proteinuria or other evidence of maternal organ dysfunction."
    ),

    (
        "Which fetal complication may occur in pregnancies complicated by pre-eclampsia?",
        "Fetal growth restriction",
        "Improved fetal growth in all cases",
        "Congenital cataracts",
        "Increased fetal bone density",
        "A",
        "Placental dysfunction can reduce oxygen and nutrient delivery to the fetus, resulting in fetal growth restriction."
    ),

    (
        "Which investigation is important when assessing a pregnant woman with suspected pre-eclampsia?",
        "Urine protein assessment",
        "Stool culture",
        "Visual acuity testing only",
        "Skin allergy testing",
        "A",
        "Urine protein assessment helps identify proteinuria, an important feature in the assessment of pre-eclampsia."
    ),

    (
        "Which of the following may indicate severe features of pre-eclampsia?",
        "Visual disturbances",
        "Mild hunger",
        "Occasional hiccups",
        "Increased hair growth",
        "A",
        "Visual disturbances may indicate neurological involvement and require urgent clinical evaluation."
    ),

    (
        "What is the definitive treatment for pre-eclampsia?",
        "Antibiotic therapy",
        "Delivery of the placenta and fetus, with timing based on maternal and fetal condition",
        "Bed rest alone",
        "Magnesium sulfate alone",
        "B",
        "Delivery is the definitive treatment. The timing depends on gestational age and the severity of maternal and fetal complications."
    )

])


# In[22]:


quiz_data = hypertension_quiz + pregnancy_quiz

print("Total questions:", len(quiz_data))


# In[24]:


cursor.executemany(
    """
    INSERT INTO quiz_questions
    (clinical_topic, question, option_a, option_b, option_c,option_d, correct_answer, explanation)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """,
    quiz_data
)
connection.commit()


# In[25]:


cursor.execute("SELECT * FROM quiz_questions")

quiz_questions=cursor.fetchall()
for question in quiz_questions:
    print(question)


# In[30]:


cursor.execute("""
    CREATE TABLE IF NOT EXISTS clinical_guidelines( 
        guideline_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        clinical_topic TEXT,
        document_url TEXT
)
""")

connection.commit()


# In[33]:


import requests 


# In[ ]:


url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"


# In[7]:

# In[15]:

import sqlite3

connection = sqlite3.connect("afyacase.db")
cursor = connection.cursor()

cursor.execute("PRAGMA table_info(quiz_questions)")

print(cursor.fetchall())

for presentations in pregnancy_related_blood_pressure_disorders["clinical_presentation"]:
    print(presentations)


###Testing different topics in the terminal.
#print(clinical_topics["Hypertension"]["patient_education"])

#pregnancy_resource.display_resource() 
#calling the argument from the method(function)
#print('-',adult_resource.display_resource())



