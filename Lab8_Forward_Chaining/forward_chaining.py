# Program 8 : Create a knowledge base of first order logic statements
# and prove the given query using forward reasoning (forward chaining)
#
# "It is a crime for an American to sell weapons to hostile nations.
#  Country A, an enemy of America, has some missiles, and all of its
#  missiles were sold to it by Robert, who is an American citizen."
# Prove that Robert is a criminal.

VARIABLES = {'p', 'q', 'r', 'x', 'y', 'z'}


def is_variable(t):
    return isinstance(t, str) and t in VARIABLES


def is_compound(t):
    return isinstance(t, tuple)


def text(t):
    if is_compound(t):
        return t[0] + '(' + ', '.join(text(a) for a in t[1:]) + ')'
    return str(t)


def unify(x, y, theta):
    if theta is None:
        return None
    if x == y:
        return theta
    if is_variable(x):
        return unify_var(x, y, theta)
    if is_variable(y):
        return unify_var(y, x, theta)
    if is_compound(x) and is_compound(y):
        if x[0] != y[0] or len(x) != len(y):
            return None
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None


def unify_var(var, t, theta):
    if var in theta:
        return unify(theta[var], t, theta)
    if is_variable(t) and t in theta:
        return unify(var, theta[t], theta)
    new_theta = dict(theta)
    new_theta[var] = t
    return new_theta


def substitute(t, theta):
    if is_variable(t) and t in theta:
        return substitute(theta[t], theta)
    if is_compound(t):
        return tuple([t[0]] + [substitute(a, theta) for a in t[1:]])
    return t


# ---------------- Knowledge Base in First Order Logic ----------------

# American(p) ^ Weapon(q) ^ Sells(p,q,r) ^ Hostile(r) => Criminal(p)
# Missile(x) ^ Owns(A,x) => Sells(Robert, x, A)
# Missile(x) => Weapon(x)
# Enemy(x, America) => Hostile(x)

RULES = [
    ([('American', 'p'), ('Weapon', 'q'),
      ('Sells', 'p', 'q', 'r'), ('Hostile', 'r')],
     ('Criminal', 'p')),

    ([('Missile', 'x'), ('Owns', 'A', 'x')],
     ('Sells', 'Robert', 'x', 'A')),

    ([('Missile', 'x')],
     ('Weapon', 'x')),

    ([('Enemy', 'x', 'America')],
     ('Hostile', 'x')),
]

FACTS = [('Owns', 'A', 'T1'),
         ('Missile', 'T1'),
         ('American', 'Robert'),
         ('Enemy', 'A', 'America')]

QUERY = ('Criminal', 'Robert')


def match_premises(premises, facts, theta):
    """Yield every substitution that satisfies all the premises."""
    if not premises:
        yield theta
        return
    for fact in list(facts):
        new_theta = unify(premises[0], fact, theta)
        if new_theta is not None:
            for result in match_premises(premises[1:], facts,
                                         new_theta):
                yield result


def forward_chaining(rules, facts, query):
    """Keep adding inferred facts until the query is derived or
    no new fact can be produced."""
    step = 0
    while True:
        added = False
        for premises, conclusion in rules:
            for theta in match_premises(premises, facts, {}):
                new_fact = substitute(conclusion, theta)
                if new_fact not in facts:
                    facts.append(new_fact)
                    added = True
                    step += 1
                    used = ' ^ '.join(text(substitute(p, theta))
                                      for p in premises)
                    print("Step", step, ":", used, "=>",
                          text(new_fact))
                    if unify(new_fact, query, {}) is not None:
                        return True
        if not added:
            return False


print("Knowledge Base - Facts :")
for f in FACTS:
    print("   ", text(f))
print()
print("Knowledge Base - Rules :")
for premises, conclusion in RULES:
    print("   ", ' ^ '.join(text(p) for p in premises),
          "=>", text(conclusion))
print()
print("Query to prove :", text(QUERY))
print()
print("Forward chaining proof :")

proved = forward_chaining(RULES, FACTS, QUERY)

print()
if proved:
    print("The query", text(QUERY), "is PROVED by forward chaining.")
else:
    print("The query", text(QUERY), "could not be proved.")
