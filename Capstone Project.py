#1. Check if any null values are present and their count
#2. Visualize the null values
#3. Handle numerical and categorical null values accordingly
#4. Create a pair plot for the dataset to understand the relationship between all the numerical features
#5. Create a heatmap for checking the correlation between all the features
#6. Create a boxplot for all the numerical features
#7. Create a count plot for feature Gender

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
# Load the dataset
data = pd.read_csv('Penguins Data.csv')
# 1. Check for null values and their count
null_values_count = data.isnull().sum()
print("Null values count for each column:")
print(null_values_count)
# 2. Visualize the null values
plt.figure(figsize=(10, 6))
sns.heatmap(data.isnull(), cbar=False, cmap='viridis')
plt.title('Null Values Heatmap')
plt.show()
# 3. Handle numerical and categorical null values accordingly
# For numerical features, we can fill null values with the mean
numerical_features = ['Culmen Length (mm)', 'Culmen Depth (mm)', 'Flipper Length (mm)', 'Body Mass (g)']
for feature in numerical_features:
    data[feature].fillna(data[feature].mean(), inplace=True)
# For categorical features, we can fill null values with the mode
categorical_features = ['Species', 'Island', 'Gender']
for feature in categorical_features:
    data[feature].fillna(data[feature].mode()[0], inplace=True)
# 4. Create a pair plot for the dataset to understand the relationship between all the numerical features
sns.pairplot(data[numerical_features])
plt.suptitle('Pair Plot of Numerical Features', y=1.02)
plt.show()
# 5. Create a heatmap for checking the correlation between all the features
plt.figure(figsize=(10, 6))
correlation_matrix = data[numerical_features].corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', linewidths=0.5)
plt.title('Correlation Heatmap of Numerical Features')
plt.show()
# 6. Create a boxplot for all the numerical features
plt.figure(figsize=(12, 8))
for i, feature in enumerate(numerical_features):
    plt.subplot(2, 2, i + 1)
    sns.boxplot(y=data[feature])
    plt.title(f'Boxplot of {feature}')
plt.tight_layout()
plt.show()
# 7. Create a count plot for feature Gender
plt.figure(figsize=(8, 6))
sns.countplot(x='Gender', data=data)
plt.title('Count Plot for Gender')
plt.xlabel('Gender')
plt.ylabel('Count')
plt.show()