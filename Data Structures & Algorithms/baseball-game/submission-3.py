class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for i in range(len(operations)):
            if operations[i] == "D":
                record.append(int(record[len(record)-1]) * 2)
            elif operations[i] == "+":
                record.append(int(record[len(record)-1]) + int(record[len(record)-2]))
            elif operations[i] == "C":
                record.pop()
            else:
                record.append(int(operations[i]))
        return sum(record)   
        #total_rec = 0
        #for i in range(len(record)):
         #   total_rec += int(record[i])
        #return total_rec