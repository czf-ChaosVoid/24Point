"query"
from .model import NTuple,NTupleWithSolve
from .file import File

class Query:
    __slots__ = ("datas",)
    @classmethod
    def analysis(cls,data:NTupleWithSolve) -> str:
        items = [(num,str(num)) for num in data.n_tuple.nums]

        for op in data.solve:
            i, j = op.address
            operator = op.opreation_type

            val_i, expr_i = items[i]
            val_j, expr_j = items[j]

            new_val = operator.calculate((val_i, val_j))

            new_expr = f"({expr_i} {operator.value} {expr_j})"

            if i > j:
                i, j = j, i
            del items[j]
            del items[i]

            items.append((new_val, new_expr))
            items.sort(key=lambda pair: pair[0])

        return items[0][1]

    def query(self,data:tuple[int,...]) -> str:
        nt = NTuple(len(data),data)
        for i in self.datas:
            if nt == i.n_tuple:
                return self.__class__.analysis(i)
        return "无四则运算解"

    def load(self,length:int=4):
        #每组NTupleWithSolve长度为4n-3 = 13
        data = File().read_data()
        m = 4*length-3
        n = len(data)//m
        assert n*m == len(data)
        datas:list[NTupleWithSolve] = list()
        for i in range(n):
            si = i*m
            datas.append(NTupleWithSolve.from_bytes(data[si:si+13]))
        self.datas:tuple[NTupleWithSolve,...] = tuple(datas)