#un utente puo entrare in biblioteca se:
#non è in ritardo con la restituzione dei libri oppure 
#ha un abbonamento premium
#scrivi un programma che, date due variabili booleane (ritardo e premium) stampi true se l'utente puo entrare altrimenti false

ritardo = input("Sei in ritardo con la scadenza ? si/no")
premium = input("Hai un abbonamento prepium? si/no")

puo_entrare = (ritardo == "no") or (premium == "si")
print(puo_entrare)