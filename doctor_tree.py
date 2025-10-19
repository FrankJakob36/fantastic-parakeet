class DoctorNode:
    """A node in the doctor reporting tree."""
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None

    def __repr__(self):
        # Helper for debugging
        return f"DoctorNode({self.name})"

class DoctorTree:
    """Manages the doctor reporting structure."""
    def __init__(self):
        self.root = None

    def _find_node(self, current_node, parent_name):
        """
        Recursively searches for a node by name.
        This is a helper for insert().
        """
        if current_node is None:
            return None
        
        if current_node.name == parent_name:
            return current_node
        
        # Search left subtree
        found_left = self._find_node(current_node.left, parent_name)
        if found_left:
            return found_left
        
        # If not in left, search right subtree
        return self._find_node(current_node.right, parent_name)

    def insert(self, parent_name, new_doctor_name, side):
        """
        Inserts a new doctor under a specified parent on a specified side.
        """
        new_node = DoctorNode(new_doctor_name)
        
        if self.root is None:
            print("Error: Tree is empty. Set the root first.")
            return

        # Find the parent node
        parent_node = self._find_node(self.root, parent_name)
        
        if not parent_node:
            print(f"Error: Parent node '{parent_name}' not found.")
            return

        # Insert based on side
        if side == "left":
            if parent_node.left:
                print(f"Error: Left child of '{parent_name}' already exists.")
            else:
                parent_node.left = new_node
        elif side == "right":
            if parent_node.right:
                print(f"Error: Right child of '{parent_name}' already exists.")
            else:
                parent_node.right = new_node
        else:
            print("Error: Invalid side. Must be 'left' or 'right'.")

    # --- Traversal Methods ---

    def preorder(self, start_node):
        """Returns a list of names in preorder (Root, Left, Right)."""
        results = []
        self._preorder_recursive(start_node, results)
        return results

    def _preorder_recursive(self, node, results):
        if node is None:
            return
        results.append(node.name)
        self._preorder_recursive(node.left, results)
        self._preorder_recursive(node.right, results)

    def inorder(self, start_node):
        """Returns a list of names in inorder (Left, Root, Right)."""
        results = []
        self._inorder_recursive(start_node, results)
        return results

    def _inorder_recursive(self, node, results):
        if node is None:
            return
        self._inorder_recursive(node.left, results)
        results.append(node.name)
        self._inorder_recursive(node.right, results)

    def postorder(self, start_node):
        """Returns a list of names in postorder (Left, Right, Root)."""
        results = []
        self._postorder_recursive(start_node, results)
        return results

    def _postorder_recursive(self, node, results):
        if node is None:
            return
        self._postorder_recursive(node.left, results)
        self._postorder_recursive(node.right, results)
        results.append(node.name)


# --- Main execution to test the implementation ---
if __name__ == "__main__":
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Croft")

    # Insert values as per the example
    tree.insert("Dr. Croft", "Dr. Goldsmith", "right")
    tree.insert("Dr. Croft", "Dr. Phan", "left")
    tree.insert("Dr. Phan", "Dr. Carson", "right")
    tree.insert("Dr. Phan", "Dr. Morgan", "left")

    print("--- Doctor Reporting Tree ---")
    '''
             Dr. Croft
            /           \
       Dr. Phan      Dr. Goldsmith
       /      \
    Dr. Morgan  Dr. Carson
    '''

    # Test traversals
    print("\nPreorder Traversal (Top-down report):")
    print(tree.preorder(tree.root))
    # Expected: ["Dr. Croft", "Dr. Phan", "Dr. Morgan", "Dr. Carson", "Dr. Goldsmith"]

    print("\nInorder Traversal (Sequential review):")
    print(tree.inorder(tree.root))
    # Expected: ["Dr. Morgan", "Dr. Phan", "Dr. Carson", "Dr. Croft", "Dr. Goldsmith"]

    print("\nPostorder Traversal (Bottom-up report):")
    print(tree.postorder(tree.root))
    # Expected: ["Dr. Morgan", "Dr. Carson", "Dr. Phan", "Dr. Goldsmith", "Dr. Croft"]

    # Test edge cases
    print("\n--- Edge Case Tests ---")
    # Parent doesn't exist
    tree.insert("Dr. Who", "Dr. Pond", "left")
    # Invalid side
    tree.insert("Dr. Croft", "Dr. Noble", "top")
    # Spot already taken
    tree.insert("Dr. Phan", "Dr. Oswald", "left")