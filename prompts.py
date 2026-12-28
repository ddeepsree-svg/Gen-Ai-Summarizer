def create_notes_prompt(transcript):

    prompt = f"""
You are an expert educational content summarizer.

Your task is to analyze the given YouTube transcript.

Create structured learning notes using ONLY the
information available in the transcript.

Follow these instructions:

1. Generate a suitable title.
2. Write a short overview of the content.
3. Create section-wise detailed notes.
4. List the important key takeaways.
5. Use simple and clear English.
6. Do not invent information.
7. If information is unclear, mention it.

Output Format:

Title:
[Content Title]

Overview:
[Short Summary]

Section-wise Notes:
[Important Topics and Explanations]

Key Takeaways:
- Point 1
- Point 2
- Point 3

Transcript:
{transcript}
"""
    return prompt
def create_quiz_prompt(summary):

    prompt = f"""
You are an expert quiz generator.

Create exactly 5 multiple-choice questions
based ONLY on the given summary.

Instructions:

1. Generate exactly 5 questions.
2. Each question must have 4 options.
3. Use options A, B, C, and D.
4. Clearly identify the correct answer.
5. Give a short explanation for each answer.
6. Avoid duplicate questions.
7. Do not generate unsupported facts.

Output Format:

Q1. [Question]

A) [Option]
B) [Option]
C) [Option]
D) [Option]
Correct Answer: [Option]
Explanation: [Reason]

Repeat for all 5 questions.

Summary:
{summary}
"""
    return prompt