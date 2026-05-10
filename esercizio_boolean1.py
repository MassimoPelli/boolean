#scrivi un programma che chiede all'utente la sua età e se ha la patente (si/no)
#il programma deve stampare true se la persona puo guidare (età maggiore o uguale a 18 e ha la patente)
#deve stampare false in tutti gli altri casi 

eta = int(input("Quanti anni hai?"))
patente = input("Hai la patente? (si/no)" )

puo_guidare = (eta >= 18) and (patente == "si")
print(puo_guidare)