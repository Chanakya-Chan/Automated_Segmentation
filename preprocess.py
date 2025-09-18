from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder, LabelEncoder
from sklearn.model_selection import train_test_split
import polars as pl
import numpy as np

class PreProcess:
    # Performs data preprocessing on the data

    def __init__(self, data: pl.DataFrame, *random_state: int):
        self.data = data
        if random_state:
            self.random_state = random_state
        else:
            self.random_state = 42
        # self.unique_threshold = 5

    def remove_nulls(self):
        self.data.drop_nulls()
        # pass

    def fill_nulls(self):
        pass

    def transform_columns(self, unique_threshold:int = 5)->None:
        # column_transformer
        if unique_threshold:
            self.unique_threshold = unique_threshold
        cat_columns = self.data.filter(exclude=[np.int32, np.int64, np.float32, np.float64])
        numerical_columns = self.data.filter(include=[np.int32, np.int64, np.float32, np.float64])
        ohe_columns = []
        le_columns=[]
        for i in cat_columns:
            if self.data[i].nunique() >= unique_threshold:
                le_columns.append(i)
            else:
                ohe_columns.append(i)

        column_transformer = ColumnTransformer(
            transformers=[
                ('numerical', self.scaler, numerical_columns),
                ('One Hot Encoding', self.ohe, ohe_columns),
                ('Label Encoding', self.le, le_columns)
            ],
            remainder='pass_through'
        )


    def encode(self, *scaler_type: str)->None:
        if scaler_type=='Label Encoder':
            self.scaler = LabelEncoder()
        else:
            self.scaler = OneHotEncoder()

        for i in self.data.columns:
            self.data[i] = self.scaler.fit_transform(self.data[i])


    def scale_data(self)->None:
        self.encoder = OneHotEncoder()
        for i in self.data.columns:
            self.data[i] = self.encoder.fit_transform(self.data[i])

    def split_data_for_training(self, test_split:float = 0.2):
        X_train, X_test, y_train, y_test = train_test_split(self.X_train, self.y_train, random_state=self.random_state)
        pass