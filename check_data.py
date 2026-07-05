import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

liver_data = pd.read_csv('indian_liver_patient.csv')
features = liver_data.drop(['Dataset'], axis=1)

print('Initial NaN per column:')
print(features.isnull().sum())

# fill missing Albumin_and_Globulin_Ratio
features['Albumin_and_Globulin_Ratio'].fillna(features['Albumin_and_Globulin_Ratio'].median(), inplace=True)

skewed = ['Total_Bilirubin', 'Direct_Bilirubin', 'Alkaline_Phosphotase', 'Alamine_Aminotransferase', 'Aspartate_Aminotransferase', 'Albumin_and_Globulin_Ratio']

ft = features.copy()
ft[skewed] = features[skewed].apply(lambda x: np.log(x))

print('\nAfter log transform: NaN per column:')
print(ft.isnull().sum())
print('Count of infinite values after log:', np.isinf(ft.values).sum())

numerical = ['Age', 'Total_Bilirubin', 'Direct_Bilirubin', 'Alkaline_Phosphotase', 'Alamine_Aminotransferase',
             'Aspartate_Aminotransferase', 'Total_Protiens', 'Albumin', 'Albumin_and_Globulin_Ratio']

scaler = MinMaxScaler()
ft_trans = ft.copy()
ft_trans[numerical] = scaler.fit_transform(ft[numerical])

print('\nAfter scaling: NaN per column:')
print(ft_trans.isnull().sum())
print('Count of infinite values after scaling:', np.isinf(ft_trans.values).sum())

rows_with_nan = ft_trans[ft_trans.isnull().any(axis=1)]
print('\nRows with any NaN (showing up to 5):')
print(rows_with_nan.head())

zeros = (features[skewed] == 0).sum()
print('\nZero counts in skewed columns:')
print(zeros)
