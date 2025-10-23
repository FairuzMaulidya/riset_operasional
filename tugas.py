from gurobipy import Model, GRB

# Model
m = Model("Distribusi_Logistik")

# Variabel Keputusan
x1A = m.addVar(lb=0, name="x1A")
x1B = m.addVar(lb=0, name="x1B")
x1C = m.addVar(lb=0, name="x1C")
x2A = m.addVar(lb=0, name="x2A")
x2B = m.addVar(lb=0, name="x2B")
x2C = m.addVar(lb=0, name="x2C")

# Fungsi Tujuan
m.setObjective(5000*(20*x1A + 25*x1B + 15*x1C +
                     20*x2A + 25*x2B + 15*x2C), GRB.MINIMIZE)

# Kendala kapasitas
m.addConstr(x1A + x1B + x1C <= 100, "kapasitas_truk1")
m.addConstr(x2A + x2B + x2C <= 100, "kapasitas_truk2")

# Kendala permintaan
m.addConstr(x1A + x2A == 60, "permintaan_A")
m.addConstr(x1B + x2B == 80, "permintaan_B")
m.addConstr(x1C + x2C == 40, "permintaan_C")

# Optimize
m.optimize()

# Output
for v in m.getVars():
    print(f"{v.varName} = {v.x}")

print("Total Biaya =", m.objVal)
