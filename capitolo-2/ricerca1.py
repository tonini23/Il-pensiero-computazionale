def ricerca1(insieme, dato):
# ricerca di un elemento DATO in un insieme INSIEME
# n indica il numero di elemnti di INSIEME
    
    """
    Ricerca di un elemento dato in un insieme
    :param insieme: insieme su cui ricercare
    :param dato: dato da ricercare
    """
    
    n = len(insieme)

    i = 0
    while i <= n-1:
        if insieme[i] == dato:
            print(dato, "è presente")
            return 
        else:
            i += 1
    print(dato, "non è presente")
    return -1

def main():

    citta = ['FI', 'MI', 'PA', 'NA', 'BO', 'TO', 'VE', 'CA']

    ricerca1(citta, 'NA')

    ricerca1(citta, 'RC')


if __name__ == "__main__":
    main()