
a = float(input("Entrez la longueur a : "))
b = float(input("Entrez la longueur b : "))
c = float(input("Entrez la longueur c : "))

if a + b > c and a + c > b and b + c > a:
    print("Ces longueurs peuvent former un triangle.")

    if a == b == c:
        print("Le triangle est équilatéral.")
   
    elif a == b or a == c or b == c:
        print("Le triangle est isocèle.")
    else:
        print("Le triangle est quelconque.")

    hyp = max(a, b, c)
    if hyp == a:
        if abs(a**2 - (b**2 + c**2)) < 1e-10:
            print("Le triangle est rectangle.")
    elif hyp == b:
        if abs(b**2 - (a**2 + c**2)) < 1e-10:
            print("Le triangle est rectangle.")
    else:  
        if abs(c**2 - (a**2 + b**2)) < 1e-10:
            print("Le triangle est rectangle.")

else:
    print("Ces longueurs ne peuvent pas former un triangle.")
