import pickle
import pandas as pd
from tensorflow.keras.models import load_model

from utility import DESCRIPTION, LANGUAGES

class Processor():
    def __init__(self) -> None:
        
        # Load the saved model
        self.model = load_model('model-24k')

        # Load the saved vectorizer
        with open('vectorizer24k.pkl', 'rb') as f:
            self.vectorizer = pickle.load(f)

    def get_language_description(self, language:str) -> str:

        description = DESCRIPTION[language]

        return description


    def predict(self, text):
        # Transform the input text using the vectorizer
        data = self.vectorizer.transform([text]).toarray()
        

        # Make predictions using the loaded model
        output = self.model.predict(data)

        # Convert predictions to DataFrame for better visualization
        model_output_df = pd.DataFrame(
            output,
            columns= LANGUAGES
        )

        # Identify the predicted language
        # Get the predicted language
        model_output_df = pd.DataFrame(output, columns=LANGUAGES)
        max_column = model_output_df.idxmax(axis=1)
        binary_model_output = model_output_df.ge(0.45).astype(int)

        column_names_with_1s = []
        for index, row in binary_model_output.iterrows():
            if 1 in row.values:
                column_name = row[row == 1].index[0]  # Find the column name with 1
                column_names_with_1s.append(column_name)
            else:
                column_names_with_1s.append(None)

        predicted_language = column_names_with_1s[0]

        description = ""

        if predicted_language:
            description = self.get_language_description(predicted_language)
        

        return predicted_language, description        