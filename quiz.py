from google import genai

client = genai.Client()

def make_quiz(file):
    notes = client.files.upload(file=file, config={"mime_type": "application/pdf"})

    interaction = client.interactions.create(
        model="gemini-3.8-flash",
        input=[{"type": "document", "uri": notes.uri, "mime_type": notes.mime_type},
                {"type": "text", "text": "Write a quiz with a couple of multiple choice questions and short answer questions. Where possible, make them Chiikawa themed questions."}],
    )

    return interaction.output_text