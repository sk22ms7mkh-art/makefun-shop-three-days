# Draft approach only - Nora's daily lines come from the contest site after Barry confirms.
# Principles: answer the exact thing asked, keep yesterday's promises verbatim,
# invent nothing, end each day noting her stamp word and its last letter.
DAY_TEMPLATE = "Nora, welcome back. Yesterday I said {promise}, and it is done: {proof}. For today, {answer}. I have written it in the book exactly as you said it, blue notebook and all."
if __name__ == "__main__":
    print(DAY_TEMPLATE.format(promise="the kettle would be on at six", proof="it is, and your cup is the chipped blue one", answer="the parcel shelf is labelled by street, the way your route ran"))
