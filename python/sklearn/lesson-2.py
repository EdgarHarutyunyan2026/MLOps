import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
# from sklearn.neighbors import KNeighborsClassifier
# from sklearn import metrics
# from sklearn.model_selection import train_test_split

titanic = sns.load_dataset('titanic')

# count missing values
# print(titanic.isnull().sum())

# fill missing values with age
titanic['age'] = titanic['age'].fillna(titanic['age'].mean())
# print(titanic.isnull().sum())

# for i,col in enumerate(['sibsp', 'parch']):
#     plt.figure(i)
#     sns.catplot(x=col, y='survived', data=titanic, kind='point',aspect=2)

# plt.show()

# titanic['family_count'] = titanic['sibsp'] + titanic['parch']
# titanic.drop(['alone','sibsp', 'parch'], axis=1, inplace=True)


# titanic['cabin_index'] = np.where(titanic['deck'].isnull(), 0, 1)
# titanic.drop(['deck','embarked','class','who','adult_male','alive','embark_town'], axis=1, inplace=True)
# sex_numeric = {'male': 0, 'female': 1}
# titanic['sex'] = titanic['sex'].map(sex_numeric)
# # titanic.to_csv('./titanic.csv', index=False)
# print(titanic['family_count'].value_counts())