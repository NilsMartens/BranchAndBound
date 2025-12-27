import pulp
"""
class Lgs:
    def __init__(self, goal, constraints):
        self.goal = goal
        self.constraints = constraints

    def solve(self):
        print(self.lgs)

Problem = Lgs([[1,2,3],[4,5,6],[7,8,9]])

Problem.solve()
"""

prob = pulp.LpProblem("MinProblem", pulp.LpMinimize)
x = pulp.LpVariable("x", lowBound=0)
y = pulp.LpVariable("y", lowBound=0)

prob += 5*x + y  # Zielfunktion
prob += 4*x + 2*y >= 9 #constraints
prob += -1*x + 3*y >= 0
prob += -2*x + 2*y <= 3

prob.solve()

print("x =", x.value(), "y =", y.value())

#mehrere Var auf einmal deklarieren, dann matrix erzeugen