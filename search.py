"search"
from dataclasses import dataclass,field
from .model import Opreation,Opreator,NTupleWithSolve,NTuple
from itertools import combinations_with_replacement,product

@dataclass(slots=True)
class Search:
    length:int = 4
    num_range:tuple[int,int] = (1,31)
    available_opreation:tuple[tuple[Opreation,...],...] = field(init=False)

    def __post_init__(self):
        ao_list:list[tuple[Opreation,...]] = list()
        for l in range(self.length,1,-1):
            back_list:list[Opreation] = list()
            for i in range(l):
                for j in range(l):
                    if i == j:
                        continue
                    for o in Opreator:
                        if o == Opreator.add or o == Opreator.mul:
                            if j<i:
                                continue
                        back_list.append(Opreation(l,(i,j),o))
            ao_list.append(tuple(back_list))
        self.available_opreation = tuple(ao_list)

    def solve(self) -> tuple[NTupleWithSolve,...]:
        ret:list[NTupleWithSolve] = list()
        init_nt:tuple[NTuple,...] = tuple(map(NTuple.build,combinations_with_replacement(range(*self.num_range),self.length)))
        for nt in init_nt:
            for solve in product(*self.available_opreation):
                if not NTupleWithSolve.judge(nt,solve):
                    continue
                nts = NTupleWithSolve(nt,solve)
                ret.append(nts)
                break
        return tuple(ret)


