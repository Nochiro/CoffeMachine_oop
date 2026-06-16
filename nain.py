from prettytable import PrettyTable
table = PrettyTable()
table.add_column("pokemon_name", ["Pikachu", "Bulbasaur", "Charizard"])
table.add_column("Type", ["Electric", "Grass", "Fire, Flying"])
table.align = "l"
print(table)