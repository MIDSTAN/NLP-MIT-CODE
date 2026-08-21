import math

input = {
    "1": "How are you, are you fine brok",
    "2": "I'am fine guts, how are you",
    "3": "I am good, then how its going"
}

documents = list(input.values())

words = []

for doc_id, document in input.items():

    word_list = document.lower().replace(",", "").split()

    words.append(word_list)

print("words : ", words)


for doc_id, doc in zip(input.keys(), words):

    total_words = len(doc)

    print(f"\nDocument {doc_id}:")

    for i in doc:

        tf = doc.count(i) / total_words

        df = sum(i in document for document in words)

        idf = math.log(len(documents) / df)

        tf_idf = tf * idf

        print(
            f"{i:10} TF={tf:.4f}  "
            f"IDF={idf:.4f}  "
            f"TF-IDF={tf_idf:.4f}"
        )