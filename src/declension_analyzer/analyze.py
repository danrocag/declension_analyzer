

def analyze_token(tok):
    raise NotImplemented("Token analysis not yet implemented")

def analyze_sentence(sentence):
    for tok in sentence:
        yield analyze_token(tok)

def analyze_article(article, title):
    nlp = spacy.load("de_core_news_sm")

    doc = nlp(article)
    sentences = [trim(sentence) for sentence in doc.sents]
    sentences = [sentence for sentence in sentences if len(sentence) > 0 and validate(sentence)]
    decl = {
        "title": title,
        "origin": "Wikipedia",
        "content": [
        {"sentence": [word for word in analyze_sentence(sentence)]}
        for sentence in sentences
    ]}
    return decl

def analyze_article(article, title):
    nlp = spacy.load("de_core_news_sm")

    doc = nlp(article)
    sentences = [trim(sentence) for sentence in doc.sents]
    sentences = [sentence for sentence in sentences if len(sentence) > 0 and validate(sentence)]
    decl = {
        "title": title,
        "origin": "Wikipedia",
        "content": [
        {"sentence": [word for word in analyze(sentence)]}
        for sentence in sentences
    ]}
    return decl