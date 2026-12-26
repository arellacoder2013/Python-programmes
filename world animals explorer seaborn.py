#seaborn library
#World Animals Explorer

import seaborn as sns
import matplotlib.pyplot as plt

df=sns.load_dataset('penguins')
df=df.dropna()

print("First 5 rows:")
print(df.head())
print()
print(df.info())
print()
print(df.describe())
print()

print("Species",df['species'].unique())
print("Islands",df['island'].unique())

#2 Histogram

sns.histplot(data=df,x='body_mass_g',bins=20,color='steelblue')
plt.title('Distribution of Penguin Body Mass')
plt.xlabel('Body Mass(grams)')
plt.ylabel('Count')
plt.show()

#KDE plot and Fitting distriution

sns.kdeplot(data=df, x='flipper_length_mm',hue='species',fill=True)
plt.title('Flipper Length shape by species(KDE)')
plt.xlabel("Flipper length(mm)")
plt.show()

sns.histplot(data=df,x='flipper_length_mm',kde=True,color='coral')
plt.title('Flipper Length -Histogram with KDE Curve')
plt.xlabel('Flippper Length (mm)')
plt.ylabel('Count')
plt.show()

#scatter plot
sns.scatterplot(data=df,x='flipper_length_mm',y='body_mass_g',hue='species')
plt.title('Flipper length vs Body Mass by Species')
plt.xlabel('Fipper Length(mm)')
plt.ylabel('Body Mass (grams)')

#Heatmap
corr=df.corr(numeric_only=True)
print("Correlation Table:")
print(corr)
print()

sns.heatmap(corr, annot=True, cmap='cool')
plt.title("Correlation HeatMap -- Penguin Measuremnts")
plt.show()


      