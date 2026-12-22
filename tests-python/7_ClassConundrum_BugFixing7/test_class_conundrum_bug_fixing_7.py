class List:
    def __init__(self,type):
        self.type=type
        self.items=[]
        self.count=0
    
    def add(self,item):
        if type(item)!=self.type:
            item_type="str" if self.type==str else "int" if self.type==int else "float"
            return "This item is not of type: %s" %(item_type)
        self.items+=[item]
        self.count+=1
        
        # return item # before fix
        return self


def test_class_conundrum_bug_fixing_7():
    my_list=List(str)
    assert my_list.add('Hello').count == 1
    assert my_list.add(5) == "This item is not of type: str"
    assert my_list.add(' ').add('World!').count == 3

    my_list=List(int)
    assert my_list.add('Hello') == "This item is not of type: int"
    assert my_list.add(5).count == 1
    assert my_list.add(8).add(9).count == 3
