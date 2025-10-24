def jegyek_atlag(lista=[]):
   oszeg = 0
   db = len(lista)
   i=0
   while i < db:
        oszeg += lista[i]
        i += 1
   if db ==0:
       return 0     
   return oszeg / db
jegyek_atlag()


def hany_db_ötös(lista=[]):
    db_ot=0
    i=0
    while i < len(lista):
        if lista[i] == 5:
            db_ot +=1
        i += 1
    return db_ot
hany_db_ötös()

def hany_db_elégtelen(lista=[]):
    db_egy = 0
    i = 0
    while i < len(lista):
        if lista[i] == 1:
            db_egy += 1
        i += 1
    return db_egy
hany_db_elégtelen()


def diak_egyes_kapott(lista=[]):
    hany_diak=0
    i=0
    while i < len(lista):
        hany_diak +=1
    i+=1
    return hany_diak
diak_egyes_kapott()



def savdiagrammal(lista=None):
    if lista is None:
        lista = []
    darabok = [1, 3, 4, 4, 7]
    i = 0
    while i < len(lista):
        jegy = lista[i]
        if 1 <= jegy <= 5:
            darabok[jegy - 1] += 1
        i += 1
        
    j = 0
    while j < 5:
        print(f"{j + 1}: {'█' * darabok[j]} ({darabok[j]} db)")
        j += 1
savdiagrammal()
