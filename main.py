import time
import sys

# TODO: Add optional input validation (e.g., reject non-integer values) when this function is used with user-provided data.
# TODO: Add a simple CLI entry point so users can run sorting + visualization directly from terminal.
# TODO: Add a configurable speed parameter (CLI or function arg) to control visualization delay globally.

# ANSI color codes
class Colors:
    RESET = "\033[0m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"


def display_array(arr, comparing_indices=None, sorted_indices=None, pass_num=0, total_passes=0, delay=0.05):
    """
    In-place redraw visualization of array state.
    
    - Uses ANSI escape codes to clear and redraw on same line
    - Shows array values with color coding:
      * YELLOW for elements being compared
      * RED for elements being swapped
      * GREEN for elements already sorted
      * CYAN for unsorted elements
    - Displays pass counter (e.g., "Pass 3/5")
    
    Args:
        arr: List of integers to display
        comparing_indices: Tuple of (i, j) indices currently being compared
        sorted_indices: Set of indices that are in final sorted position
        pass_num: Current pass number
        total_passes: Total expected passes
        delay: Delay in seconds between redraws

    TODO:
        - Add a non-ANSI fallback mode for terminals that do not support color escapes.
    """
    if not sorted_indices:
        sorted_indices = set()
    if not comparing_indices:
        comparing_indices = (-1, -1)
    
    # Build visual representation of array
    display_str = f"Pass {pass_num}/{total_passes} | "
    
    for idx, val in enumerate(arr):
        # Color-code elements based on state
        if idx in sorted_indices:
            colored_val = f"{Colors.GREEN}{val}{Colors.RESET}"
        elif idx in comparing_indices:
            colored_val = f"{Colors.YELLOW}{val}{Colors.RESET}"
        else:
            colored_val = f"{Colors.CYAN}{val}{Colors.RESET}"
        
        display_str += f"[{colored_val}] "
    
    # Use \r to clear previous line (in-place redraw)
    sys.stdout.write("\r" + display_str)
    sys.stdout.flush()
    
    # Add delay for visualization
    time.sleep(delay)


def bubble_sort(arr, visualize=False):
    """
    Bubble sort with optional in-place visualization.
    
    Args:
        arr: List of integers to sort
        visualize: Boolean to enable in-place redraw visualization
        
    Returns:
        Sorted list

    TODO:
        - Add optional metrics output (comparisons, swaps, elapsed time) for report analysis.
    """
    n = len(arr)
    sorted_indices = set()
    pass_num = 0

    for i in range(n):
        swapped = False
        pass_num += 1

        for j in range(0, n - i - 1):
            # Mark the last i elements as sorted
            for k in range(n - i, n):
                sorted_indices.add(k)
            
            if visualize:
                # Call display_array with current state
                display_array(arr, comparing_indices=(j, j + 1), sorted_indices=sorted_indices, 
                            pass_num=pass_num, total_passes=n, delay=0.05)
            
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    if visualize:
        # Mark all elements as sorted at the end
        sorted_indices = set(range(n))
        display_array(arr, sorted_indices=sorted_indices, pass_num=pass_num, total_passes=pass_num, delay=0.05)
        print()  # Newline after visualization

    return arr
