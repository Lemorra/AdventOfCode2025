from pathlib import Path
from typing import Generator

CWD = Path(__file__).parent.resolve()

INPUT_FILE = "input.txt"

START_POINT = 50


def stream_input(file_name: str) -> Generator[str, None, None]:
    """
    Generator to stream input file line by line.
    
    :param file_name: Name of the input file
    :type file_name: str
    """
    input_file = CWD / file_name
    with input_file.open("r") as f:
        for line in f:
            yield line.strip()

def extract_operation(line: str) -> tuple[str, int]:
    """
    Extract operation and distance from the input line.
    
    :param line: Input line containing operation and distance
    :type line: str
    """
    operation = "add" if line.startswith("R") else "subtract"
    dist = int(line[1:])
    return operation, dist

def perform_operation(cursor: int, operation: str, dist: int) -> tuple[int, int]:
    """
    Perform the operation on the cursor based on the distance.
    
    :param cursor: Current cursor position
    :type cursor: int
    :param operation: Operation to perform ("add" or "subtract")
    :type operation: str
    :param dist: Distance to move
    :type dist: int
    :return: Updated cursor position and number of full rotations
    :rtype: tuple[int, int]
    """
    indirect_dist = dist % 100
    n_rotations = dist // 100
    if operation == "add":
        cursor += indirect_dist
    elif operation == "subtract":
        cursor -= indirect_dist
    return cursor, n_rotations

def check_zero_landing(cursor: int) -> bool:
    """
    Check if the cursor is landing on zero.
    
    :param cursor: Current cursor position
    :type cursor: int
    :return: True if landing on zero, False otherwise
    :rtype: bool
    """
    if cursor == 0:
        return True
    return False

def is_full_rotation(rotations: int) -> bool:
    """
    Check if there are any full rotations.
    
    :param rotations: Number of full rotations
    :type rotations: int
    :return: Description of whether there are full rotations
    :rtype: bool
    """
    return rotations > 0

def is_left_zero_crossing(prev_cursor: int, cursor: int, operation: str) -> bool:
    """
    Check for left zero crossing.
    
    :param prev_cursor: Position of the cursor before the operation
    :type prev_cursor: int
    :param cursor: Current position of the cursor
    :type cursor: int
    :param operation: Operation performed ("add" or "subtract")
    :type operation: str
    :return: True if left zero crossing occurred, False otherwise
    :rtype: bool
    """
    status = False
    if operation == "subtract" and prev_cursor < cursor and prev_cursor > 0 and cursor < 100:
        status = True
    
    return status

def is_right_zero_crossing(prev_cursor: int, cursor: int, operation: str) -> bool:
    """
    Check for right zero crossing.
    
    :param prev_cursor: Position of the cursor before the operation
    :type prev_cursor: int
    :param cursor: Current position of the cursor
    :type cursor: int
    :param operation: Operation performed ("add" or "subtract")
    :type operation: str
    :return: True if right zero crossing occurred, False otherwise
    :rtype: bool
    """
    status = False
    if operation == "add" and prev_cursor > cursor and prev_cursor < 100 and cursor > 0:
        status = True
    
    return status

def is_zero_crossing(prev_cursor: int, cursor: int, operation: str, rotations: int) -> bool:
    """
    Check if there is any zero crossing.
    
    :param prev_cursor: Position of the cursor before the operation
    :type prev_cursor: int
    :param cursor: Current position of the cursor
    :type cursor: int
    :param operation: Operation performed ("add" or "subtract")
    :type operation: str
    :param rotations: Number of full rotations
    :type rotations: int
    :return: True if any zero crossing occurred, False otherwise
    :rtype: bool
    """
    rot_status = is_full_rotation(rotations)
    left_status = is_left_zero_crossing(prev_cursor, cursor, operation)
    right_status = is_right_zero_crossing(prev_cursor, cursor, operation)

    return rot_status or left_status or right_status

def get_zero_touch_count(prev_cursor: int, cursor: int, operation: str, rotations: int) -> int:
    """
    Get the count of zero touches based on the operation and rotations.
    
    :param prev_cursor: Position of the cursor before the operation
    :type prev_cursor: int
    :param cursor: Current position of the cursor
    :type cursor: int
    :param operation: Operation performed ("add" or "subtract")
    :type operation: str
    :param rotations: Number of full rotations
    :type rotations: int
    :return: Count of zero touches
    :rtype: int
    """
    count = 0
    if is_full_rotation(rotations):
        count += rotations
    if is_left_zero_crossing(prev_cursor, cursor, operation):
        count += 1
    if is_right_zero_crossing(prev_cursor, cursor, operation):
        count += 1

    return count


def circular_correction(cursor: int) -> int:
    """
    Correct the cursor position to ensure it stays within the circular range of 0-99.
    
    :param cursor: Current cursor position
    :type cursor: int
    :return: Corrected cursor position
    :rtype: int
    """
    if cursor < 0:
        return 100 + cursor
    elif cursor > 99:
        return cursor - 100
    return cursor

def crack_it():
    """
    Crack the secret entrance by processing the input operations.
    """
    cursor = START_POINT
    zero_landing_count = 0
    zero_touch_count = 0
    for line in stream_input(INPUT_FILE):
        prev_cursor = cursor
        operation, dist = extract_operation(line)
        cursor, n_full_rotations = perform_operation(cursor, operation, dist)
        cursor = circular_correction(cursor)

        if check_zero_landing(cursor):
            zero_landing_count += 1

        if is_zero_crossing(prev_cursor, cursor, operation, n_full_rotations):
            zero_touch_count += get_zero_touch_count(prev_cursor, cursor, operation, n_full_rotations)

        if check_zero_landing(cursor):
            zero_touch_count += 1


    return zero_landing_count, zero_touch_count

if __name__ == "__main__":
    zero_land, zero_touch = crack_it()
    print(f"Number of times landing on zero: {zero_land}")
    print(f"Number of times crossing zero: {zero_touch}")