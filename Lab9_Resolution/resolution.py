# Program 9 : Create a knowledge base of first order logic statements
# and prove the given query using Resolution (proof by refutation)
#
# Premises
#   a. John likes all kinds of food.
#   b. Apple and vegetables are food.
#   c. Anything anyone eats and is not killed by is food.
#   d. Anil eats peanuts and is still alive.
#   e. Harry eats everything that Anil eats.
#   f. Anyone who is alive is not killed.
#   g. Anyone who is not killed is alive.
# Prove by resolution :  John likes peanuts.
#
# A literal is written as (negated, atom), for example
#   (True,  ('Food', 'x'))     means  ~Food(x)
#   (False, ('Likes', 'John', 'x'))  means  Likes(John, x)

import itertools


def is_variable(t):
    return isinstance(t, str) and t[0].islower()


def is_compound(t):
    return isinstance(t, tuple)


def text_term(t):
    if is_compound(t):
        return t[0] + '(' + ', '.join(text_term(a) for a in t[1:]) + ')'
    return str(t)


def text_clause(clause):
    if not clause:
        return '[ ] (empty clause)'
    return ' v '.join(('~' if neg else '') + text_term(a)
                      for neg, a in clause)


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
    if occur_check(var, t, theta):
        return None
    new_theta = dict(theta)
    new_theta[var] = t
    return new_theta


def occur_check(var, t, theta):
    if var == t:
        return True
    if is_variable(t) and t in theta:
        return occur_check(var, theta[t], theta)
    if is_compound(t):
        return any(occur_check(var, a, theta) for a in t[1:])
    return False


def substitute(t, theta):
    if is_variable(t) and t in theta:
        return substitute(theta[t], theta)
    if is_compound(t):
        return tuple([t[0]] + [substitute(a, theta) for a in t[1:]])
    return t


def rename(clause, n):
    """Standardize apart : give the variables of a clause fresh
    names so that two clauses never share a variable."""
    mapping = {}

    def walk(t):
        if is_variable(t):
            if t not in mapping:
                mapping[t] = t + str(n)
            return mapping[t]
        if is_compound(t):
            return tuple([t[0]] + [walk(a) for a in t[1:]])
        return t

    return tuple((neg, walk(atom)) for neg, atom in clause)


def resolve(c1, c2):
    """Return every resolvent that can be produced from c1 and c2."""
    resolvents = []
    for i, (neg1, a1) in enumerate(c1):
        for j, (neg2, a2) in enumerate(c2):
            if neg1 == neg2:
                continue
            theta = unify(a1, a2, {})
            if theta is None:
                continue
            merged = ([lit for k, lit in enumerate(c1) if k != i] +
                      [lit for k, lit in enumerate(c2) if k != j])
            new = []
            for neg, atom in merged:
                lit = (neg, substitute(atom, theta))
                if lit not in new:
                    new.append(lit)
            resolvents.append(tuple(new))
    return resolvents


# ------------------- Knowledge base in clause form -------------------

CLAUSES = [
    ((True, ('Food', 'x')), (False, ('Likes', 'John', 'x'))),
    ((False, ('Food', 'Apple')),),
    ((False, ('Food', 'Vegetables')),),
    ((True, ('Eats', 'x', 'y')), (False, ('Killed', 'x')),
     (False, ('Food', 'y'))),
    ((False, ('Eats', 'Anil', 'Peanuts')),),
    ((False, ('Alive', 'Anil')),),
    ((True, ('Eats', 'Anil', 'x')), (False, ('Eats', 'Harry', 'x'))),
    ((True, ('Alive', 'x')), (True, ('Killed', 'x'))),
    ((False, ('Killed', 'x')), (False, ('Alive', 'x'))),
]

GOAL = ('Likes', 'John', 'Peanuts')
NEGATED_GOAL = ((True, GOAL),)


def resolution(clauses, negated_goal):
    """Proof by refutation : add the negated goal and resolve until
    the empty clause is derived."""
    clauses = list(clauses) + [negated_goal]
    parents = {}
    seen = {frozenset(c) for c in clauses}
    counter = 0

    while True:
        new_clauses = []
        for c1, c2 in itertools.combinations(clauses, 2):
            counter += 1
            for resolvent in resolve(c1, rename(c2, counter)):
                key = frozenset(resolvent)
                if key in seen:
                    continue
                seen.add(key)
                parents[key] = (c1, c2, resolvent)
                if not resolvent:
                    return parents, key
                new_clauses.append(resolvent)
        if not new_clauses:
            return parents, None
        clauses.extend(new_clauses)


def print_proof(parents, key):
    """Print every resolution step used to derive the empty clause,
    parents first, by walking back through the derivation."""
    printed = []

    def walk(k):
        if k not in parents or k in printed:
            return
        printed.append(k)
        c1, c2, resolvent = parents[k]
        walk(frozenset(c1))
        walk(frozenset(c2))
        print("   Resolve :", text_clause(c1))
        print("      with :", text_clause(c2))
        print("     gives :", text_clause(resolvent))
        print()

    walk(key)


print("Knowledge base in clause form :")
for i, c in enumerate(CLAUSES, 1):
    print("   C" + str(i) + " :", text_clause(c))
print()
print("Goal to prove  :", text_term(GOAL))
print("Negated goal   :", text_clause(NEGATED_GOAL))
print()
print("Resolution proof :")
print()

parents, empty = resolution(CLAUSES, NEGATED_GOAL)

if empty is not None:
    print_proof(parents, empty)
    print("Empty clause derived, so the negated goal is false.")
    print("Hence", text_term(GOAL), "is PROVED by resolution.")
else:
    print("The goal could not be proved by resolution.")
