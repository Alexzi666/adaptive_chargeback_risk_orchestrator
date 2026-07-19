from src.data.generator import generate
from src.features.temporal_features import add_features
print(add_features(generate()).head())
