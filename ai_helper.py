import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")

def generate_health_remark(glucose, haemoglobin, cholesterol, prediction):

    try:

        prompt = f"""
        Glucose: {glucose}
        Haemoglobin: {haemoglobin}
        Cholesterol: {cholesterol}

        Prediction: {prediction}

        Give a short health analysis.
        """

        response = model.generate_content(prompt)

        return response.text

    except Exception:

        remark = prediction

        if glucose > 180:
            remark += " | High Glucose"

        if haemoglobin < 12:
            remark += " | Possible Anemia"

        if cholesterol > 240:
            remark += " | High Cholesterol"

        return remark