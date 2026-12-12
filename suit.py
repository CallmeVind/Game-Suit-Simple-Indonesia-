import random 
komputer = random.choice(["gunting", "batu", "kertas"])
player = str(input("masukkan pilihan mu(batu,gunting,kertas): ")).lower()
if player == komputer:
    print("seri")
    print(f"komputer memilih: {komputer}")
elif player == "batu" and komputer == "gunting":
    print("kamu menang")
    print(f"komputer memilih {komputer}")
elif player == "gunting" and komputer == "kertas":
    print("kamu menang")
    print(f"komputer memilih: {komputer}")
elif player == "kertas" and komputer == "batu":
    print("kamu menang")
    print(f"komputer memilih: {komputer}")
else:
    print("kamu kalah")
    print(f"komputer memilih: {komputer}")