from lib.todo import *

#Test the todo function, returns True,. If it finds #TODO, return true
def test_includes_todo_check():
    #Parameters: string #TODO
    result =  includes_todo("#TODO buy milk")
    assert result == True
    
#Test the todo function, if it doesn't contain a #
def test_does_not_include_hash():
    result = includes_todo("TODO buy milk")
    assert result == False

"""Test lower case todo and the result will return False"""

def test_todo_lowercase_check():
    result = includes_todo("todo buy bread")
    assert result == False


"""Test with an empty string will return False"""

def test_empty_string_todo():
    result = includes_todo("")
    assert result == False 

"""Test if #TODO at the end of string returns True"""

def test_todo_at_the_end():
    result = includes_todo("buy milk #TODO")
    assert result == True

"""Test with #todo in a string will return False"""

def test_hash_lowercase_todo():
    result = includes_todo("#todo buy chocolate and bread")
    assert result == False
    

