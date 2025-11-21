def chiffre_cesar(message, decalage):
    resultat = ""
    
    for caractere in message:
        if caractere.isalpha():  
            ascii_base = ord('A') if caractere.isupper() else ord('a')
            nouveau = (ord(caractere) - ascii_base + decalage) % 26 + ascii_base
            resultat += chr(nouveau)
        else:
            resultat += caractere
            
    return resultat

message = "Bonjour le monde"
decalage = 3
print(chiffre_cesar(message, decalage))
