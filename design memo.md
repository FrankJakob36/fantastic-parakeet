design memo

A tree is appropriate for the doctor structure because it builds hierarchal style relationships. What this means is there are managers or parent nodes, which have direct reports or child nodes. For example the doctor “Doctor Croft” supervises and oversees the doctors “Phan” and “Goldman” Trees are the most effective data structure to traverse these reporting lines. If you were to use a list on the other hand, it would be linear and take forever.

An engineer might use these Preorder, Inorder, and Postorder traversals in the following scenarios.

Preorder: Used for top down operations where parents are processed before the child nodes. For example printing an organization chart, starting with the ceo and passing through directors, supervisors, and employees.

Inorder: These are used in Binary Search Trees which visits nodes in a specific, and sorted order. This would be used to model workflow where managers reports are processed first, then the manager themselves and then other reports.

Postorder: This is for a bottom up approach meaning children must be processed before the parent. This would be used for deleting a data tree. You have to remove the children before you get rid of the parents.



Heaps help simulate real time systems like emergency intake by guaranteeing that the most urgent patient is always at the root of the tree. So when nurses need to look at the patient in the most need they can simply use the peek() function as to find them instead of searching.  This also brings efficient updates to the table, now new patients can simply be inserted and the current patient being seen can simply be removed. This structure is stored in Logarithmic time, meaning that you don’t have to constantly resort a list when you want to make a change or when you make one.