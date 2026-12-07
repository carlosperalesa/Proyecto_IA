"""Clasificación y recomendación básica de productos mediante KNN."""

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier


CSV_FILE = "products.csv"
TARGET_COLUMN = "product"  # Cambiar si la etiqueta tiene otro nombre.


def load_and_train(csv_file=CSV_FILE, target_column=TARGET_COLUMN):
	"""Carga products.csv, entrena KNN y devuelve el modelo y métricas necesarias."""
	data = pd.read_csv(csv_file)
	if target_column not in data.columns:
		raise ValueError(
			f"No existe la columna '{target_column}'. Columnas disponibles: {list(data.columns)}"
		)

	data = data.dropna(subset=[target_column])
	if len(data) < 2:
		raise ValueError("El conjunto de datos debe tener al menos dos filas válidas.")

	x = data.drop(columns=[target_column])
	y = data[target_column]
	if y.nunique() < 2:
		raise ValueError("La columna de etiqueta debe tener al menos dos clases.")

	# Convierte características categóricas a columnas numéricas para KNN.
	x = pd.get_dummies(x, dummy_na=True)
	stratify = y if y.value_counts().min() >= 2 else None
	x_train, x_test, y_train, y_test = train_test_split(
		x, y, test_size=0.2 if len(data) >= 5 else 0.5,
		random_state=42, stratify=stratify,
	)

	model = KNeighborsClassifier(n_neighbors=min(5, len(x_train)))
	model.fit(x_train, y_train)
	predictions = model.predict(x_test)
	accuracy = accuracy_score(y_test, predictions)
	return model, accuracy, x.columns


def recommend(new_features, model, feature_columns):
	"""Predice el producto para un diccionario o una lista de diccionarios."""
	if isinstance(new_features, dict):
		new_features = [new_features]
	features = pd.DataFrame(new_features)
	features = pd.get_dummies(features, dummy_na=True)
	features = features.reindex(columns=feature_columns, fill_value=0)
	return model.predict(features)


if __name__ == "__main__":
	knn_model, model_accuracy, feature_columns = load_and_train()
	print(f"Precisión del modelo: {model_accuracy:.2%}")

	# Ejemplo: reemplazar estos valores por características de products.csv.
	sample = {column: np.nan for column in feature_columns}
	print("Producto recomendado:", recommend(sample, knn_model, feature_columns)[0])
