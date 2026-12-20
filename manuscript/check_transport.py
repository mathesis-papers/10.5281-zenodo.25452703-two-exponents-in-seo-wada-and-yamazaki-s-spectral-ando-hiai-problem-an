"""Clear the denominator in equation (3), keeping the off-diagonal sqrt(3) factor separate."""
def verify(x, y):
    # N is 4x times the numerator. Z is four times the squared denominator.
    a = x*(3+y*y+4*x*y)
    c = x*(1-y*y)
    d = x*(1+3*y*y)+4*y
    z = 3+x*x+(1+3*x*x)*y*y+8*x*y
    return (a*a+3*x*x*c*c == x*x*z*(3+y*y)
            and c*(a+x*x*d) == x*x*z*(1-y*y)
            and 3*c*c+x*x*d*d == x*x*z*(1+3*y*y)
            and a*d-3*c*c == 4*x*y*z)


if __name__ == '__main__':
    for x in range(1, 6):
        for y in range(1, 6):
            if not verify(x, y):
                raise ArithmeticError((x,y))
    print("Three transport entries and the determinant agree on the grid {1,...,5} squared.")
    print("Each polynomial has degree at most four in each variable, so all identities hold.")
