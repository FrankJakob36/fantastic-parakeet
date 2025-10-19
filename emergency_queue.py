class Patient:
    """Stores patient data."""
    def __init__(self, name, urgency):
        self.name = name
        self.urgency = urgency # 1 is most urgent

    def __repr__(self):
        """Provides a clean string representation for printing."""
        return f"{self.name} ({self.urgency})"

class MinHeap:
    """Manages the emergency patient queue using a min-heap."""
    
    def __init__(self):
        # data[0] is always the root and the highest priority (lowest urgency)
        self.data = []

    # --- Internal Helper Methods ---
    
    def _parent_index(self, index):
        return (index - 1) // 2

    def _left_child_index(self, index):
        return 2 * index + 1

    def _right_child_index(self, index):
        return 2 * index + 2

    def _has_left_child(self, index):
        return self._left_child_index(index) < len(self.data)

    def _has_right_child(self, index):
        return self._right_child_index(index) < len(self.data)

    def _swap(self, i1, i2):
        """Swaps two patients in the heap data list."""
        self.data[i1], self.data[i2] = self.data[i2], self.data[i1]

    # --- Public Heap Operations ---

    def heapify_up(self, index):
        """
        Restores heap property by moving a node up the tree.
        Called after an insert.
        """
        parent_idx = self._parent_index(index)
        # While we are not at the root and the current node is more urgent
        # than its parent, swap them.
        if index > 0 and self.data[index].urgency < self.data[parent_idx].urgency:
            self._swap(index, parent_idx)
            # Recurse on the new position (which is the parent's old index)
            self.heapify_up(parent_idx)

    def heapify_down(self, index):
        """
        Restores heap property by moving a node down the tree.
        Called after a removal.
        """
        smallest_child_idx = index # Assume parent is the smallest

        if self._has_left_child(index):
            left_idx = self._left_child_index(index)
            if self.data[left_idx].urgency < self.data[smallest_child_idx].urgency:
                smallest_child_idx = left_idx

        if self._has_right_child(index):
            right_idx = self._right_child_index(index)
            if self.data[right_idx].urgency < self.data[smallest_child_idx].urgency:
                smallest_child_idx = right_idx

        # If the smallest is not the parent, swap and recurse
        if smallest_child_idx != index:
            self._swap(index, smallest_child_idx)
            self.heapify_down(smallest_child_idx)

    def insert(self, patient):
        """Adds a new patient to the queue and restores the heap."""
        self.data.append(patient)
        self.heapify_up(len(self.data) - 1) # Start heapify from the last element

    def print_heap(self):
        """Prints the current state of the queue."""
        print("Current Queue:")
        if not self.data:
            print("- Empty -")
            return
        # Note: This prints the list, not a "tree".
        # The heap property is internal, not based on print order.
        for patient in self.data:
            print(f"- {patient.name} ({patient.urgency})")

    def peek(self):
        """Returns the most urgent patient without removing them."""
        if not self.data:
            return None
        return self.data[0]

    def remove_min(self):
        """Removes and returns the most urgent patient."""
        if not self.data:
            return None # Queue is empty
        
        if len(self.data) == 1:
            return self.data.pop() # Only one item, just pop it

        # Store the root (most urgent) to return later
        min_patient = self.data[0]
        
        # Move the last patient to the root
        self.data[0] = self.data.pop()
        
        # Restore the heap property from the root down
        self.heapify_down(0)
        
        return min_patient

# --- Main execution to test the implementation ---
if __name__ == "__main__":
    heap = MinHeap()
    
    print("--- Emergency Priority Queue ---")
    heap.insert(Patient("Jordan", 3))
    heap.insert(Patient("Taylor", 1)) # Most urgent
    heap.insert(Patient("Avery", 5))
    heap.insert(Patient("Riley", 2))

    heap.print_heap()
    '''
    Expected (order might vary after root):
    Current Queue:
    - Taylor (1)
    - Riley (2)
    - Avery (5)
    - Jordan (3)
    '''

    print("\n--- Peeking ---")
    next_up = heap.peek()
    if next_up:
        print(f"Next patient is: {next_up.name} ({next_up.urgency})") # Taylor, 1
    
    print("\n--- Serving Patient ---")
    served = heap.remove_min()
    if served:
        print(f"Serving: {served.name}") # Taylor

    heap.print_heap()
    '''
    Expected (order might vary after root):
    Current Queue:
    - Riley (2)
    - Jordan (3)
    - Avery (5)
    '''
    
    print("\n--- Serving Next Patient ---")
    served = heap.remove_min()
    if served:
        print(f"Serving: {served.name}") # Riley
        
    heap.print_heap()
    '''
    Expected:
    Current Queue:
    - Jordan (3)
    - Avery (5)
    '''