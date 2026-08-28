def complex(real=0.0, imag=0.0):
    def complex_zero():
        print(int(input("Enter a number: ")))
        if imag == 0.0 and real == 0.0:
            return complex_zero
        elif imag == 0.0:
            return complex_real(real)
    

    """Form a complex number.

    Keyword Arguments:
        real (float): The real part of the number (default 0.0)
        imag (float): The imaginary part of the number (default 0.0)
        
    """

    if imag == 0.0 and real == 0.0:
        return complex_zero

    elif imag == 0.0:
        return complex_real(real)
    else:
        return complex_full(real, imag)

print(complex.__doc__)

help(complex)

import inspect
print(inspect.getdoc(complex))h

