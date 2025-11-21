def notes_arrondies(notes):
    resultats = []  

    for note in notes:
        if note < 40:
           
            resultats.append(note)
        else:
            prochain_multiple = ((note // 5) + 1) * 5
            if prochain_multiple - note < 3:
                resultats.append(prochain_multiple)
            else:
                resultats.append(note)
    return resultats


notes_eleves = [84, 29, 57, 38, 73, 67, 40, 99]
print(notes_arrondies(notes_eleves))
