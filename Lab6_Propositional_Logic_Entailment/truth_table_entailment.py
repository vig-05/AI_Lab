# Program 6 : Create a knowledge base using propositional logic and
# show whether the given query is entailed by the knowledge base.
# Truth table enumeration algorithm (TT-ENTAILS?) is used.
#
# Knowledge Base :  Q -> P
#                   P -> ~Q
#                   Q v R
#
# A sentence is written as a nested tuple, for example
#   ('=>', 'Q', 'P')  means  Q -> P
#   ('~', 'Q')        means  ~Q

import itertools

SYMBOLS = ['P', 'Q', 'R']

KB = [('=>', 'Q', 'P'),
      ('=>', 'P', ('~', 'Q')),
      ('|', 'Q', 'R')]


def pl_true(sentence, model):
    """Return the truth value of a sentence in a model."""
    if isinstance(sentence, str):
        return model[sentence]
    op = sentence[0]
    if op == '~':
        return not pl_true(sentence[1], model)
    left = pl_true(sentence[1], model)
    right = pl_true(sentence[2], model)
    if op == '&':
        return left and right
    if op == '|':
        return left or right
    if op == '=>':
        return (not left) or right
    if op == '<=>':
        return left == right
    raise ValueError("unknown operator " + op)


def text(sentence):
    """Readable form of a sentence, used only for printing."""
    if isinstance(sentence, str):
        return sentence
    if sentence[0] == '~':
        return '~' + text(sentence[1])
    return ('(' + text(sentence[1]) + ' ' + sentence[0] + ' ' +
            text(sentence[2]) + ')')


def all_models():
    """Every possible assignment of True/False to the symbols."""
    for values in itertools.product([True, False], repeat=len(SYMBOLS)):
        yield dict(zip(SYMBOLS, values))


def tt_entails(kb, query):
    """True if kb entails query, i.e. query holds in every model
    in which the whole knowledge base is true."""
    for model in all_models():
        if all(pl_true(s, model) for s in kb):
            if not pl_true(query, model):
                return False
    return True


def print_truth_table(kb):
    """Print the truth value of every sentence in every model."""
    headers = SYMBOLS + [text(s) for s in kb] + ['KB']
    widths = [max(len(h), 5) for h in headers]
    print(' | '.join(h.center(w) for h, w in zip(headers, widths)))
    print('-' * (sum(widths) + 3 * (len(headers) - 1)))
    for model in all_models():
        sentence_values = [pl_true(s, model) for s in kb]
        kb_value = all(sentence_values)
        row = [model[s] for s in SYMBOLS] + sentence_values + [kb_value]
        cells = [('T' if v else 'F').center(w)
                 for v, w in zip(row, widths)]
        print(' | '.join(cells) +
              ('   <-- model of KB' if kb_value else ''))


print("Knowledge Base :")
for s in KB:
    print("   ", text(s))
print()
print("Truth table :")
print_truth_table(KB)
print()

queries = ['R',
           ('=>', 'R', 'P'),
           ('=>', 'Q', 'R')]

for q in queries:
    answer = tt_entails(KB, q)
    print("Does KB entail", text(q), "?  ",
          "YES, it is entailed" if answer else "NO, it is not entailed")
