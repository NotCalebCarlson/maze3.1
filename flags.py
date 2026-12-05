# pyright: reportExplicitAny=false, reportAny=false
from types import FunctionType
from typing import Any
from sys import argv


application_flags: dict[str, tuple[FunctionType, list[Any]]] = {}


def flag(flag_string: str, argument_types: list[Any]) -> FunctionType:
    """ Decorator function to register program flags.
    This decorator does not modify the decorated functions, it only adds them to a list.
    Args:
        argument_types: A list describing the types of arguments the function can take
    Returns:
        A function pointing to the original, decorated function
    """
    def wrapper(function: FunctionType) -> FunctionType:
        application_flags[flag_string] = (
            function,
            argument_types
        )
        return function
    return wrapper


@flag('-h', [str])
def help(callback: str = "") -> None:
    """ Displays this help message
    Args:
        callback: (optional) which flag to display a help message for.
        If left blank, a help message for all functions will be shown.
    """
    ind: str = ""
    print(f"{ind}Usage:")
    ind += "\t"

    for flag in application_flags.keys() if not callback else [callback,]:
        diciontary_entry: tuple[FunctionType, list[Any]] = application_flags[flag]
        function: FunctionType = diciontary_entry[0]
        parameters: list[Any] = diciontary_entry[1]

        print(f"{ind}{function.__name__}({flag}) {parameters}:")
        ind += "\t"
        docstring: str | None = function.__doc__
        if docstring:
            docstring = docstring.replace("\n", f"\n{ind}")
        print(f"{ind}{docstring}\n")
        ind = ind[:-1]


def process_flags() -> None:
    """ This function will inspect any arguments passed to the program through sys.argv() and
    then call any appropriate callback functions.
    """
    given_flag: str = ""
    given_parameters: list[Any] = []

    if len(argv) == 1:
        return
    if len(argv) >= 2:
        given_flag = argv[1]
    if len(argv) >= 3:
        given_parameters = argv[2:]

    if given_flag not in application_flags.keys():
        help()
        return

    function: FunctionType
    argument_types: list[Any]
    function, argument_types = application_flags[given_flag]

    if len(given_parameters) > len(argument_types):
        help(given_flag)
        return

    converted_parameters: Any = []
    for type, parameter in zip(argument_types, given_parameters):
        try:
            converted_parameters.append(type(parameter))
        except Exception:
            print(f"[Error] Unable to convert parameter '{parameter}' to type '{type.__name__}'")
            help(given_flag)
            return

    function(*converted_parameters)
