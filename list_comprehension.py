names = ["Ana", "Bruno", "Carlos", "Ana", "Bruno", "Ana"]

repeatedNames = [name for name in set(names) if names.count(name) > 1]     #Significa: "crie uma lista contendo name para cada name em set(names) que satisfaz a condição do if" 

print(repeatedNames)
