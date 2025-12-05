# Day1

## Problem

Problem is divided into two parts:
1. Find the number of times the dial lands zero after every "L" or "R" operation
2. Find the number of times the dial touches zero throughout the "L" or "R" operations.

## Solution

### Part 1

Solution to part 1 involves:
- Make sure the cursor is within the range (0-99) after every operation
- After every operation check if the dial has landed 0.
    - If yes, then increment count
- For operations whose rotation is greater than 99 i.e 1 rotation or more,
    - Find the indirect distance i.e actual distance % 100
    - Use this as the new rotation distance

### Part 2

Solution to part 2 uses part 1 solution with some additional checks and operations:
- For operations whose rotation is greater than 1 roation,
    - Find the indirect distance and also the number of full rotations to achieve it
    - n rotations means n 0 touches
- Check for zero crossing for both "L" and "R" operations
    - Make sure the previous and current dial positions are between 0 and 100
    - We don't want crossing with either cursor positions being at 0
- Count the number of full rotations and zero crossing
    - This is the intermediate answer to final answer
- Final answer is zero touches + zero landings

## Feedback

Feel free to give feedbacks on the solution.

