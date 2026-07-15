from .file import File
from .search import Search
from .model import NTupleWithSolve
from .query import Query

def main():
    mode = input("s.寻找解 q.查询解")
    assert mode == "s" or mode == "q","选项无效"
    match mode:
        case "s":
            File().write_data(b"".join(map(lambda nts: NTupleWithSolve.to_bytes(nts),Search().solve())))
            exit()
        case "q":
            Q = Query()
            Q.load()
            while True:
                sdata = input("输入一个四元组,用空格分隔,范围为1~30")
                data = tuple(sorted(map(int,sdata.split())))
                print(Q.query(data))



