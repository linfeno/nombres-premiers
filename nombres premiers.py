def error(i):
	k="AGGTCC"
	while type(k)==str:
		g=input(f"Entrez {i} : ")
		try :
			k=int(g)
		except :
			print("Ce n'est pas un nombre !")
			print("ENCULÉ !")
			print(" ")
	return k
	
	
n=error("n")
l=0
print(f"Les nombres premiers entre 1 et {n} sont : ")
for i in range(1,int(n)+1):
	t=0
	for j in range(1,int(i)+1):
		if int(i)%j==0:
			t+=1
		else :
			continue
	if t==2 :
		l+=1
		print(f"{i} ; n°{l}")