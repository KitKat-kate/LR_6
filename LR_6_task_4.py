import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

# 1. Завантаження даних
url = 'https://raw.githubusercontent.com/susanli2016/Machine-Learning-with-Python/master/data/renfe_small.csv'
df = pd.read_csv(url)

# 2. Попередня обробка
# Видаляємо пусті значення (вони заважають навчанню)
df = df.dropna()

# Наївний Байєс працює з числами, тому перетворимо текст у коди (Label Encoding)
le = LabelEncoder()
df['train_type'] = le.fit_transform(df['train_type'])
df['train_class'] = le.fit_transform(df['train_class'])
df['fare'] = le.fit_transform(df['fare'])
df['destination'] = le.fit_transform(df['destination'])
df['origin'] = le.fit_transform(df['origin'])

# Визначимо ознаки (X) та цільову змінну (y). 
# Наприклад, спробуємо передбачити тип квитка (fare) на основі ціни та маршруту
X = df[['price', 'train_type', 'train_class']]
y = df['fare']

# 3. Розподіл на навчальну та тестову вибірки
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 4. Створення та навчання моделі (використовуємо Гауссів тип)
model = GaussianNB()
model.fit(X_train, y_train)

# 5. Прогноз та оцінка
y_pred = model.predict(X_test)

print(f"Точність моделі (Accuracy): {accuracy_score(y_test, y_pred):.2%}")
print("\nДетальний звіт:")
print(classification_report(y_test, y_pred))