# Program 7 : Implement unification in First Order Logic
#
# A term is written as follows
#   variable          : 'x', 'y', 'z' ...   (listed in VARIABLES)
#   constant          : 'a', 'John', 'Apple' ...
#   compound term     : ('Eats', 'x', 'Apple')  means Eats(x, Apple)
#
# unify() returns the Most General Unifier as a substitution
# dictionary, or None if the two expressions cannot be unified.

VARIABLES = {'x', 'y', 'z', 'u', 'v', 'w'}


def is_variable(t):
    return isinstance(t, str) and t in VARIABLES


def is_compound(t):
    return isinstance(t, tuple)


def text(t):
    """Readable form of a term, used only for printing."""
    if is_compound(t):
        return t[0] + '(' + ', '.join(text(a) for a in t[1:]) + ')'
    return str(t)


def occur_check(var, t, theta):
    """True if var occurs inside t, which would make unification
    impossible (for example unifying x with F(x))."""
    if var == t:
        return True
    if is_variable(t) and t in theta:
        return occur_check(var, theta[t], theta)
    if is_compound(t):
        return any(occur_check(var, a, theta) for a in t[1:])
    return False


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


def unify(x, y, theta):
    """Unification algorithm for first order logic."""
    if theta is None:
        return None
    if x == y:
        return theta
    if is_variable(x):
        return unify_var(x, y, theta)
    if is_variable(y):
        return unify_var(y, x, theta)
    if is_compound(x) and is_compound(y):
        if x[0] != y[0] or len(x) != len(y):      # name or arity differs
            return None
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None


def substitute(t, theta):
    """Apply a substitution to a term."""
    if is_variable(t) and t in theta:
        return substitute(theta[t], theta)
    if is_compound(t):
        return tuple([t[0]] + [substitute(a, theta) for a in t[1:]])
    return t


def show(expr1, expr2):
    print("UNIFY(", text(expr1), ",", text(expr2), ")")
    theta = unify(expr1, expr2, {})
    if theta is None:
        print("   Result : FAILURE, the expressions cannot be unified")
    else:
        pairs = ', '.join(v + '/' + text(t) for v, t in theta.items())
        print("   MGU    : {", pairs, "}")
        print("   Unified:", text(substitute(expr1, theta)))
    print()


show(('Eats', 'x', 'Apple'), ('Eats', 'Riya', 'y'))
show(('P', 'x', ('h', 'y')), ('P', 'a', ('f', 'z')))
show(('p', ('f', 'a'), ('g', 'y')), ('p', 'x', 'x'))
show(('Knows', 'John', 'x'), ('Knows', 'x', 'Elisabeth'))
show(('Q', 'x'), ('Q', ('F', 'x')))
