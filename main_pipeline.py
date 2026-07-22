import json
import os
from openai import OpenAI
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# -------------------------------------------------------------
# 1. LOAD KNOWLEDGE BASE & TEST CASES
# -------------------------------------------------------------
try:
    with open("scam_patterns.json", "r", encoding="utf-8") as f:
        SCAM_PATTERNS = json.load(f)

    with open("test_cases.json", "r", encoding="utf-8") as f:
        TEST_CASES = json.load(f)
    print("✅ Files loaded successfully!")
except FileNotFoundError as e:
    print(
        f"❌ File missing error: {e}. Ensure scam_patterns.json and test_cases.json exist in the same folder."
    )
    exit()

# -------------------------------------------------------------
# 2. TF-IDF RETRIEVAL ENGINE (Hours 2 - 3.5)
# -------------------------------------------------------------
# Extract corpus for vectorizer
corpus = [pattern["retrieval_corpus"] for pattern in SCAM_PATTERNS]
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(corpus)


def retrieve_top_k_patterns(user_text: str, top_k: int = 2):
    """Calculates Cosine Similarity and retrieves Top-K matching scam patterns."""
    user_vec = vectorizer.transform([user_text])
    similarities = cosine_similarity(user_vec, tfidf_matrix)[0]

    # Get top indices sorted by similarity score
    top_indices = similarities.argsort()[-top_k:][::-1]

    retrieved = []
    for idx in top_indices:
        pattern_data = SCAM_PATTERNS[idx].copy()
        pattern_data["similarity_score"] = round(float(similarities[idx]), 3)
        retrieved.append(pattern_data)

    return retrieved


# -------------------------------------------------------------
# 3. LLM CLASSIFIER (Hours 3.5 - 5.5)
# -------------------------------------------------------------
# Note: Set GROQ_API_KEY in environment variables or hardcode safely for testing
API_KEY = os.environ.get("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY environment variable set nahi hai!")

client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=API_KEY)

# def classify_scam_message(user_input: str, target_language: str = "Hindi"):
#     # Step A: Retrieve relevant context using TF-IDF
#     retrieved_patterns = retrieve_top_k_patterns(user_input, top_k=2)

#     # Step B: Build prompt with explicit JSON instructions
#     system_prompt = f"""
#     You are an AI Cyber Public Safety Officer specializing in Indian digital scam detection.
#     Analyze the user input text using the provided RETRIEVED PATTERNS as reference context.

#     RETRIEVED KNOWLEDGE BASE CONTEXT:
#     {json.dumps(retrieved_patterns, indent=2)}

#     RULES:
#     1. Determine if the input message is "SCAM" or "GENUINE".
#     2. If SCAM, identify the best matching Pattern ID (e.g., SP001). If GENUINE, output "NONE".
#     3. Generate red flags and actionable guidance in both English and {target_language}.
#     4. Respond ONLY with a valid raw JSON object. Do NOT wrap it in markdown codeblocks (```json).

#     EXPECTED JSON SCHEMA:
#     {{
#       "is_scam": true,
#       "verdict": "SCAM",
#       "confidence_score": 0.95,
#       "detected_language": "English",
#       "matched_pattern_id": "SP001",
#       "matched_pattern_name": "Digital Arrest",
#       "red_flags": ["Demand for video call", "Fake legal threat"],
#       "advisory_native": "Kripya call turant kaatein aur 1930 par report karein.",
#       "advisory_english": "Disconnect immediately and report to Cyber Crime Helpline 1930.",
#       "ncrp_category": "Financial Fraud"
#     }}
#     """

#     try:
#         response = client.chat.completions.create(
#             model="llama-3.3-70b-versatile",
#             messages=[
#                 {"role": "system", "content": system_prompt},
#                 {
#                     "role": "user",
#                     "content": f"Analyze this user message: {user_input}",
#                 },
#             ],
#             response_format={"type": "json_object"},
#             temperature=0.0,
#         )

#         raw_content = response.choices[0].message.content
#         parsed_output = json.loads(raw_content)
#         parsed_output["retrieved_context"] = retrieved_patterns
#         return parsed_output

#     except Exception as e:
#         print(f"⚠️ API/Parsing Error: {e}")
#         # Robust Fallback Response
#         return {
#             "is_scam": True,
#             "verdict": "SCAM",
#             "confidence_score": 0.50,
#             "detected_language": "Unknown",
#             "matched_pattern_id": retrieved_patterns[0]["id"]
#             if retrieved_patterns
#             else "SP001",
#             "matched_pattern_name": retrieved_patterns[0]["pattern_name"]
#             if retrieved_patterns
#             else "Unknown",
#             "red_flags": ["Suspicious communication pattern detected."],
#             "advisory_native": "Sandigdha sandesh. Kripya kisi ko paisa na bhejein.",
#             "advisory_english": "Suspicious message. Do not make any financial transfers.",
#             "ncrp_category": "General Fraud",
#             "retrieved_context": retrieved_patterns,
#         }
import json


def classify_scam_message(user_input: str, target_language: str = "Hindi"):
    # Step A: Retrieve relevant context using TF-IDF
    retrieved_patterns = retrieve_top_k_patterns(user_input, top_k=2)

    # Robust Case-Insensitive Script Enforcement
    lang_lower = str(target_language).lower()

    if "tamil" in lang_lower:
        script_rule = "CRITICAL: Write 'advisory_native' ONLY using native Tamil script (தமிழ் எழுத்துக்கள்). Do NOT use English alphabets or Tanglish."
    elif "kannada" in lang_lower:
        script_rule = "CRITICAL: Write 'advisory_native' ONLY using native Kannada script (ಕನ್ನಡ ಲಿಪಿ). Do NOT use English alphabets or Kanglish."
    elif "hindi" in lang_lower:
        script_rule = "CRITICAL: Write 'advisory_native' ONLY using native Devanagari script (हिंदी देवनागरी लिपि). Do NOT use English alphabets or Hinglish."
    else:
        script_rule = (
            "Write 'advisory_native' in clean, plain English script."
        )

    # Step B: Build prompt with explicit JSON instructions
    system_prompt = f"""
    You are an AI Cyber Public Safety Officer specializing in Indian digital scam detection.
    Analyze the user input text using the provided RETRIEVED PATTERNS as reference context.

    RETRIEVED KNOWLEDGE BASE CONTEXT:
    {json.dumps(retrieved_patterns, indent=2)}

    RULES:
    1. Determine if the input message is "SCAM" or "GENUINE".
    2. If SCAM, identify the best matching Pattern ID (e.g., SP001). If GENUINE, output "NONE".
    3. Generate red flags and actionable guidance in both English and {target_language}.
    4. STRICT SCRIPT REQUIREMENT: The field "advisory_native" MUST be written 100% in the native script of the requested target language ({target_language}). 
       - If target_language is "Kannada", write entirely in Kannada script (e.g., ಕನ್ನಡ). Do NOT use Romanized Hinglish or English.
       - If target_language is "Hindi", write entirely in Devanagari script (हिंदी).
       - If target_language is "Tamil", write entirely in Tamil script (தமிழ்).
       - If target_language is "English", write in English.
    5. Respond ONLY with a valid raw JSON object. Do NOT wrap it in markdown codeblocks (```json).

    EXPECTED JSON SCHEMA:
    {{
      "is_scam": true,
      "verdict": "SCAM",
      "confidence_score": 0.95,
      "detected_language": "English",
      "matched_pattern_id": "SP001",
      "matched_pattern_name": "Digital Arrest",
      "red_flags": ["Demand for video call", "Fake legal threat"],
      "advisory_native": "Advisory written strictly in native script of requested language",
      "advisory_english": "Disconnect immediately and report to Cyber Crime Helpline 1930.",
      "ncrp_category": "Financial Fraud"
    }}
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {
                    "role": "user",
                    "content": f"Analyze this user message: {user_input}",
                },
            ],
            response_format={"type": "json_object"},
            temperature=0.0,
        )

        raw_content = response.choices[0].message.content
        parsed_output = json.loads(raw_content)
        parsed_output["retrieved_context"] = retrieved_patterns
        return parsed_output

    except Exception as e:
        print(f"⚠️ API/Parsing Error: {e}")

        # Safe fallback pattern extraction
        first_pattern = (
            retrieved_patterns[0]
            if (retrieved_patterns and isinstance(retrieved_patterns, list))
            else {}
        )
        pattern_id = first_pattern.get("id", "SP001")
        pattern_name = first_pattern.get("pattern_name", "Unknown Fraud")

        # Robust Fallback Response
        return {
            "is_scam": True,
            "verdict": "SCAM",
            "confidence_score": 0.50,
            "detected_language": "Unknown",
            "matched_pattern_id": pattern_id,
            "matched_pattern_name": pattern_name,
            "red_flags": ["Suspicious communication pattern detected."],
            "advisory_native": "संदिग्ध संदेश। कृपया किसी को पैसा न भेजें।",
            "advisory_english": "Suspicious message. Do not make any financial transfers.",
            "ncrp_category": "General Fraud",
            "retrieved_context": retrieved_patterns,
        }

# -------------------------------------------------------------
# 4. EVALUATION SCRIPT (Hours 8.75 - 9.75)
# -------------------------------------------------------------
def run_evaluations():
    print("\n--- 🚀 Running Evaluation on 15 Labeled Test Cases ---")
    tp, fp, tn, fn = 0, 0, 0, 0

    for test in TEST_CASES:
        res = classify_scam_message(
            test["text"], target_language=test.get("language", "Hindi")
        )
        predicted = res.get("verdict", "GENUINE").upper()
        actual = test["expected_label"].upper()

        if actual == "SCAM" and predicted == "SCAM":
            tp += 1
        elif actual == "GENUINE" and predicted == "SCAM":
            fp += 1
        elif actual == "GENUINE" and predicted == "GENUINE":
            tn += 1
        elif actual == "SCAM" and predicted == "GENUINE":
            fn += 1

        print(f"[{test['test_id']}] Actual: {actual} | Predicted: {predicted}")

    total = len(TEST_CASES)
    accuracy = (tp + tn) / total if total > 0 else 0
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0

    print("\n================ EVALUATION METRICS ================")
    print(f"Total Test Cases : {total}")
    print(f"Accuracy         : {accuracy * 100:.2f}%")
    print(f"Precision        : {precision * 100:.2f}%")
    print(f"Recall           : {recall * 100:.2f}%")
    print(f"False Positive Rate (FPR): {fpr * 100:.2f}%")
    print("====================================================")


if __name__ == "__main__":
    # Test Single Run
    print("Testing single message processing...")
    sample = "Aapka electricity bill update nahi hua hai. Aaj raat 9:30 baje connection kat jayega."
    output = classify_scam_message(sample, "Hindi")
    print("\nSample Output:\n", json.dumps(output, indent=2, ensure_ascii=False))

    # Uncomment line below to run full 15 test evaluation when API Key is active
    # run_evaluations()