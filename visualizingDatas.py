# Loading in required libraries
import pandas as pd
import seaborn as sns
import numpy as np

nobel=pd.read_csv("data/nobel.csv")
nobel.head(20)

top_gender=nobel['sex'].value_counts().index[0]
top_country=nobel['birth_country'].value_counts().index[0]
print("The top gender is :"+ top_gender)
print("/n The top countrie is:"+ top_country)

nobel['usa_born'] = nobel['birth_country'] == "United States of America"
nobel['decade'] = (np.floor(nobel['year'] / 10) * 10).astype(int)
usa_born_winners = nobel.groupby("decade", as_index=False)["usa_born"].mean()
max_decade_usa = usa_born_winners[usa_born_winners['usa_born'] == usa_born_winners['usa_born'].max()]['decade'].values[0]
print(max_decade_usa)

nobel['female']=nobel['sex'] == 'Female'
female_winners = nobel.groupby(['decade','category'],as_index=False)["female"].mean()
max_female_decade=female_winners[female_winners['female'] == female_winners['female'].max()][['decade','category']]
max_female_dict = {max_female_decade['decade'].values[0]:max_female_decade['category'].values[0]}
print(max_female_dict)

nobel_female=nobel[nobel['female']]
first_woman=nobel_female[nobel_female['year']==nobel_female['year'].min()]
first_woman_name=first_woman['full_name'].values[0]
first_woman_category=first_woman['category'].values[0]
print(first_woman_name+':'+first_woman_category)

counts=nobel['full_name'].value_counts()
repeats=counts[counts >= 2].index
repeat_list=list(repeats)
print(repeat_list)
