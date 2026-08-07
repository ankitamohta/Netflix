#!/usr/bin/env python
# coding: utf-8

# # Importing Pandas

# In[9]:


import pandas as pd 


# # Importing Files

# In[10]:


df = pd.read_csv("netflix_data.csv")
print(df.shape)
df.head()


# In[ ]:


# Taking down Information
df.info()


# # Cleaning Data

# In[ ]:


# Dropping uncessary columns
df.drop(columns=['show_id', 'description'], inplace=True)
df.info()


# In[ ]:


# Renaming Columns
df = df.rename(columns={
    'type':'content_type',
    'listed_in':'genres'
})


# In[ ]:


# Deleting duplicates
df.drop_duplicates(inplace=True)
df.reset_index(drop= True, inplace =True)
df.info()


# In[ ]:


# Dealing with Null Values
for col in ['director','cast','country','rating']:
    df[col] = df[col].fillna('Unknown')
df['genres'] = df['genres'].fillna('Unknown')
df['duration'] = df['duration'].fillna('Unknown')
df['title'] = df['title'].fillna('Unknown')
df['content_type'] = df['content_type'].fillna('Unknown')
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df.info()


# # Save the Clean Dataset

# In[17]:


df.to_csv('netflix_cleaned_dataset.csv')
print('Cleaned dataset exported successfully.')

