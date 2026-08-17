### LÓGICAS CONDICIONAIS

# cnh = True
# bebidinha = False
#                #True    #True
# posso_dirigir = cnh and not bebidinha
# print(posso_dirigir)

# busaum = True
# trem = False

# venho_pra_aula = busaum or trem
# print("Venho pra aula?",venho_pra_aula)

#3

locomocao = input("diga qual sua locomocao")
choveu = True
  

if choveu and locomocao== 'moto' :
    resultado = "Tô todo molhado :("
elif not choveu and locomocao=='moto' :

    resultado = "Tô seco :)"

    print(resultado)

