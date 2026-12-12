class Person:
    def __init__(self, first_name, last_name):
        self._first_name = first_name
        self._last_name = last_name
        
    def greet(self) -> str:
        return f'Hello, {self._first_name} {self._last_name}!'


def test_greetings_with_first_name_and_last_name():
    person = Person('Bob', 'Smith')
    assert person.greet() == 'Hello, Bob Smith!'

    person = Person('Montgomery', 'Montgomery')
    assert person.greet() == 'Hello, Montgomery Montgomery!'

    person = Person('Nosferatu', 'Alucard')
    assert person.greet() == 'Hello, Nosferatu Alucard!'

    person = Person('Ceres', 'Victoria')
    assert person.greet() == 'Hello, Ceres Victoria!'
    