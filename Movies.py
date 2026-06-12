import pandas as pd
#     Clean data
# Delete $
df = pd.read_csv('movies.csv')
df['Gross']= df['Gross'].replace('[\$,]','',regex=True)

# Columns space 
df.columns = df.columns.str.strip()

# profit non
df['Profit']= df['Profit'].fillna(0)
#   Preparing columns 
# mutual rotten / score
df['score_di']= ((df['Score']-df['Rotten'])/ df['Rotten'])*100

compare= df.groupby('Film')[['Score','Rotten','score_di']].sum(). round(2)

# Average score and rotten
avg_score= df['Score'].mean()
avg_rotten= df['Rotten'].mean()

# Top 3 movie
Top3= df.groupby('Film')[['Profit','Score','Rotten','score_di']].sum().sort_values('Profit',ascending=False)

# relative average audience score
score_B= df.loc[df['Score']>avg_score,['Film','Profit']]

# down average 
score_S= df.loc[df['Score']<avg_score,['Film','Profit']]

profit= df['Profit'].sum()
above = score_B['Profit'].sum()
down = score_S['Profit'].sum()
# Compare audience profit
# 31.69% different 
aud_dif= ((above-down)/down*100).round(2)

# realtive average Rotten
rotten_B= df.loc[df['Rotten']>avg_rotten,['Film','Profit']]

rotten_S= df.loc[df['Rotten']<avg_rotten,['Film','Profit']]

above2= rotten_B['Profit'].sum()
down2= rotten_S['Profit'].sum()

# Compare rotten profit
# 22.64% different 
rot_dif= ((down2-above2)/above2*100).round(2)

# Diagram for mutual score
import matplotlib.pyplot as plt

seize = [above,down,profit]
label= ['+score','-score','Total']
plt.pie(seize,labels=label,autopct='%1.1f%%',colors=['blue','red','green'])
plt.title('Mutual score')
plt.show()

# تقرير
# مجموعة الافلام التقييمة فوق متوسط نسبة الارباح اكبر 31.69% من افلام تحت متوسط

 # مجموعة الافلام انتقادها اقل من متوسط نسبة ارباح اكبر 22.64% من فوق المتوسط