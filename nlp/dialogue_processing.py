import spacy

nlp = spacy.load('en_core_web_sm')

def segment_dialogues(texts):
    dialogues = []
    for text in texts:
        doc = nlp(text)
        for sent in doc.sents:
            dialogues.append(sent.text.strip())
    return dialogues
