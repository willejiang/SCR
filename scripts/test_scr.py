import sys, spacy
sys.path.insert(0, "/content")
from scr_format import nlp_tag_sentence, strip_tags, normalize_text, count_tags

nlp = spacy.load("en_core_web_sm")
examples = [
    "The cat sat on the mat because it was tired.",
    "Natalia sold clips to 48 of her friends in April, and then she sold half as many clips in May.",
    "What is the total number of clips she sold in April and May?",
    "If there are 3 apples and you add 5 more, how many apples are there?",
    "She was happy because she passed the exam yesterday.",
]
for s in examples:
    tagged = nlp_tag_sentence(nlp, s)
    stripped = normalize_text(strip_tags(tagged))
    ok = stripped == normalize_text(s)
    print("\nORIG:", s)
    print("SCR :", tagged)
    print("STRIP:", stripped)
    print("LOSSLESS:", ok, "TAGS:", count_tags(tagged))
