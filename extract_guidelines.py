#!/usr/bin/env python
# coding: utf-8

# In[10]:


#pip install pypdf


# In[11]:
from pypdf import PdfReader

reader = PdfReader("2024 KENYA NATIONAL GUIDELINES FOR CVD MANAGEMENT.pdf")

print("Total pages:", len(reader.pages))


# In[7]:


import requests


# In[8]:


for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text()

    if text and "hypertension" in text.lower():
        print("Hypertension found on page:", page_number)


# In[9]:
first_page = reader.pages[0]

text = first_page.extract_text()

print(text)


# In[ ]:


import requests

from bs4 import BeautifulSoup


# In[13]:


url=" https://repo.ncd-icc.or.ke/ncd_resource/kenya-national-guidelines-for-cardiovascular-diseases-management-2024/"


# In[17]:


response =requests.get(url)
response

print(response.text)


# In[26]:


soup = BeautifulSoup(response.text, "html.parser")

print(soup.text.strip())


# In[30]:
content = soup.get_text("\n", strip=True)

print(content)


# In[29]:


title = soup.find("h3")

print(title.text.strip())


# In[31]:


abstract = soup.find("div")

print(abstract.text.strip())


# In[33]:


divisions = soup.find_all("div")
print(len(divisions))

for division in divisions:
    print(division.get("class"))


# In[35]:


paragraphs = soup.find_all("p")

for paragraph in paragraphs:
    print(paragraph.text.strip())


# In[46]:


for page_number in range(35, 44):
    print("\n"+"page:", page_number + 1)
    print(reader.pages[page_number].extract_text())


# In[ ]:

#Creating a file for the extracted hypertension guidelines.
with open("hypertension_guidelines.txt", "w", encoding="utf-8",) as file:


    for page_number in range(35, 44):
        text = reader.pages[page_number].extract_text()
        file.write(text)
        file.write("\n")


# In[ ]:


import sqlite3

# Open the text file
with open("hypertension_guidelines.txt", "r", encoding="utf-8") as file:
    content = file.read()

#the utf-8 is to preserve the special characters such as >, < 

# Connect to database
connection = sqlite3.connect("afyacase.db")
cursor = connection.cursor()

# Insert guidelines
cursor.execute(
    "INSERT INTO clinical_guidelines(title,clinical_topic,document_url)VALUES (?, ?, ?)",
    ("Kenya CVD Guidelines 2024",
    "Hypertension",
    "document_url")
)

connection.commit()

page_text=reader.pages[42].extract_text()
print(page_text)



