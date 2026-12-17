import re
import random

# Common words that should not be treated as keywords
STOP_WORDS = {
    "this", "that", "these", "those", "with", "from",
    "have", "has", "had", "will", "would", "should",
    "could", "their", "there", "where", "which",
    "when", "what", "while", "about", "after",
    "before", "because", "into", "also", "such",
    "than", "then", "they", "them", "being",
    "been", "were", "was", "are", "and", "the",
    "for", "but", "not", "you", "your", "our",
    "can", "may", "its", "use", "used", "using",
    "a", "an", "of", "in", "on", "at", "to",
    "by", "is", "it", "as", "or", "be"
}


def extract_keywords(text):

    words = re.findall(r"\b[A-Za-z][A-Za-z'-]*\b", text)

    keywords = []

    for word in words:
        clean_word = word.lower()

        if len(clean_word) >= 4 and clean_word not in STOP_WORDS:
            if clean_word not in keywords:
                keywords.append(clean_word)

    return keywords


def generate_quiz(notes, number_of_questions=5):

    sentences = re.split(r'[.!?]+', notes)

    keywords = extract_keywords(notes)

    quiz = []

    for sentence in sentences:

        sentence = sentence.strip()

        words = re.findall(r"\b[A-Za-z][A-Za-z'-]*\b", sentence)

        if len(words) < 5:
            continue

        possible_answers = [
            word for word in words
            if word.lower() in keywords
            and word.lower() not in STOP_WORDS
        ]

        if not possible_answers:
            continue

        answer = random.choice(possible_answers)

        # Find distractor words
        distractors = [
            word for word in keywords
            if word != answer.lower()
            and word not in [w.lower() for w in words]
        ]

        # Use other keywords if there are not enough distractors
        if len(distractors) < 3:
            distractors = [
                word for word in keywords
                if word != answer.lower()
            ]

        distractors = list(set(distractors))

        if len(distractors) < 3:
            continue

        selected_options = random.sample(distractors, 3)

        options = selected_options + [answer.lower()]

        random.shuffle(options)

        # Replace answer with blank
        question = re.sub(
            r"\b" + re.escape(answer) + r"\b",
            "________",
            sentence,
            count=1,
            flags=re.IGNORECASE
        )

        quiz.append({
            "question": question,
            "options": options,
            "answer": answer.lower()
        })

    # Remove duplicate questions
    unique_quiz = []
    seen = set()

    for item in quiz:
        if item["question"] not in seen:
            seen.add(item["question"])
            unique_quiz.append(item)

    random.shuffle(unique_quiz)

    return unique_quiz[:number_of_questions]