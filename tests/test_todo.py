from lib.todo import *

#Test the todo function, returns True,. If it finds #TODO, return true
def test_includes_todo_check():
    #Parameters: string #TODO
    result =  includes_todo("#TODO buy milk")
    assert result == True
    
#Test the todo function, if it doesn't contain a #
def test_does_not_include_hash():
    result = includes_todo("TODO buy milk")
