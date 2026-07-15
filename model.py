"models"
from dataclasses import dataclass
from enum import Enum
from typing import Self,cast
from copy import deepcopy

EPS:float = 1e-9

class Opreator(Enum):
    add = "+"
    mul = "*"
    sub = "-"
    div = "/"

    def calculate(self,nums:tuple[float|int,float|int]) -> float|int:
        match self.value:
            case "+":
                return nums[0] + nums[1]
            case "-":
                return nums[0] - nums[1]
            case "*":
                return nums[0] * nums[1]
            case "/":
                return nums[0] / nums[1] if nums[1] != 0 else float("nan")

@dataclass(slots=True,frozen=True)
class Opreation:
    length:int
    address:tuple[int,int]
    opreation_type:Opreator

    def _judge(self,address_data:tuple[int,int]) -> bool:
        if address_data[0] < 0 or address_data[1] < 0:
            return False
        if address_data[0] >= self.length or address_data[1] >= self.length:
            return False
        return True

    def __post_init__(self) -> None:
        assert self._judge(self.address)

    def _to_bytes(self) -> bytes:
        return bytes([self.address[0]])+bytes([self.address[1]])+self.opreation_type.value.encode()
    
    def to_bytes(self) -> bytes:
        return self._to_bytes()

    @classmethod
    def _from_bytes(cls,length:int,data:bytes) -> Self:
        return cls(length,(int(data[0]),int(data[1])),Opreator(chr(data[2])))
    
    @classmethod
    def from_bytes(cls,length:int,data:bytes) -> Self:
        return cls._from_bytes(length,data)


@dataclass(slots=True)
class NTuple:
    length:int = 4
    nums:tuple[float|int,...] = (1,1,1,1) #中间可能出现小数
    
    @classmethod
    def step(cls,data:Self,method:Opreation) -> Self:
        ret:Self = cls()
        ret.length = data.length - 1
        address1:int = method.address[0]
        address2:int = method.address[1]
        back_num:float|int = method.opreation_type.calculate((data.nums[address1],data.nums[address2]))
        if address1 > address2:
            address1,address2 = address2,address1
        ret.nums = tuple(sorted(list(data.nums[0:address1])+list(data.nums[address1+1:address2])+list(data.nums[address2+1:])+[back_num]))
        return ret
    @classmethod
    def build(cls,nums:tuple[float|int,...]) -> Self:
        return cls(len(nums),nums)
    @classmethod
    def to_bytes(cls,data:Self) -> bytes:
        assert all(isinstance(x, int) for x in data.nums)
        return bytes(cast(tuple[int,...],data.nums))
    @classmethod
    def from_bytes(cls,data:bytes) -> Self:
        return cls(len(data),tuple(data))

@dataclass(slots=True)
class NTupleWithSolve:
    n_tuple:NTuple
    solve:tuple[Opreation,...]

    def _judge(self) -> bool:
        jnt = deepcopy(self.n_tuple)
        s = deepcopy(self.solve)
        while jnt.length > 1:
            jnt = NTuple.step(jnt,s[0])
            s = s[1:]
        return abs(jnt.nums[0]-24) < EPS

    def __post_init__(self):
        assert len(self.solve) == self.n_tuple.length - 1
        # assert self._judge()

    @classmethod
    def to_bytes(cls,data:Self) -> bytes:
        return NTuple.to_bytes(data.n_tuple)+b''.join([i.to_bytes() for i in data.solve])
    
    @classmethod
    def from_bytes(cls,data:bytes) -> Self:
        #设数组长为n,则len(data) = n + (n-1)*3 = 4n-3
        n:int = (3+len(data))//4
        assert len(data) == 4*n-3

        nt:NTuple = NTuple.from_bytes(data[:n])
        
        ops:list[Opreation] = list()
        for i in range(n-1):
            op_len = n-i
            start = n + i*3
            op_bytes = data[start:start+3]
            ops.append(Opreation.from_bytes(op_len, op_bytes))
        
        return cls(nt,tuple(ops))
    
    @classmethod
    def judge(cls,nt:NTuple,solve:tuple[Opreation,...]):
        jnt = deepcopy(nt)
        s = list(solve)
        while jnt.length > 1:
            jnt = NTuple.step(jnt,s[0])
            s = s[1:]
        return abs(jnt.nums[0]-24) < EPS