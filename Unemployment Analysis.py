#!/usr/bin/env python
# coding: utf-8

#  Unemployment Analysis

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[2]:


df = pd.read_csv('Unemployment in India.csv')


# In[3]:


df.head()


# In[4]:


df.tail()


# In[5]:


df.isnull().sum()


# In[6]:


df.info()


# In[7]:


df.describe()


# In[8]:


df.rename(columns={
    "Estimated Unemployment Rate (%)":"UnEmployment(%)",
    "Estimated Employed":"Employed",
    "Estimated Labour Participation Rate (%)":"LabourParticipationRate"
},inplace=True)


# In[9]:


df.head()


# In[14]:


display(df.describe(include='all'))


# In[15]:


df = df.dropna().reset_index(drop=True)


# In[19]:


df.columns = df.columns.str.strip()


# In[20]:


df['Date']= pd.to_datetime(df['Date'],errors = 'coerce')


# In[21]:


df['Date']


# In[22]:


df.drop('Frequency',axis=1,inplace = True)


# In[23]:


df.head()


# In[24]:


df.info()


# In[25]:


df.rename(columns={
    "Estimated Unemployment Rate (%)":"UnEmployment(%)",
    "Estimated Employed":"Employed",
    "Estimated Labour Participation Rate (%)":"LabourParticipationRate"
},inplace=True)


# In[26]:


df.head()


# In[27]:


df.duplicated().sum()


# In[28]:


df['Area'].value_counts()


# In[29]:


df.groupby('Area')['Employed'].sum()


# In[30]:


df.groupby('Area')['UnEmployment(%)'].mean()


# In[31]:


df.head()


# In[32]:


df['Area'].unique()


# In[33]:


df['Region'].unique()


# In[34]:


df['Region'].value_counts


# In[35]:


import matplotlib.pyplot as plt
import seaborn as sns
import  plotly.express as px


# In[36]:


sns.set(style='whitegrid')
plt.rcParams['figure.figsize']=(12,6)


# In[37]:


plt.figure()
sns.histplot(df['UnEmployment(%)'],bins=True,kde=True)
plt.title("Distribution of unemployment Rates in india")
plt.xlabel("UnEmployement Rate in (%)")
plt.ylabel("Frequency")
plt.show()


# In[38]:


region_unemp =df.groupby('Region')['UnEmployment(%)'].mean().sort_values(ascending=False)

plt.figure()
region_unemp.plot(kind='bar',color='teal')
plt.title("Average Unemployment rate by region")
plt.xlabel('Region')
plt.ylabel('Average Unemployment Rate (%)')
plt.xticks(rotation=90)
plt.show()


# In[39]:


trend = df.groupby('Date')['UnEmployment(%)'].mean().reset_index()


# In[40]:


plt.figure()
sns.lineplot(data = trend ,x = 'Date',y = 'UnEmployment(%)',marker='o')
plt.title("Average Unemployment rate overtime")
plt.xlabel('Date')
plt.ylabel("Unemploymetn Rate (%)")
plt.show()


# In[41]:


fig = px.line(df,x='Date',y='UnEmployment(%)',color='Region',
              title='Unemployment Rate Over time by Region')

fig.show()


# In[42]:


plt.figure()

sns.scatterplot(
    data=df,
    x='LabourParticipationRate',
    y='UnEmployment(%)',
    hue='Area',
    alpha=0.7
)
plt.title('Labour Participation vs Unemployment Rate')


# In[43]:


df.head()


# In[44]:


import numpy as np


# In[45]:


covid_start = pd.Timestamp("2020-03-01")


# In[46]:


print(type(covid_start))


# In[47]:


pre_covid = df[df['Date'] < covid_start]
during_covid = df[df['Date'] >= covid_start]

print("Pre-Covid Samples:",len(pre_covid))
print("During Covid Samples",len(during_covid))


# In[48]:


pre_mean = pre_covid['UnEmployment(%)'].mean()
during_mean = during_covid['UnEmployment(%)'].mean()

print(f"Average Unemployment Rate Before COVID: {pre_mean:.2f}%")
print(f"Average Unemployment Rate during COVID:{during_mean:.2f}%")


# In[49]:


fig, ax = plt.subplots(figsize=(7,5))
sns.barplot(x=['Pre-Covid','During-Covid'],y=[pre_mean,during_mean],palette='rocket')
plt.title("UnEmployment Rate Before and During Covid")
plt.xlabel("COVID ANALYSIS")
plt.ylabel("Unemployment Rate (%)")
plt.show()


# In[50]:


region_change = (
    during_covid.groupby('Region')['UnEmployment(%)'].mean()
    -pre_covid.groupby('Region')['UnEmployment(%)'].mean()
).sort_values(ascending=False).dropna()

plt.figure(figsize=(10,6))
region_change.plot(kind='bar',color='salmon')
plt.title('Change in Average Unemployment Rate by Region ')
plt.xlabel("Regions")
plt.ylabel("Region Change (%)")
plt.xticks(rotation=90)
plt.show()


# In[51]:


df.head()


# In[52]:


df.to_csv("Cleaned_Data.csv",index=False)


# In[55]:


df.isnull().sum()


# In[ ]:




