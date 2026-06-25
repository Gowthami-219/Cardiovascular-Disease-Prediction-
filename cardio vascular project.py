#!/usr/bin/env python
# coding: utf-8

# # MINOR PROJECT ( CARDIO VASCULAR DISEASE )

# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[2]:


df=pd.read_csv('cardio_train.csv.zip',sep=";")


# In[3]:


df


# In[4]:


df.shape


# In[5]:


df.columns


# In[6]:


df['cardio'].value_counts()


# In[7]:


df.drop(df[df["ap_hi"]<60].index,axis=0,inplace=True)
df.drop(df[df["ap_hi"]>240].index,axis=0,inplace=True)
df.drop(df[df["ap_lo"]>80].index,axis=0,inplace=True)
df.drop(df[df["ap_lo"]<40].index,axis=0,inplace=True)
df.drop(df[df["weight"]<50].index,axis=0,inplace=True)
df.drop(df[df["height"]<120].index,axis=0,inplace=True)


# In[8]:


df['gender']=df['gender'].replace(1,'female')
df['gender']=df['gender'].replace(2,'male')
df['cholesterol']=df['cholesterol'].replace(1,'c1_average')
df['cholesterol']=df['cholesterol'].replace(2,'c2_aboveaverage')
df['cholesterol']=df['cholesterol'].replace(3,'c3_high')
df['gluc']=df['gluc'].replace(1,'g1_average')
df['gluc']=df['gluc'].replace(2,'g2_aboveaverage')
df['gluc']=df['gluc'].replace(3,'g3_high')


# In[9]:


print(df.shape)


# In[10]:


print(df.head())


# In[11]:


df


# In[12]:


import numpy as np
import pandas as pd


# In[13]:


datafile=pd.read_csv('34.2cardiocleaned.csv')


# In[14]:


label=datafile['cardio'].values
df=datafile.drop(['cardio'],axis=1)
print(label)
print(df)


# In[15]:


from sklearn.model_selection import train_test_split
input_train,input_test,output_train,output_test=train_test_split(df,label,test_size=0.2,stratify=label)
input_train,input_cv,output_train,output_cv=train_test_split(input_train,output_train,test_size=0.2,stratify=output_train)
print(input_train.shape)
print(input_cv.shape)
print(input_test.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[16]:


from sklearn.preprocessing import MinMaxScaler
from sklearn.feature_extraction.text import CountVectorizer


# In[17]:


scale=MinMaxScaler()
scale.fit(input_train['age'].values.reshape(-1,1))


# In[18]:


input_train_age=scale.transform(input_train['age'].values.reshape(-1,1))
input_cv_age=scale.transform(input_train['age'].values.reshape(-1,1))
input_test_age=scale.transform(input_train['age'].values.reshape(-1,1))
print(input_train_age.shape)
print(input_cv_age.shape)
print(input_test_age.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[19]:


input_train_age=scale.transform(input_train['age'].values.reshape(-1,1))
input_cv_age=scale.transform(input_train['age'].values.reshape(-1,1))
input_test_age=scale.transform(input_train['age'].values.reshape(-1,1))
print(input_train_age.shape)
print(input_cv_age.shape)
print(input_test_age.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[20]:


input_train_gender=vec.transform(input_train['gender'].values)
input_cv_gender=vec.transform(input_train['gender'].values)
input_test_gender=vec.transform(input_train['gender'].values)
print(input_train_gender.shape)
print(input_cv_gender.shape)
print(input_test_gender.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[21]:


scale=MinMaxScaler()
scale.fit(input_train['height'].values.reshape(-1,1))


# In[22]:


input_train_height=scale.transform(input_train['height'].values.reshape(-1,1))
input_cv_height=scale.transform(input_cv['height'].values.reshape(-1,1))
input_test_height=scale.transform(input_test['height'].values.reshape(-1,1))
print(input_train_height.shape)
print(input_cv_height.shape)
print(input_test_height.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[23]:


scale=MinMaxScaler()
scale.fit(input_train['weight'].values.reshape(-1,1))


# In[24]:


input_train_weight=scale.transform(input_train['weight'].values.reshape(-1,1))
input_cv_weight=scale.transform(input_train['weight'].values.reshape(-1,1))
input_test_weight=scale.transform(input_train['weight'].values.reshape(-1,1))
print(input_train_weight.shape)
print(input_cv_weight.shape)
print(input_test_weight.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[25]:


scale=MinMaxScaler()
scale.fit(input_train['ap_hi'].values.reshape(-1,1))


# In[26]:


input_train_ap_hi=scale.transform(input_train['ap_hi'].values.reshape(-1,1))
input_cv_ap_hi=scale.transform(input_train['ap_hi'].values.reshape(-1,1))
input_test_ap_hi=scale.transform(input_train['ap_hi'].values.reshape(-1,1))
print(input_train_ap_hi.shape)
print(input_cv_ap_hi.shape)
print(input_test_ap_hi.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[27]:


scale=MinMaxScaler()
scale.fit(input_train['ap_lo'].values.reshape(-1,1))


# In[28]:


input_train_ap_lo=scale.transform(input_train['ap_lo'].values.reshape(-1,1))
input_cv_ap_lo=scale.transform(input_train['ap_lo'].values.reshape(-1,1))
input_test_ap_lo=scale.transform(input_train['ap_lo'].values.reshape(-1,1))
print(input_train_ap_lo.shape)
print(input_cv_ap_lo.shape)
print(input_test_ap_lo.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[29]:


vec=CountVectorizer()
vec.fit(input_train['cholesterol'].values)


# In[30]:


input_train_cholesterol=vec.transform(input_train['cholesterol'].values)
input_cv_cholesterol=vec.transform(input_train['cholesterol'].values)
input_test_cholesterol=vec.transform(input_train['cholesterol'].values)
print(input_train_cholesterol.shape)
print(input_cv_cholesterol.shape)
print(input_test_cholesterol.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[31]:


vec=CountVectorizer()
vec.fit(input_train['gluc'].values)


# In[32]:


input_train_gluc=vec.transform(input_train['gluc'].values)
input_cv_gluc=vec.transform(input_train['gluc'].values)
input_test_gluc=vec.transform(input_train['gluc'].values)
print(input_train_gluc.shape)
print(input_cv_gluc.shape)
print(input_test_gluc.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[33]:


input_train_smoke=input_train['smoke'].values.reshape(-1,1)
input_cv_smoke=input_cv['smoke'].values.reshape(-1,1)
input_test_smoke=input_test['smoke'].values.reshape(-1,1)
print(input_train_smoke.shape)
print(input_cv_smoke.shape)
print(input_test_smoke.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[34]:


input_train_alco=input_train['alco'].values.reshape(-1,1)
input_cv_alco=input_cv['alco'].values.reshape(-1,1)
input_test_alco=input_test['alco'].values.reshape(-1,1)
print(input_train_alco.shape)
print(input_cv_alco.shape)
print(input_test_alco.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[35]:


input_train_active=input_train['active'].values.reshape(-1,1)
input_cv_active=input_cv['active'].values.reshape(-1,1)
input_test_active=input_test['active'].values.reshape(-1,1)
print(input_train_active.shape)
print(input_cv_active.shape)
print(input_test_active.shape)
print(output_train.shape)
print(output_cv.shape)
print(output_test.shape)


# In[37]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[38]:


data=pd.read_csv('34.2cardiocleaned.csv')


# In[39]:


data


# In[40]:


data.info()


# In[41]:


data.isnull().values.any()


# In[42]:


data.isna().sum()


# In[43]:


data.describe()


# In[44]:


data_dup=data.duplicated().any()
print(data_dup)


# In[45]:


corr=data[['smoke','alco','active','cardio']].corr()
corr


# In[46]:


plt.figure(figsize=(10,6))
sns.heatmap(corr,annot=True)


# In[47]:


data['cardio'].value_counts().plot(kind='bar')


# In[48]:


data['smoke'].plot(kind='hist')


# In[49]:


data['active'].value_counts().plot(kind='barh')


# In[50]:


data['alco'].value_counts().plot(kind='bar')


# In[51]:


data.active.plot(kind='box')


# In[52]:


data.ap_lo.plot(kind='box')


# In[53]:


data.ap_hi.plot(kind='box')


# In[55]:


data.cardio.plot(kind='box')


# In[56]:


fig, ax = plt.subplots(figsize=(6, 6))
sns.barplot(data=data,y='active',x="cardio",ax=ax)
plt.show()


# In[57]:


fig, ax = plt.subplots(figsize=(6, 6))
sns.barplot(data=data,y='alco',x="smoke",ax=ax)
plt.show()


# In[58]:


fig, ax = plt.subplots(figsize=(6, 4))
sns.barplot(data=data,y='ap_hi',x="ap_lo",ax=ax)
plt.show()


# In[59]:


data.columns


# In[60]:


data['smoke'].value_counts()


# In[61]:


data['alco'].value_counts()


# In[62]:


data['active'].value_counts()


# In[74]:


data['cardio'].value_counts()


# In[79]:


data['gender'].replace({'male':0,'female':1},inplace=True)
data


# In[82]:


x=data.iloc[:,1:11]
x


# In[83]:


y=data.iloc[:,12:13]
y


# In[71]:


from sklearn.model_selection import train_test_split
xtrain,xtest,ytrain,ytest=train_test_split(x,y,train_size=0.80)


# In[72]:


len(xtrain)


# In[73]:


len(xtest)


# In[85]:


from sklearn.naive_bayes import GaussianNB
model=GaussianNB()
model.fit(xtrain,ytrain)


# In[86]:


ans=model.predict(xtest)
ans


# In[87]:


model.score(xtest,ytest)


# # KNN

# In[88]:


from sklearn.neighbors import KNeighborsClassifier
knn=KNeighborsClassifier(n_neighbors=3)


# In[89]:


knn.fit(xtrain,ytrain)


# In[92]:


ans2=knn.predict(xtest)
ans2


# In[90]:


knn.score(xtest,ytest)


# # LOGESTIC REGRESSION

# In[20]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[23]:


a1=pd.read_csv('34.2cardiocleaned.csv')


# In[24]:


a1


# In[25]:


a1['gender'].unique()


# In[26]:


a1.isnull().sum()


# In[35]:


x=a1.iloc[:,1:11]
x


# In[30]:


y=a1.iloc[:,12:13]
y


# # Decision Tree

# In[22]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[41]:


a2=pd.read_csv('34.2cardiocleaned.csv')
a2


# In[42]:


a2["cholesterol"].unique()


# In[43]:


a2["gluc"].unique()


# In[44]:


a2["smoke"].unique()


# In[45]:


a2["alco"].unique()


# In[47]:


a2["active"].unique()


# In[48]:


a2["cardio"].unique()


# In[46]:


a2.isnull().sum()


# In[ ]:


cholesterol,gluc,smoke,alco,active->input
cardio->output


# In[63]:


x=a2.iloc[:,0:12]
x


# In[ ]:


from sklearn.preprocessing import LabelEncoder

lid=LabelEncoder()
lage=LabelEncoder()
lgender=LabelEncoder()
lheight=LabelEncoder()
lweight=LabelEncoder()
lap_hi=LabelEncoder()
lap_lo=LabelEncoder()
lcholesterol=LabelEncoder()
lgluc=LabelEncoder()
lsmoke=LabelEncoder()
lalco=LabelEncoder()
lactive=LabelEncoder()

x["id_con"]=lid.fit_transform(x["id"])
x["age_con"]=lage.fit_transform(x["age"])
x["gender_con"]=lgender.fit_transform(x["gender"])
x["height_con"]=lheight.fit_transform(x["height"])
x["weight_con"]=lweight.fit_transform(x["weight"])
x["ap_hi_con"]=lap_hi.fit_transform(x["ap_hi"])
x["ap_lo_con"]=lap_lo.fit_transform(x["ap_lo"])
x["cholesterol_con"]=lcholesterol.fit_transform(x["cholesterol"])
x["gluc_con"]=lgluc.fit_transform(x["gluc"])
x["smoke_con"]=lsmoke.fit_transform(x["smoke"])
x["alco_con"]=lalco.fit_transform(x["alco"])
x["active_con"=]lactive.fit_transform(x["active"])


# In[77]:


x


# In[78]:


x=x.iloc[:,3:]
x


# In[79]:


y=a2.iloc[:,13:]
y


# In[80]:


from sklearn.model_selection import train_test_split
xtrain,xtest,ytrain,ytest=train_test_split(x,y,train_size=0.8)


# In[81]:


xtrain


# In[82]:


ytrain


# In[83]:


xtest


# In[84]:


ytest


# In[85]:


len(xtrain)


# In[86]:


len(xtest)


# # Project Done By Gowthami C S
