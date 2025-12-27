import operator
from typing import List, Tuple, Dict

class LProblem:

    legal_ops = ["<", "<="]
    """
    This class displays and solves a linear programming problem.
    """
    def __init__(self, mode:str, variables:list, objective:list, constraints:list):
        """
        sense: 'max' oder 'min'
        variables: ["x","y","z"]
        objective: [c1,c2,c3]
        constraints: z.B.
            [3,2,0,"<",0,0,5]
            [5,1,0,"<=",3,0,0]
        Format:
        [a1 ... an | op | b1 ... bn | const]
        """

        if mode not in ("max", "min"):
            raise ValueError("mode muss 'max' oder 'min' sein")

        valid_ops = ["<", "<=", ">", ">=", "="]

        self.mode = mode
        self.variables = variables                    # Liste von Variablennamen
        self.objective = objective                    # Zielfunktion
        self.constraints = constraints                # Matrix

        self.var_count = len(variables)
        self.op_index = self.var_count
        self.right_start = self.var_count + 1



    def to_text(self):
        """Gibt das LP als gut lesbaren Text zurück."""

        # Zielfunktion
        text = f"{self.mode} z = " + " + ".join(
            f"{c}{v}" for c, v in zip(self.objective, self.variables) if c != 0
        ) + "\n"


        # constraints
        for row in self.constraints:
            left = " + ".join(
                f"{coef}{var}"
                for coef, var in zip(row[:self.var_count], self.variables)
                if coef != 0
            )

            op = row[self.op_index]

            right_vars = row[self.right_start:-1]
            const = row[-1]

            right = " + ".join(
                f"{coef}{var}"
                for coef, var in zip(right_vars, self.variables)
                if coef != 0
            )

            if const != 0:
                right += (" + " if right else "") + str(const)

            text += f"{left} {op} {right}\n"

        return text

    def solve(self):
        """
        Solves the linear programming problem using simplex algorithm.
        """

        # TODO: Allow all Operators
        for i, constraint in enumerate(self.constraints):
            if constraint[self.op_index] not in self.legal_ops:
                raise ValueError(f"Constraint {i}: Only </<= accepted")


        for constraint in self.constraints:
            if (len(constraint) - 1) - (self.op_index + 1) != 0:
                constraint[]


lp = LProblem(
    mode="max",
    variables=["x1","x2","x3","x4"],
    objective=[1,2,3,4],
    constraints=[
        [3,2,1,5, "<", 25],
        [5,1,3,4, "<", 13]
    ]
)

#print(lp.to_text())
lp.solve()